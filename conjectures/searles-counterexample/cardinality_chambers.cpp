// Enumerate strict subset-sum orders whose cardinality layers are separated.
#include <algorithm>
#include <array>
#include <cassert>
#include <bitset>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <numeric>
#include <unordered_map>
#include <vector>

#ifndef WEIGHT_COUNT
#define WEIGHT_COUNT 8
#endif
constexpr int n = WEIGHT_COUNT, q = n - 2;
static_assert(n == 7 || n == 8);
// Each point stores q numerators followed by a positive denominator.
using Point = std::array<int64_t, q+1>;
using Mask = std::bitset<512>;
using Cell = std::vector<std::pair<Point, Mask>>;
std::vector<Point> planes;
std::unordered_map<Mask, bool> rank_cache;
std::map<std::pair<int,int>, int64_t> histogram;
constexpr int N = 1 << n;
std::array<int, N * N> hits{};
int64_t visited = 0;
int best_flips = 0, best_edges = 0;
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


void score(const Cell& cell) {
    // Summing the homogeneous points yields a strictly positive convex average.
    Point point{};
    for (const auto& [vertex, support] : cell)
        for (int k=0;k<=q;++k) point[k]+=vertex[k];
    std::array<int64_t,n> weights{};
    const int64_t scale=point[q], base=(n+1)*scale;
    weights[0]=base;
    for (int k=1; k<n-1; ++k) weights[k]=base+2*point[k-1];
    weights[n-1]=base+scale;

    std::array<std::pair<int64_t,int>,N> order{};
    for (unsigned mask=1;mask<N;++mask)
        order[mask]={order[mask&(mask-1)].first+weights[__builtin_ctz(mask)],int(mask)};
    std::sort(order.begin(),order.end());
    std::array<int,N-1> touched{};
    int edge_count=0, touched_count=0;
    for (int k=1;k<N;++k) {
        assert(order[k-1].first<order[k].first);
        const int left=order[k-1].second, right=order[k].second;
        assert(__builtin_popcount(unsigned(left))<=__builtin_popcount(unsigned(right)));
        edge_count+=(left&right)==0;
        const int key=((left&~right)<<n)|(right&~left);
        if (hits[key]++==0) touched[touched_count++]=key;
    }
    int flip_count=0;
    for(int k=0;k<touched_count;++k){
        const unsigned key=touched[k], used=(key>>n)|(key&(N-1));
        flip_count+=hits[key]==(1<<(n-__builtin_popcount(used)));
        hits[key]=0;
    }
    if(flip_count>best_flips || edge_count>best_edges || (n==8 && flip_count==21)){
        best_flips=std::max(flip_count,best_flips);
        best_edges=std::max(edge_count,best_edges);
        std::cout << "Chamber " << visited+1 << " flips " << flip_count << " disjoint " << edge_count;
        const auto divisor=std::accumulate(weights.begin(),weights.end(),int64_t{0},
                                         [](auto a, auto b){return std::gcd(a,b);});
        for(auto w:weights)std::cout << ' ' << w/divisor;
        std::cout << std::endl;
    }
    ++histogram[{flip_count,edge_count}];
    if(++visited%1000000==0)std::cerr<<visited<<" chambers checked"<<std::endl;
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
        walk(left,j+1);
        walk(right,j+1);
        return;
    }
    score(cell);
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

    // Equal-size subset comparisons give exactly the balanced ternary rows.
    std::map<Point, bool> unique;
    int words=1;
    for (int i=0;i<n;++i) words*=3;
    for (int id=0;id<words;++id) {
        Point row{};
        int code=id, total=0;
        for(int k=0;k<n;++k){
            const int coeff=code%3-1;
            code/=3;
            total+=coeff;
            if(k>0)row[k-1]=k==n-1?coeff:2*coeff;
        }
        if(total)continue;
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
    assert(planes.size()<512);
    std::cout<<unique.size()<<" interior planes"<<std::endl;
    walk(cell,q+1);
    const int expected_flips = n == 7 ? 13 : 21;
    const int expected_edges = n == 7 ? 30 : 49;
    const int64_t expected_chambers = n == 7 ? 52956 : 57475886;
    assert(best_flips == expected_flips && best_edges == expected_edges);
    assert(visited == expected_chambers);
    if constexpr (n == 8) {
        int64_t top_orders = 0;
        for (const auto& [scores, count] : histogram)
            if (scores.first == expected_flips)
                top_orders += count;
        assert(top_orders == 6);
    }

    std::cout<<"Completed "<<n<<" weights, "<<visited<<" chambers. Flips "<<best_flips
             <<", disjoint adjacencies "<<best_edges<<std::endl;
    for(const auto& [key,value]:histogram)
        std::cout<<key.first<<' '<<key.second<<' '<<value<<'\n';
}
