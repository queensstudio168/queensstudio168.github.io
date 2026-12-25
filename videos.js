// 讀 videos.json，換上最新影片；讀不到就維持網頁原本的影片
(async () => {
  const own = {XaVGhVA82IM: 'ep1', '5glSk5a2djo': 'ep3', wwsQDQa2hwQ: 's1', V6smeozSqd0: 's2', '6RwyWrppVMo': 's3'};
  const get = async u => { const r = await fetch(u, {cache: 'no-cache'}); if (!r.ok) throw r.status; return r.json(); };
  let d;
  try { d = await get('https://raw.githubusercontent.com/queensstudio168/queensstudio168.github.io/main/videos.json'); }
  catch { try { d = await get('videos.json'); } catch { return; } }
  const card = (v, short) => {
    const a = document.createElement('a'), i = new Image(), b = document.createElement('b'), y = 'https://i.ytimg.com/vi/' + v.id + '/';
    a.href = 'https://www.youtube.com/' + (short ? 'shorts/' : 'watch?v=') + v.id;
    i.loading = 'lazy'; i.alt = (short ? '短影音：' : '節目封面：') + v.title;
    const next = own[v.id] ? [] : [y + 'hq720.jpg', y + 'hqdefault.jpg'];
    const swap = () => { if (next.length) i.src = next.shift(); };
    i.onerror = swap; i.onload = () => { if (i.naturalWidth <= 120) swap(); };
    i.src = own[v.id] ? own[v.id] + '.jpg' : y + (short ? 'oardefault.jpg' : 'maxresdefault.jpg');
    if (short && !own[v.id]) i.style.objectPosition = '50% 95%';
    b.textContent = v.title; a.append(i, b);
    if (!short) { const s = document.createElement('span'); s.textContent = [v.guest && '來賓' + (/^[A-Za-z]/.test(v.guest) ? ' ' : '') + v.guest, v.min + ' 分鐘'].filter(Boolean).join('，'); a.append(s); }
    return a;
  };
  const put = (q, l, n, short) => { const e = document.querySelector(q); if (e && l && l.length) e.replaceChildren(...l.slice(0, n).map(v => card(v, short))); };
  put('#ep .ep', d.long, 2, false); put('#ep .sh', d.short, 3, true);
})();
