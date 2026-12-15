from pathlib import Path
import concurrent.futures,urllib.request,hashlib,csv,re,time,shutil
root=Path('E:/Downloads/League Universe/Audio Quotes/Blitzcrank')
out=root/'Wiki Audio';out.mkdir(exist_ok=True)
site='https://wiki.leagueoflegends.com'
page=site+'/en-us/Blitzcrank/Audio'
import subprocess
def download(url):return subprocess.check_output(['curl.exe','-fsSL','--max-time','25',url],stderr=subprocess.PIPE)
s=download(page).decode()
urls=sorted(set(re.findall(r'<source src="(/en-us/images/Blitzcrank_[^"/]+\.ogg[^"]*)"',s)))
assert len(urls)>=276
def fetch(u):
 name=u.split('/')[-1].split('?')[0];p=out/name
 for f in [root/'Voice'/name,root/'Sound Effects'/name,p]:
  if f.exists() and f.read_bytes().startswith(b'OggS'):p=f;break
 else:
  for i in range(3):
   try:
    data=download(site+u)
    assert data.startswith(b'OggS')
    p.write_bytes(data);break
   except Exception as e:
    if i==2:return [name,site+u,'',str(e)]
    time.sleep(2+i)
  time.sleep(.15)
 return [name,site+u,hashlib.sha256(p.read_bytes()).hexdigest(),str(p)]
with concurrent.futures.ThreadPoolExecutor(5) as pool, (out/'index.csv').open('w',newline='',encoding='utf-8-sig') as file:
 w=csv.writer(file);w.writerow(['name','url','sha256','path'])
 for row in pool.map(fetch,urls):
  w.writerow(row);file.flush()
  if not row[2]:print(row)
print(len(urls))


