# Ręczna publikacja przez Graph API (token systemowy w sekrecie sesji graph.facebook.com). Użycie: python3 studio/tools/ig_post_now.py car|reel-beat|reel-vo-3s|reel-vo-szkic <plik z podpisem>
import json,sys,time,urllib.parse,urllib.request,urllib.error
B='https://graph.facebook.com/v23.0'; U='17841409711337794'; M='https://hator1-full.github.io/hatori/media/ig/'
def api(m,p,**k):
    d=urllib.parse.urlencode(k).encode()
    r=urllib.request.Request(f'{B}/{p}'+('' if m=='POST' else '?'+d.decode()),data=d if m=='POST' else None,method=m,headers={'Authorization':'Bearer proxy-injected'})
    try: return json.load(urllib.request.urlopen(r,timeout=120))
    except urllib.error.HTTPError as e: raise RuntimeError(e.read().decode()[:500])
def wait(c):
    for _ in range(90):
        s=api('GET',c,fields='status_code,status')
        if s.get('status_code')=='FINISHED': return
        if s.get('status_code') in('ERROR','EXPIRED'): raise RuntimeError(str(s))
        time.sleep(10)
    raise RuntimeError('timeout')
def retry(f):
    for i in range(20):
        try: return f()
        except RuntimeError as e:
            print('retry',i,str(e)[:200],flush=True); time.sleep(30)
    raise SystemExit('fail')
kind,cap=sys.argv[1],open(sys.argv[2]).read().strip()
if kind=='car':
    kids=[]
    for i in range(1,8):
        k=retry(lambda:api('POST',f'{U}/media',image_url=f'{M}2027-01-06_car_10s_0{i}.jpg',is_carousel_item='true')['id']); wait(k); kids.append(k)
    c=api('POST',f'{U}/media',media_type='CAROUSEL',children=','.join(kids),caption=cap)['id']
else:
    c=retry(lambda:api('POST',f'{U}/media',media_type='REELS',video_url=f'{M}{kind}.mp4',cover_url=f'{M}{kind}_cover.jpg',caption=cap,share_to_feed='true')['id'])
wait(c)
mid=api('POST',f'{U}/media_publish',creation_id=c)['id']
print('PUBLISHED',mid,api('GET',mid,fields='permalink')['permalink'])
