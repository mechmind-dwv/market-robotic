import json,os,re,sys
root=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ok=True
for j in ["data/services.json","data/products.json"]:
 json.load(open(os.path.join(root,j))); print("JSON PASS",j)
for f in ["index.html","static.html","idea.html"]:
 html=open(os.path.join(root,f)).read()
 for href in re.findall(r"(?:href|src)=\"([^\"]+)\"",html):
  if href.startswith(("http","#","mailto:")): continue
  p=href.split("#")[0]
  if p and not os.path.exists(os.path.join(root,p)): print("FAIL enlace",f,href); ok=False
 print("HTML PASS",f)
sys.exit(0 if ok else 1)
