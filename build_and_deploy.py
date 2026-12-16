#!/usr/bin/env python3
"""
Build & deploy the dedicated Ocean Style & New Series gallery website
from Desktop/fol_追加分_2358 to GitHub Pages:
https://fmlysato-sys.github.io/taramanta2-ocean-style/
"""
from __future__ import annotations

import html
import json
import os
import shutil
import subprocess
import time
import urllib.request
from pathlib import Path
from PIL import Image

SRC_DIR = Path(r"C:\Users\fmlys\OneDrive\Desktop\fol_追加分_2358")
SITE_DIR = Path(r"C:\Users\fmlys\.gemini\antigravity\scratch\taramanta2-ocean-style")
GIT_BIN = r"C:\Users\fmlys\.gemini\antigravity\scratch\tools\mingit\cmd"
GH_BIN = r"C:\Users\fmlys\.gemini\antigravity\scratch\tools\gh\bin"
OWNER = "fmlysato-sys"
REPO_NAME = "taramanta2-ocean-style"
LIVE_URL = f"https://{OWNER}.github.io/{REPO_NAME}/"
BUILD_TAG = "BUILD_TARAMANTA2_OCEAN_V1"

SECTIONS = [
    {
        "id": "underwater",
        "tab": "海中シリーズ (5)",
        "title": "1. 海中スタイル（Underwater シリーズ）",
        "desc": "天井アートと同色ブルー壁で「海の中にいるような空間」を表現したメインシリーズです。タップで拡大できます。",
        "layout": "grid-2",
        "items": [
            ("02_海中シリーズ_静止画/01_海中ワイド_客席全体.png", "海中ワイド｜客席全体イメージ", "天井アートから同色ブルー壁へシームレスにつながる、没入感たっぷりの客席ホール全体像。"),
            ("02_海中シリーズ_静止画/02_海中_右入口ドア込み客席.png", "海中スタイル｜右入口ドア込み客席", "入口ガラスドアを残した実動線アングルでの海中スタイル客席レイアウト。"),
            ("02_海中シリーズ_静止画/03_海中_反対側厨房＆トイレv3.png", "海中スタイル｜反対側（厨房＆1畳トイレ）", "左入口ドア・1畳トイレ個室（手前ドア）・厨房＆ショーケースを海中トーンで統一。"),
            ("02_海中シリーズ_静止画/04_海中_夜のにぎわい営業シーン.png", "海中スタイル｜夜のにぎわい営業シーン", "実際に営業してお客さまが入った夜のライトアップ＆にぎわいの雰囲気イメージ。"),
            ("02_海中シリーズ_静止画/05_海中_昼の明るいサンゴ空間.png", "海中スタイル｜昼の明るいサンゴ空間", "自然光が差し込む昼間の明るく爽やかな海中・サンゴ空間イメージ。"),
        ],
    },
    {
        "id": "vertical",
        "tab": "海中・縦アングル (3)",
        "title": "2. 海中スタイル（縦アングル比較）",
        "desc": "同色青壁ベース・天井客席範囲フィット・天井全面の3パターンを並べて比較できます。",
        "layout": "grid-3",
        "items": [
            ("01_海中スタイル_縦アングル/01_海中ベース_同色青壁.jpg", "海中ベース｜同色青壁", "壁全体を海の青で統一したベース空間。"),
            ("01_海中スタイル_縦アングル/02_海中スタイル_天井客席範囲フィット.jpg", "海中スタイル｜天井アート客席範囲フィット", "客席範囲に天井アートを収めたバランス案。"),
            ("01_海中スタイル_縦アングル/04_海中スタイル_天井全面.jpg", "海中スタイル｜天井アート全面", "天井いっぱいまでアートを広げた没入感重視案。"),
        ],
    },
    {
        "id": "seafood",
        "tab": "与儀アート海鮮 (6)",
        "title": "3. 与儀アート×海鮮居酒屋バリエーション",
        "desc": "満月パレス・翡翠イルカ・ブルーワールド・生け簀ライブ厨房など、アート作品別の店舗テイスト展開です。",
        "layout": "grid-2",
        "items": [
            ("03_与儀アート海鮮シリーズ_静止画/01_満月パレス×海鮮居酒屋.png", "満月パレス×海鮮居酒屋", "幻想的な満月アートを主役にした上質な海鮮居酒屋スタイル。"),
            ("03_与儀アート海鮮シリーズ_静止画/02_翡翠イルカリゾート×海鮮居酒屋.png", "翡翠イルカリゾート×海鮮居酒屋", "爽やかなエメラルドグリーンとイルカが映えるリゾート海鮮空間。"),
            ("03_与儀アート海鮮シリーズ_静止画/03_ブルーワールド×泡盛酒バー.png", "ブルーワールド×泡盛酒バー", "深い青と間接照明が引き立つ大人の泡盛＆海鮮酒バー仕様。"),
            ("03_与儀アート海鮮シリーズ_静止画/04_ブルーワールド×にぎわい営業.png", "ブルーワールド×にぎわい営業シーン", "ブルーワールド空間でお客さまが食事を楽しむ営業イメージ。"),
            ("03_与儀アート海鮮シリーズ_静止画/05_生け簀ライブ厨房.png", "生け簀ライブ厨房", "鮮魚ショーケース・生け簀のライブ感を打ち出した厨房側デザイン。"),
            ("03_与儀アート海鮮シリーズ_静止画/06_厨房＆トイレ_壁強化v2.png", "厨房＆トイレ｜壁強化v2", "厨房の壁面とトイレ区画の納まりをブラッシュアップしたv2案。"),
        ],
    },
    {
        "id": "ultra",
        "tab": "Ultra高精細 (5)",
        "title": "4. Ultra高精細コンセプトギャラリー",
        "desc": "質感・ライティング・空間演出をさらに高精細に仕上げたコンセプト案5選です。",
        "layout": "grid-2",
        "items": [
            ("04_Ultra高精細ギャラリー_静止画/00_翡翠イルカにぎわい_Ultra.png", "翡翠イルカにぎわい（Ultra）", "翡翠イルカ空間での賑やかなダイニングシーン高精細版。"),
            ("04_Ultra高精細ギャラリー_静止画/01_深海アクアリウム_ドア込み_Ultra.png", "深海アクアリウム・ドア込み（Ultra）", "右入口ドア越しに広がる深海アクアリウム風ダイニング。"),
            ("04_Ultra高精細ギャラリー_静止画/02_サンゴ夕焼け×満月_Ultra.png", "サンゴ夕焼け×満月（Ultra）", "夕焼けの暖色と満月の青が溶け合うドラマチックな空間。"),
            ("04_Ultra高精細ギャラリー_静止画/03_掘りごたつ×海座敷_Ultra.png", "掘りごたつ×海座敷（Ultra）", "ゆったりくつろげる掘りごたつ座敷と海アートの融合案。"),
            ("04_Ultra高精細ギャラリー_静止画/04_夜の厨房×満月_Ultra.png", "夜の厨房×満月（Ultra）", "夜の営業照明に映える満月アートと厨房カウンター。"),
        ],
    },
    {
        "id": "blueorange",
        "tab": "ブルー×オレンジ暖色 (2)",
        "title": "5. 最新ブルー×オレンジ暖色シリーズ",
        "desc": "海の青に夕焼け・木目のオレンジ暖色照明を掛け合わせた、温かみと居心地重視の最新コンセプトです。",
        "layout": "grid-2",
        "items": [
            ("05_最新ブルー×オレンジ暖色/01_ブルー×オレンジ夕焼け木目ワイド.png", "ブルー×オレンジ｜夕焼け木目ワイド", "青アートの涼やかさに、暖色照明と木目の温もりを合わせた客席案。"),
            ("05_最新ブルー×オレンジ暖色/02_ブルー×オレンジ最新v2(23時57分).jpg", "ブルー×オレンジ｜最新v2", "暖色ライティングとブルーの対比をさらに整えた最新バリエーション。"),
        ],
    },
]

VIDEOS = [
    ("06_新規動画まとめ/01_海中比較15秒(ffmpeg).mp4", "vid_01_uw_compare.mp4", "海中スタイル 比較動画（15秒）", "海中スタイルの各アングルを滑らかに比較できる15秒動画。"),
    ("06_新規動画まとめ/02_海中シリーズ総集編15秒(ffmpeg).mp4", "vid_02_uw_series.mp4", "海中シリーズ 総集編（15秒）", "昼・夜・客席・厨房まで海中シリーズ全体を一気見できる総集編。"),
    ("06_新規動画まとめ/03_海中夜のにぎわい10秒(Omni).mp4", "vid_03_uw_lively.mp4", "海中・夜のにぎわい内覧（10秒）", "夜の営業シーンを立体的に見渡す10秒ウォークスルー映像。"),
    ("06_新規動画まとめ/04_海中厨房ライブ10秒(Omni).mp4", "vid_04_uw_kitchen.mp4", "海中・厨房ライブ映像（10秒）", "反対側の厨房＆トイレ側を臨場感たっぷりに見せる10秒映像。"),
    ("06_新規動画まとめ/05_与儀アート海鮮4スタイル比較15秒(ffmpeg).mp4", "vid_05_yogi4.mp4", "与儀アート海鮮 4スタイル比較（15秒）", "満月・翡翠イルカ・ブルーワールド・厨房を繋いだ比較動画。"),
    ("06_新規動画まとめ/06_満月パレス海鮮10秒(Omni).mp4", "vid_06_fullmoon.mp4", "満月パレス海鮮 内覧（10秒）", "満月パレス空間を歩く10秒ウォークスルー映像。"),
    ("06_新規動画まとめ/07_海鮮厨房ライブ10秒(Omni).mp4", "vid_07_sf_kitchen.mp4", "海鮮厨房ライブ 内覧（10秒）", "生け簀・海鮮ショーケース周りの臨場感10秒映像。"),
    ("06_新規動画まとめ/08_海鮮厨房壁強化v2_10秒(Omni).mp4", "vid_08_sf_solidwall.mp4", "海鮮厨房・壁強化v2 内覧（10秒）", "壁強化v2仕様の厨房＆トイレ側10秒ウォークスルー。"),
    ("06_新規動画まとめ/09_Ultra高精細ギャラリー15秒(ffmpeg).mp4", "vid_09_ultra_gallery.mp4", "Ultra高精細ギャラリー 総集編（15秒）", "Ultra高精細コンセプトをまとめた15秒ダイジェスト動画。"),
]


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def build_site() -> None:
    SITE_DIR.mkdir(parents=True, exist_ok=True)
    assets_dir = SITE_DIR / "assets"
    if assets_dir.exists():
        shutil.rmtree(assets_dir)
    assets_dir.mkdir(parents=True, exist_ok=True)

    lightbox_items = []
    sec_html_parts = []
    img_counter = 0

    for sec in SECTIONS:
        cards = []
        for rel_src, title, caption in sec["items"]:
            src_path = SRC_DIR / rel_src
            if not src_path.exists():
                raise FileNotFoundError(f"Missing image: {src_path}")
            img_counter += 1
            out_name = f"img_{img_counter:02d}.jpg"
            out_path = assets_dir / out_name
            with Image.open(src_path) as im:
                im = im.convert("RGB")
                im.save(out_path, "JPEG", quality=88, optimize=True)
            idx = len(lightbox_items)
            lightbox_items.append({
                "src": f"assets/{out_name}",
                "title": title,
                "caption": caption,
            })
            cards.append(f"""
      <article class="card-item" onclick="openLb({idx})">
        <div class="thumb-wrap"><img src="assets/{out_name}" alt="{esc(title)}" loading="lazy"></div>
        <div class="card-body">
          <h3>{esc(title)}</h3>
          <p>{esc(caption)}</p>
        </div>
      </article>""")

        sec_html_parts.append(f"""
  <section class="sec" data-cat="{sec['id']}">
    <div class="sec-head">
      <h2>{esc(sec['title'])}</h2>
      <p>{esc(sec['desc'])}</p>
    </div>
    <div class="{sec['layout']}">{''.join(cards)}
    </div>
  </section>""")

    vid_cards = []
    for rel_src, out_name, title, caption in VIDEOS:
        src_path = SRC_DIR / rel_src
        if not src_path.exists():
            raise FileNotFoundError(f"Missing video: {src_path}")
        shutil.copy2(src_path, assets_dir / out_name)
        vid_cards.append(f"""
      <article class="card-item vid-card">
        <video controls playsinline preload="metadata" src="assets/{out_name}"></video>
        <div class="card-body">
          <h3>{esc(title)}</h3>
          <p>{esc(caption)}</p>
        </div>
      </article>""")

    sec_html_parts.append(f"""
  <section class="sec" data-cat="videos">
    <div class="sec-head">
      <h2>6. 動画コレクション（全9本）</h2>
      <p>再生ボタンでそのまま視聴できます（スマホ・PC対応）。</p>
    </div>
    <div class="grid-2">{''.join(vid_cards)}
    </div>
  </section>""")

    total_count = img_counter + len(VIDEOS)
    tabs_html = [f'<button type="button" class="tab active" data-filter="all" onclick="setFilter(\'all\')">すべて ({total_count})</button>']
    for sec in SECTIONS:
        tabs_html.append(f'<button type="button" class="tab" data-filter="{sec["id"]}" onclick="setFilter(\'{sec["id"]}\')">{esc(sec["tab"])}</button>')
    tabs_html.append(f'<button type="button" class="tab" data-filter="videos" onclick="setFilter(\'videos\')">動画 ({len(VIDEOS)})</button>')

    page_html = f"""<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<meta name="robots" content="noindex, nofollow, noimageindex">
<meta name="build-id" content="{BUILD_TAG}">
<meta property="og:title" content="たらまんた2号店｜海スタイル＆新コンセプトギャラリー">
<meta property="og:image" content="assets/img_01.jpg">
<title>たらまんた2号店｜海スタイル＆新コンセプトギャラリー</title>
<style>
  :root {{
    --bg: #04101f;
    --panel: #0a1b33;
    --card: #0e2442;
    --border: #1d3d68;
    --text: #f1f5f9;
    --muted: #93c5fd;
    --accent: #38bdf8;
    --teal: #2dd4bf;
  }}
  * {{ box-sizing: border-box; }}
  html, body {{
    margin: 0; padding: 0;
    background: radial-gradient(circle at top center, #0a2547 0%, var(--bg) 52%);
    color: var(--text);
    font-family: -apple-system, BlinkMacSystemFont, "Hiragino Sans", "Hiragino Kaku Gothic ProN", "Yu Gothic UI", "Meiryo", sans-serif;
    line-height: 1.55; overflow-x: hidden; -webkit-text-size-adjust: 100%;
  }}
  .top-links {{
    display: flex; gap: 8px; flex-wrap: wrap; justify-content: center;
    padding: 10px 12px; background: rgba(3, 10, 22, 0.92); border-bottom: 1px solid var(--border);
  }}
  .top-links a {{
    color: #bae6fd; text-decoration: none; font-size: 12px; font-weight: 600;
    padding: 6px 12px; border-radius: 999px; border: 1px solid rgba(56, 189, 248, 0.35);
    background: rgba(56, 189, 248, 0.12);
  }}
  .top-links a.here {{
    background: #0284c7; color: #fff; border-color: #7dd3fc;
  }}
  .wrap {{ max-width: 1240px; margin: 0 auto; padding: 18px 14px 56px; }}
  header {{
    background: linear-gradient(135deg, #0b2d52 0%, #0a1b33 100%);
    border: 1px solid rgba(56, 189, 248, 0.35); border-radius: 16px;
    padding: 18px 18px 16px; margin-bottom: 16px;
  }}
  h1 {{ margin: 0 0 6px; font-size: clamp(1.18rem, 3.8vw, 1.65rem); }}
  .lead {{ margin: 0; color: #cbd5e1; font-size: 0.9rem; }}
  .tabs {{
    position: sticky; top: 0; z-index: 20;
    display: flex; gap: 8px; overflow-x: auto; padding: 10px 2px 12px;
    background: rgba(4, 16, 31, 0.94); backdrop-filter: blur(8px);
    margin-bottom: 14px; -webkit-overflow-scrolling: touch;
  }}
  .tab {{
    flex: 0 0 auto; border: 1px solid var(--border); background: var(--panel); color: var(--text);
    padding: 7px 14px; border-radius: 999px; font-size: 13px; font-weight: 600; cursor: pointer;
    white-space: nowrap;
  }}
  .tab.active {{ background: linear-gradient(135deg, #0284c7, #0d9488); border-color: #7dd3fc; color: #fff; }}
  .sec {{ margin-bottom: 30px; }}
  .sec.hidden {{ display: none; }}
  .sec-head {{ margin-bottom: 12px; padding-left: 10px; border-left: 4px solid var(--teal); }}
  .sec-head h2 {{ margin: 0 0 4px; font-size: 1.12rem; }}
  .sec-head p {{ margin: 0; color: #94a3b8; font-size: 0.86rem; }}
  .grid-2 {{ display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 14px; }}
  .grid-3 {{ display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 14px; }}
  .card-item {{
    background: var(--card); border: 1px solid var(--border); border-radius: 14px;
    overflow: hidden; display: flex; flex-direction: column; cursor: zoom-in;
    transition: transform 0.14s ease, border-color 0.14s ease;
  }}
  .card-item:hover {{ border-color: var(--accent); transform: translateY(-2px); }}
  .vid-card {{ cursor: default; }}
  .vid-card:hover {{ transform: none; }}
  .thumb-wrap {{ background: #030a15; display: flex; align-items: center; justify-content: center; overflow: hidden; }}
  .thumb-wrap img {{ width: 100%; height: auto; max-height: 460px; object-fit: contain; display: block; }}
  video {{ width: 100%; aspect-ratio: 16 / 9; background: #000; display: block; }}
  .card-body {{ padding: 11px 13px 13px; }}
  .card-body h3 {{ margin: 0 0 4px; font-size: 0.94rem; line-height: 1.35; }}
  .card-body p {{ margin: 0; color: #94a3b8; font-size: 0.82rem; }}
  .lb {{
    display: none; position: fixed; inset: 0; z-index: 9999;
    background: rgba(2, 8, 18, 0.95); padding: 16px;
    flex-direction: column; align-items: center; justify-content: center;
  }}
  .lb.open {{ display: flex; }}
  .lb-img {{ max-width: 96vw; max-height: 76vh; border-radius: 10px; box-shadow: 0 18px 50px rgba(0,0,0,0.75); }}
  .lb-cap {{ margin-top: 12px; text-align: center; max-width: 720px; }}
  .lb-cap h3 {{ margin: 0 0 4px; font-size: 1rem; }}
  .lb-cap p {{ margin: 0; color: #94a3b8; font-size: 0.86rem; }}
  .lb-bar {{ display: flex; gap: 10px; margin-top: 12px; }}
  .lb-btn {{
    background: #1e293b; color: #fff; border: 1px solid #475569; border-radius: 999px;
    padding: 8px 18px; font-size: 13px; font-weight: 600; cursor: pointer;
  }}
  @media (max-width: 820px) {{
    .grid-3 {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }}
  }}
  @media (max-width: 600px) {{
    .wrap {{ padding: 12px 10px 44px; }}
    .grid-2, .grid-3 {{ grid-template-columns: minmax(0, 1fr); }}
  }}
</style>
</head>
<body>
<!-- {BUILD_TAG} -->
<nav class="top-links">
  <a href="./" class="here">海スタイル＆新コンセプト（このページ）</a>
  <a href="https://fmlysato-sys.github.io/taramanta2-gallery/" target="_blank" rel="noopener">第1弾ギャラリー（基本案） ↗</a>
  <a href="https://fmlysato-sys.github.io/izakaya-art-layout-mock/window-manta/?v=5" target="_blank" rel="noopener">正面2窓 マンタ配置シミュレーター ↗</a>
</nav>

<div class="wrap">
  <header>
    <h1>湧川畜産 たらまんた2号店｜海スタイル＆新コンセプトギャラリー</h1>
    <p class="lead">海の中にいるような没入空間（海中スタイル）・与儀アート海鮮展開・Ultra高精細案・最新ブルー×オレンジ暖色案と動画9本をまとめた専用ギャラリーです（画像タップで拡大）。</p>
  </header>

  <div class="tabs" role="tablist">
    {''.join(tabs_html)}
  </div>
{''.join(sec_html_parts)}
</div>

<div class="lb" id="lb" onclick="if(event.target===this)closeLb()">
  <img id="lbImg" class="lb-img" src="" alt="">
  <div class="lb-cap">
    <h3 id="lbTitle"></h3>
    <p id="lbDesc"></p>
  </div>
  <div class="lb-bar">
    <button type="button" class="lb-btn" onclick="stepLb(-1)">← 前へ</button>
    <button type="button" class="lb-btn" onclick="closeLb()">閉じる</button>
    <button type="button" class="lb-btn" onclick="stepLb(1)">次へ →</button>
  </div>
</div>

<script>
const ITEMS = {json.dumps(lightbox_items, ensure_ascii=False)};
let curIdx = 0;

function setFilter(cat) {{
  document.querySelectorAll('.tab').forEach(b => b.classList.toggle('active', b.dataset.filter === cat));
  document.querySelectorAll('.sec').forEach(s => {{
    s.classList.toggle('hidden', cat !== 'all' && s.dataset.cat !== cat);
  }});
  window.scrollTo({{ top: 0, behavior: 'smooth' }});
}}

function openLb(i) {{
  curIdx = (i + ITEMS.length) % ITEMS.length;
  const it = ITEMS[curIdx];
  document.getElementById('lbImg').src = it.src;
  document.getElementById('lbTitle').textContent = (curIdx + 1) + ' / ' + ITEMS.length + '　' + it.title;
  document.getElementById('lbDesc').textContent = it.caption;
  document.getElementById('lb').classList.add('open');
}}

function stepLb(d) {{ openLb(curIdx + d); }}
function closeLb() {{ document.getElementById('lb').classList.remove('open'); }}

document.addEventListener('keydown', e => {{
  const lb = document.getElementById('lb');
  if (!lb.classList.contains('open')) return;
  if (e.key === 'Escape') closeLb();
  if (e.key === 'ArrowLeft') stepLb(-1);
  if (e.key === 'ArrowRight') stepLb(1);
}});
</script>
</body>
</html>
"""
    (SITE_DIR / "index.html").write_text(page_html, encoding="utf-8")
    (SITE_DIR / ".nojekyll").write_text("", encoding="utf-8")
    print(f"Built site at {SITE_DIR} ({len(lightbox_items)} images, {len(VIDEOS)} videos)")


def deploy_site() -> None:
    env = os.environ.copy()
    env["PATH"] = f"{GIT_BIN};{GH_BIN};" + env.get("PATH", "")

    def run(cmd: str, check: bool = True) -> int:
        print(f"> {cmd}", flush=True)
        res = subprocess.run(cmd, cwd=SITE_DIR, env=env, shell=True, text=True)
        if check and res.returncode != 0:
            raise RuntimeError(f"Command failed ({res.returncode}): {cmd}")
        return res.returncode

    run("gh auth setup-git")
    if not (SITE_DIR / ".git").exists():
        run("git init -b main")
        run('git config user.name "fmlysato-sys"')
        run('git config user.email "fmlysato-sys@users.noreply.github.com"')

    rc_view = run(f"gh repo view {OWNER}/{REPO_NAME}", check=False)
    if rc_view != 0:
        run(f'gh repo create {OWNER}/{REPO_NAME} --public --description "Taramanta 2nd Store ocean style & new concepts gallery"')

    rc_rem = run("git remote get-url origin", check=False)
    if rc_rem != 0:
        run(f"git remote add origin https://github.com/{OWNER}/{REPO_NAME}.git")

    run("git config http.postBuffer 524288000")
    run("git add -A")
    rc_diff = subprocess.run("git diff --cached --quiet", cwd=SITE_DIR, env=env, shell=True).returncode
    if rc_diff != 0:
        run('git commit -m "Publish Taramanta 2nd Store ocean style & new concepts gallery"')
    run("git push -u origin main --force")

    rc_pages = run(f"gh api repos/{OWNER}/{REPO_NAME}/pages", check=False)
    if rc_pages != 0:
        run(f'gh api -X POST repos/{OWNER}/{REPO_NAME}/pages -f "source[branch]=main" -f "source[path]=/"', check=False)

    print(f"Waiting for GitHub Pages to serve {LIVE_URL} ...", flush=True)
    for attempt in range(1, 50):
        try:
            req = urllib.request.Request(f"{LIVE_URL}?t={int(time.time())}", headers={"Cache-Control": "no-cache"})
            with urllib.request.urlopen(req, timeout=10) as resp:
                body = resp.read().decode("utf-8", errors="ignore")
                if resp.status == 200 and BUILD_TAG in body:
                    print(f"[OK] LIVE at {LIVE_URL} (attempt {attempt})!", flush=True)
                    break
                print(f"Attempt {attempt}: status={resp.status} tag={BUILD_TAG in body}", flush=True)
        except Exception as e:
            print(f"Attempt {attempt}: {e}", flush=True)
        time.sleep(5)
    else:
        raise RuntimeError("Timeout waiting for GitHub Pages")


if __name__ == "__main__":
    build_site()
    deploy_site()
