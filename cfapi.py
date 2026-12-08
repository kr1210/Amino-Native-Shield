import json,os,sys,urllib.request,re,glob
p=glob.glob(os.path.expanduser('~/.config/.wrangler/config/default.toml')) or glob.glob(os.path.expanduser('~/.wrangler/config/default.toml'))
tok=re.search(r'oauth_token\s*=\s*"([^"]+)"',open(p[0]).read()).group(1)
A='e4cf4c9b35b50d7a7785296fc2512201'
def call(method,path,body=None):
    req=urllib.request.Request('https://api.cloudflare.com/client/v4'+path.replace('{A}',A),method=method,data=json.dumps(body).encode() if body is not None else None,headers={'Authorization':'Bearer '+tok,'Content-Type':'application/json'})
    try: return json.loads(urllib.request.urlopen(req,timeout=60).read())
    except urllib.error.HTTPError as e: return json.loads(e.read() or b'{}')
if __name__=='__main__':
    m,pth=sys.argv[1],sys.argv[2]; b=json.loads(sys.argv[3]) if len(sys.argv)>3 else None
    r=call(m,pth,b); print(json.dumps(r,indent=1)[:3000])
