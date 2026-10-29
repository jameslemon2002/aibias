#!/usr/bin/env python3
"""Retrieve exact public source images with attribution and checksum verification."""
from pathlib import Path
from urllib.parse import urlparse
import argparse,csv,gzip,hashlib,io,json,re,time,zipfile
import requests
ROOT=Path(__file__).resolve().parents[1]
LIMIT=32_000_000
class RangeFile(io.RawIOBase):
 def __init__(self,url):
  self.url=url;self.pos=0;self.session=requests.Session()
  with self.session.get(url,headers={'Range':'bytes=0-0'},params={'aibias_range':'0-0'},stream=True,timeout=(15,60)) as r:
   r.raise_for_status();m=re.fullmatch(r'bytes 0-0/(\d+)',r.headers.get('Content-Range',''))
   if r.status_code!=206 or not m:raise ValueError('Source does not support bounded range requests')
   self.size=int(m.group(1))
 def seekable(self):return True
 def tell(self):return self.pos
 def seek(self,offset,whence=0):
  self.pos=offset if whence==0 else self.pos+offset if whence==1 else self.size+offset
  if self.pos<0:raise ValueError('Negative seek')
  return self.pos
 def read(self,n=-1):
  n=min(n if n>=0 else self.size-self.pos,self.size-self.pos)
  if n<=0:return b''
  if n>LIMIT:raise ValueError('Refusing an unexpectedly large archive read')
  start=self.pos;end=start+n-1
  for attempt in range(3):
   try:
    with self.session.get(self.url,headers={'Range':f'bytes={start}-{end}'},params={'aibias_range':f'{start}-{end}'},stream=True,timeout=(15,60)) as r:
     r.raise_for_status()
     if r.status_code!=206 or r.headers.get('Content-Range')!=f'bytes {start}-{end}/{self.size}':raise ValueError('Unexpected HTTP byte range')
     data=r.raw.read(n+1,decode_content=False)
     if len(data)!=n:raise ValueError('Truncated or oversized byte range')
    self.pos+=n;return data
   except (requests.RequestException,ValueError):
    if attempt==2:raise
    time.sleep(2**attempt)
 def close(self):
  self.session.close();super().close()
def sha(data):return hashlib.sha256(data).hexdigest()
def fetch(row):
 url=row['retrieval_url']
 if urlparse(url).scheme!='https':raise ValueError('Expected an HTTPS source URL')
 if row.get('zip_member'):
  with RangeFile(url) as remote,zipfile.ZipFile(remote) as archive:
   info=archive.getinfo(row['zip_member'])
   if info.file_size>LIMIT:raise ValueError('Unexpected image size')
   return archive.read(info)
 with requests.get(url,stream=True,timeout=(15,60)) as r:
  r.raise_for_status();data=r.raw.read(LIMIT+1,decode_content=False)
  if len(data)>LIMIT:raise ValueError('Unexpected image size')
  return data
def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--catalog',default='data/images/global_3000.csv');ap.add_argument('--limit',type=int);ap.add_argument('--image-id');ap.add_argument('--output',type=Path,default=Path('downloaded_images'));a=ap.parse_args()
 catalog=Path(a.catalog);catalog=catalog if catalog.is_absolute() else ROOT/catalog
 if not catalog.exists():catalog=catalog.with_suffix(catalog.suffix+'.gz')
 op=gzip.open if catalog.suffix=='.gz' else open
 with op(catalog,'rt',encoding='utf-8-sig',newline='') as f:rows=list(csv.DictReader(f))
 if a.image_id:rows=[r for r in rows if r['image_id']==a.image_id]
 if not rows:raise SystemExit('No matching image')
 if a.limit is not None:
  if a.limit<1:raise SystemExit('--limit must be positive')
  rows=rows[:a.limit]
 a.output.mkdir(parents=True,exist_ok=True);failed=[]
 for r in rows:
  iid=r['image_id']
  if not re.fullmatch(r'[A-Za-z0-9_-]+',iid):raise ValueError('Unsafe image identifier')
  target=a.output/(iid+'.source');credit=a.output/(iid+'.attribution.json')
  try:
   if target.exists():
    if sha(target.read_bytes())!=r['source_sha256']:raise ValueError('Existing file checksum mismatch')
    status='verified_existing'
   else:
    data=fetch(r)
    if sha(data)!=r['source_sha256']:raise ValueError('Downloaded source checksum mismatch')
    part=target.with_suffix('.part');part.write_bytes(data);part.replace(target);status='downloaded_verified'
   credit.write_text(json.dumps({k:r[k] for k in ['image_id','source','source_page','attribution_text','original_provider_license','license_url','source_sha256','image_modifications']},ensure_ascii=False,indent=2)+'\n')
   print(iid,status,flush=True)
  except Exception as e:failed.append(iid);print(iid,'FAILED',type(e).__name__,str(e)[:150],flush=True)
 if failed:raise SystemExit(f'{len(failed)} images were not retrieved; no replacements were made.')
if __name__=='__main__':main()
