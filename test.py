from weekly import *
import tempfile,shutil,os,source_parser,yaml
assert yaml.safe_load(Path('.github/workflows/weekly.yml').read_text())['jobs']
rows=read(D/'comparison-2026-12-27.json')['rows']
raw='<div class="box_kqxs">27/12/2026'
for s in ['tien giang','kien giang','da lat']:
 raw+='<table class="rightcl"><tr><td class="tinh">'+s+'</td>'
 for g in '876543210':
  raw+='<td class="giai'+(g if g!='0' else 'db')+'">'+' '.join(r['Ket_qua'] for r in rows if r['Dai']==s and r['Giai']==('G'+g if g!='0' else 'DB'))+'</td>'
 raw+='</tr></table>'
assert len(source_parser.parse(raw.encode(),dt.date(2026,12,27),'test'))==54
try:source_parser.parse(raw.encode(),dt.date(2027,1,3),'test')
except ValueError:pass
else:raise AssertionError
with tempfile.TemporaryDirectory() as temp:
 shutil.copytree(D,Path(temp)/D);shutil.copy('pending.json',temp)
 cwd=Path.cwd();os.chdir(temp)
 before=dt.datetime(2027,1,2,14,59,tzinfo=VN)
 assert not publish(before)
 assert publish(before+dt.timedelta(minutes=1))
 assert not publish(before+dt.timedelta(minutes=2))
 assert len(read(D/'data.json')[0]['rows'])==54
 os.chdir(cwd)
print('PASS')
