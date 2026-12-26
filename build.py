"""Build the 주말여행가자 link page (index.html) from stays.json. Newest stay is shown first.

usage: python build.py            (run inside this folder)
To add a stay: add an entry to stays.json (+ a photo in photos/), then run again.
"""
import json, html
from pathlib import Path

here = Path(__file__).parent
d = json.loads((here / "stays.json").read_text(encoding="utf-8"))
stays = sorted(d["stays"], key=lambda s: s["no"], reverse=True)
assert all(s["link"].startswith("https://") for s in stays), "every stay needs an https link"
nos = [s["no"] for s in stays if "rank" not in s]  # a ranking video lists several stays under one number
assert len(set(nos)) == len(nos), "stay numbers must be unique"
e = html.escape

cards = "\n".join(f"""
  <a class="card{' new' if i == 0 else ''}" data-no="{s['no']}" data-q="{s['no']} {e(s['name'])} {e(s['region'])} {e(s['hook'])} {e(s.get('keywords',''))}"
     href="{e(s['link'])}" rel="sponsored">
    <span class="no">{s['no']}</span>
    <img src="photos/{e(s['photo'])}" alt="{e(s['name'])}" loading="lazy">
    <div class="txt"><span class="region">{e(s['region'])}</span>
      <b>{e(s['name'])}</b><span class="hook">{e(s['hook'])}</span></div>
    <span class="go">할인가 보기 ›</span>
  </a>""" for i, s in enumerate(stays))

page = f"""<!doctype html>
<html lang="ko"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(d['title'])} · 여행 모아보기</title>
<meta name="description" content="{e(d['bio'])}">
<link rel="icon" href="photos/profile.png">
<style>
@font-face{{font-family:P;src:url(https://cdn.jsdelivr.net/gh/projectnoonnu/pretendard@1.0/Pretendard-Bold.woff2);font-weight:700}}
@font-face{{font-family:P;src:url(https://cdn.jsdelivr.net/gh/projectnoonnu/pretendard@1.0/Pretendard-ExtraBold.woff2);font-weight:800}}
@font-face{{font-family:P;src:url(https://cdn.jsdelivr.net/gh/projectnoonnu/pretendard@1.0/Pretendard-Regular.woff2);font-weight:400}}
*{{box-sizing:border-box}}
body{{margin:0;font-family:P,system-ui,sans-serif;background:linear-gradient(180deg,#dff4ff,#fff7ea);color:#14212b;min-height:100vh}}
main{{max-width:480px;margin:0 auto;padding:36px 18px 40px}}
header{{text-align:center;margin-bottom:24px}}
header img{{width:92px;height:92px;border-radius:50%;box-shadow:0 6px 20px #0002}}
h1{{font-weight:800;font-size:26px;margin:12px 0 4px}}
header p{{margin:0;color:#4a5a66;font-size:15px}}
.card{{display:flex;align-items:center;gap:12px;background:#fff;border-radius:18px;padding:10px;margin:12px 0;
  text-decoration:none;color:inherit;box-shadow:0 4px 14px #0b3a5a14;transition:transform .15s}}
.card:active,.card:hover{{transform:translateY(-2px)}}
.card img{{width:84px;height:84px;object-fit:cover;border-radius:12px;flex:none}}
.txt{{display:flex;flex-direction:column;gap:2px;flex:1;min-width:0}}
.region{{font-size:12px;color:#0a84c6;font-weight:700}}
.txt b{{font-size:17px;font-weight:800}}
.hook{{font-size:13px;color:#56656f}}
.go{{font-size:13px;font-weight:700;color:#fff;background:#0aa3ef;border-radius:99px;padding:7px 11px;flex:none}}
.new{{outline:3px solid #ffd400}}
.new .region::after{{content:" · NEW";color:#e0a800}}
.sns{{display:flex;justify-content:center;gap:16px;margin:0 0 18px}}
.sns a{{display:flex;align-items:center;justify-content:center;width:52px;height:52px;border-radius:13px;background:linear-gradient(45deg,#feda75,#fa7e1e 25%,#d62976 55%,#962fbf 80%,#4f5bd5)}}
.sns .yt{{background:#f00}}
.sns .th{{background:#000}}
.sns svg{{width:30px;height:30px;fill:#fff}}
.card{{position:relative}}
.no{{position:absolute;left:4px;top:4px;z-index:1;min-width:30px;height:30px;padding:0 8px;border-radius:99px;background:#14212b;
  color:#fff;font-weight:800;font-size:15px;display:flex;align-items:center;justify-content:center;box-shadow:0 2px 6px #0004}}
.search{{position:sticky;top:10px;z-index:5;display:flex;gap:8px;background:#fff;border-radius:16px;padding:8px 8px 8px 14px;
  box-shadow:0 6px 18px #0b3a5a22;margin-bottom:6px}}
.search input{{flex:1;border:0;outline:0;font:700 17px P,system-ui,sans-serif;min-width:0}}
.search button{{border:0;border-radius:12px;background:#0aa3ef;color:#fff;font:800 15px P,system-ui,sans-serif;padding:0 16px}}
.hint{{text-align:center;font-size:13px;color:#4a5a66;margin:0 0 4px}}
.hit{{outline:3px solid #0aa3ef;animation:pop .5s}}
@keyframes pop{{50%{{transform:scale(1.03)}}}}
.empty{{display:none;text-align:center;color:#7a8790;padding:20px 0}}
.ad{{background:#fff3cd;border:2px solid #ff8a00;border-radius:14px;padding:12px 14px;margin:0 0 18px;font-size:16px;font-weight:800;color:#222;line-height:1.45;text-align:center}}
.ad span{{display:inline-block;background:#e8340c;color:#fff;border-radius:6px;padding:1px 8px;margin-right:6px}}
footer{{margin-top:22px;font-size:11.5px;color:#7a8790;text-align:center;line-height:1.5}}
</style></head>
<body><main>
<p class="ad"><span>광고</span>{e(d['disclosure'])}</p>
<header><img src="photos/profile.png" alt=""><h1>{e(d['title'])}</h1><p>{e(d['bio'])}</p></header>
<div class="sns"><a class="yt" href="{e(d['youtube'])}" aria-label="유튜브"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M23.498 6.186a3.016 3.016 0 0 0-2.122-2.136C19.505 3.545 12 3.545 12 3.545s-7.505 0-9.377.505A3.017 3.017 0 0 0 .502 6.186C0 8.07 0 12 0 12s0 3.93.502 5.814a3.016 3.016 0 0 0 2.122 2.136c1.871.505 9.376.505 9.376.505s7.505 0 9.377-.505a3.015 3.015 0 0 0 2.122-2.136C24 15.93 24 12 24 12s0-3.93-.502-5.814zM9.545 15.568V8.432L15.818 12l-6.273 3.568z"/></svg></a><a href="{e(d['instagram'])}" aria-label="인스타그램"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7.0301.084c-1.2768.0602-2.1487.264-2.911.5634-.7888.3075-1.4575.72-2.1228 1.3877-.6652.6677-1.075 1.3368-1.3802 2.127-.2954.7638-.4956 1.6365-.552 2.914-.0564 1.2775-.0689 1.6882-.0626 4.947.0062 3.2586.0206 3.6671.0825 4.9473.061 1.2765.264 2.1482.5635 2.9107.308.7889.72 1.4573 1.388 2.1228.6679.6655 1.3365 1.0743 2.1285 1.38.7632.295 1.6361.4961 2.9134.552 1.2773.056 1.6884.069 4.9462.0627 3.2578-.0062 3.668-.0207 4.9478-.0814 1.28-.0607 2.147-.2652 2.9098-.5633.7889-.3086 1.4578-.72 2.1228-1.3881.665-.6682 1.0745-1.3378 1.3795-2.1284.2957-.7632.4966-1.636.552-2.9124.056-1.2809.0692-1.6898.063-4.948-.0063-3.2583-.021-3.6668-.0817-4.9465-.0607-1.2797-.264-2.1487-.5633-2.9117-.3084-.7889-.72-1.4568-1.3876-2.1228C21.2982 1.33 20.628.9208 19.8378.6165 19.074.321 18.2017.1197 16.9244.0645 15.6471.0093 15.236-.005 11.977.0014 8.718.0076 8.31.0215 7.0301.0839m.1402 21.6932c-1.17-.0509-1.8053-.2453-2.2287-.408-.5606-.216-.96-.4771-1.3819-.895-.422-.4178-.6811-.8186-.9-1.378-.1644-.4234-.3624-1.058-.4171-2.228-.0595-1.2645-.072-1.6442-.079-4.848-.007-3.2037.0053-3.583.0607-4.848.05-1.169.2456-1.805.408-2.2282.216-.5613.4762-.96.895-1.3816.4188-.4217.8184-.6814 1.3783-.9003.423-.1651 1.0575-.3614 2.227-.4171 1.2655-.06 1.6447-.072 4.848-.079 3.2033-.007 3.5835.005 4.8495.0608 1.169.0508 1.8053.2445 2.228.408.5608.216.96.4754 1.3816.895.4217.4194.6816.8176.9005 1.3787.1653.4217.3617 1.056.4169 2.2263.0602 1.2655.0739 1.645.0796 4.848.0058 3.203-.0055 3.5834-.061 4.848-.051 1.17-.245 1.8055-.408 2.2294-.216.5604-.4763.96-.8954 1.3814-.419.4215-.8181.6811-1.3783.9-.4224.1649-1.0577.3617-2.2262.4174-1.2656.0595-1.6448.072-4.8493.079-3.2045.007-3.5825-.006-4.848-.0608M16.953 5.5864A1.44 1.44 0 1 0 18.39 4.144a1.44 1.44 0 0 0-1.437 1.4424M5.8385 12.012c.0067 3.4032 2.7706 6.1557 6.173 6.1493 3.4026-.0065 6.157-2.7701 6.1506-6.1733-.0065-3.4032-2.771-6.1565-6.174-6.1498-3.403.0067-6.156 2.771-6.1496 6.1738M8 12.0077a4 4 0 1 1 4.008 3.9921A3.9996 3.9996 0 0 1 8 12.0077"/></svg></a><a class="th" href="{e(d['threads'])}" aria-label="스레드"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12.186 24h-.007c-3.581-.024-6.334-1.205-8.184-3.509C2.35 18.44 1.5 15.586 1.472 12.01v-.017c.03-3.579.879-6.43 2.525-8.482C5.845 1.205 8.6.024 12.18 0h.014c2.746.02 5.043.725 6.826 2.098 1.677 1.29 2.858 3.13 3.509 5.467l-2.04.569c-1.104-3.96-3.898-5.984-8.304-6.015-2.91.022-5.11.936-6.54 2.717C4.307 6.504 3.616 8.914 3.589 12c.027 3.086.718 5.496 2.057 7.164 1.43 1.783 3.631 2.698 6.54 2.717 2.623-.02 4.358-.631 5.8-2.045 1.647-1.613 1.618-3.593 1.09-4.798-.31-.71-.873-1.3-1.634-1.75-.192 1.352-.622 2.446-1.284 3.272-.886 1.102-2.14 1.704-3.73 1.79-1.202.065-2.361-.218-3.259-.801-1.063-.689-1.685-1.74-1.752-2.964-.065-1.19.408-2.285 1.33-3.082.88-.76 2.119-1.207 3.583-1.291a13.853 13.853 0 0 1 3.02.142c-.126-.742-.375-1.332-.75-1.757-.513-.586-1.308-.883-2.359-.89h-.029c-.844 0-1.992.232-2.721 1.32L7.734 7.847c.98-1.454 2.568-2.256 4.478-2.256h.044c3.194.02 5.097 1.975 5.287 5.388.108.046.216.094.321.142 1.49.7 2.58 1.761 3.154 3.07.797 1.82.871 4.79-1.548 7.158-1.85 1.81-4.094 2.628-7.277 2.65Zm1.003-11.69c-.242 0-.487.007-.739.021-1.836.103-2.98.946-2.916 2.143.067 1.256 1.452 1.839 2.784 1.767 1.224-.065 2.818-.543 3.086-3.71a10.5 10.5 0 0 0-2.215-.221z"/></svg></a></div>
<p class="hint">영상에서 본 <b>번호</b>나 이름을 검색하세요</p>
<form class="search" onsubmit="go();return false">
  <input id="q" type="search" inputmode="search" placeholder="번호 · 숙소명 · 지역 · 키워드 (예: 1, 강릉, 오션뷰)" aria-label="번호 또는 이름 검색" oninput="filter()">
  <button>검색</button>
</form>
<div id="list">{cards}
</div>
<p class="empty" id="empty">찾는 곳이 없어요. 번호를 다시 확인해 주세요.</p>
<footer>가격·객실 운영은 날짜에 따라 달라질 수 있어요.</footer>
</main>
<script>
const cards=[...document.querySelectorAll('.card')], q=document.getElementById('q');
function filter(){{
  const t=q.value.trim().replace(/번$/,'');
  let n=0;
  cards.forEach(c=>{{
    // a bare number matches that stay number exactly; words match name/region/description
    const ok=!t || (/^\\d+$/.test(t) ? c.dataset.no===t : c.dataset.q.includes(t));
    c.style.display=ok?'':'none'; c.classList.remove('hit'); if(ok)n++;
  }});
  document.getElementById('empty').style.display=n?'none':'block';
  return n;
}}
function go(){{
  if(filter()===1){{const c=cards.find(c=>c.style.display!=='none'); c.classList.add('hit'); c.scrollIntoView({{block:'center',behavior:'smooth'}});}}
  q.blur();
}}
// direct link: .../#2 or ?n=2 opens with stay 2 found
const pre=(location.hash.slice(1)||new URLSearchParams(location.search).get('n')||'').replace(/^n/,'');
if(pre){{q.value=pre; go();}}
</script>
</body></html>
"""
(here / "index.html").write_text(page, encoding="utf-8")
missing = [s["photo"] for s in stays if not (here / "photos" / s["photo"]).exists()]
print(f"index.html: {len(stays)} stays", "| missing photos: " + ", ".join(missing) if missing else "")
