import os, json, urllib.request
key=os.environ["ENZONIC_API_KEY"]
base="https://panel.enzonic.com/api/client"
def req(method,path,data=None):
    r=urllib.request.Request(base+path,method=method,data=json.dumps(data).encode() if data else None,headers={"Authorization":f"Bearer {key}","Content-Type":"application/json","Accept":"application/json","User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0 Safari/537.36"})
    try:
        with urllib.request.urlopen(r,timeout=30) as resp:
            body=resp.read().decode(); print(method,path,resp.status,body[:1500]); return body
    except Exception as e:
        print(method,path,"error",e)
        if hasattr(e,'read'): print(e.read().decode()[:1500])
req("GET","/")
# try power signals
for sig in ["start"]:
    req("POST","/servers/06b193ca/power",{"signal":sig})
# try other endpoints
for p in ["/servers/06b193ca","/servers/06b193ca/resources","/account","/account/activity"]:
    req("GET",p)
