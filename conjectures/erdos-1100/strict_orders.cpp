// Enumerate strict subset-sum orders of increasing positive real weights.
#include <algorithm>
#include <array>
#include <cassert>
#include <bitset>
#include <cstdint>
#include <iostream>
#include <map>
#include <numeric>
#include <unordered_map>
#include <vector>
#include <atomic>
#include <condition_variable>
#include <deque>
#include <mutex>
#include <thread>

#ifndef WEIGHT_COUNT
#define WEIGHT_COUNT 7
#endif
constexpr int n = WEIGHT_COUNT, q = n - 1;
static_assert(3 <= n && n <= 7);
// Each point stores q numerators followed by a positive denominator.
using Point = std::array<int64_t, q+1>;
using Mask = std::bitset<1024>;
using Cell = std::vector<std::pair<Point, Mask>>;
std::vector<Point> planes;
thread_local std::unordered_map<Mask, bool> rank_cache;
std::mutex queue_mutex, output_mutex;
std::condition_variable queued;
std::deque<std::pair<Cell,size_t>> tasks;
int active=0;
std::atomic<int64_t> total{0};
constexpr int N = 1 << n;
thread_local std::array<int, N * N> hits{};
thread_local int64_t visited = 0;
std::atomic<int> best{0}, best_disjoint{0};
int64_t dot(const Point& a, const Point& b) {
    int64_t total=0;
    for (int i=0; i<=q; ++i) total+=a[i]*b[i];
    return total;
}

// A common face of two distinct vertices is an edge when its active normals
// have rank q - 1. The affine constants are omitted from this calculation.
bool rank_enough(const Mask& support) {
    if (support.count()<q-1) return false;
    auto old=rank_cache.find(support);
    if (old!=rank_cache.end()) return old->second;
    std::array<Point,q> basis{};
    std::array<int,q> pivots{};
    int rank=0;
    for (size_t i=0; i<planes.size(); ++i) {
        if (!support[i]) continue;
        auto row=planes[i];
        for (int b=0; b<rank; ++b) {
            int p=pivots[b];
            if (!row[p]) continue;
            auto value=row[p];
            auto coefficient=basis[b][p];
            int64_t divisor=0;
            for (int j=0; j<q; ++j) {
                row[j]=coefficient*row[j]-value*basis[b][j];
                divisor=std::gcd(divisor,row[j]);
            }
            if (divisor>1) for (int j=0; j<q; ++j) row[j]/=divisor;
        }
        for (int j=0; j<q; ++j) {
            if (!row[j]) continue;
            pivots[rank]=j;
            basis[rank++]=row;
            break;
        }
        if (rank==q-1) break;
    }
    bool answer=rank==q-1;
    rank_cache.emplace(support,answer);
    return answer;
}


void record_maximum(std::atomic<int>& maximum, const char* label, int score,
                    const std::array<int64_t, n>& weights, bool report_all = false) {
    if (score <= maximum.load() && !report_all)
        return;
    std::lock_guard lock(output_mutex);
    if (score <= maximum.load() && !report_all)
        return;
    maximum.store(std::max(score, maximum.load()));
    const auto divisor = std::accumulate(weights.begin(), weights.end(), int64_t{0},
                                         [](auto a, auto b) { return std::gcd(a, b); });
    std::cout << label << ' ' << score << " at";
    for (auto weight : weights)
        std::cout << ' ' << weight / divisor;
    std::cout << std::endl;
}

void score(const Cell& cell) {
    Point sample{};
    for (const auto& entry : cell)
        for (int i=0;i<=q;++i) sample[i]+=entry.first[i];
    std::array<int64_t,n> weights{};
    for (int i=0;i<q;++i) weights[i]=2*sample[i];
    weights[q]=sample[q];

    const int64_t total_weight=std::accumulate(weights.begin(),weights.end(),int64_t{0});
    std::array<int64_t,N> sums{};
    std::array<std::pair<int64_t,int>,N/2> lower_half{};
    int used=1;
    for (unsigned mask=1;mask<N;++mask){
        sums[mask]=sums[mask&(mask-1)]+weights[__builtin_ctz(mask)];
        if (2*sums[mask]<total_weight) {
            assert(used<N/2);
            lower_half[used++]={sums[mask],int(mask)};
        }
    }
    assert(used==N/2);
    std::sort(lower_half.begin(),lower_half.end());
    std::array<int,N/2-1> touched{};
    int touched_count=0, disjoint=1;
    for (int k=1;k<N/2;++k) {
        assert(lower_half[k-1].first<lower_half[k].first);
        const int left=lower_half[k-1].second, right=lower_half[k].second;
        disjoint += (left & right) == 0;
        const int key=((left&~right)<<n)|(right&~left);
        if (hits[key]++==0) touched[touched_count++]=key;
    }
    // The central complementary pair always contributes one. Every other
    // translate set splits into pairs exchanged by complementation.
    int flips=1;
    for(int k=0;k<touched_count;++k){
        const unsigned key=touched[k], used=(key>>n)|(key&(N-1));
        const int free=n-__builtin_popcount(used);
        assert(free>0);
        flips+=hits[key]==(1<<(free-1));
        hits[key]=0;
    }
    record_maximum(best, "Flips", flips, weights, n == 7 && flips > 21);
    record_maximum(best_disjoint, "Disjoint", disjoint, weights);
    if(++visited==1000000){
        visited=0;
        const auto done=total.fetch_add(1000000)+1000000;
        std::lock_guard lock(output_mutex);
        std::cerr<<done<<" chambers checked"<<std::endl;
    }
}

// A cut retains the old vertices on its side and adds every crossing edge
// intersection. Depth-first traversal keeps only the active branch in memory.
void walk(const Cell& cell, size_t j) {
    for (;j<planes.size();++j) {
        std::vector<std::pair<size_t,int64_t>> positive,negative;
        std::map<Point,Mask> zero;
        for (size_t i=0;i<cell.size();++i) {
            auto val=dot(planes[j],cell[i].first);
            if (val>0) positive.emplace_back(i,val);
            else if (val<0) negative.emplace_back(i,val);
            else {auto support=cell[i].second; support.set(j);zero.emplace(cell[i].first,support);}
        }
        if (positive.empty() || negative.empty()) continue;
        for (const auto& l:positive) for (const auto& r:negative) {
            auto common=cell[l.first].second & cell[r.first].second;
            if (!rank_enough(common)) continue;
            const auto& a=cell[l.first].first;
            const auto& b=cell[r.first].first;
            Point cross{};
            int64_t divisor=0;
            for (int k=0;k<=q;++k) {
                cross[k]=l.second*b[k]-r.second*a[k];
                divisor=std::gcd(divisor,cross[k]);
            }
            for (auto& v:cross) v/=divisor;
            common.set(j);
            zero[cross]|=common;
        }
        Cell left(zero.begin(),zero.end()),right=left;
        for (const auto& l:positive) left.push_back(cell[l.first]);
        for (const auto& r:negative) right.push_back(cell[r.first]);
        bool scheduled=false;
        if(j<350){
            std::lock_guard lock(queue_mutex);
            if(tasks.size()<32){
                tasks.emplace_back(std::move(right),j+1);
                scheduled=true;
            }
        }
        if(scheduled)queued.notify_one();
        walk(left,j+1);
        if(!scheduled)walk(right,j+1);
        return;
    }
    score(cell);
}

void worker(){
    for(;;){
        std::pair<Cell,size_t> task;
        {
            std::unique_lock lock(queue_mutex);
            queued.wait(lock,[]{return !tasks.empty() || active==0;});
            if(tasks.empty())break;
            task=std::move(tasks.front());
            tasks.pop_front();
            ++active;
        }
        walk(task.first,task.second);
        {
            std::lock_guard lock(queue_mutex);
            --active;
        }
        queued.notify_all();
    }
    total.fetch_add(visited);
}

int main() {
    Point first{}; first[0]=1; planes.push_back(first);
    for (int i=0;i<q-1;++i) {Point p{};p[i]=1;p[i+1]=-1;planes.push_back(p);}
    Point last{};last[q-1]=2;last[q]=-1;planes.push_back(last);
    Cell cell;
    for (int i=0;i<=q;++i) {
        Point point{};
        for (int j=i;j<q;++j) point[j]=1;
        point[q]=(i==q)?1:2;
        Mask support;
        for (size_t j=0;j<planes.size();++j) if (!dot(planes[j],point)) support.set(j);
        cell.emplace_back(point,support);
    }

    // All signed ternary rows encode comparisons of two disjoint subsets.
    std::map<Point, bool> unique;
    int words=1;
    for (int i=0;i<n;++i) words*=3;
    for (int id=0;id<words;++id) {
        Point row{};
        int code=id;
        for(int k=0;k<n;++k){
            const int coeff=code%3-1;
            code/=3;
            row[k]=k==n-1?coeff:2*coeff;
        }
        bool pos=false,neg=false;
        for(const auto& [point,support]:cell){
            const auto val=dot(row,point);
            pos|=val>0; neg|=val<0;
        }
        if(!pos||!neg)continue;
        const auto divisor=std::accumulate(row.begin(),row.end(),int64_t{0},
                                         [](auto a,auto b){return std::gcd(a,b);});
        const auto first=*std::find_if(row.begin(),row.end(),[](auto a){return a!=0;});
        for(auto& coeff:row) coeff /= first>0 ? divisor : -divisor;
        unique.emplace(row,true);
    }
    for(const auto& [row,unused]:unique)planes.push_back(row);
    assert(planes.size()<1024);
    std::cout<<unique.size()<<" interior planes"<<std::endl;
    tasks.emplace_back(std::move(cell),q+1);
    std::vector<std::thread> workers;
    for(int k=0;k<6;++k)workers.emplace_back(worker);
    for(auto& worker:workers)worker.join();
    if constexpr (n <= 6) {
        constexpr std::array<int64_t, 4> chambers{2, 14, 516, 124187};
        constexpr std::array<int, 4> flippable{3, 5, 8, 13};
        constexpr std::array<int, 4> disjoint{4, 7, 13, 22};
        assert(total == chambers[n - 3]);
        assert(best == flippable[n - 3]);
        assert(best_disjoint == disjoint[n - 3]);
    } else {
        assert(total == 214580603);
        assert(best == 21);
        assert(best_disjoint == 38);
    }
    std::cout<<"Completed "<<total<<" chambers, maximum "<<best<<", maximum disjoint "<<best_disjoint<<std::endl;
}
