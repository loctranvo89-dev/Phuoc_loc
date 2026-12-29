import argparse, concurrent.futures, json, pathlib, subprocess, struct, time
P=pathlib.Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--target',type=int,default=10**9);p.add_argument('--batch',type=int,default=10**8);p.add_argument('--workers',type=int,default=1);p.add_argument('--state',default='state');a=p.parse_args()
assert a.target>0 and a.batch>0 and 1<=a.workers<=8
state=pathlib.Path(a.state).resolve();state.mkdir(parents=True,exist_ok=True)
exe=P/'engine';subprocess.run(['g++','-O3','-std=c++17',str(P/'phuoc_loc_checkpoint.cpp'),'-o',str(exe)],check=True)
rows=(P/'phuoc_loc_probabilities.txt').read_text().splitlines();assert len(rows)==54
start=time.monotonic()
def run(i):
 subprocess.run([str(exe),str(P/'phuoc_loc_probabilities.txt'),str(state),str(a.target),str(a.batch),str(i)],check=True)
 with (state/f'slot_{i}.bin').open('rb') as f:
  _,done,_,size=struct.unpack('=4Q',f.read(32)); counts=struct.unpack(f'={size}Q',f.read())
 assert done==a.target and sum(counts)==done
 station,prize,slot,k=rows[i].split()[:4]
 return dict(station=station,prize=prize,slot=int(slot),digits=int(k),iterations=done,distinct=sum(x>0 for x in counts))
with concurrent.futures.ThreadPoolExecutor(max_workers=a.workers) as pool: results=list(pool.map(run,range(54)))
report=dict(total=sum(r['iterations'] for r in results),elapsed_seconds=time.monotonic()-start,slots=results)
(state/'report.json').write_text(json.dumps(report,indent=2));print(json.dumps({k:v for k,v in report.items() if k!='slots'}))
