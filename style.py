import base64
import json
import streamlit as st

COLORS = {
    "pink": "#F9B6CE", "pink-d": "#E5799F", "pink-l": "#FFE6EE",
    "green": "#B9DF8C", "green-d": "#6A9F35", "green-l": "#EAF6DA",
    "yellow": "#FFE59A", "yellow-d": "#D49A1A", "yellow-l": "#FFF6D6",
    "orange": "#FFC48C", "orange-d": "#EE8A55", "orange-l": "#FFEBD9",
    "blue": "#ADD9F5", "blue-d": "#5FA9DC", "blue-l": "#E3F3FD",
    "cream": "#FFFBF1", "brown": "#6B4532", "brown-l": "#A57A62", "red": "#E9665A",
}
PASTELS = ["pink", "green", "yellow", "blue", "orange"]

FONTS = '<link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@400;500;600;700&family=Mali:wght@400;500;600;700&display=swap" rel="stylesheet">'
ROOT = "<style>:root{" + "".join(f"--{k}:{v};" for k, v in COLORS.items()) + "}</style>"


@st.cache_data
def mascot():
    with open("data/mascot.svg", "rb") as f:
        return "data:image/svg+xml;base64," + base64.b64encode(f.read()).decode()


def _frame(html, height):
    if hasattr(st, "iframe"):
        st.iframe(html, height=height)
    else:
        import streamlit.components.v1 as components
        components.html(html, height=height)


CSS = """
<style>
.stApp {
  background-color: #fff;
  background-image:
    linear-gradient(90deg, rgba(249,182,206,.38) 50%, transparent 50%),
    linear-gradient(rgba(185,223,140,.38) 50%, transparent 50%);
  background-size: 46px 46px;
}
header[data-testid="stHeader"], #MainMenu, footer { display: none !important; }

/* the whole page is a cute browser window */
.block-container {
  max-width: 1180px; margin: 2.2rem auto 2.5rem;
  padding: 0 2rem 1.5rem !important;
  background-color: var(--cream);
  background-image: radial-gradient(var(--pink-l) 2.5px, transparent 3px);
  background-size: 22px 22px;
  border: 3px solid var(--brown-l); border-radius: 24px;
  box-shadow: 0 0 0 6px #fff, 0 0 0 9px var(--pink), 12px 14px 0 9px rgba(107,69,50,.15);
  overflow: hidden; flex-shrink: 0;
}

html, body, .stApp, p, li, label, td, th, input, textarea, .stMarkdown, [data-testid="stWidgetLabel"] {
  font-family: "Mali", cursive; color: var(--brown);
}
h1, h2, h3, h4, h5 { font-family: "Fredoka", sans-serif !important; color: var(--brown) !important; letter-spacing: .3px; }
[data-testid="stHeaderActionElements"], h1 a, h2 a, h3 a, h4 a { display: none !important; }

/* title bar + address bar */
.sx-titlebar {
  margin: 0 -2rem; height: 54px; display: flex; align-items: center; gap: 12px; padding: 0 22px;
  background: repeating-linear-gradient(90deg, var(--green) 0 18px, #c8e7a3 18px 36px);
  border-bottom: 3px solid var(--brown-l);
  font-family: "Fredoka", sans-serif; font-weight: 600; font-size: 1.25rem; color: #fff;
  text-shadow: 0 2px 0 var(--green-d);
}
.sx-titlebar img { height: 32px; animation: bob 2.6s ease-in-out infinite; }
.sx-titlebar .btns { margin-left: auto; display: flex; gap: 8px; }
.sx-titlebar .btns span {
  width: 30px; height: 30px; border-radius: 9px; background: var(--yellow-l); border: 2px solid var(--brown-l);
  display: grid; place-items: center; color: var(--brown); font-size: .9rem; text-shadow: none;
  transition: transform .2s;
}
.sx-titlebar .btns span:hover { transform: scale(1.12) rotate(-6deg); }
.sx-address {
  margin: 0 -2rem 14px; padding: 10px 22px; display: flex; align-items: center; gap: 14px;
  background: repeating-linear-gradient(90deg, var(--pink-l) 0 10px, #fff 10px 20px);
  border-bottom: 3px solid var(--pink);
  font-family: "Fredoka", sans-serif; color: var(--brown-l); font-size: 1.2rem;
}
.sx-address .url {
  flex: 1; background: var(--cream); border: 2px solid var(--pink); border-radius: 999px;
  padding: 4px 18px; font-family: "Mali", cursive; font-size: 1rem; color: var(--brown);
  display: flex; justify-content: space-between;
}

/* nav pills */
.st-key-navrow { padding: 4px 0 8px; row-gap: 12px !important; column-gap: 8px !important; }
[class*="st-key-nav_"] [data-testid="stPageLink"] a span[data-testid="stIconEmoji"], [class*="st-key-nav_"] [data-testid="stPageLink"] a > span:first-child { font-size: .95rem; }
[class*="st-key-nav_"] [data-testid="stPageLink"] a {
  justify-content: center; border-radius: 999px; padding: 5px 13px !important; white-space: nowrap; min-height: 0; line-height: 1.2;
  border: 2px solid var(--c-d); background: var(--c);
  outline: 2px dashed rgba(255,255,255,.95); outline-offset: -6px;
  box-shadow: 0 4px 0 var(--c-d); transition: transform .15s, box-shadow .15s;
}
[class*="st-key-nav_"] [data-testid="stPageLink"] a:hover { transform: translateY(-3px); box-shadow: 0 7px 0 var(--c-d); }
[class*="st-key-nav_"] [data-testid="stPageLink"] a p, [class*="st-key-nav_"] [data-testid="stPageLink"] a span {
  font-family: "Fredoka", sans-serif !important; font-weight: 600; color: #fff !important;
  font-size: .9rem; margin: 0;
  text-shadow: -1px -1px 0 var(--c-d), 1px -1px 0 var(--c-d), -1px 1px 0 var(--c-d), 1px 2px 0 var(--c-d);
}
[class*="st-key-nav_on"] [data-testid="stPageLink"] a { transform: translateY(3px); box-shadow: 0 1px 0 var(--c-d); filter: saturate(1.25); }
.st-key-nav_0, .st-key-nav_on_0, .st-key-nav_5, .st-key-nav_on_5 { --c: var(--pink); --c-d: var(--pink-d); }
.st-key-nav_1, .st-key-nav_on_1, .st-key-nav_6, .st-key-nav_on_6 { --c: var(--orange); --c-d: var(--orange-d); }
.st-key-nav_2, .st-key-nav_on_2, .st-key-nav_7, .st-key-nav_on_7 { --c: var(--yellow); --c-d: var(--yellow-d); }
.st-key-nav_3, .st-key-nav_on_3 { --c: var(--green); --c-d: var(--green-d); }
.st-key-nav_4, .st-key-nav_on_4 { --c: var(--blue); --c-d: var(--blue-d); }

/* lace divider */
.sx-lace {
  height: 26px; margin: 8px -2rem;
  background:
    radial-gradient(circle at 13px 0, #fff 12px, transparent 13px) 0 0 / 26px 26px repeat-x,
    radial-gradient(circle at 13px 7px, var(--pink) 2.5px, transparent 3px) 0 0 / 26px 26px repeat-x,
    repeating-linear-gradient(90deg, var(--pink-l) 0 14px, var(--yellow-l) 14px 28px);
}

/* ribbon banner like a menu title */
.sx-ribbon { text-align: center; margin: 14px 0 12px; position: relative; z-index: 0; }
.sx-ribbon span {
  position: relative; display: inline-block; padding: 7px 34px;
  background: var(--rb, var(--red)); color: var(--cream);
  font-family: "Fredoka", sans-serif; font-weight: 600; font-size: 1.55rem; letter-spacing: 3px;
  border-radius: 6px; box-shadow: 0 4px 0 rgba(107,69,50,.25);
  outline: 2px dashed rgba(255,255,255,.7); outline-offset: -6px;
}
.sx-ribbon span::before, .sx-ribbon span::after {
  content: ""; position: absolute; top: 10px; width: 26px; height: 100%; z-index: -1;
  background: var(--rb, var(--red)); filter: brightness(.82);
}
.sx-ribbon span::before { left: -18px; clip-path: polygon(0 0, 100% 0, 100% 100%, 0 100%, 35% 50%); }
.sx-ribbon span::after { right: -18px; clip-path: polygon(0 0, 100% 0, 65% 50%, 100% 100%, 0 100%); }

/* stitched cards: st.container(key="card_pink_...") */
[class*="st-key-card_"] {
  background: #fff; border: 3px solid var(--c); border-radius: 18px;
  outline: 2px dashed var(--c); outline-offset: -10px;
  padding: 1.4rem 1.5rem !important;
  box-shadow: 5px 6px 0 var(--c-l);
  transition: transform .25s ease, box-shadow .25s ease;
  animation: pop .6s cubic-bezier(.2,1.4,.4,1) both;
}
[class*="st-key-card_"]:hover { transform: translateY(-4px) rotate(-.4deg); box-shadow: 7px 10px 0 var(--c); }
[class*="st-key-card_pink"] { --c: var(--pink); --c-d: var(--pink-d); --c-l: var(--pink-l); }
[class*="st-key-card_green"] { --c: var(--green); --c-d: var(--green-d); --c-l: var(--green-l); }
[class*="st-key-card_yellow"] { --c: var(--yellow); --c-d: var(--yellow-d); --c-l: var(--yellow-l); }
[class*="st-key-card_blue"] { --c: var(--blue); --c-d: var(--blue-d); --c-l: var(--blue-l); }
[class*="st-key-card_orange"] { --c: var(--orange); --c-d: var(--orange-d); --c-l: var(--orange-l); }
.sx-label {
  display: inline-block; background: var(--c, var(--pink)); color: #fff;
  font-family: "Fredoka", sans-serif; font-weight: 600; font-size: 1.15rem;
  padding: 3px 16px; border-radius: 999px; margin-bottom: 4px;
  text-shadow: -1px -1px 0 var(--c-d, var(--pink-d)), 1px -1px 0 var(--c-d, var(--pink-d)), -1px 1px 0 var(--c-d, var(--pink-d)), 1px 2px 0 var(--c-d, var(--pink-d));
  outline: 2px dashed rgba(255,255,255,.8); outline-offset: -5px;
}

@keyframes pop { from { opacity: 0; transform: translateY(18px) scale(.97); } to { opacity: 1; transform: none; } }
@keyframes bob { 0%,100% { transform: translateY(0) rotate(-4deg); } 50% { transform: translateY(-5px) rotate(4deg); } }

/* chips + badges */
.sx-chip {
  display: inline-block; padding: 3px 13px; margin: 3px 5px 3px 0; border-radius: 999px;
  border: 2px solid var(--c-d); background: var(--c-l); color: var(--brown);
  font-family: "Mali", cursive; font-weight: 600; font-size: .86rem;
  transition: transform .2s;
}
.sx-chip:hover { transform: translateY(-2px) rotate(-2deg); }
.sx-chip.hot { background: var(--c); color: #fff; text-shadow: -1px -1px 0 var(--c-d), 1px -1px 0 var(--c-d), -1px 1px 0 var(--c-d), 1px 1px 0 var(--c-d); }
.sx-badge { display: inline-block; padding: 2px 12px; border-radius: 8px; font-family: "Fredoka"; font-weight: 600; font-size: .85rem; margin: 0 6px 4px 0; }

/* review cards that look like lined menu paper */
.sx-review {
  background: var(--cream); border: 2px solid var(--yellow); border-radius: 14px; padding: 12px 16px 10px; margin-bottom: 12px;
  background-image: repeating-linear-gradient(transparent 0 25px, rgba(165,122,98,.22) 25px 26px);
  background-position: 0 6px; animation: pop .5s ease both;
}
.sx-review .top { display: flex; justify-content: space-between; align-items: center; font-family: "Fredoka"; font-weight: 600; }
.sx-review .stars { color: var(--yellow-d); letter-spacing: 1px; }
.sx-review p { margin: 6px 0 2px; font-size: .92rem; line-height: 26px; }
.sx-review small { color: var(--brown-l); }

/* streamlit widgets */
div[data-baseweb="select"] > div, div[data-baseweb="input"], div[data-baseweb="textarea"] {
  background: #fff !important; border: 2px solid var(--pink) !important; border-radius: 14px !important;
}
div[data-baseweb="select"] > div:hover, div[data-baseweb="input"]:focus-within { border-color: var(--pink-d) !important; }
.stButton > button, .stDownloadButton > button, [data-testid="stFormSubmitButton"] > button {
  border-radius: 999px; background: var(--pink-l); border: 2px solid var(--pink-d); color: var(--brown);
  font-family: "Fredoka", sans-serif; font-weight: 600; box-shadow: 0 4px 0 var(--pink-d);
  transition: transform .15s, box-shadow .15s;
}
.stButton > button:hover, .stDownloadButton > button:hover, [data-testid="stFormSubmitButton"] > button:hover {
  transform: translateY(-2px); box-shadow: 0 6px 0 var(--pink-d); color: var(--brown); border-color: var(--pink-d);
}
.stButton > button:active { transform: translateY(3px); box-shadow: 0 1px 0 var(--pink-d); }
.stButton > button[kind="primary"], [data-testid="stFormSubmitButton"] > button[kind="primaryFormSubmit"] {
  background: var(--green); border-color: var(--green-d); color: var(--brown); box-shadow: 0 4px 0 var(--green-d);
}
.stButton > button[kind="primary"] p, [data-testid="stFormSubmitButton"] > button[kind="primaryFormSubmit"] p { color: var(--brown) !important; text-shadow: none; font-weight: 600; }
.stButton > button p, .stDownloadButton > button p, [data-testid="stFormSubmitButton"] p {
  font-family: "Fredoka", sans-serif !important; color: inherit !important;
  white-space: normal !important; overflow: visible !important; text-overflow: clip !important; line-height: 1.25;
}
.stButton > button, .stDownloadButton > button { height: auto; min-height: 2.6rem; padding: 6px 16px; }
.stButton > button div, .stDownloadButton > button div { overflow: visible !important; }
.stTabs [role="tab"] {
  background: var(--cream); border: 2px solid var(--pink); border-bottom: 0; border-radius: 14px 14px 0 0;
  padding: 6px 18px; margin-right: 6px; height: auto; transition: transform .15s;
}
.stTabs [role="tab"]:hover { transform: translateY(-2px); }
.stTabs [role="tab"] p { font-family: "Fredoka", sans-serif; font-size: 1.02rem; }
.stTabs [role="tab"][aria-selected="true"] { background: var(--pink); }
.stTabs [role="tab"][aria-selected="true"] p { color: #fff !important; }
.stTabs [role="tab"]::after, .stTabs [role="tab"]::before { display: none !important; }
[data-testid="stTab"] ~ div:empty { display: none; }
[data-testid="stMetric"] {
  background: #fff; border: 3px solid var(--blue); outline: 2px dashed var(--blue); outline-offset: -8px;
  border-radius: 16px; padding: 12px 16px; text-align: center;
}
[data-testid="stMetricValue"] { font-family: "Fredoka", sans-serif; color: var(--brown); }
[data-testid="stDataFrame"] { border: 2px solid var(--pink); border-radius: 14px; overflow: hidden; }
[data-testid="stExpander"] details { background: #fff; border: 2px dashed var(--green); border-radius: 14px; }
[data-testid="stExpander"] summary p { font-family: "Fredoka"; font-weight: 600; }
[data-testid="stForm"] { border: 3px dashed var(--orange); border-radius: 18px; background: var(--orange-l); }
[data-testid="stAlert"] { border-radius: 14px; }

/* chat */
[data-testid="stChatMessage"] { border-radius: 18px; padding: 12px 16px; border: 2px solid var(--blue); background: var(--blue-l); animation: pop .4s ease both; }
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) { border-color: var(--pink); background: var(--pink-l); }
[data-testid="stBottom"] > div, [data-testid="stBottomBlockContainer"] { background: transparent !important; }
[data-testid="stChatInput"] { border: 3px solid var(--pink) !important; border-radius: 999px !important; background: #fff !important; }

/* footer */
.sx-footer {
  margin: 26px -2rem -1.5rem; padding: 14px 22px; text-align: center;
  background: repeating-linear-gradient(-45deg, var(--green-l) 0 14px, var(--green) 14px 28px);
  border-top: 3px solid var(--green-d);
}
.sx-footer span { background: var(--cream); padding: 4px 16px; border-radius: 999px; font-size: .85rem; border: 2px solid var(--green-d); }

@media (max-width: 800px) {
  .block-container { padding: 0 1rem 1rem !important; margin: 1rem .4rem; }
  .sx-titlebar, .sx-address, .sx-lace { margin-left: -1rem; margin-right: -1rem; }
  .sx-footer { margin: 20px -1rem -1rem; }
}
</style>
"""


def apply_style():
    st.html(FONTS + ROOT + CSS)


def window_bar(page_slug):
    st.html(f"""
<div class="sx-titlebar"><img src="{mascot()}"> https://pocketpill.app
  <div class="btns"><span>&#8212;</span><span>&#9633;</span><span>&#10005;</span></div></div>
<div class="sx-address">&#8592; &#8594; &#10227;
  <div class="url"><span>pocketpill.app/{page_slug}</span><span>&#9825;</span></div></div>""")


def navbar(pages, current):
    with st.container(horizontal=True, wrap=True, gap="small", horizontal_alignment="center", key="navrow"):
        for i, page in enumerate(pages):
            key = f"nav_on_{i}" if page.title == current.title else f"nav_{i}"
            with st.container(key=key, width="content"):
                st.page_link(page, label=page.title, icon=page.icon)


def lace():
    st.html('<div class="sx-lace"></div>')


def ribbon(text, color="red"):
    st.html(f'<div class="sx-ribbon"><span style="--rb:var(--{color})">{text}</span></div>')


def label(text, color="pink"):
    st.html(f'<span class="sx-label" style="--c:var(--{color});--c-d:var(--{color}-d)">{text}</span>')


def chips(items, hot=None):
    hot = {h.lower() for h in (hot or [])}
    tags = ""
    for i, x in enumerate(items):
        c = PASTELS[i % len(PASTELS)]
        cls = "sx-chip hot" if x.lower() in hot else "sx-chip"
        tags += f'<span class="{cls}" style="--c:var(--{c});--c-d:var(--{c}-d);--c-l:var(--{c}-l)">{x}</span>'
    st.html(f"<div>{tags}</div>")


def badge(text, color="green"):
    return f'<span class="sx-badge" style="background:var(--{color}-l);border:2px solid var(--{color}-d)">{text}</span>'


def stars(rating):
    full = round(rating / 2)
    return "★" * full + "☆" * (5 - full)


def review_card(text, rating, meta, limit=420):
    short = text if len(text) <= limit else text[:limit].rsplit(" ", 1)[0] + "..."
    st.html(f"""<div class="sx-review"><div class="top"><span class="stars">{stars(rating)} <small>{rating}/10</small></span>
<small>{meta}</small></div><p>{short}</p></div>""")


def footer():
    st.html('<div class="sx-footer"><span>made with &#9825; by the PocketPill team · for learning only, always ask a doctor or pharmacist</span></div>')


def hero(words, tips, height=330):
    _frame(FONTS + ROOT + f"""
<div id="hero">
  <canvas id="fx"></canvas>
  <div class="left">
    <div class="by">by pocketpill.app</div>
    <h1>PocketPill</h1>
    <h2>finding medicine isn't <span id="sw">{words[0]}</span></h2>
    <p>look up meds, read real reviews, track your doses &#9825;</p>
  </div>
  <div class="right"><div class="ring"><img src="{mascot()}" title="click me!"></div></div>
  <div class="ticker"><b>&#10047; tip</b><div class="track"><span id="tip">{tips[0]}</span></div></div>
</div>
<style>
  html,body {{ margin:0; overflow:hidden; background:transparent; }}
  #hero {{ position:relative; height:{height - 8}px; border-radius:20px; overflow:hidden; border:3px solid var(--pink); box-sizing:border-box;
    background: var(--pink-l); background-image: radial-gradient(#fff 4px, transparent 5px); background-size: 26px 26px; }}
  #fx {{ position:absolute; inset:0; width:100%; height:100%; pointer-events:none; }}
  .left {{ position:absolute; left:6%; top:12%; z-index:2; max-width:calc(88% - 230px); }}
  .by {{ display:inline-block; background:var(--yellow); color:var(--brown); font-family:"Mali"; font-weight:600; font-size:.8rem; padding:2px 12px; border-radius:8px; }}
  h1 {{ margin:4px 0 0; font-family:"Fredoka"; font-weight:700; font-size:clamp(3rem,7.5vw,5.4rem); line-height:1;
    color:var(--pink-d); -webkit-text-stroke:3px #fff; paint-order:stroke fill; text-shadow:4px 5px 0 var(--yellow); animation:in 1s cubic-bezier(.2,1.4,.4,1) both; }}
  h2 {{ margin:8px 0 0; font-family:"Fredoka"; font-weight:500; color:var(--brown); font-size:clamp(1.1rem,2.4vw,1.7rem); }}
  #sw {{ display:inline-block; color:var(--green-d); background:#fff; border:2px dashed var(--green); border-radius:999px; padding:0 12px; transition:all .4s; }}
  p {{ font-family:"Mali"; color:var(--brown-l); margin:10px 0 0; font-size:1rem; }}
  .right {{ position:absolute; right:7%; top:50%; transform:translateY(-58%); z-index:2; }}
  .ring {{ width:190px; height:190px; border-radius:50%; display:grid; place-items:center;
    background: repeating-conic-gradient(var(--green-l) 0 15deg, #fff 15deg 30deg); border:4px dashed var(--green);
    box-shadow:0 0 0 8px #fff, 0 0 0 12px var(--pink); animation:spin 30s linear infinite; }}
  .ring img {{ width:115px; animation:bob 2.4s ease-in-out infinite, unspin 30s linear infinite; cursor:pointer; }}
  .ticker {{ position:absolute; left:0; right:0; bottom:0; height:40px; display:flex; align-items:center; gap:12px; padding:0 18px; z-index:3;
    background:var(--green); border-top:3px solid var(--green-d); outline:2px dashed rgba(255,255,255,.8); outline-offset:-7px; }}
  .ticker b {{ font-family:"Fredoka"; color:#fff; white-space:nowrap; text-shadow:0 1px 0 var(--green-d); }}
  .track {{ overflow:hidden; flex:1; }}
  #tip {{ display:inline-block; font-family:"Mali"; font-weight:600; color:#fff; line-height:1.15; transition:opacity .5s, transform .5s;
    text-shadow:-1px -1px 0 var(--green-d),1px -1px 0 var(--green-d),-1px 1px 0 var(--green-d),1px 1px 0 var(--green-d); }}
  @keyframes in {{ from {{ opacity:0; transform:translateY(30px) scale(.8); }} to {{ opacity:1; transform:none; }} }}
  @keyframes bob {{ 0%,100% {{ translate:0 0; }} 50% {{ translate:0 -10px; }} }}
  @keyframes spin {{ to {{ transform:rotate(360deg); }} }}
  @keyframes unspin {{ to {{ rotate:-360deg; }} }}
  @media (max-width:700px) {{ .right {{ display:none; }} .left {{ max-width:88%; top:8%; }} #tip {{ font-size:.82rem; }} }}
</style>
<script>
const words = {json.dumps(words)}, tips = {json.dumps(tips)};
const sw = document.getElementById("sw"), tip = document.getElementById("tip");
let w = 0, t = 0;
setInterval(() => {{
  sw.style.opacity = 0; sw.style.transform = "translateY(-8px) rotate(-4deg)";
  setTimeout(() => {{ w = (w + 1) % words.length; sw.textContent = words[w]; sw.style.opacity = 1; sw.style.transform = "none"; }}, 400);
}}, 2200);
setInterval(() => {{
  tip.style.opacity = 0; tip.style.transform = "translateX(30px)";
  setTimeout(() => {{ t = (t + 1) % tips.length; tip.textContent = tips[t]; tip.style.opacity = 1; tip.style.transform = "none"; }}, 500);
}}, 5000);

// floating hearts, flowers and stars
const cv = document.getElementById("fx"), ctx = cv.getContext("2d");
const shapes = ["♡", "✿", "☆", "✦", "♥"], cols = ["#E5799F", "#78AE42", "#E8B93C", "#5FA9DC", "#EE8A55"];
let bits = [];
function size() {{ cv.width = cv.clientWidth; cv.height = cv.clientHeight; }}
size(); window.addEventListener("resize", size);
function spawn(x, y, burst) {{
  bits.push({{ x: x ?? Math.random() * cv.width, y: y ?? cv.height + 10, s: 12 + Math.random() * 14,
    vy: burst ? -2 - Math.random() * 3 : -0.4 - Math.random() * 0.6, vx: burst ? (Math.random() - .5) * 4 : (Math.random() - .5) * .4,
    r: Math.random() * 6, ch: shapes[Math.random() * shapes.length | 0], c: cols[Math.random() * cols.length | 0], life: 1, burst }});
}}
for (let i = 0; i < 14; i++) spawn(undefined, Math.random() * cv.height);
document.querySelector(".ring img").onclick = e => {{
  const b = cv.getBoundingClientRect();
  for (let i = 0; i < 18; i++) spawn(e.clientX - b.left, e.clientY - b.top, true);
}};
(function loop() {{
  ctx.clearRect(0, 0, cv.width, cv.height);
  if (Math.random() < 0.05) spawn();
  bits = bits.filter(p => p.y > -30 && p.life > 0);
  for (const p of bits) {{
    p.x += p.vx + Math.sin((p.y + p.r * 40) / 30) * .3; p.y += p.vy;
    if (p.burst) {{ p.vy += .05; p.life -= .012; }}
    ctx.globalAlpha = .6 * p.life; ctx.fillStyle = p.c; ctx.font = p.s + "px Fredoka, sans-serif"; ctx.fillText(p.ch, p.x, p.y);
  }}
  requestAnimationFrame(loop);
}})();
</script>""", height)


def carousel(items, height=170):
    # items: dicts with title, optional subtitle and url
    cells = ""
    for i, it in enumerate(items):
        c = PASTELS[i % len(PASTELS)]
        sub = f'<small>{it["subtitle"]}</small>' if it.get("subtitle") else ""
        cells += (f'<a class="cell" style="--c:var(--{c});--c-d:var(--{c}-d)" href="{it.get("url", "#")}" target="_blank">'
                  f'<div class="ph">{it["title"]}</div>{sub}</a>')
    _frame(FONTS + ROOT + f"""
<div class="row">
  <button class="nav l" onclick="go(-1)">&#8249;</button>
  <div class="track" id="t">{cells}</div>
  <button class="nav r" onclick="go(1)">&#8250;</button>
</div>
<style>
  html,body {{ margin:0; background:transparent; font-family:"Mali",cursive; }}
  .row {{ position:relative; padding:0 4px; }}
  .track {{ display:flex; gap:12px; overflow-x:auto; scroll-snap-type:x mandatory; scroll-behavior:smooth; padding:8px 4px 14px; scrollbar-width:none; }}
  .track::-webkit-scrollbar {{ display:none; }}
  .cell {{ flex:0 0 31%; min-width:150px; scroll-snap-align:start; border:3px solid var(--c); border-radius:16px; overflow:hidden; background:#fff;
    text-decoration:none; color:var(--brown); display:flex; flex-direction:column; box-shadow:0 4px 0 var(--c-d); transition:transform .25s; }}
  .cell:hover {{ transform:translateY(-4px) rotate(-1.5deg); }}
  .ph {{ height:88px; display:flex; align-items:center; justify-content:center; text-align:center; padding:0 10px;
    font-family:"Fredoka"; font-weight:600; font-size:.98rem; background:var(--c); color:#fff; text-shadow:-1px -1px 0 var(--c-d),1px -1px 0 var(--c-d),-1px 1px 0 var(--c-d),1px 2px 0 var(--c-d);
    outline:2px dashed rgba(255,255,255,.85); outline-offset:-7px; }}
  .cell small {{ padding:6px 10px; font-weight:600; font-size:.75rem; }}
  .nav {{ position:absolute; top:44%; transform:translateY(-50%); z-index:2; width:34px; height:34px; border-radius:50%;
    border:2px solid var(--pink-d); background:#fff; color:var(--pink-d); font-size:1.4rem; line-height:1; cursor:pointer; transition:transform .2s; }}
  .nav:hover {{ transform:translateY(-50%) scale(1.15); }}
  .l {{ left:0; }} .r {{ right:0; }}
</style>
<script>
const t = document.getElementById("t");
function go(d) {{
  const step = t.querySelector(".cell").offsetWidth + 12;
  if (d > 0 && t.scrollLeft + t.clientWidth >= t.scrollWidth - 5) t.scrollTo({{ left: 0 }});
  else t.scrollBy({{ left: d * step }});
}}
</script>""", height)
