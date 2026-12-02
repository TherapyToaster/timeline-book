import glob,json,csv,collections,datetime as dt
from zoneinfo import ZoneInfo
NY=ZoneInfo('America/New_York'); CUT=dt.datetime(2026,4,1,tzinfo=NY)
H={'therapytoaster':'TherapyToaster','yellowblankey':'YellowBlankey','ashleysavvie':'AshleySavvie','fatcoty':'FatCoty','toastycoty':'ToastyCoty','triggeredcoty':'TriggeredCoty'}
IDS={'therapytoaster':'215425902','yellowblankey':'2053516291508441088','ashleysavvie':'2054310024994824194','fatcoty':'2094298909271089152','toastycoty':'1586041650723315712','triggeredcoty':'2092880429980250112'}
rows=[];stats={}
for a in sorted(H):
  posts={};media={};reps=0;nt=None
  for f in sorted(glob.glob(f'raw/{a}/*.txt')):
    t=open(f).read(); d=json.JSONDecoder().raw_decode(t[t.index('{'):])[0]
    for m in d.get('includes',{}).get('media',[]): media[m['media_key']]=m.get('url') or m.get('preview_image_url') or ''
    for p in d.get('data',[]): posts[p['id']]=p
    nt=d.get('meta',{}).get('next_token')
  for f in sorted(glob.glob('raw/accident_extra/*.txt')):
    t=open(f).read(); d=json.JSONDecoder().raw_decode(t[t.index('{'):])[0]
    for m in d.get('includes',{}).get('media',[]): media[m['media_key']]=m.get('url') or m.get('preview_image_url') or ''
    for p in d.get('data',[]):
      if p.get('author_id')==IDS[a]: posts[p['id']]={**posts.get(p['id'],{}),**p}
  json.dump(list(posts.values()),open(f'raw/{a}.json','w'),indent=1)
  c=collections.Counter()
  for p in posts.values():
    t=dt.datetime.fromisoformat(p['created_at'].replace('Z','+00:00')).astimezone(NY)
    if t<CUT: continue
    r=[x['type'] for x in p.get('referenced_tweets',[])]
    ty='repost' if 'retweeted' in r else 'reply' if 'replied_to' in r else 'quote' if 'quoted' in r else 'original'
    c[ty]+=1
    if ty=='repost': continue
    pm=p.get('public_metrics',{})
    rows.append(dict(date=t.strftime('%Y-%m-%d %H:%M %Z'),account='@'+H[a],id=p['id'],url=f"https://x.com/{H[a]}/status/{p['id']}",text=p.get('note_tweet',{}).get('text',p['text']),type=ty,
      likes=pm.get('like_count',0),reposts=pm.get('retweet_count',0),replies=pm.get('reply_count',0),quotes=pm.get('quote_count',0),impressions=pm.get('impression_count',''),
      media=' '.join(media.get(k,'') for k in p.get('attachments',{}).get('media_keys',[])),_t=t))
  ts=[r['_t'] for r in rows if r['account']=='@'+H[a]]
  stats[a]=dict(counts=dict(c),kept=sum(v for k,v in c.items() if k!='repost'),earliest=str(min(ts)) if ts else None,latest=str(max(ts)) if ts else None,more_pages=bool(nt),resume_token=nt)
rows.sort(key=lambda r:r['_t'])
with open('posts.csv','w',newline='') as f:
  w=csv.DictWriter(f,[k for k in rows[0] if k!='_t']); w.writeheader(); [w.writerow({k:v for k,v in r.items() if k!='_t'}) for r in rows]
with open('posts.md','w') as f:
  f.write('# Coty Lake X archive (Apr 1 2026 – Oct 25 2026, partial; see analysis.md)\n\n')
  for r in rows:
    f.write(f"### {r['date']} · {r['account']} · {r['type']}\n{r['text']}\n\n[link]({r['url']}) · ♥{r['likes']} ↻{r['reposts']} 💬{r['replies']} ❝{r['quotes']} 👁{r['impressions']}"+(f"\nMedia: {r['media']}" if r['media'] else '')+"\n\n")
json.dump(stats,open('stats.json','w'),indent=1)
# monthly
m=collections.Counter((r['_t'].strftime('%Y-%m'),r['account']) for r in rows)
print(json.dumps(stats,indent=1)); print(sorted(m.items()))
