import json,sys,urllib.request
text=open(sys.argv[1],encoding="utf-8").read()
prompt="Summarize as Summary, Decisions, Actions with owners/dates only when stated, and Risks. Never invent details.\n\n"+text
data=json.dumps({"model":"llama3.2","prompt":prompt,"stream":False}).encode()
r=urllib.request.Request("http://localhost:11434/api/generate",data=data,headers={"Content-Type":"application/json"})
with urllib.request.urlopen(r,timeout=120) as x:print(json.loads(x.read())["response"])