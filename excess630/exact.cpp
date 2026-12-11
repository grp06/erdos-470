#include <cassert>
#include <cstdio>
#include <cstdint>
#include <algorithm>
#ifdef NDEBUG
#error Assertions are required
#endif
using namespace std;
using I = int64_t;
using W = __int128;
constexpr I X = I(1)<<62, M=2000000;
int prevp[M+1],P[20000],n;
I counts[7],nodes,kept;
int k, p[6], e[6], err;
void rays(I L, I H){
    ++nodes;
    if(L>X+err) return;
    if(H<X){
        I q=X/(X-H);
        if(q<=M) q=prevp[q];
        if(q<=p[k-2] || (X-L+err)*(W)(q+1)<X) return;
        // Only q can work when the lower bound for X - q*d is positive.
        W d=X-(W)(X-L+err)*q;
        if(d>0){
            I u=X-(X-H)*q, s=q+1;
            while((W)u*s<X){
                if(s>X/q) return;
                s=q*s+1;
            }
            if(d*s>X) return;
        }
    }
    int j=-1; I v=X;
    for(int i=0;i<k-1;i++) if(e[i]>0){
        I t=p[i];
        for(int h=0;h<e[i] && t<X/p[i];h++) t*=p[i];
        if(t<X/p[i] && t<v) v=t,j=i;
    }
    if(j<0){
        ++kept;
        for(int i=0;i<k-1;i++) printf("%d %d ",p[i],e[i]);
        puts("");return;
    }
    e[j]=-e[j];
    rays(L,H-H/v);
    e[j]=1-e[j];
    rays(L+L/((v-1)/(p[j]-1)*p[j]),H);
    --e[j];
}
void visit(int i,int r,I L,I H){
    ++counts[r];
    if(r==1){rays(L,H);return;}
    assert(H<X);
    I bound = (W)r*X/(X-H);
    assert(bound<P[n-1]);
    while(P[i]<=bound){
        int q=P[i++];
        I l=L+L/q,h=H+H/(q-1)+1;
        if(l>X+err) continue;
        p[k-r]=q;e[k-r]=1;
        visit(i,r-1,l,h);
    }
}
int main(){
    for(int i=2;i<=M;i++){
        if(!prevp[i]){
            for(int j=2*i;j<=M;j+=i)prevp[j]=-1;
            prevp[i]=i;
            if(i>=631 && i<100000)P[n++]=i;
        }else prevp[i]=prevp[i-1];
    }
    for(k=5;k<=6;k++){
        err=(k==5?150:1);
        I a=(W)32656*X/32865;
        visit(0,k,a,a+1);
        fprintf(stderr,"%d %lld %lld %lld\n",k,(long long)counts[1],(long long)nodes,(long long)kept);
    }
}
