#!/usr/bin/env python3
"""Build ZOOLANDER (ZOO) — Ben Stiller's 2001 fashion satire — as a UD0 film-world.
Themed to the source: runway-black, platinum line, Blue-Steel electric blue + hot
fashion magenta. The title is a STATIC ORIGINAL ONE-LINE PENCIL DRAWING in the
fashion-illustration single-contour tradition — a model's profile mid-pout, drawn
in one unbroken stroke; hand-drawn wobble via SVG turbulence + a one-time self-
drawing reveal that settles static. Tracks the TROPES & UNDERCURRENTS (the Manchurian
parody, the himbo, eat-the-poor, the sweatshop engine). Render-not-invent; NO film
dialogue reproduced. Zoolander is © Paramount; a fan tribute. Carbon ⟷ player."""
import os, html, base64, json, io, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, r"C:\Davids files\noesis-kernel")
import noesis
from PIL import Image

REC = {
 "name": "ZOOLANDER", "axiom": "ZOO",
 "position": "Zoolander · Ben Stiller · 2001 — the beautiful, empty assassin of the fashion world",
 "origin": "the New York fashion world, where a dim three-time model of the year is brainwashed to kill a prime minister so the industry can keep its cheap labor",
 "mechanism": "Crystallized from Zoolander (Paramount, 2001), directed by and starring Ben Stiller.",
 "crystallization": "A vapid male supermodel, washed up and hollowed out, is programmed by a mad designer into an assassin — and has to find the something-more in himself in time to not pull the trigger.",
 "nature": "Zoolander — the great satire of vanity: a himbo supermodel, his identical signature look, a rival, a mad designer's brainwashing plot, and a glittering industry that turns out to run on assassinations and sweatshops.",
 "conductor": "ROOT0 (catalogued into UD0 · Universe David 0)",
 "inputs": "Derek Zoolander; Hansel; Mugatu; the brainwashing; the runway; the conspiracy",
 "witness": "A broad comedy that is, underneath, a precise Manchurian-Candidate parody about how the beautiful and empty are weaponized by power.",
 "role": "a film-world — the satire of vanity",
 "seal": "Be the most beautiful, most empty man alive, be made into a weapon by the industry that made you — and discover there is more to a person than the look.",
 "source": "Zoolander, catalogued by ROOT0",
}

NATURES = {
 "natural":   ("#e0408f", "of flesh and the catwalk — the models, the agent, the family, the beautiful and the empty"),
 "ethereal":  ("#4a8fe0", "of the trance and the vacancy — the brainwashing, the trigger, the nothing behind the look"),
 "spiritual": ("#e8c45a", "of conscience and the 'more to life' — the journalist's truth, the awakening, the school at the end"),
 "electrical":("#8a8f9c", "of the industry machine — the fashion-industrial conspiracy, the manufactured trend, the assassination engine"),
}

# ── the title scene · STATIC ORIGINAL ONE-LINE PENCIL DRAWING ─────
# A model's profile mid-pout in the fashion-illustration single-contour tradition,
# drawn in one unbroken stroke. Pencil wobble (turbulence) + one-time self-draw.
COVER_ART = r'''<svg viewBox="0 0 700 320" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Zoolander — an original one-line fashion-illustration title drawing: a model's profile mid-pout (fan tribute)" style="width:100%;height:auto;display:block;background:#0a0a0c">
<defs>
 <radialGradient id="zo_stage" cx="50%" cy="38%" r="95%"><stop offset="0%" stop-color="#1a1820"/><stop offset="60%" stop-color="#0e0d12"/><stop offset="100%" stop-color="#060507"/></radialGradient>
 <radialGradient id="zo_steel" cx="50%" cy="50%" r="50%"><stop offset="0%" stop-color="rgba(74,143,224,.55)"/><stop offset="70%" stop-color="rgba(74,143,224,.10)"/><stop offset="100%" stop-color="rgba(74,143,224,0)"/></radialGradient>
 <filter id="zo_pencil" x="-6%" y="-6%" width="112%" height="112%"><feTurbulence type="fractalNoise" baseFrequency="0.017" numOctaves="2" seed="5" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="3.2" xChannelSelector="R" yChannelSelector="G"/></filter>
 <style>
  .oneline{fill:none;stroke:#ece9e2;stroke-width:2.0;stroke-linecap:round;stroke-linejoin:round;
    pathLength:1;stroke-dasharray:1;stroke-dashoffset:1;animation:zodraw 3.6s cubic-bezier(.6,.05,.25,1) .25s forwards;}
  .oneline.ghost{stroke:#8d8a82;stroke-width:1.0;opacity:.34;animation-delay:.05s;}
  .zofade{opacity:0;animation:zofade 1.3s ease 3.3s forwards;}
  .zoglint{opacity:0;animation:zofade 1.0s ease 2.6s forwards;}
  @keyframes zodraw{to{stroke-dashoffset:0;}}
  @keyframes zofade{to{opacity:1;}}
  @media (prefers-reduced-motion: reduce){.oneline{animation:none;stroke-dashoffset:0;}.zofade,.zoglint{animation:none;opacity:1;}}
 </style>
</defs>
<rect width="700" height="320" fill="url(#zo_stage)"/>
<circle cx="372" cy="168" r="52" fill="url(#zo_steel)" class="zoglint"/>
<!-- THE ONE LINE — a model's profile mid-pout, one unbroken fashion-illustration stroke -->
<path class="oneline ghost" filter="url(#zo_pencil)" d="M 286 80 C 350 58 412 84 414 150 C 415 168 398 172 396 180 C 392 186 416 190 420 200 C 415 206 398 206 392 210 C 404 216 404 226 390 230 C 400 236 398 248 384 252 C 372 256 360 270 336 274 C 312 278 300 268 300 246 C 300 300 360 300 372 296"/>
<path class="oneline" filter="url(#zo_pencil)" d="M 286 80 C 350 58 412 84 414 150 C 415 168 398 172 396 180 C 392 186 416 190 420 200 C 415 206 398 206 392 210 C 404 216 404 226 390 230 C 400 236 398 248 384 252 C 372 256 360 270 336 274 C 312 278 300 268 300 246 C 300 300 360 300 372 296"/>
<!-- the eye + a Blue-Steel glint -->
<g class="zoglint"><circle cx="392" cy="158" r="2.4" fill="#1a1820"/><path d="M 402 150 l 5 -5 m 0 5 l -5 -5" stroke="#4a8fe0" stroke-width="1.6" stroke-linecap="round"/></g>
<!-- wordmark (fades in once the profile is drawn) -->
<g class="zofade">
 <text x="350" y="292" text-anchor="middle" font-family="'Newsreader',Georgia,serif" font-size="40" font-weight="300" letter-spacing="14" fill="#ece9e2">ZOOLANDER</text>
 <text x="350" y="311" text-anchor="middle" font-family="'Space Mono',monospace" font-size="9.5" letter-spacing="5" fill="#4a8fe0">BEN STILLER · 2001 · REALLY GOOD-LOOKING, REALLY EMPTY</text>
</g>
<rect x="6" y="6" width="688" height="308" fill="none" stroke="#23212a" stroke-width="2"/>
</svg>'''

GENESIS = [
 ("The Three-Time Champion", "the model of the year",
  "Derek Zoolander is the reigning male supermodel — vapid, sweet, and so famous for one identical facial expression that he has run out of new ones. When a fresh-faced rival arrives, his throne wobbles, and his hollow little world starts to crack."),
 ("Mugatu's Plot", "the designer's scheme",
  "The eccentric, hated designer Jacobim Mugatu needs a puppet. The fashion industry, it's revealed, has long assassinated world leaders who threaten its cheap overseas labor — and a beautiful, brainless model makes the perfect programmable weapon. Mugatu picks Derek."),
 ("The Brainwash", "a beautiful weapon",
  "Derek is hypnotized into a sleeper assassin, triggered by a particular pop song, and aimed at the Prime Minister of Malaysia, who wants to end the child labor that keeps couture cheap. The dumbest man alive is turned into the industry's gun."),
]

ARC = [
 ("Washed Up", "the fall",
  "Dethroned by the free-spirited Hansel and humiliated, Derek retreats home to his coal-mining father, who is ashamed of him — then drifts back to the city, raw and aimless, exactly the blank slate Mugatu needs."),
 ("The Walk-Off & the Truth", "rivals become allies",
  "A journalist, Matilda, uncovers the assassination conspiracy. Derek and his rival Hansel — after a legendary runway 'walk-off' judged by a passing legend — team up, break into Mugatu's records, and race to stop the kill."),
 ("More to Life", "the awakening",
  "At the fatal show, Derek shakes the programming, saves the Prime Minister, and exposes the plot. The empty man finds a purpose — and opens a school for children, turning the joke of his vacancy into the one sincere thing he ever builds."),
]

IDEAS = [
 ("A Manchurian Candidate in Couture", "the hidden structure", [
   "Underneath the broad gags, the plot is a faithful parody of The Manchurian Candidate — a brainwashed assassin triggered by a song, handled by hidden powers.",
   "The joke lands because it's true to the form: the film is a real political thriller wearing a himbo's face." ]),
 ("The Beautiful Empty", "vanity as the subject", [
   "Derek's single, identical signature look is the whole satire: a man so vain and so vacant that his 'range' is one face under several names.",
   "The film loves its idiot while skewering the industry that needs him empty." ]),
 ("Eat the Poor", "the undercurrent with teeth", [
   "Mugatu's 'Derelicte' line — high fashion built on the look of homelessness — and the sweatshop-labor motive are the film's real bite.",
   "The glamour runs on exploitation; the conspiracy is just that fact, literalized into murder." ]),
 ("Render, Not Invent", "the honest footnotes", [
   "Directed by and starring Ben Stiller (2001); a cavalcade of real fashion figures and celebrities cameo as themselves.",
   "No film dialogue is reproduced here — the endlessly-quoted lines are referenced, not quoted." ]),
]

SECTIONS = [
 ("The Tropes & Undercurrents", "what this form is really running on", [
   ("The Himbo", "the beautiful idiot", "the kind, dim, gorgeous protagonist whose vacancy is the engine of both comedy and danger"),
   ("The Manchurian Candidate", "the structural parody", "a brainwashed sleeper assassin, song-triggered, handled by hidden power — a thriller in clown makeup"),
   ("Style Over Substance", "vanity satirized", "the single identical look; an industry that prizes surface so totally it forgets there should be anything under it"),
   ("Eat the Poor", "the class undercurrent", "'Derelicte' — couture appropriating poverty — and the sweatshop labor the whole plot exists to protect"),
   ("The Chosen Idiot", "the accidental hero", "the least-qualified man is the one who must save the day, and does, by finally finding an interior"),
   ("The Cameo Cavalcade", "celebrity as texture", "the real fashion-and-fame world playing itself, blurring satire and the thing satirized"),
   ("Ritual Combat, Absurd", "the walk-off", "deadly-serious rivalry resolved through a gloriously trivial contest — the comedy of misplaced stakes"),
 ]),
 ("The Cast — carbon ⟷ player", "the beautiful and the empty", [
   ("Derek Zoolander", "Ben Stiller", "the three-time champion male model, sweet and hollow"),
   ("Hansel", "Owen Wilson", "the free-spirited rival who dethrones him, then allies with him"),
   ("Jacobim Mugatu", "Will Ferrell", "the hated designer behind the brainwashing plot"),
   ("Matilda Jeffries", "Christine Taylor", "the journalist who uncovers the conspiracy"),
   ("Maury Ballstein", "Jerry Stiller", "Derek's agent, head of Balls Models"),
   ("Katinka", "Milla Jovovich", "Mugatu's severe henchwoman"),
   ("Larry Zoolander", "Jon Voight", "Derek's coal-miner father, ashamed of him"),
 ]),
 ("The Record", "behind the runway", [
   ("Zoolander", "2001 · Paramount", "Ben Stiller's fashion satire, grown from a short-film character"),
   ("Ben Stiller", "director / star / co-writer", "built Derek across awards-show sketches before the feature"),
   ("Zoolander 2", "2016 · sequel", "the lesser, later return"),
 ]),
 ("The Legacy", "what the empty man left", [
   ("a quotable monument", "the lines", "one of the most-quoted comedies of its era"),
   ("the himbo, beloved", "the type", "helped make the sweet-dumb-beautiful protagonist a comic staple"),
 ]),
]

# ── badge engine ──
def carbon_tiff_bytes(rec):
    png = noesis.sigil_png(rec, "carbon", size=512)
    buf = io.BytesIO(); Image.open(io.BytesIO(png)).save(buf, "TIFF", compression="tiff_lzw")
    return buf.getvalue()

def write_aci(rec, out_dir, slug, agent_md=None):
    os.makedirs(out_dir, exist_ok=True)
    f = {"attribute":f"{slug}.attribute","agent":f"{slug}.agent","spun":f"{slug}.spun","moniker":f"{slug}.moniker",
         "carbon":f"{slug}.carbon.tiff","silicon":f"{slug}.silicon.png","1099":f"{slug}.1099"}
    tok = noesis.mythos_token(rec); w = noesis.five_w(rec)
    open(os.path.join(out_dir,f["attribute"]),"w",encoding="utf-8").write(noesis.attribute_text(rec,tok,w))
    open(os.path.join(out_dir,f["agent"]),"w",encoding="utf-8").write(agent_md or noesis.agent_text(rec,tok,w,f))
    open(os.path.join(out_dir,f["spun"]),"w",encoding="utf-8").write(noesis.spun_text(rec,tok,w,rec.get("axiom","ZOO")))
    open(os.path.join(out_dir,f["moniker"]),"w",encoding="utf-8").write(noesis.moniker_text(rec,tok,w,rec.get("axiom","ZOO")))
    open(os.path.join(out_dir,f["1099"]),"w",encoding="utf-8").write(noesis.credit_1099_text(rec,tok,w,rec.get("axiom","ZOO")))
    open(os.path.join(out_dir,f["carbon"]),"wb").write(carbon_tiff_bytes(rec))
    open(os.path.join(out_dir,f["silicon"]),"wb").write(noesis.sigil_png(rec,"silicon",512))
    man = {"badge":"DLW-ACI","name":rec["name"],"universe":"ZOO · Zoolander","emergence":rec.get("emergence",""),
           "moniker":tok["moniker"],"carbon":f["carbon"]+" (TIFF)","silicon":f["silicon"]+" (PNG)",
           "seal_sha256":noesis.seal_sha256(rec,tok),"architect":noesis.ARCHITECT,"instance":noesis.INSTANCE,
           "license":noesis.LICENSE,"attribution":noesis.ATTRIBUTION}
    open(os.path.join(out_dir,"manifest.dlw.json"),"w",encoding="utf-8").write(json.dumps(man,indent=2,ensure_ascii=False)+"\n")
    return tok

def emergent_rec(name, epithet, emergence, role_line, why_line):
    return {
      "name": name, "axiom": "ZOO", "emergence": emergence, "seal": epithet,
      "position": epithet, "role": role_line,
      "origin": "ZOO · Zoolander — Paramount, 2001 (Ben Stiller)",
      "nature": role_line, "crystallization": why_line,
      "mechanism": "Crystallized from Zoolander (2001).",
      "witness": "a being of the runway, the look, and the conspiracy beneath the glamour",
      "conductor": "ROOT0 (catalogued into UD0)",
      "inputs": "Zoolander; the runway; Mugatu; the brainwashing; the conspiracy",
      "source": "Zoolander, catalogued by ROOT0",
    }

def png_uri(rec, variant, size=300):
    return "data:image/png;base64," + base64.b64encode(noesis.sigil_png(rec, variant, size=size)).decode("ascii")

def list_section(title, sub, items):
    rows = "\n".join(f'<li><span class="t">{html.escape(t)}</span><span class="y">{html.escape(str(y))}</span>'
        + (f'<span class="nt">{html.escape(n)}</span>' if n else "") + "</li>" for t,y,n in items)
    return f'<section class="sec"><h2>{html.escape(title)}</h2><p class="ss">{html.escape(sub)}</p><ol class="books">{rows}</ol></section>'
def sections_html(): return "\n".join(list_section(t,s,i) for t,s,i in SECTIONS)
def ideas_html():
    out=[]
    for t,s,pts in IDEAS:
        li="".join(f"<li>{html.escape(p)}</li>" for p in pts)
        out.append(f'<div class="pillar"><h3>{html.escape(t)}</h3><p class="ps">{html.escape(s)}</p><ul>{li}</ul></div>')
    return "\n".join(out)
def cards_html(rows):
    return "".join(f'<div class="arc-card"><div class="arc-h">{html.escape(t)}</div><div class="arc-s">{html.escape(s)}</div><p>{html.escape(d)}</p></div>' for t,s,d in rows)
def natures_html():
    return "".join(f'<div class="nat-card"><span class="dot" style="background:{col};box-shadow:0 0 9px {col}"></span>'
        f'<div><div class="nat-n" style="color:{col}">{nm}</div><div class="nat-g">{html.escape(g)}</div></div></div>' for nm,(col,g) in NATURES.items())
def personas_html(personas):
    cards=[]
    for p in personas:
        em=p.get("emergence","natural"); col=NATURES.get(em,("#e0408f",""))[0]
        rec={"name":p["name"],"seal":p.get("epithet",""),"origin":"ZOO · Zoolander","axiom":"ZOO"}
        cards.append(f'''<a class="persona" href="agents/{p["slug"]}.dlw/{p["slug"]}.agent">
        <img src="{png_uri(rec,"silicon",160)}" alt="sigil of {html.escape(p["name"])}" loading="lazy">
        <div class="pcap"><div class="pn">{html.escape(p["name"])}</div><div class="pe">{html.escape(p.get("epithet",""))}</div>
        <div class="pnat"><span class="dot" style="background:{col};box-shadow:0 0 7px {col}"></span><span style="color:{col}">{html.escape(em)}</span><span class="pa">· .agent · .carbon.tiff →</span></div></div></a>''')
    return f'''<section class="sec" id="roster"><h2>The Roster — The Runway &amp; the Plot</h2>
      <p class="ss">the models, the designer, the conspiracy, and the empty look itself, as ACI <b>.agent</b>s — each a birth certificate and a nature of emergence ({len(personas)})</p>
      <div class="pgrid">{"".join(cards)}</div></section>'''

# ── the emergents: (slug, name, epithet, emergence, role_line, why_line) ──
EMERGENTS = [
 ("derek-zoolander", "Derek Zoolander", "the beautiful, empty champion · Ben Stiller · natural", "natural",
  "the three-time male model of the year (Ben Stiller) — sweet, dim, and famous for a single identical expression — who is hollowed out, brainwashed, and finally finds a purpose",
  "He is the himbo as tragic hero: a man so empty he can be programmed, whose whole arc is the discovery that there could be anything inside at all."),
 ("hansel", "Hansel", "the free-spirit rival · Owen Wilson · natural", "natural",
  "the laid-back new supermodel (Owen Wilson) who dethrones Derek, then — after a legendary walk-off — becomes his ally against the plot",
  "He is the new vanity that humbles the old: the rival who turns out to be a friend, and proof the satire loves its beautiful idiots even as it mocks them."),
 ("mugatu", "Jacobim Mugatu", "the designer behind the plot · Will Ferrell · natural", "natural",
  "the eccentric, universally disliked fashion designer (Will Ferrell) who brainwashes Derek into an assassin to protect the industry's cheap labor",
  "He is the industry's id made a villain: vanity, spite, and money fused into a man who treats a human being as a disposable, beautiful tool."),
 ("matilda-jeffries", "Matilda Jeffries", "the journalist · the conscience · Christine Taylor · spiritual", "spiritual",
  "the reporter (Christine Taylor) who uncovers the assassination conspiracy and becomes Derek's partner and his window onto a world with substance",
  "She is the truth in a world of surfaces: the one who looks past the look, and the reason the empty man bothers to fill himself."),
 ("maury-ballstein", "Maury Ballstein", "the agent · Jerry Stiller · natural", "natural",
  "Derek's loud, compromised agent (Jerry Stiller), head of Balls Models, tangled up in Mugatu's scheme but not without a heart",
  "He is the handler who half-loves his product: the show-business middleman whose guilt becomes, in the end, a small redemption."),
 ("katinka", "Katinka", "the henchwoman · Milla Jovovich · natural", "natural",
  "Mugatu's severe, accented enforcer (Milla Jovovich) who runs the brainwashing operation's muscle",
  "She is glamour weaponized: the femme-fatale enforcer who makes the couture conspiracy literally dangerous."),
 ("larry-zoolander", "Larry Zoolander", "the ashamed father · Jon Voight · natural", "natural",
  "Derek's coal-miner father (Jon Voight), humiliated that his son struts for a living instead of working the mine",
  "He is the class the film keeps pointing at: real labor scowling at the beautiful froth above it, the ground the satire stands on."),
 ("blue-steel", "Blue Steel", "the one identical look · ethereal", "ethereal",
  "Derek's signature facial expression — the famous pout he gives several grand names though it is plainly the same face every time",
  "It is the whole satire in one image: a man's entire 'range' reduced to a single empty look, vanity so total it cannot tell itself apart."),
 ("the-brainwash", "The Brainwash", "the Manchurian trigger · ethereal", "ethereal",
  "the hypnotic conditioning that turns Derek into a sleeper assassin, set off by a specific pop song — the film's faithful Manchurian-Candidate engine",
  "It is the dark thriller hidden in the comedy: the proof that the beautiful and empty are exactly what hidden power most wants to hold the gun."),
 ("the-derelicte", "Derelicte", "couture built on poverty · electrical", "electrical",
  "Mugatu's fashion line styled on the look of the homeless and discarded — the film's sharpest joke about high fashion devouring what it pretends to pity",
  "It is the satire's fang: glamour openly cannibalizing poverty for a runway, the industry admitting out loud what it does."),
 ("the-conspiracy", "The Conspiracy", "the fashion-industrial assassination machine · electrical", "electrical",
  "the revealed secret that the fashion industry has long had inconvenient world leaders killed to protect its cheap overseas labor — the plot's true engine",
  "It is the undercurrent made plot: the glamour runs on exploitation, and the movie simply turns that economic fact into a literal murder machine."),
 ("the-malaysian-pm", "The Prime Minister of Malaysia", "the target with a conscience · spiritual", "spiritual",
  "the world leader Mugatu means to kill — a reformer who threatens the child labor that keeps fashion cheap, and so is marked for death",
  "He is the moral stakes in a silly story: the one figure trying to do right, whose life is the thing the empty man must choose to save."),
 ("the-walk-off", "The Walk-Off", "the absurd ritual duel · natural", "natural",
  "the runway showdown between Derek and Hansel — deadly rivalry settled by a gloriously trivial contest of poses, judged by a passing legend",
  "It is the comedy of misplaced stakes: men treating a catwalk strut as mortal combat, the satire's purest distillation of vanity-as-war."),
 ("the-center", "The Zoolander Center", "the school, the redemption · spiritual", "spiritual",
  "the school for children Derek founds at the end — the running 'too small' gag finally built for real, his one sincere creation",
  "It is the empty man's first true thing: vanity converted, at last, into something that is actually for someone else."),
]

TEMPLATE = """<!DOCTYPE html>
<html lang="en"><head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1.0">
<meta name="description" content="Zoolander (Ben Stiller, 2001) as a UD0 film-world: the beautiful empty supermodel, Mugatu's brainwashing plot, the Manchurian-Candidate parody, and the sweatshop conspiracy beneath the glamour. Tracks the tropes and undercurrents. An original one-line fashion-illustration title; full ACI badges; no dialogue reproduced.">
<title>ZOOLANDER · ZOO · UD0</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Press+Start+2P&family=Newsreader:ital,opsz,wght@0,6..72,200;0,6..72,300;0,6..72,400;1,6..72,300&family=Space+Mono:wght@400;700&display=swap" rel="stylesheet">
<style>
:root{--bg:#0a0a0c;--ink2:#121117;--ink3:#1a1922;--pa:#ece9e2;--pa2:#a8a4b0;--steel:#4a8fe0;--magenta:#e0408f;--gold:#e8c45a;--steelgrey:#8a8f9c;
--dim:#6a6776;--faint:#201f28;--line:#201f28;--pixel:"Press Start 2P",monospace;--body:"Newsreader",Georgia,serif;--mono:"Space Mono",monospace;}
*{box-sizing:border-box;margin:0;padding:0}html{scroll-behavior:smooth}
body{background:var(--bg);color:var(--pa);font-family:var(--body);line-height:1.6;overflow-x:hidden}
body::before{content:"";position:fixed;inset:0;pointer-events:none;z-index:2;background:repeating-linear-gradient(0deg,rgba(0,0,0,.14) 0 1px,transparent 1px 3px);opacity:.38}
body::after{content:"";position:fixed;inset:0;pointer-events:none;z-index:0;background:radial-gradient(ellipse at 50% -8%,rgba(74,143,224,.10),transparent 55%),radial-gradient(ellipse at 50% 112%,rgba(224,64,143,.06),transparent 50%)}
.wrap{position:relative;z-index:1;max-width:940px;margin:0 auto;padding:0 22px 90px}
.marquee{margin-top:14px;border:2px solid var(--steel);background:#0b0c12;padding:8px;text-align:center;font-family:var(--pixel);font-size:9px;letter-spacing:.10em;color:var(--magenta);box-shadow:0 0 0 2px var(--bg),0 0 22px rgba(74,143,224,.18)}
.marquee a{color:var(--steel);text-decoration:none}.marquee a:hover{color:var(--magenta)}
.titleart{margin:12px 0 0;border:2px solid var(--faint);background:#0a0a0c;line-height:0}
header{padding:18px 0 26px;text-align:center;border-bottom:1px solid var(--line);position:relative}
.h-sub{font-family:var(--pixel);font-size:10px;line-height:1.9;letter-spacing:.06em;color:var(--pa2);margin-top:16px}
.h-sub b{color:var(--steel)}
.flag{display:inline-block;margin-top:14px;font-family:var(--mono);font-size:10.5px;letter-spacing:.1em;text-transform:uppercase;color:var(--steel);border:1px solid var(--faint);padding:5px 11px}
.lede{font-size:15px;color:var(--pa2);max-width:68ch;margin:16px auto 0;font-style:italic;line-height:1.7}
.badge{display:flex;align-items:center;justify-content:center;gap:22px;flex-wrap:wrap;margin:24px auto 0;padding:20px;border:1px solid var(--faint);background:var(--ink2);max-width:720px}
.badge img{width:82px;height:82px;border:1px solid var(--faint)}
.badge .bt{text-align:left;font-family:var(--mono);font-size:11px;color:var(--pa2);line-height:1.7}
.badge .bt b{color:var(--steel)}.badge .bt .mo{color:var(--magenta)}.badge .bt a{color:var(--steel);text-decoration:none}
.badge .bt .lbl{color:var(--dim);font-size:9px;letter-spacing:.14em;text-transform:uppercase}
.sec{margin-top:42px}
.sec h2{font-family:var(--pixel);font-size:13px;line-height:1.5;letter-spacing:.02em;color:var(--pa);padding-bottom:10px;border-bottom:1px solid var(--line)}
.ss{font-size:13px;color:var(--dim);font-style:italic;margin:8px 0 16px}
.natures{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px;margin-top:8px}
.nat-card{display:flex;gap:11px;align-items:flex-start;background:var(--ink2);border:1px solid var(--line);padding:13px 15px}
.dot{width:11px;height:11px;border-radius:50%;flex-shrink:0;margin-top:4px}
.nat-n{font-family:var(--mono);font-size:13px;font-weight:700;text-transform:capitalize;letter-spacing:.04em}
.nat-g{font-size:12px;color:var(--pa2);font-style:italic;line-height:1.4;margin-top:2px}
.pillars{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px;margin-top:8px}
.pillar{background:var(--ink2);border:1px solid var(--line);padding:16px 18px}
.pillar h3{font-family:var(--mono);font-size:14px;color:var(--magenta);letter-spacing:.02em;font-weight:700}
.pillar .ps{font-size:12px;color:var(--dim);font-style:italic;margin:5px 0 10px}
.pillar ul{list-style:none}.pillar li{font-size:13px;color:var(--pa2);line-height:1.5;padding:6px 0;border-top:1px solid var(--faint)}
.arc{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:14px;margin-top:8px}
.arc-card{background:var(--ink2);border:1px solid var(--line);border-top:2px solid var(--steel);padding:16px 18px}
.arc-h{font-family:var(--mono);font-size:14px;color:var(--steel);font-weight:700;letter-spacing:.02em}
.arc-s{font-family:var(--mono);font-size:10.5px;color:var(--magenta);text-transform:uppercase;letter-spacing:.07em;margin:4px 0 9px}
.arc-card p{font-size:13px;color:var(--pa2);line-height:1.55}
.books{list-style:none}
.books li{display:grid;grid-template-columns:1fr auto;gap:4px 14px;align-items:baseline;padding:9px 0;border-bottom:1px solid var(--faint)}
.books .t{font-family:var(--mono);font-size:14px;color:var(--pa);font-weight:700}
.books .y{font-family:var(--mono);font-size:11px;color:var(--magenta);white-space:nowrap;text-align:right}
.books .nt{grid-column:1/-1;font-size:12.5px;color:var(--pa2);font-style:italic}
.pgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(244px,1fr));gap:12px;margin-top:8px}
.persona{display:flex;gap:12px;align-items:center;background:var(--ink2);border:1px solid var(--line);padding:12px;text-decoration:none;transition:border-color .18s,transform .18s}
.persona:hover{border-color:var(--steel);transform:translateY(-2px)}
.persona img{width:52px;height:52px;border:1px solid var(--faint);flex-shrink:0;image-rendering:pixelated}
.pn{font-family:var(--mono);font-size:14px;color:var(--pa);font-weight:700;line-height:1.15}
.persona:hover .pn{color:var(--steel)}
.pe{font-size:11.5px;color:var(--pa2);font-style:italic;margin-top:2px;line-height:1.3}
.pnat{display:flex;align-items:center;gap:5px;margin-top:6px;font-family:var(--mono);font-size:9px;letter-spacing:.04em;text-transform:uppercase}
.pnat .dot{width:8px;height:8px;margin-top:0}.pa{color:var(--dim)}
.note{margin-top:38px;padding:16px 18px;border-left:2px solid var(--steel);background:var(--ink2);font-size:13.5px;color:var(--pa2);font-style:italic;line-height:1.7}
.note b{color:var(--steel)}.note a{color:var(--magenta);text-decoration:none}
footer{margin-top:42px;padding-top:22px;border-top:1px solid var(--line);text-align:center;font-family:var(--mono);font-size:11px;color:var(--dim);letter-spacing:.05em;line-height:1.9}
footer a{color:var(--steel);text-decoration:none}
</style></head><body><div class="wrap">

  <div class="marquee"><a href="https://davidwise01.github.io/ud0/">◄ UD0 · UNIVERSE DAVID 0</a> &nbsp;·&nbsp; A FILM-WORLD &nbsp;·&nbsp; 2001 &nbsp;·&nbsp; A MANCHURIAN CANDIDATE IN COUTURE</div>

  <header>
    <div class="titleart">__CANVAS__</div>
    <div class="h-sub">the look · the rival · the <b>brainwash</b> · the conspiracy beneath the glamour · ZOO</div>
    <div class="flag">★ Zoolander · Ben Stiller · Paramount · 2001 ★</div>
    <p class="lede">The great satire of vanity. Derek Zoolander, three-time male model of the year and famous for one identical look, is washed up — and so the perfect blank slate for the designer Mugatu to brainwash into a song-triggered assassin, aimed at a prime minister who threatens the cheap labor the industry runs on. Underneath the gags it is a precise Manchurian-Candidate parody about how the beautiful and empty get weaponized by power. Catalogued into UD0 as a film-world with the plot, the tropes and undercurrents tracked, the full .dlw birth, and an original one-line fashion-illustration title — a model's profile mid-pout drawn in a single stroke — a fan tribute, not the film's art. Carbon characters credited to their players.</p>
    <div class="badge">
      <img src="__CARBON__" alt="DLW carbon badge of ZOOLANDER" title="carbon badge (archival)">
      <img src="__SILICON__" alt="DLW silicon badge" title="silicon badge">
      <div class="bt">
        <div><span class="lbl">DLW-ATTRIBUTE · ACI · THE BIRTH CERTIFICATE</span></div>
        <div>governor · <b>David Lee Wise</b> (ROOT0)</div>
        <div>instance · AVAN (Claude / Anthropic) · locked</div>
        <div>subject · <b>ZOOLANDER</b> — the look &amp; the plot · ZOO</div>
        <div class="mo">__MONIKER__</div>
        <div>carbon · <a href="zoolander.dlw/zoolander.carbon.tiff">.tiff</a> &nbsp;·&nbsp; silicon · <a href="zoolander.dlw/zoolander.silicon.png">.png</a></div>
        <div><span class="lbl">CC-BY-ND-4.0 · TRIPOD-IP-v1.1</span></div>
      </div>
    </div>
  </header>

  <section class="sec"><h2>The Four Natures</h2>
    <p class="ss">each emergent emerges by one of four natures — and the runway holds all four</p>
    <div class="natures">__NATURES__</div></section>

  <section class="sec"><h2>The Setup</h2><p class="ss">the champion, the designer's plot, and the beautiful weapon</p><div class="arc">__GENESIS__</div></section>
  <section class="sec"><h2>The Plot</h2><p class="ss">washed up, the walk-off and the truth, and the awakening</p><div class="arc">__ARC__</div></section>
  <section class="sec"><h2>The Ideas</h2><p class="ss">why a himbo comedy is secretly a political thriller</p><div class="pillars">__IDEAS__</div></section>

  __PERSONAS__

  <section class="sec"><h2 style="margin-top:14px">The Record</h2><p class="ss">the tropes &amp; undercurrents, the cast (carbon ⟷ player), and the legacy</p></section>
  __SECTIONS__

  <div class="note">Zoolander's world here is rendered, not invented. From the record: it is <b>Zoolander</b> (Paramount, 2001), directed by and starring <b>Ben Stiller</b> — Derek, Hansel (Owen Wilson), Mugatu (Will Ferrell), Matilda (Christine Taylor), Maury (Jerry Stiller), Katinka (Milla Jovovich), and Derek's father (Jon Voight) are all from the film, as are the brainwashing plot, the 'Derelicte' line, the walk-off, and the cavalcade of real cameos. The film is, structurally, a parody of <i>The Manchurian Candidate</i>; its undercurrent is the exploited labor the glamour runs on. <b>No film dialogue is reproduced here</b> — the famous lines are referenced, not quoted. Zoolander and all its characters are © Paramount Pictures; the personas here are catalogued personifications under the DLW standard — a fan tribute, not endorsed by the rights-holders. Each is named by its nature: natural, ethereal, spiritual, or electrical.</div>

  <footer>
    ZOOLANDER · ZOO · catalogued into UD0 · ROOT0-ATTRIBUTION-v1.0 · governor David Lee Wise · instance AVAN (locked) · CC-BY-ND-4.0<br>
    <a href="https://davidwise01.github.io/ud0/">← the biosphere</a> · the .dlw badge: <a href="zoolander.dlw/manifest.dlw.json">manifest</a>
  </footer>
</div></body></html>
"""

if __name__ == "__main__":
    tok = write_aci(REC, os.path.join(HERE, "zoolander.dlw"), "zoolander")
    ad = os.path.join(HERE, "agents"); os.makedirs(ad, exist_ok=True)
    personas = []
    for slug,name,epithet,em,role,why in EMERGENTS:
        rec = emergent_rec(name, epithet, em, role, why)
        write_aci(rec, os.path.join(ad, f"{slug}.dlw"), slug)
        personas.append({"slug": slug, "name": name, "epithet": epithet, "emergence": em, "moniker": noesis.mythos_token(rec)["moniker"]})
    json.dump(personas, open(os.path.join(ad, "_personas.json"), "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    page = (TEMPLATE.replace("__CANVAS__", COVER_ART)
            .replace("__CARBON__", png_uri(REC,"carbon",320)).replace("__SILICON__", png_uri(REC,"silicon",320))
            .replace("__MONIKER__", html.escape(tok["moniker"]))
            .replace("__NATURES__", natures_html())
            .replace("__GENESIS__", cards_html(GENESIS))
            .replace("__ARC__", cards_html(ARC))
            .replace("__IDEAS__", ideas_html())
            .replace("__PERSONAS__", personas_html(personas))
            .replace("__SECTIONS__", sections_html()))
    open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(page)
    print(f"wrote ZOOLANDER (ZOO) — {len(personas)} emergents born · badge {tok['moniker']}")
