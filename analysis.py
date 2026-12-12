import csv,re,json
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parent

def read(name):
    with (ROOT/'data'/name).open(encoding='utf-8-sig',newline='') as f: return list(csv.DictReader(f))
vocab={r['skill'] for r in read('skill-list.csv')}
alias={'Excel':'Microsoft Excel','JS':'JavaScript','Node':'Node.js','Postgres':'PostgreSQL','Financial Modeling':'Financial Modelling','ML':'Machine Learning','Social Media':'Social Media Marketing'}
# API is deliberately not equated with REST APIs: APIs need not be RESTful.
def parse(s):
    # Split sentences only at periods followed by whitespace, preserving Node.js.
    sentences=re.split(r'\.\s+',s)
    required=[]; optional=[]
    for line in sentences:
        m=re.match(r'(?:We need someone who knows |You will use |You must be comfortable with |Required: )(.+)',line)
        if m: required=re.split(r',\s*| and ',m[1].removesuffix(' every day'))
        m=re.match(r'(?:Nice to have: |Bonus if you have used )(.+)',line)
        if m: optional=[m[1]]
        elif line.endswith(' is a plus, not a must'): optional=[line.removesuffix(' is a plus, not a must')]
    assert required and len(optional)==1 and set(required+optional)<=vocab,(s,required,optional)
    return set(required),set(optional)
rows=[]; totals=Counter(); alt=Counter()
for r in read('job-descriptions-tagged.csv'):
    req,opt=parse(r['description']); raw=[t.strip() for t in r['model_tags'].split(';') if t.strip()]; pred={alias.get(t,t) for t in raw}; right=pred&req; wrong=pred-req; missing=req-pred
    groups={'optional':wrong&opt,'unsupported':(wrong&vocab)-opt,'outside':wrong-vocab}
    counts={'TP':len(right),'FP':len(wrong),'FN':len(missing),**{k:len(v) for k,v in groups.items()}}; totals.update(counts)
    alt.update(TP=len(pred&(req|opt)),FP=len(pred-(req|opt)),FN=len((req|opt)-pred))
    def fmt(s): return '; '.join(sorted(s))
    rows.append({**r,'required_gold':fmt(req),'optional_gold':fmt(opt),'normalized_tags':fmt(pred),'right':fmt(right),'wrong':fmt(wrong),'missing':fmt(missing),**{k+'_tags':fmt(v) for k,v in groups.items()},**counts})
assert len(rows)==50 and len({r['jd_id'] for r in rows})==50
with (ROOT/'labels.csv').open('w',newline='',encoding='utf-8-sig') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def metrics(c):
    t,p,n=(c[k] for k in ('TP','FP','FN'));return {**c,'precision':t/(t+p),'recall':t/(t+n),'miss_rate':n/(t+n),'f1':2*t/(2*t+p+n)}
result={'required_only':metrics(totals),'required_and_optional':metrics(alt),'exact_matches':sum(r['FP']==r['FN']==0 for r in rows)}
(ROOT/'metrics.json').write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
