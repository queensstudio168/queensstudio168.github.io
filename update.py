# 抓「下班進修事」頻道最新 2 支長片、3 支短片，寫進 videos.json
import json, os, re, sys, time, urllib.request
C = 'https://www.youtube.com/channel/UCn4HSeGqT3Uj-8D3pkXE25w/'
H = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/140.0 Safari/537.36',
     'Accept-Language': 'zh-TW,zh;q=0.9', 'Cookie': 'SOCS=CAI'}
ID = re.compile(r'[\w-]{11}')

def find(o, key):
    if isinstance(o, dict):
        for k, v in o.items():
            if k == key: yield v
            else: yield from find(v, key)
    elif isinstance(o, list):
        for v in o: yield from find(v, key)

def page(tab):
    t = urllib.request.urlopen(urllib.request.Request(C + tab, headers=H), timeout=30).read().decode()
    return json.loads(t.split('var ytInitialData = ')[1].split(';</script>')[0])

def cut(s):
    p = [x.strip() for x in re.split('[｜|]', re.sub(r'#[^\s｜|]+', '', s)) if x.strip()]
    p = [p[0]] + [x for x in p[1:] if not x.startswith('下班進修')]
    return p[0], p[1] if len(p) > 1 else ''

def longs(j):
    r = []
    for v in find(j, 'lockupViewModel'):
        d = re.search(r'"text": "((?:\d+:)?\d+:\d\d)"', json.dumps(v.get('contentImage')))
        if not d or not ID.fullmatch(v.get('contentId', '')): continue  # 還沒公開的沒有長度，跳過
        n = [int(x) for x in d[1].split(':')]
        t, g = cut(next(find(v['metadata'], 'title'))['content'])
        r.append({'id': v['contentId'], 'title': t, 'guest': g, 'min': max(1, n[-2] + (n[0] * 60 if len(n) > 2 else 0))})
    return r[:2]

def shorts(j):
    r = []
    for v in find(j, 'shortsLockupViewModel'):
        i = v.get('entityId', '')[-11:]
        if ID.fullmatch(i): r.append({'id': i, 'title': cut(v['overlayMetadata']['primaryText']['content'])[0]})
    return r[:3]

def main():
    old = json.load(open('videos.json')) if os.path.exists('videos.json') else {}
    for n in range(3):
        try:
            new = {'long': longs(page('videos')), 'short': shorts(page('shorts'))}
            if new['long'] and new['short']: break
            raise ValueError('抓到空的清單')
        except Exception as e:
            print('失敗', n + 1, repr(e)); time.sleep(20)
    else:
        # 抓不到就保留原本的影片；一天只在早上 9 點那次報錯，避免一直寄信
        sys.exit(1 if not old or time.gmtime().tm_hour == 1 else 0)
    same = all(old.get(k) == new[k] for k in new)
    if same and time.time() - old.get('t', 0) < 40 * 86400: return print('沒有新影片')
    new['t'] = int(time.time())
    json.dump(new, open('videos.json', 'w'), ensure_ascii=False, indent=1)
    print('已更新', new)

if __name__ == '__main__': main()
