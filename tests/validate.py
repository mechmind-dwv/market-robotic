import json,os,re,sys
root=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));ok=True
def check(cond,msg):
 global ok;print(("PASS " if cond else "FAIL ")+msg);ok=ok and cond
products=json.load(open(os.path.join(root,"data/products.json")));services=json.load(open(os.path.join(root,"data/services.json")))
check(isinstance(products,list),"products JSON lista")
check(products==[],"catálogo Static vacío sin ficticios")
check(all(set(["id","categoria","nombre","problema","solucion","alcance","entregables","plazo","contratacion"])<=set(s) for s in services),"estructura servicios")
for f in ["index.html","static.html","idea.html","producto.html"]:
 html=open(os.path.join(root,f)).read()
 check("<title>" in html and 'name="description"' in html and 'rel="canonical"' in html,f"SEO básico {f}")
 for href in re.findall(r'(?:href|src)="([^"]+)"',html):
  if href.startswith(("http","#","mailto:")):continue
  p=href.split("#")[0]
  if p:check(os.path.exists(os.path.join(root,p)),f"enlace {f} -> {p}")
for base,_,files in os.walk(root):
 for fn in files:
  if fn.endswith((".html",".js",".json",".md")):
   t=open(os.path.join(base,fn),errors="ignore").read()
   check(not re.search(r"(ghp_|github_pat_|AKIA[0-9A-Z]{16}|-----BEGIN .*PRIVATE KEY)",t),f"sin secretos {fn}")
sys.exit(0 if ok else 1)
