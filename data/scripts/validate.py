import json,sys,collections
path=sys.argv[1] if len(sys.argv)>1 else "data/seed/wicked730-seed.jsonl"
n=0; roles=collections.Counter(); bad=[]
for i,line in enumerate(open(path),1):
    if not line.strip(): continue
    try:
        r=json.loads(line); msgs=r["messages"]; assert msgs and msgs[-1]["role"]=="assistant"
        for m in msgs: roles[m["role"]]+=1; assert m["content"].strip()
        n+=1
    except Exception as e: bad.append((i,str(e)))
print(f"examples={n} roles={dict(roles)} bad={bad}")
sys.exit(1 if bad or n==0 else 0)
