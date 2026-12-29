import argparse,csv,json,datetime as dt,pathlib,collections,os
P=pathlib.Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--date',required=True);p.add_argument('--input',type=pathlib.Path);a=p.parse_args();day=dt.date.fromisoformat(a.date)
assert day.weekday()==6
fields=['Ngay','Dai','Giai','Vi_tri','Ket_qua','So_chu_so','Nguon']
def read(path):
 with path.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def key(r):return r['Dai'],r['Giai'],str(r['Vi_tri'])
slots={}
for line in (P/'phuoc_loc_probabilities.txt').read_text().splitlines():
 s,g,i,k,*_=line.split();slots[(s.replace('_',' '),g,i)]=int(k)
old=read(P/'history.csv')
if a.input: new=read(a.input)
else:
 from source_parser import fetch
 new=[dict(zip(fields,x)) for x in fetch(day)]
assert len(new)==54 and {key(r) for r in new}==set(slots),'Incomplete or duplicate results'
assert all(r['Ngay']==a.date and r['Ket_qua'].isascii() and r['Ket_qua'].isdigit() and len(r['Ket_qua'])==slots[key(r)] and int(r['So_chu_so'])==slots[key(r)] for r in new),'Invalid date or digits'
prior=[r for r in old if r['Ngay']==a.date]
if prior: assert {key(r):r['Ket_qua'] for r in prior}=={key(r):r['Ket_qua'] for r in new},'Conflicting existing draw'
else:
 assert day==dt.date.fromisoformat(max(r['Ngay'] for r in old))+dt.timedelta(days=7),'Historical insertion not allowed'
 latest=max(r['Ngay'] for r in old);prev={key(r):r['Ket_qua'] for r in old if r['Ngay']==latest}
 for s in {k[0] for k in slots}: assert any(r['Ket_qua']!=prev.get(key(r)) for r in new if r['Dai']==s),'Repeated station table'
 old+=new
forecast=json.loads((P/'docs/forecast.json').read_text()); comparison=None
if forecast['date']==a.date:
 pred={key(r):r['So_tham_khao'] for r in forecast['rows']};assert set(pred)==set(slots)
 comparison={'date':a.date,'exact':sum(pred[key(r)]==r['Ket_qua'] for r in new),'digit_matches':sum(sum(x==y for x,y in zip(pred[key(r)],r['Ket_qua'])) for r in new),'digits':sum(slots.values()),'rows':[dict(r,prediction=pred[key(r)]) for r in new],'verified_pre_draw_timestamp':False}
def write(path,data):
 tmp=path.with_suffix(path.suffix+'.tmp');tmp.write_text(data,encoding='utf-8');os.replace(tmp,path)
import io
buf=io.StringIO();w=csv.DictWriter(buf,fieldnames=fields);w.writeheader();w.writerows(old)
write(P/'history.csv',buf.getvalue())
if comparison:write(P/'docs'/f'comparison-{a.date}.json',json.dumps(comparison,ensure_ascii=False))
print(json.dumps({'date':a.date,'history_rows':len(old),'slots':len(slots),'comparison':comparison is not None}))
