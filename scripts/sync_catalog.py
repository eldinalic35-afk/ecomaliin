"""Importe un flux CSV Awin autorisé vers le catalogue.
Ne renseignez AWIN_FEED_URL qu'après acceptation Awin et accès explicite au flux.
"""
import csv, json, os, urllib.request
from datetime import datetime, timezone
from io import StringIO

url=os.environ.get("AWIN_FEED_URL","").strip()
if not url:
    print("AWIN_FEED_URL absent : aucune modification (normal tant que l'accès Awin n'est pas accordé).")
    raise SystemExit(0)
if not url.startswith("https://"):
    raise SystemExit("Le flux doit utiliser HTTPS.")
req=urllib.request.Request(url,headers={"User-Agent":"EcoMalinCatalogSync/1.0"})
with urllib.request.urlopen(req,timeout=45) as response:
    raw=response.read(25*1024*1024+1)
if len(raw)>25*1024*1024: raise SystemExit("Flux trop volumineux.")
text=raw.decode("utf-8-sig",errors="replace")
try: dialect=csv.Sniffer().sniff(text[:5000],delimiters=",;|\t")
except csv.Error: dialect=csv.excel
rows=csv.DictReader(StringIO(text),dialect=dialect)
def get(row,*keys):
    d={str(k).lower():v for k,v in row.items()}
    for key in keys:
        if d.get(key): return str(d[key]).strip()
    return ""
allowed={"Technologie","Maison","Automobile","Mode","Beauté","Électroménager"}
out=[]
for i,row in enumerate(rows):
    name=get(row,"product_name","productname","name","title")
    link=get(row,"aw_deep_link","deep_link","affiliate_url","link","url")
    cat=get(row,"category","merchant_category","product_category")
    if not name or not link.startswith("https://") or cat not in allowed: continue
    image=get(row,"merchant_image_url","image_url","image","aw_image_url")
    if image and not image.startswith("https://"): image=""
    out.append({"id":get(row,"aw_product_id","id","sku") or f"awin-{i}","name":name[:160],"category":cat,
      "description":get(row,"description","product_description")[:260] or "Consultez les caractéristiques chez le marchand.",
      "price":get(row,"search_price","price","sale_price") or None,"image":image or None,"url":link,"emoji":"✦","badge":"PARTENAIRE"})
    if len(out)>=500: break
if not out: raise SystemExit("Aucun produit exploitable. Vérifiez le format CSV et les noms de colonnes du flux.")
with open("data/products.json","w",encoding="utf-8") as f:
    json.dump({"updated_at":datetime.now(timezone.utc).isoformat(),"source":"awin-feed","products":out},f,ensure_ascii=False,indent=2)
print(f"{len(out)} produits importés.")
