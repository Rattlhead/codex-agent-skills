import sys,pathlib,json
log,path,*range_=sys.argv[1:]
p=pathlib.Path(path)
s=p.read_text()
if range_:
    a,b=map(int,range_);s=''.join(s.splitlines(keepends=True)[a-1:b])
with open(log,'a') as f: f.write(json.dumps({'path':str(p),'range':range_,'text':s},ensure_ascii=False)+'\n')
print(s,end='')
