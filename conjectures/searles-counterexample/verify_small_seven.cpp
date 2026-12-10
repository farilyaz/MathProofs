// Enumerate sorted positive seven-weight vectors with a cap of at most 100.
#include <cstdint>
#include <algorithm>
#include <array>
#include <bit>
#include <cstdlib>
#include <iostream>

using I = long long;
constexpr int n=7, N=1<<n, full=N-1;
using W=std::array<I,n>;
std::array<int,N*N> hits{};
int score(const W &w) {
    std::array<std::pair<I,int>,N> levels{};
    for (unsigned a=1;a<N;++a) {
        levels[a]={levels[a&(a-1)].first+w[std::countr_zero(a)],int(a)};
    }
    std::sort(levels.begin(),levels.end());
    for(int i=1;i<N;++i)
        if(levels[i-1].first==levels[i].first) return -1;
    std::array<int,N> seen{};
    int t=0;
    for(int i=1;i<N;++i){
        int a=levels[i-1].second,b=levels[i].second;
        int key=((a&~b)<<n)|(b&~a);
        if(!hits[key]++)seen[t++]=key;
    }
    int out=0;
    for(int i=0;i<t;++i){
        int k=seen[i], a=k>>n,b=k&full;
        out+=hits[k]==(1<<(n-std::popcount(unsigned(a|b))));
        hits[k]=0;
    }
    return out;
}


constexpr int origin=832;
constexpr int words=27;
using Word=std::uint64_t;
using Differences=std::array<Word,words>;
W weights{};
int bound=0, highest=0;
unsigned long long eligible=0, violations=0;
Word window(const Differences& d, int position){
    const int index=position/64;
    const int shift=position%64;
    return (d[index]>>shift)|(shift?d[index+1]<<(64-shift):0);
}
// Add the new weight with coefficient zero, plus one, or minus one.
Differences extend(const Differences& d,int weight,int sum){
    Differences next{};
    const int word=weight/64, bits=weight%64;
    const int begin=(origin-sum-weight)/64, end=(origin+sum+weight)/64;
    for(int i=begin;i<=end;++i){
        Word value=d[i];
        if(i-word>=0)value|=d[i-word]<<bits;
        if(i+word<words)value|=d[i+word]>>bits;
        if(bits && i-word-1>=0)value|=d[i-word-1]>>(64-bits);
        if(bits && i+word+1<words)value|=d[i+word+1]<<(64-bits);
        next[i]=value;
    }
    return next;
}
void score_candidate(int weight){
    weights[n-1]=weight;
    ++eligible;
    const int result=score(weights);
    if(result>highest || result>21){
        std::cout<<"score "<<result;
        for(auto w:weights)std::cout<<' '<<w;
        std::cout<<std::endl;
    }
    highest=std::max(highest,result);
    violations+=result>21;
}
template<class F>
void take(Word available,int start,int end,F run){
    if(end-start<63)available&=(Word(1)<<(end-start+1))-1;
    while(available){
        int shift=std::countr_zero(available);
        available&=available-1;
        run(start+shift);
    }
}
void enumerate(const Differences &d,int used,int minimum,int total){
    const int remaining=n-used;
    if(total+remaining*bound-remaining*(remaining-1)/2<N-1)return;
    const int last=bound-remaining+1;
    for(int block=minimum;block<=last;block+=64){
        take(~window(d,origin+block),block,last,[&](int w){
            weights[used]=w;
            if(remaining>2){
                enumerate(extend(d,w,total),used+1,w+1,total+w);
                return;
            }
            for(int v=std::max(w+1,N-1-total-w);v<=bound;v+=64){
                // Appending w then v creates a tie precisely when w or one of
                // v, v-w, v+w is an old signed difference. w passed above.
                const Word bad=window(d,origin+v)|window(d,origin+v-w)|window(d,origin+v+w);
                take(~bad,v,bound,score_candidate);
            }
        });
    }
}
int main(int argc,char**argv){
    if(argc!=4){
        std::cerr<<"Usage: verify-small-seven CAP FIRST LAST\n";
        return 1;
    }
    bound=std::atoi(argv[1]);
    const int lower=std::atoi(argv[2]), upper=std::atoi(argv[3]);
    if(bound>100 || lower<1 || lower>upper || upper>bound-(n-1))return 1;
    Differences d{};
    d[origin/64]=Word(1)<<(origin%64);
    for(int w=lower;w<=upper;++w){
        weights[0]=w;
        enumerate(extend(d,w,0),1,w+1,w);
    }
    std::cout<<"Finished "<<bound<<" "<<lower<<"-"<<upper<<" eligible "<<eligible<<" max "<<highest<<" counterexamples "<<violations<<std::endl;
}
