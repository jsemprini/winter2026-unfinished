"""Run from project root. Keep individual records outside the project."""
from pathlib import Path
import zipfile,hashlib,urllib.request,re
import pandas as pd,pyreadstat
raw=Path('../raw')
raw.mkdir(exist_ok=True)
for line in sorted(open('code/urls.tsv')):
 y,url=line.strip().split()
 z=raw/(y+'.zip')
 if not z.exists(): urllib.request.urlretrieve(url,z)
 assert hashlib.sha256(z.read_bytes()).hexdigest()==dict((r.split()[0],r.split()[2]) for r in open('code/expected_hashes.txt'))[y]
 with zipfile.ZipFile(z) as ar:
  name,=[x for x in ar.namelist() if x.lower().endswith('sas7bdat')]
  f=raw/name
  ar.extract(name,raw)
 _,m=pyreadstat.read_sas7bdat(f,metadataonly=True,encoding='latin1')
 labels={k.upper():v or '' for k,v in m.column_names_to_labels.items()}
 take=['Q1','Q2','Q3','CELCIGT','CCIGT','EELCIGT','ECIGT','PSU','V_STRATUM','STRATUM','FINWGT','WT_ANALYSIS','LOCATION','Q114D','Q114A','Q153A','Q153B','Q136A','Q136B','Q141A','Q141B']
 take.extend(k for k,v in labels.items() if k=='RACE_M' or (re.fullmatch('C[A-Z]+',k) and k!='CFLAVCIGTS') or (re.fullmatch('Q[0-9]+',k) and 'harm themselves' in v.lower()))
 for k,v in labels.items():
  if re.fullmatch('Q[0-9]+',k) and re.search('every 10|how many days did you (smoke|use)|have you ever (used an e|tried cigarette|smoked a cigarette)',v,re.I): take.append(k)
 use=[k for k in m.column_names if k.upper() in take and (k[-1].isdigit() or not k.upper().startswith('Q') or 'lives with' in labels[k.upper()])]
 a,_=pyreadstat.read_sas7bdat(f,usecols=use,encoding='latin1')
 a.columns=a.columns.str.upper()
 a.to_pickle(raw/(y+'.pkl'))
 print(y,len(a),hashlib.sha256(z.read_bytes()).hexdigest(),flush=True)
 with open('logs/'+y+'.tsv','w') as out:
  for k in a:
   vc=a[k].value_counts(dropna=False)
   print(k,labels[k].encode('latin1').decode('utf8','replace') if 'â' in labels[k] else labels[k].replace(chr(133),'...').replace(chr(147),'“').replace(chr(148),'”'),len(vc),vc.to_dict() if len(vc)<40 and k not in ['PSU','STRATUM','V_STRATUM'] else '',sep='\t',file=out)
