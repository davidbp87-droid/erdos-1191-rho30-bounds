#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
#include <time.h>
static int n,capv[64],b[64]; static unsigned char diff[8192];
static long long nodes,budget; static uint64_t rs; static double noise,tslope,tbase;
static uint64_t rnd(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return rs;}
static int dfs(int k){
 if(k>n)return 1;
 if(++nodes>budget)return 0;
 int adm[1024],na=0;
 for(int x=b[k-1]+1;x<=capv[k];x++){int ok=1;
   for(int i=0;i<k;i++)if(diff[x-b[i]]){ok=0;break;}
   if(ok)adm[na++]=x;}
 double target=fmin(0.995,tbase+tslope*k);
 // sort by |x/cap-target|+noise*rand via simple insertion (na smallish)
 double sc[1024];
 for(int i=0;i<na;i++)sc[i]=fabs((double)adm[i]/capv[k]-target)+noise*(rnd()%10000)/10000.0;
 for(int i=1;i<na;i++){int x=adm[i];double s=sc[i];int j=i-1;
   while(j>=0&&sc[j]>s){adm[j+1]=adm[j];sc[j+1]=sc[j];j--;}adm[j+1]=x;sc[j+1]=s;}
 for(int t=0;t<na;t++){int x=adm[t];b[k]=x;
   for(int i=0;i<k;i++)diff[x-b[i]]=1;
   if(dfs(k+1))return 1;
   for(int i=0;i<k;i++)diff[x-b[i]]=0;
   if(nodes>budget)return 0;}
 return 0;
}
int main(int argc,char**argv){
 n=atoi(argv[1]);long long p=atoll(argv[2]),q=atoll(argv[3]);
 double tlim=atof(argv[4]); budget=atoll(argv[5]); noise=atof(argv[6]);
 tbase=atof(argv[7]); tslope=atof(argv[8]); rs=strtoull(argv[9],0,10)|1;
 for(int k=1;k<=n;k++)capv[k]=(int)(p*(long long)k*k/q);
 struct timespec t0;clock_gettime(CLOCK_MONOTONIC,&t0);
 for(long long restart=0;;restart++){
   memset(diff,0,sizeof diff);b[0]=0;nodes=0;
   if(dfs(1)){printf("SAT restart=%lld nodes=%lld witness:",restart,nodes);
     for(int i=0;i<=n;i++)printf(" %d",b[i]);printf("\n");return 0;}
   struct timespec t;clock_gettime(CLOCK_MONOTONIC,&t);
   double el=t.tv_sec-t0.tv_sec+(t.tv_nsec-t0.tv_nsec)*1e-9;
   if(el>tlim){printf("NO SAT restarts=%lld elapsed=%.1f\n",restart,el);return 2;}
 }
}
