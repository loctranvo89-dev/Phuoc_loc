#include <bits/stdc++.h>
#include <filesystem>
using namespace std;

uint64_t rng(uint64_t &s){
uint64_t z=(s+=0x9e3779b97f4a7c15ULL);
z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;
z=(z^(z>>27))*0x94d049bb133111ebULL;
return z^(z>>31);

}

int main(int argc,char**argv){
try{if(argc!=6)throw runtime_error("usage: program probabilities directory target batch slot_index");
ifstream in(argv[1]);
string line;
int idx=stoi(argv[5]);
if(idx<0||idx>=54)throw runtime_error("slot");
for(int i=0;
i<=idx;
i++)if(!getline(in,line))throw runtime_error("missing slot");
istringstream ss(line);
string station,g;
int slot,k;
ss>>station>>g>>slot>>k;
if(k<2||k>6)throw runtime_error("digits");
uint64_t fingerprint=14695981039346656037ULL;
for(unsigned char c:line){
fingerprint^=c;
fingerprint*=1099511628211ULL;

}
uint64_t target=stoull(argv[3]),batch=stoull(argv[4]);
if(!batch||!target)throw runtime_error("zero batch/target");
vector<vector<unsigned char>> lut(k,vector<unsigned char>(65536));
bool uniform=true;
int size=1;
for(int j=0;
j<k;
j++){
size*=10;
double c=0,p;
int start=0;
for(int d=0;
d<10;
d++){
if(!(ss>>p)||!isfinite(p)||p<0)throw runtime_error("probability");
uniform=uniform && abs(p-0.1)<1e-15;
c+=p;
int end=d==9?65536:lround(c*65536);
if(end<start||end>65536)throw runtime_error("cdf");
fill(lut[j].begin()+start,lut[j].begin()+end,d);
start=end;

}
if(abs(c-1)>1e-8)throw runtime_error("sum probability");

}
filesystem::create_directories(argv[2]);
string path=string(argv[2])+"/slot_"+to_string(idx)+".bin";
vector<uint64_t> count(size);
uint64_t done=0,seed=(fingerprint*0xd1342543de82ef95ULL) ^ (uint64_t(idx)<<48);
 if(filesystem::exists(path)){
ifstream f(path,ios::binary);
uint64_t h[4];
f.read((char*)h,sizeof h);
f.read((char*)count.data(),size*8);
if(!f||h[0]!=fingerprint||h[3]!=uint64_t(size))throw runtime_error("invalid checkpoint");
done=h[1];
seed=h[2];
if(accumulate(count.begin(),count.end(),uint64_t(0))!=done)throw runtime_error("count mismatch");

}
if(done>target)throw runtime_error("target below checkpoint");
while(done<target){
uint64_t n=min(batch,target-done);
if(uniform){

 // Each draw multiplies a fresh 64-bit word by the range.
 for(uint64_t i=0;
i<n;
i++){

  uint64_t word=rng(seed);

  ++count[(__uint128_t(word)*size)>>64];

 
}


}
 else for(uint64_t i=0;
i<n;
i++){
int v=0;
uint64_t r=0;
for(int j=0;
j<k;
j++){
if(j%4==0)r=rng(seed);
v=v*10+lut[j][r&65535];
r>>=16;

}
++count[v];

}
done+=n;
uint64_t h[]={fingerprint,done,seed,uint64_t(size)
}
;
ofstream f(path+".tmp",ios::binary|ios::trunc);
f.write((char*)h,sizeof h);
f.write((char*)count.data(),size*8);
f.close();
if(!f)throw runtime_error("write failed");
filesystem::rename(path+".tmp",path);
cout<<station<<','<<g<<','<<slot<<','<<done<<','<<accumulate(count.begin(),count.end(),uint64_t(0))<<endl;

}
return 0;

}
catch(exception&e){
cerr<<e.what()<<endl;
return 1;

}

}

