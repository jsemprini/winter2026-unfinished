from concurrent.futures import ThreadPoolExecutor
import urllib.request,urllib.parse,json,pathlib
out=pathlib.Path('logs')
def search(ix):
 i,s=ix
 q='("national youth tobacco survey" OR NYTS) AND ('+s+') AND FIRST_PDATE:[2010-01-01 TO 2026-12-21]'
 url='https://www.ebi.ac.uk/europepmc/webservices/rest/search'+'?'+urllib.parse.urlencode(dict(query=q,format='json',pageSize=1000))
 r=urllib.request.urlopen(url,timeout=100)
 print(i,r.status,flush=True)
 if r.status==200:
  data=json.load(r)
  with open(out/f'epmc{i}.tsv','w') as f:
   print(q,data['hitCount'],sep='\t',file=f)
   for x in data['resultList']['result']:print(*(x.get(k,'') for k in ['pubYear','pmcid','doi','title']),sep='\t',file=f)
with ThreadPoolExecutor(5) as pool:list(pool.map(search,enumerate(['"students in your grade"','"perceived peer" AND ("cigarette" OR vaping)','"perceived prevalence" OR "overestimation"','"out of every 10"','"descriptive norms" AND tobacco'])))
