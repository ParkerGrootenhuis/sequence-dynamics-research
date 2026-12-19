"""Generate presentations and count common metrics."""
import ast,inspect,json,zlib,tokenize,io
from pathlib import Path
import recipes
D=Path(__file__).resolve().parent
def size(expr):
    pending=[expr];seen={}
    while pending:
        for x in ast.walk(ast.parse(pending.pop())):
            if isinstance(x,ast.Name) and x.id not in seen:
                obj=vars(recipes).get(x.id)
                if inspect.isfunction(obj):
                    seen[x.id]=inspect.getsource(obj)
                    pending.append(seen[x.id])
    code=''.join('from '+module+' import '+name+'\n' for module,name in [('itertools','combinations'),('math','gcd')] if any(name in s for s in seen.values()))
    code+='\n'.join(seen[k] for k in sorted(seen))+'\nresult='+expr+'\n'
    for name in ['classic','short','counters']:
        code=code.replace(name+'(', 'method(').replace('('+name+')','(method)').replace('('+name+',','(method,')
    ctx={};exec(code,ctx)
    tok=list(tokenize.generate_tokens(io.StringIO(code).readline))
    tokens=sum(t.type not in (tokenize.INDENT,tokenize.DEDENT,tokenize.COMMENT,tokenize.NEWLINE,tokenize.NL,tokenize.ENDMARKER) for t in tok)
    n,words,gen=ctx['result']
    data=dict(call=expr,rank=n,relators=len(words),letters=sum(map(len,words)),output_pairs=len(gen or []),tokens=tokens,bytes=len(code.encode()),compressed=len(zlib.compress(code.encode(),9)))
    return data,ctx['result']
rows=[]
for name in ['classic','short','counters']:
    for expr in [name+'((4,4,3))','embedded('+name+')','marked('+name+')']+(['direct('+name+',(4,4,3))'] if name!='counters' else []):
        row,out=size(expr);rows.append(row)
        if expr.startswith('direct'):
            (D/(name+'_direct.json')).write_text(json.dumps(dict(rank=out[0],relators=out[1]),indent=1)+'\n')
rows.append(size('plane()')[0])
rows.append(size('bounded(6)')[0])
for row in rows:print(*row.values())
(D/'scores.json').write_text(json.dumps(rows,indent=2)+'\n')
