#!/usr/bin/env python3
"""Build the Amino Native static site into ./site from the product data below."""
import html, json, os, pathlib

ROOT = pathlib.Path(__file__).parent / "site"
EMAIL = "team@amino-native.com"
PHONE = "+1 214 899 0033"
PHONE_TEL = "+12148990033"
ADDRESS = "2560 King Arthur Blvd, Lewisville, TX 75056, United States"
YEAR = 2026
ENTITY = "Amino Native Inc."

PRODUCTS = [
  dict(slug="ring-foundations", kind="Guide", cat="gymnastics", img="rings",
       title="Ring Foundations",
       sub="Gymnastics rings for adults who never did gymnastics.",
       price=32, pages="96 pages", length="8 weeks", level="Beginner",
       desc="Support holds, rows, dips and your first skin-the-cat, built up slowly enough that your elbows and shoulders keep up.",
       long=["Rings are the cheapest piece of serious training kit you can own, and the most humbling. Most programs written for them assume you were a gymnast at twelve. This one doesn't.",
             "You start with the support hold and ring rows, and only move on when you can hit the standard on a test day. Every week has three sessions of about 45 minutes, plus a short tendon-prep routine you do on the other days."],
       toc=[("Hanging your rings","Strap length, height, and a safe set-up for garages, beams and door frames"),
            ("Tests before you start","Four simple checks that decide your starting point"),
            ("Weeks 1–2: support and rows","Building the base everything else sits on"),
            ("Weeks 3–4: dips and false grip","Why your wrists complain and what to do about it"),
            ("Weeks 5–6: inversions","Tuck hang, skin-the-cat and German hang, done carefully"),
            ("Weeks 7–8: putting it together","A test week and how to keep going afterwards"),
            ("Elbows, wrists and shoulders","Warning signs, deloads, and when to see a physio")],
       who=["You can do at least a few push-ups and hang from a bar","You train at home or in a gym that lets you hang rings","You want strength you can see, without a barbell"],
       notfor=["You have a current shoulder injury","You want a fat-loss plan"]),
  dict(slug="handstand-notebook", kind="Guide", cat="gymnastics", img="handstand",
       title="The Handstand Notebook",
       sub="A wall-to-freestanding progression with a training log you'll actually fill in.",
       price=24, pages="64 pages + log sheets", length="10 weeks", level="Beginner–Intermediate",
       desc="Short daily practice, filmed checkpoints, and the wrist prep that stops handstands from ending in sore forearms.",
       long=["Handstands come from frequent, short practice, not long sessions. The notebook gives you ten to fifteen minutes a day and a clear checkpoint each week, so you always know what you're working on.",
             "Half the book is a printable log. Writing down your holds sounds dull. It's also the thing people who get a freestanding handstand tend to have in common."],
       toc=[("Wrists first","A five-minute prep you do before every session"),
            ("Chest-to-wall line","Learning the shape before balancing it"),
            ("Kick-ups and bail-outs","How to fall safely, so you stop being scared of it"),
            ("Heel pulls and toe pulls","Finding balance off the wall"),
            ("Freestanding attempts","Counting, filming and judging progress honestly"),
            ("The log","Ten weeks of sheets, with notes on what to write")],
       who=["You can hold a plank for 45 seconds","You have a clear bit of wall","You're patient with slow progress"],
       notfor=["You have wrist or high blood pressure issues without medical clearance"]),
  dict(slug="bodyweight-base", kind="Program", cat="strength", img="bodyweight",
       title="Bodyweight Base",
       sub="Twelve weeks of calisthenics with nothing but a pull-up bar.",
       price=29, pages="88 pages", length="12 weeks", level="Beginner",
       desc="Push-ups, pull-ups, squats and core work on a plan that tells you what to do when you stall, not just when things go well.",
       long=["A good bodyweight program is mostly a good plan for progression. Bodyweight Base uses rep ranges and harder variations instead of more weight, with a clear rule for when to move up a level.",
             "Three full-body sessions a week, about 40 minutes each. Works in a park, a hotel room or a garage."],
       toc=[("How the levels work","Six variations per movement, from easy to hard"),
            ("Phase 1, weeks 1–4","Technique and volume"),
            ("Phase 2, weeks 5–8","Harder variations and lower reps"),
            ("Phase 3, weeks 9–12","Building towards your first strict pull-up or ten"),
            ("When you stall","Three fixes, in the order to try them"),
            ("Travel sessions","Twenty-minute versions for busy weeks")],
       who=["You're new to training or coming back after a long break","You'd rather not join a gym yet"],
       notfor=["You already do 15+ strict pull-ups"]),
  dict(slug="barbell-basics", kind="Program", cat="strength", img="barbell",
       title="Barbell Basics for Busy People",
       sub="Three days a week. Squat, press, deadlift. Done in under an hour.",
       price=27, pages="72 pages", length="16 weeks", level="Beginner",
       desc="A plain, proven way to get strong on the big lifts, with coaching notes for each one and a warm-up you won't skip.",
       long=["Most people don't need a clever program. They need one they can run on a Tuesday night after work. This is that program: three lifts a session, a simple way to add weight, and a reset rule for bad weeks.",
             "Each lift has a page of coaching cues with the mistakes we see most often, and what to film to check yourself."],
       toc=[("Gym set-up","What you need and what you don't"),
            ("The lifts","Squat, bench, overhead press, deadlift, row"),
            ("Weeks 1–8","Linear progression"),
            ("Weeks 9–16","Weekly progression once the easy gains slow down"),
            ("Bad weeks","Sleep, stress and travel, and how to adjust"),
            ("Logging","A one-page sheet for the whole block")],
       who=["You have access to a barbell and rack","You can train three times a week"],
       notfor=["You're preparing for a powerlifting meet"]),
  dict(slug="kitchen-rules", kind="Guide", cat="nutrition", img="kitchen",
       title="Kitchen Rules",
       sub="Clean eating without the food rules. Sixty recipes, four prep plans.",
       price=22, pages="140 pages", length="60 recipes", level="All levels",
       desc="Batch-cook friendly meals, a simple way to build a plate, and shopping lists that don't assume you have three hours on Sunday.",
       long=["Kitchen Rules isn't a diet. It's a set of habits for people who train and want to eat better without weighing every meal: build the plate around protein and vegetables, cook twice a week, keep a few fallback meals in the freezer.",
             "Every recipe lists prep time, how well it keeps, and the protein per serving. Nothing calls for an ingredient you'll use once."],
       toc=[("Building a plate","The one method we use for every meal"),
            ("Two cooking sessions a week","Four rotating prep plans with shopping lists"),
            ("Breakfasts","Twelve recipes, most under ten minutes"),
            ("Lunches that travel","Bowls, wraps and salads that survive a work bag"),
            ("Dinners","Twenty-four recipes, mostly one pan"),
            ("Snacks and fallbacks","Freezer meals for the nights you can't be bothered")],
       who=["You cook at least a little","You want structure without counting everything"],
       notfor=["You need a medical or clinical diet: speak to a dietitian"]),
  dict(slug="mobility-in-ten", kind="Guide", cat="mobility", img="mobility",
       title="Mobility in Ten",
       sub="Ten-minute routines for hips, shoulders and backs that sit at desks.",
       price=16, pages="48 pages", length="12 routines", level="All levels",
       desc="Short follow-along routines you can do before training or first thing in the morning. A free sample is below.",
       long=["Ten minutes a day beats an hour once a month. Mobility in Ten gives you twelve short routines grouped by what's stiff, and a simple weekly rotation so you don't have to think about it.",
             "Every movement has photos and a line on what you should feel, and what you shouldn't."],
       toc=[("How to use the routines","Daily, pre-training, or as a recovery day"),
            ("Hips","Four routines"),
            ("Shoulders and upper back","Four routines"),
            ("Ankles and lower legs","Two routines"),
            ("Whole body","Two routines for mornings and travel days")],
       who=["You sit most of the day","You lift and feel tight in the bottom of a squat"],
       notfor=["You have pain that's getting worse: see a physio first"]),
  dict(slug="strength-foundations-course", kind="Course", cat="strength", img="course",
       title="Strength Foundations",
       sub="An eight-module course on learning to train, not just following a plan.",
       price=129, pages="8 modules · video + workbook", length="Self-paced, about 6 weeks", level="Beginner",
       desc="How programs are built, how to coach yourself on the main lifts, and how to write your own training once this course ends.",
       long=["Programs run out. Knowing how to build the next one doesn't. Strength Foundations teaches the reasoning behind sets, reps, rest and progression, then has you write and run your own four-week block.",
             "Each module is a set of short videos (10–20 minutes in total), a workbook chapter, and one practical task."],
       toc=[("How strength is built","Load, volume and recovery in plain English"),
            ("Squat and hinge","Technique, cues and filming yourself"),
            ("Push and pull","Bench, press, rows and pull-ups"),
            ("Warm-ups that work","And the ones that are a waste of time"),
            ("Progression models","Linear, weekly and block, and when to use each"),
            ("Recovery","Sleep, food and deloads"),
            ("Writing your own block","A guided worksheet"),
            ("Review","Reading your logs and planning what's next")],
       who=["You've followed a program or two and want to understand them","You coach friends or family informally"],
       notfor=["You want a coach to write everything for you"]),
  dict(slug="adult-gymnastics-course", kind="Course", cat="gymnastics", img="hero",
       title="Adult Gymnastics, Six Weeks",
       sub="A structured start in gymnastics strength: rings, bars, floor.",
       price=149, pages="6 modules · video + workbook", length="6 weeks", level="Beginner",
       desc="Weekly video lessons, three sessions a week, and the conditioning that stops beginners getting hurt.",
       long=["This course puts Ring Foundations and The Handstand Notebook into a six-week block with video lessons, and adds floor work: hollow body, arch, bridges and basic rolls.",
             "It's built for adults training at home or in an open gym, with at least a pull-up bar and a pair of rings."],
       toc=[("Week 1: positions","Hollow, arch, support and hang"),
            ("Week 2: pulling","Rows, pull-up progressions, active hangs"),
            ("Week 3: pushing","Dips, push-up variations, pike push-ups"),
            ("Week 4: upside down","Wall handstands and inversions on rings"),
            ("Week 5: floor","Bridges, rolls and cartwheel drills"),
            ("Week 6: test week","Retesting, and a plan for the next three months")],
       who=["You're an adult beginner with no gymnastics background","You have rings and a bar"],
       notfor=["You have an untreated injury"]),
]
BUNDLE = dict(title="The whole library", price=99, items=[p for p in PRODUCTS if p["kind"] != "Course"])

CATS = [("all","All"),("strength","Strength"),("gymnastics","Gymnastics"),("mobility","Mobility"),("nutrition","Nutrition")]

def e(s): return html.escape(str(s), quote=True)

def head(title, desc, depth=0):
    up = "../" * depth
    return f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="icon" href="{up}img/favicon.png">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="https://amino-native.com/img/hero.jpg">
<link rel="stylesheet" href="{up}style.css">
</head><body>
<header class="top"><div class="wrap">
  <a class="logo" href="{up}index.html">Amino<span>·</span>Native</a>
  <nav class="nav">
    <a href="{up}index.html#shop">Shop</a>
    <a href="{up}free-guide.html">Free guide</a>
    <a class="hide-sm" href="{up}index.html#about">About</a>
    <a href="{up}contact.html">Contact</a>
  </nav>
</div></header>
"""

def foot(depth=0):
    up = "../" * depth
    return f"""
<footer class="foot-site"><div class="wrap">
  <div><a class="logo" href="{up}index.html">Amino<span style="color:var(--accent)">·</span>Native</a>
    <p>Training guides and courses for adults who want to get strong at home or in the gym.</p>
    <p>{ADDRESS}<br><a style="display:inline" href="mailto:{EMAIL}">{EMAIL}</a> · <a style="display:inline" href="tel:{PHONE_TEL}">{PHONE}</a></p>
    <p>© {YEAR} {ENTITY} All rights reserved.</p></div>
  <div><h4>Shop</h4><a href="{up}index.html#shop">All guides</a><a href="{up}index.html#courses">Courses</a><a href="{up}free-guide.html">Free guide</a></div>
  <div><h4>Help</h4><a href="{up}contact.html">Contact</a><a href="{up}refunds.html">Refunds</a><a href="{up}terms.html">Terms</a><a href="{up}privacy.html">Privacy</a></div>
</div></footer>
<dialog id="wl"><div class="dlg">
  <button class="close" aria-label="Close" onclick="this.closest('dialog').close()">×</button>
  <div class="kicker">Early access</div>
  <h3 id="wl-t">Not on sale yet</h3>
  <p>We're finishing the final edit and checkout isn't open yet. Leave your email and we'll send you one message when it's ready, with an early-access discount.</p>
  <div class="btn-row"><a class="btn" id="wl-a" href="mailto:{EMAIL}">Email me when it's out</a></div>
  <p class="note">Or start with the <a href="{up}free-guide.html">free mobility guide</a>.</p>
</div></dialog>
<script>
document.querySelectorAll('[data-wl]').forEach(b=>b.addEventListener('click',ev=>{{
  ev.preventDefault();const t=b.dataset.wl;
  document.getElementById('wl-t').textContent=t+' isn\\u2019t on sale yet';
  document.getElementById('wl-a').href='mailto:{EMAIL}?subject='+encodeURIComponent('Early access: '+t)+'&body='+encodeURIComponent('Please let me know when '+t+' is available.');
  document.getElementById('wl').showModal();}}));
</script>
</body></html>"""

def card(p, depth=0):
    up = "../" * depth
    return f"""<article class="card" data-cat="{p['cat']}">
  <a class="cover" href="{up}guides/{p['slug']}.html"><img src="{up}img/{p['img']}.jpg" alt="" loading="lazy"><span class="type">{p['kind']}</span></a>
  <h3><a href="{up}guides/{p['slug']}.html" style="text-decoration:none">{e(p['title'])}</a></h3>
  <div class="meta">{e(p['length'])} · {e(p['level'])}</div>
  <p class="desc">{e(p['desc'])}</p>
  <div class="foot"><span class="price">${p['price']}<small>USD</small></span><a href="{up}guides/{p['slug']}.html">Details</a></div>
</article>"""

def index():
    guides = [p for p in PRODUCTS if p["kind"] != "Course"]
    courses = [p for p in PRODUCTS if p["kind"] == "Course"]
    total = sum(p["price"] for p in BUNDLE["items"])
    filt = "".join(f'<button type="button" data-f="{k}" aria-pressed="{str(k=="all").lower()}">{v}</button>' for k,v in CATS)
    blist = "".join(f"<li><span>{e(p['title'])}</span><span>${p['price']}</span></li>" for p in BUNDLE["items"])
    return head("Amino Native · Training guides for real life", "Practical ebooks and courses on strength, gymnastics, mobility and everyday nutrition.") + f"""
<main>
<div class="wrap">
<section class="hero">
  <div>
    <div class="kicker">Training guides &amp; courses</div>
    <h1>Get strong in the time <em>you actually have.</em></h1>
    <p class="lede">Practical ebooks and short courses on strength, adult gymnastics, mobility and eating well. Written for people with jobs, kids and a gym membership they'd like to use more.</p>
    <div class="btn-row"><a class="btn" href="#shop">Browse the guides</a><a class="btn ghost" href="free-guide.html">Read the free guide</a></div>
  </div>
  <figure><img src="img/hero.jpg" alt="Chalked hands gripping wooden gymnastics rings"></figure>
</section>
</div>

<section class="sec" id="shop"><div class="wrap">
  <div class="sec-head"><div><div class="kicker">The guides</div><h2>Ebooks</h2></div>
  <p>Each one is a PDF you keep, with photos for every exercise and printable logs. Pick one area to start with; you can always add more later.</p></div>
  <div class="filters" role="group" aria-label="Filter by topic">{filt}</div>
  <div class="grid" id="g">{''.join(card(p) for p in guides)}</div>

  <div class="bundle">
    <div class="txt"><div class="kicker" style="color:#e0a27f">Bundle</div>
      <h3>{BUNDLE['title']}</h3>
      <p>All six ebooks for less than the price of four. Good if you want to set up strength, mobility and food at the same time.</p>
      <div class="price">${BUNDLE['price']}<s>${total}</s></div>
      <a class="btn" href="#" data-wl="The whole library">Get the bundle</a></div>
    <ul>{blist}</ul>
  </div>
</div></section>

<section class="sec" id="courses"><div class="wrap">
  <div class="sec-head"><div><div class="kicker">Courses</div><h2>Learn it properly</h2></div>
  <p>Video lessons plus a workbook, done at your own pace. For when you want to understand the why, not just follow a sheet.</p></div>
  <div class="grid" style="grid-template-columns:repeat(2,1fr)">{''.join(card(p) for p in courses)}</div>
</div></section>

<section class="sec" id="about"><div class="wrap">
  <div class="split">
    <img src="img/barbell.jpg" alt="Barbell, chalk bowl and a paper training log on a gym floor" loading="lazy">
    <div><div class="kicker">About</div>
      <h2 style="font-size:clamp(30px,3.6vw,44px);margin-bottom:18px">Plain training advice, written down properly.</h2>
      <p>Amino Native is a small publisher of training guides. We write for adults who want to be stronger and move better, and who don't have two hours a day to give it.</p>
      <p>Everything we sell follows the same rules: a clear starting test, a plan that fits in an ordinary week, and honest notes on what to do when progress stalls. No supplements to buy, no gadgets, no transformation photos.</p>
    </div>
  </div>
</div></section>

<section class="sec"><div class="wrap">
  <div class="cols">
    <div><span class="n">01</span><h3>Start where you are</h3><p>Every guide opens with a few simple tests, so you begin at the right level instead of the hardest one.</p></div>
    <div><span class="n">02</span><h3>Fit it into a week</h3><p>Sessions are 30 to 60 minutes, three or four days a week, with shorter versions for when life gets in the way.</p></div>
    <div><span class="n">03</span><h3>Keep the book</h3><p>PDFs are yours to keep, with free updates when we revise a guide. Print the logs, or fill them in on a tablet.</p></div>
  </div>
</div></section>

<section class="sec" id="faq"><div class="wrap" style="max-width:860px">
  <div class="kicker">Questions</div><h2 style="font-size:clamp(30px,3.6vw,44px);margin-bottom:24px">Before you buy</h2>
  <details><summary>What format are the guides?</summary><p>PDF ebooks that work on phones, tablets and computers, with printable training logs. Courses add short videos you stream from a private page.</p></details>
  <details><summary>When can I buy?</summary><p>We're finishing the final edits now. Press any buy button to leave your email and we'll send you one note when checkout opens, with an early-access discount. The free mobility guide is available today.</p></details>
  <details><summary>Do I need equipment?</summary><p>It depends on the guide. Bodyweight Base needs only a pull-up bar, Ring Foundations needs a set of rings, and Barbell Basics needs a barbell and rack. Each guide's page lists exactly what you need.</p></details>
  <details><summary>Is this medical advice?</summary><p>No. Our guides are general fitness education. If you have an injury, a medical condition or you're pregnant, check with a doctor or physiotherapist before starting a new program.</p></details>
  <details><summary>What if it isn't right for me?</summary><p>Email us within 14 days of buying and we'll refund you. See our <a href="refunds.html">refund policy</a>.</p></details>
</div></section>
</main>
<script>
const bs=document.querySelectorAll('.filters button');
bs.forEach(b=>b.addEventListener('click',()=>{{bs.forEach(x=>x.setAttribute('aria-pressed',x===b));
 document.querySelectorAll('#g .card').forEach(c=>c.style.display=(b.dataset.f==='all'||c.dataset.cat===b.dataset.f)?'':'none');}}));
</script>
""" + foot()

def product(p):
    toc = "".join(f"<li><div><b>{e(t)}</b><span>{e(s)}</span></div></li>" for t,s in p["toc"])
    who = "".join(f"<li>{e(x)}</li>" for x in p["who"])
    nf = "".join(f"<li>{e(x)}</li>" for x in p["notfor"])
    longp = "".join(f"<p>{e(x)}</p>" for x in p["long"])
    others = [x for x in PRODUCTS if x["slug"] != p["slug"] and x["cat"] == p["cat"]][:3] or [x for x in PRODUCTS if x["slug"] != p["slug"]][:3]
    sample = '<p class="note">Want a taste first? <a href="../free-guide.html">Read the free sample routines</a>.</p>' if p["slug"]=="mobility-in-ten" else ""
    return head(f"{p['title']} · Amino Native", p["sub"], 1) + f"""
<main class="wrap">
  <div class="crumbs"><a href="../index.html#shop">Shop</a> / {e(p['kind'])}s / {e(p['title'])}</div>
  <section class="prod">
    <div class="img"><img src="../img/{p['img']}.jpg" alt=""></div>
    <div class="buybox">
      <div class="kicker">{e(p['kind'])}</div>
      <h1>{e(p['title'])}</h1>
      <p class="sub">{e(p['sub'])}</p>
      <div class="facts"><div>Format<b>{e(p['pages'])}</b></div><div>Length<b>{e(p['length'])}</b></div><div>Level<b>{e(p['level'])}</b></div></div>
      <div class="price">${p['price']} <small>USD</small></div>
      <div class="btn-row" style="margin-top:18px"><a class="btn" href="#" data-wl="{e(p['title'])}">Buy now</a></div>
      <p class="note">Digital product, delivered by email as a PDF{" with access to the video lessons" if p['kind']=="Course" else ""}. 14-day refund.</p>
      {sample}
    </div>
  </section>
  <section class="sec" style="padding-top:48px"><div class="split" style="align-items:start">
    <div><div class="kicker">About this {p['kind'].lower()}</div>{longp}</div>
    <div><div class="kicker">What's inside</div><ol class="toc">{toc}</ol></div>
  </div></section>
  <section class="sec"><div class="who">
    <div><h3>Good fit if</h3><ul>{who}</ul></div>
    <div><h3>Not the right one if</h3><ul>{nf}</ul></div>
  </div></section>
  <section class="sec"><div class="kicker">You might also like</div><div class="grid" style="margin-top:20px">{''.join(card(x,1) for x in others)}</div></section>
</main>""" + foot(1)

def page(slug, title, body, desc=""):
    return head(f"{title} · Amino Native", desc or title) + f'<main class="article">{body}</main>' + foot()

FREE = """
<div class="kicker">Free guide</div>
<h1>Ten minutes for stiff hips and shoulders</h1>
<p class="lede">Three short routines from <a href="guides/mobility-in-ten.html">Mobility in Ten</a>. No equipment, no sign-up. Do one a day, or the first one before you train.</p>
<figure><img src="img/mobility.jpg" alt="A person holding a deep squat on a mat in a sunlit room"></figure>
<div class="aside"><b>How to use these.</b> Move slowly and breathe through your nose. You should feel a stretch, never a sharp or pinching pain. If something pinches, make the range smaller or skip it. If you have an injury, check with a physiotherapist first.</div>

<h2>Routine 1: Desk hips (10 minutes)</h2>
<table><tr><th>Movement</th><th>Time</th><th>What to feel</th></tr>
<tr><td>Deep squat hold, hands on a table if needed</td><td>2 × 45 s</td><td>Hips and ankles opening. Heels down if you can, a book under them if you can't.</td></tr>
<tr><td>Half-kneeling hip flexor stretch, squeeze the back glute</td><td>60 s each side</td><td>Front of the back hip. Don't arch your lower back to get further.</td></tr>
<tr><td>90/90 sit, switching sides slowly</td><td>10 switches</td><td>Outer hips. Use your hands behind you for support.</td></tr>
<tr><td>Pigeon stretch on the floor or a bed</td><td>60 s each side</td><td>Back of the hip of the front leg.</td></tr>
<tr><td>Glute bridge with a 2-second hold</td><td>2 × 10</td><td>Glutes working, not hamstrings cramping.</td></tr>
</table>

<h2>Routine 2: Shoulders and upper back (10 minutes)</h2>
<table><tr><th>Movement</th><th>Time</th><th>What to feel</th></tr>
<tr><td>Thoracic extension over a rolled towel or foam roller</td><td>10 slow reps</td><td>Mid-back. Keep your ribs down.</td></tr>
<tr><td>Open book rotation, lying on your side</td><td>8 each side</td><td>Rotation through the upper back, chest opening.</td></tr>
<tr><td>Wall slides, forearms on the wall</td><td>2 × 10</td><td>Shoulder blades moving up and around.</td></tr>
<tr><td>Doorway chest stretch, elbow at shoulder height</td><td>45 s each side</td><td>Front of the shoulder and chest.</td></tr>
<tr><td>Dead hang from a bar (or band pull-aparts)</td><td>3 × 20 s</td><td>Lats and shoulders lengthening. Stop if your grip hurts your elbows.</td></tr>
</table>

<h2>Routine 3: Before you lift (8 minutes)</h2>
<table><tr><th>Movement</th><th>Reps</th><th>Notes</th></tr>
<tr><td>Cat–cow on hands and knees</td><td>10</td><td>Move one segment of the spine at a time.</td></tr>
<tr><td>World's greatest stretch</td><td>5 each side</td><td>Lunge, elbow to instep, rotate and reach up.</td></tr>
<tr><td>Goblet squat pry, light weight</td><td>60 s</td><td>Sit in the bottom and push your knees out with your elbows.</td></tr>
<tr><td>Ankle rocks, knee over toe</td><td>10 each side</td><td>Heel stays down.</td></tr>
<tr><td>Bodyweight squats, slow on the way down</td><td>2 × 8</td><td>Then start your first lift with an empty bar.</td></tr>
</table>

<h2>A simple week</h2>
<p>Monday, Wednesday, Friday: Routine 3 before training. Tuesday and Thursday: Routine 1. Weekend: Routine 2, whenever you remember. After two weeks, retest your deep squat hold and see how it feels.</p>
<p>The full guide has twelve routines, photos for every movement, and a rotation for each kind of week. <a href="guides/mobility-in-ten.html">See Mobility in Ten</a>.</p>
"""

CONTACT = f"""
<div class="kicker">Contact</div><h1>Get in touch</h1>
<p class="lede">Questions about a guide, a refund, or which one to start with? Email us and a real person will reply, usually within one business day.</p>
<p><a class="btn" href="mailto:{EMAIL}">{EMAIL}</a></p>
<table><tr><th>Email</th><td><a href="mailto:{EMAIL}">{EMAIL}</a></td></tr>
<tr><th>Phone</th><td><a href="tel:{PHONE_TEL}">{PHONE}</a> (Mon–Fri, 9am–5pm Central)</td></tr>
<tr><th>Mail</th><td>{ENTITY}<br>{ADDRESS}</td></tr></table>
<h2>Before you email</h2>
<p><b>Order problems:</b> include the email address you bought with.</p>
<p><b>Training questions:</b> we're happy to point you to the right guide. We can't give individual medical or injury advice.</p>
"""

REFUNDS = f"""
<div class="kicker">Policy</div><h1>Refunds</h1>
<p class="lede">If a guide or course isn't right for you, email us within 14 days of purchase and we'll refund you in full.</p>
<h2>How it works</h2>
<p>Email <a href="mailto:{EMAIL}">{EMAIL}</a> from the address you bought with and tell us which product. You don't need to give a reason, though we'd like to know so we can improve it.</p>
<p>Refunds go back to your original payment method, usually within 5–10 business days depending on your bank.</p>
<h2>After 14 days</h2>
<p>We don't normally refund after 14 days, but if something has gone wrong (a broken download, a duplicate charge) email us and we'll sort it out.</p>
<h2>Delivery</h2>
<p>All products are digital. Ebooks are delivered as PDF downloads by email straight after purchase. Course access is sent by email at the same time. Nothing is shipped.</p>
"""

TERMS = f"""
<div class="kicker">Legal</div><h1>Terms of sale</h1>
<p>These terms apply when you buy from amino-native.com, operated by {ENTITY} ("Amino Native", "we").</p>
<h2>Products</h2>
<p>We sell digital training guides (PDF ebooks) and online courses. Prices are in US dollars and include any taxes shown at checkout.</p>
<h2>Licence</h2>
<p>When you buy a guide you get a personal licence to download, print and use it yourself. Please don't share, resell or republish it. Coaches who want to use a guide with clients can email us about a team licence.</p>
<h2>Health</h2>
<p>Our content is general fitness and nutrition education, not medical advice. Exercise carries a risk of injury. Check with a doctor or physiotherapist before starting if you have an injury or medical condition, are pregnant, or are unsure. You train at your own risk.</p>
<h2>Refunds</h2>
<p>See our <a href="refunds.html">refund policy</a>.</p>
<h2>Changes</h2>
<p>We may update guides, prices and these terms. The terms in place when you bought apply to that purchase.</p>
<h2>Contact</h2>
<p>{ENTITY}, {ADDRESS}<br><a href="mailto:{EMAIL}">{EMAIL}</a> · <a href="tel:{PHONE_TEL}">{PHONE}</a></p>
<p class="note">Last updated December {YEAR}.</p>
"""

PRIVACY = f"""
<div class="kicker">Legal</div><h1>Privacy</h1>
<p class="lede">We collect as little as we can, and we don't sell it.</p>
<h2>What we collect</h2>
<p><b>When you buy:</b> your name, email address and order details, so we can deliver your purchase and handle refunds. Card payments are processed by our payment provider; we never see or store your full card number.</p>
<p><b>When you email us:</b> your email address and what you wrote, so we can reply.</p>
<p><b>When you visit:</b> basic, anonymous traffic statistics from our hosting provider. We don't use advertising trackers on this site.</p>
<h2>How we use it</h2>
<p>To deliver what you bought, answer you, and send product updates you asked for. You can unsubscribe from any email with one click.</p>
<h2>Your rights</h2>
<p>Email <a href="mailto:{EMAIL}">{EMAIL}</a> or write to {ENTITY}, {ADDRESS}, to see, correct or delete the information we hold about you.</p>
<p class="note">Last updated December {YEAR}.</p>
"""

def main():
    (ROOT / "guides").mkdir(parents=True, exist_ok=True)
    (ROOT / "index.html").write_text(index())
    for p in PRODUCTS:
        (ROOT / "guides" / f"{p['slug']}.html").write_text(product(p))
    for slug, title, body, desc in [
        ("free-guide","Free guide: ten minutes for stiff hips and shoulders",FREE,"Three free ten-minute mobility routines, no sign-up."),
        ("contact","Contact",CONTACT,""),("refunds","Refunds",REFUNDS,""),
        ("terms","Terms of sale",TERMS,""),("privacy","Privacy",PRIVACY,"")]:
        (ROOT / f"{slug}.html").write_text(page(slug, title, body, desc))
    (ROOT / "404.html").write_text(page("404","Page not found",'<h1>Page not found</h1><p class="lede">That page doesn\'t exist. <a href="index.html">Back to the shop</a>.</p>'))
    (ROOT / "robots.txt").write_text("User-agent: *\nAllow: /\n")
    print("built", len(list(ROOT.rglob('*.html'))), "pages")

if __name__ == "__main__":
    main()
