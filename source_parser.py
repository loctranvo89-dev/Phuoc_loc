import re,unicodedata,urllib.request
import lxml.html as html
def norm(t):
 return ''.join(c for c in unicodedata.normalize('NFD',t.lower().replace('đ','d')) if not unicodedata.combining(c))
def parse(raw,day,url):
 root=html.fromstring(raw.decode('utf-8-sig'))
 for block in root.xpath('//table[contains(@class,"bkqmiennam") or contains(@class,"bkqtinhmiennam")] | //div[contains(@class,"box_kqxs")]') or [root]:
  tables=block.xpath('.//table[contains(@class,"rightcl")]')
  if len(tables)!=3:continue
  dates=re.findall(r'\b\d{2}/\d{2}/\d{4}\b',' '.join(block.itertext()))
  if set(dates)!={day.strftime('%d/%m/%Y')}:continue
  rows=[]
  for tab in tables:
   def cell(name):
    el=tab.find_class(name)
    if len(el)!=1:raise ValueError(name)
    return ' '.join(el[0].itertext()).strip()
   s=norm(cell('tinh'))
   for g,n,k in zip('876543210',[1,1,3,1,7,2,1,1,1],[2,3,4,4,5,5,5,5,6]):
    vals=cell('giai'+(g if g!='0' else 'db')).split()
    if len(vals)!=n or any(not re.fullmatch('[0-9]{%d}'%k,v) for v in vals):raise ValueError('Incomplete')
    for i,v in enumerate(vals,1):
     rows.append([day.isoformat(),s,'G'+g if g!='0' else 'DB',str(i),v,str(k),url])
  if len({r[1] for r in rows})==3:return rows
 raise ValueError('Không xác nhận được ngày và ba đài trong cùng bảng')
def fetch(day):
 for domain in ['www.minhngoc.net.vn','www.minhngoc.com.vn']:
  url=f'https://{domain}/ket-qua-xo-so/mien-nam/{day:%d-%m-%Y}.html'
  try:
   with urllib.request.urlopen(url,timeout=25) as f:return parse(f.read(),day,url)
  except Exception as e: print(domain,e)
 raise RuntimeError('Không có dữ liệu đủ điều kiện')
