import csv,re,glob,datetime as dt
R={r['id']:r for r in csv.DictReader(open('posts.csv'))}
def block(i):
    r=R[i]; d=dt.datetime.strptime(r['date'][:16],'%Y-%m-%d %H:%M')
    t=re.sub(r'\s*https://t\.co/\S+','',r['text']).strip()
    media=bool(re.search(r'https://t\.co/',r['text']))
    trunc=len(r['text'])>=270 and i not in ACC
    h=f"{d:%b} {d.day}, {d.year} · {d:%I:%M %p}".replace(' 0',' ',1) if False else f"{d:%b} {d.day}, {d.year} · {int(d.strftime('%I'))}:{d:%M} {d:%p} EDT"
    lines=[f"> **{r['account']}** · {h}",">"]+['> '+l if l.strip() else '>' for l in t.split('\n')]
    if trunc: lines.append("> [post continues; full text not captured]")
    if media: lines.append("> *[image/video in original post]*")
    lines.append(f"> <{r['url']}>")
    return '\n'.join(lines)
import json
s=open('raw/accident_extra/page_001.txt').read();ACC={p['id'] for p in json.JSONDecoder().raw_decode(s[s.index('{'):])[0]['data']}
for f in sorted(glob.glob('chapters/src/ch*.md')):
    src=open(f).read()
    out=re.sub(r'\{\{P:(\d+)\}\}',lambda m:block(m.group(1)),src)
    open('chapters/'+f.split('/')[-1],'w').write(out)
    print(f, len(re.sub(r'[#>*\[\]]',' ',out).split()))
