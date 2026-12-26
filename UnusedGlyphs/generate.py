"""Run python3 generate.py from the catalog to refresh it from ../SVG."""
import ast, itertools, json, os
from collections import Counter, defaultdict
from pathlib import Path
import xml.etree.ElementTree as ET

os.chdir(Path(__file__).resolve().parent)
P = dict(zip("ABCDEF",[(500,32.82),(279.8,414.21),(720.2,414.21),(59.61,795.6),(500,795.6),(940.39,795.6)]))
grid = dict(zip(P,[(2,0),(1,1),(3,1),(0,2),(2,2),(4,2)]))
edges = "AB AC BC BD BE CE CF DE EF".split()
faces = "ABC BDE BCE CEF".split()
split = {"AD":["AB","BD"],"AF":["AC","CF"],"DF":["DE","EF"]}
def bits(items,mask):
    return [s for i,s in enumerate(items) if mask & 1<<i]
def number(items,chosen):
    return sum(1<<items.index(s) for s in set(chosen))
def key(k,m):
    return f"{k}{m:03}"
def decode(path):
    root=ET.parse(path).getroot()
    nodes={v:k for k,v in P.items()}
    parts=set()
    for e in root.findall('{*}line'):
        a,b=[nodes[float(e.get('x'+i)),float(e.get('y'+i))] for i in '12']
        edge=''.join(sorted((a,b)))
        parts.update(split.get(edge,[edge]))
    if parts:
        return 'L',number(edges,parts)
    polygons=root.findall('{*}polygon')
    assert len(polygons)==4,path
    for e in polygons:
        if e.get('fill')!='none':
            parts.add(''.join(sorted(nodes[tuple(map(float,p.split(',')))] for p in e.get('points').split())))
    return 'F',number(faces,parts)
used={}
for path in sorted(Path('../SVG').glob('*.svg')):
    pair=decode(path)
    assert pair not in used and pair[1],path
    used[pair]=path.stem
def shape(k,m):
    if k=="F":return k,m  # The enclosing triangle fixes the position of each fill.
    part=bits(edges if k=='L' else faces,m)
    x,y=[min(grid[v][i] for s in part for v in s) for i in (0,1)]
    return k,tuple(sorted(tuple(sorted((grid[v][0]-x,grid[v][1]-y) for v in s)) for s in part))
def turns(k,m):
    items=edges if k=='L' else faces
    for perm in itertools.permutations('ADF'):
        t=dict(zip('ADF',perm))
        mid={'AD':'B','AF':'C','DF':'E'}
        for s,v in mid.items():
            t[v]=mid[''.join(sorted(t[a] for a in s))]
        yield number(items,[''.join(sorted(t[a] for a in s)) for s in bits(items,m)])
def classify(k,m):
    if k=='F':return 'Filled faces'
    s=set(bits(edges,m))
    deg=Counter(''.join(s))
    groups=[{a} for a in deg]
    for e in s:
        hits=[g for g in groups if g.intersection(e)]
        for g in hits:groups.remove(g)
        groups.append(set.union(*hits))
    holes=len(s)-len(deg)+len(groups)
    if len(groups)>1:return 'Detached parts' if not holes else 'Loops with satellites'
    if holes>=3:return 'Three windows'
    if holes==2:return 'Twin windows'
    if holes:
        if {'BC','BE','CE'}<=s:return 'Inverted centers'
        if any(set(tri.split())<=s for tri in ['AB AC BC','BD BE DE','CE CF EF']):return 'Corner triangles'
        return 'Open interiors'
    if max(deg.values())==4:return 'Four-way junctions'
    if max(deg.values())==3:return 'Forks'
    if len(s)<=2:return 'Simple marks'
    return 'Bent paths'
def svg(k,m):
    out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000">']
    if k=='L':
        out.append('  <defs><style>.edge {fill:none;stroke:#000;stroke-width:10px}</style></defs>')
        s=set(bits(edges,m))
        for long,short in split.items():
            if s.issuperset(short):
                s.difference_update(short)
                s.add(long)
        for a,b in sorted(s):
            x,y=P[a];u,v=P[b]
            out.append(f'  <line class="edge" x1="{x}" y1="{y}" x2="{u}" y2="{v}"/>')
    else:
        for i,face in enumerate(faces):
            points=' '.join(f'{P[a][0]},{P[a][1]}' for a in face)
            fill='#000000' if m & (1<<i) else 'none'
            out.append(f'  <polygon points="{points}" fill="{fill}" stroke="#000000" stroke-width="10" stroke-linejoin="miter"/>')
    return '\n'.join(out+['</svg>',''])
universe=[('L',m) for m in range(1,512)]+[('F',m) for m in range(1,16)]
def name(pair):
    return used.get(pair,key(*pair))
matches=defaultdict(list)
for pair in universe:matches[shape(*pair)].append(pair)
rows=[]
for k,m in universe:
    if (k,m) in used:continue
    family=classify(k,m)
    ident=key(k,m)
    orbit=sorted(set(turns(k,m)))
    assert all(classify(k,n)==family for n in orbit)
    file=Path('SVG',family.replace(' ','-').lower(),ident+'.svg')
    file.parent.mkdir(parents=True,exist_ok=True)
    file.write_text(svg(k,m))
    assert decode(file)==(k,m)
    same=[p for p in matches[shape(k,m)] if p!=(k,m)]
    rows.append(dict(id=ident,family=family,file=str(file),svg=svg(k,m),parts=bits(edges if k=='L' else faces,m),
        group=key(k,orbit[0]),related=[name((k,n)) for n in orbit if n!=m],
        shifted=[name(p) for p in same],existing=[used[p] for p in same if p in used],
        symmetric=m==number(edges if k=='L' else faces,[''.join(sorted(s.translate(str.maketrans('BCDF','CBFD')))) for s in bits(edges if k=='L' else faces,m)])))
rows.sort(key=lambda r:(len(r['parts']),r['group'],r['id']))
assert len(rows)+len(used)==526
print(Counter(r['family'] for r in rows),len(rows),sum(bool(r['existing']) for r in rows),len(set(r['group'] for r in rows)))
print([(r['id'],r['existing']) for r in rows if r['existing']])
# Read the builder's aliases without importing FontForge.
builder = ast.parse(Path('../build_triforce_font.py').read_text())
mapping = next(ast.literal_eval(n.value) for n in ast.walk(builder)
               if isinstance(n, ast.Assign) and getattr(n.targets[0], 'id', '') == 'symbol_map')
labels = {Path(file).stem: chr(cp) for file, (_, cp) in mapping.items()}
current = []
for (k,m), stem in used.items():
    if len(stem)==1 and stem.isupper():
        group, label = 'Letters', stem+' '+stem.lower()
    elif stem.isdigit():
        group, label = 'Numerals', stem
    elif stem=='notdef':
        group, label = 'Symbols', '.notdef'
    else:
        group, label = 'Symbols', labels[stem]
    current.append(dict(id=key(k,m), family=group, label=label, source=stem,
        parts=bits(edges if k=='L' else faces,m), svg=Path('../SVG',stem+'.svg').read_text(),
        related=[key(k,n) for n in sorted(set(turns(k,m))) if n!=m],
        shifted=[key(*p) for p in matches[shape(k,m)] if p!=(k,m)]))
current.sort(key=lambda r:(r['source']=='notdef',r['label']))
manifest=dict(current=current,vertices=P,edges=edges,faces=faces,assigned={key(*p):v for p,v in used.items()},candidates=rows)
Path('catalog.json').write_text(json.dumps(manifest,indent=2)+'\n')
if Path('template.html').exists():
    Path('index.html').write_text(Path('template.html').read_text().replace('/*CATALOG*/',json.dumps(manifest)))
