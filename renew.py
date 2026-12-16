import os, json, urllib.request
key=os.environ["ENZONIC_API_KEY"]
base="https://panel.enzonic.com/api/client"
def req(method,path,data=None):
    r=urllib.request.Request(base+path,method=method,data=json.dumps(data).encode() if data else None,headers={"Authorization":f"Bearer {key}","Content-Type":"application/json","Accept":"application/json","User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0 Safari/537.36"})
    try:
        with urllib.request.urlopen(r,timeout=30) as resp:
            body=resp.read().decode(); print(method,path,resp.status,body[:1000]); return resp.status,body
    except Exception as e:
        print(method,path,"error",e)
        if hasattr(e,'read'): print(e.read().decode()[:1000])
        return None,None
# list servers
req("GET","/")
req("GET","/servers")
# try keep-alive endpoints for server 06b193ca
for path,data in [
 ("/servers/06b193ca/power",{"signal":"keep-alive"}),
 ("/servers/06b193ca/keep-alive",{}),
 ("/servers/06b193ca/keepalive",{}),
 ("/servers/06b193ca/wake",{}),
]:
    req("POST",path,data)
