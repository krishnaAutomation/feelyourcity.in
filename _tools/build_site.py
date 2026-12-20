# Builds every page of feelyourcity.in from this one file (shared header/footer).
# Run:  python _tools/build_site.py   (from the repo root). Then commit the .html files.
# Never touches app-ads.txt, ads.txt or CNAME.
# When the game is live on Google Play, set PLAY_LIVE = True and run again.
import os, html, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PLAY_LIVE = False
PLAY_URL = "https://play.google.com/store/apps/details?id=com.neetugamer.feelyourcity"
SITE = "https://feelyourcity.in"
EMAIL = "caneeturajput@gmail.com"
GA = "G-RLRJW0WR60"

NAV = [("index.html", "Home"), ("attractions.html", "Attractions"), ("features.html", "Features"),
       ("how-to-play.html", "How to play"), ("guides.html", "Guides"), ("whats-new.html", "What's new"), ("support.html", "Support")]

PLAY_SVG = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="#00d7fe" d="M3.6 1.8 13.4 12l-9.8 10.2c-.4-.2-.6-.6-.6-1.1V2.9c0-.5.2-.9.6-1.1z"/>'
            '<path fill="#ffce00" d="m16.8 8.6 3.6 2c1 .6 1 1.8 0 2.4l-3.6 2L13.4 12z"/>'
            '<path fill="#ff3a44" d="M16.8 15 13.4 12l-9.8 10.2c.4.2.9.2 1.4-.1z"/>'
            '<path fill="#00f076" d="M5 1.9 16.8 8.6 13.4 12 3.6 1.8c.4-.2.9-.2 1.4.1z"/></svg>')

def play_badge():
    if PLAY_LIVE:
        return f'<a class="play" href="{PLAY_URL}" rel="noopener">{PLAY_SVG}<span><small>Get it on</small><strong>Google Play</strong></span></a>'
    return f'<span class="play soon" title="The new version is on its way">{PLAY_SVG}<span><small>Coming soon on</small><strong>Google Play</strong></span></span>'

def img(name, alt, cls="", big=False, eager=False):
    f = f"/img/shots/{name}.webp" if big else f"/img/shots/{name}-s.webp"
    w, h = (1280, 720) if big else (640, 360)
    lz = "" if eager else ' loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    sz = '100vw' if big else '(max-width:700px) 100vw, 50vw'
    ss = f' srcset="/img/shots/{name}-s.webp 640w, /img/shots/{name}.webp 1600w" sizes="{sz}"'
    return f'<img src="{f}"{ss} width="{w}" height="{h}" alt="{html.escape(alt)}"{c}{lz}>'

def page(fname, title, desc, body, og="hero", noindex=False, redirect=None):
    cur = fname
    AC = ' aria-current="page"'
    nav = "".join('<a href="/%s"%s>%s</a>' % ("" if u == "index.html" else u, AC if u == cur else "", t) for u, t in NAV)
    canon = SITE + "/" + ("" if fname == "index.html" else fname)
    extra = ""
    if noindex: extra += '<meta name="robots" content="noindex">\n'
    if redirect:
        extra += f'<meta http-equiv="refresh" content="0; url=/{redirect}">\n'
        canon = SITE + "/" + redirect
    full_title = title if fname == "index.html" else f"{title} · Feel Your City"
    doc = f'''<!DOCTYPE html>
<html lang="en">
<head>
<script>document.documentElement.className="js"</script>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(full_title)}</title>
<meta name="description" content="{html.escape(desc)}">
{extra}<link rel="canonical" href="{canon}">
<meta name="theme-color" content="#07080d">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Feel Your City">
<meta property="og:title" content="{html.escape(full_title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="{SITE}/img/shots/{og}.jpg">
<meta property="og:url" content="{canon}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/img/fyc-32.png" sizes="32x32">
<link rel="apple-touch-icon" href="/img/fyc-192.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@400;600;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/site.css">
<script async src="https://www.googletagmanager.com/gtag/js?id={GA}"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag("js",new Date());gtag("config","{GA}");</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap">
<a class="brand" href="/"><img src="/img/logo-160.webp" width="48" height="48" alt=""><span>FEEL <b>YOUR CITY</b></span></a>
<input type="checkbox" id="m" aria-label="Menu"><label class="burger" for="m" aria-label="Open menu"><span></span><span></span><span></span></label>
<nav class="nav" aria-label="Main">{nav}</nav>
</div></header>
<main id="main">
{body}
</main>
<footer><div class="wrap">
<div class="cols">
<div><a class="brand" href="/"><img src="/img/logo-160.webp" width="48" height="48" alt=""><span>FEEL <b>YOUR CITY</b></span></a>
<p style="margin-top:10px">An open-world city game for Android phones. One fictional city with a sea, a cruise ship, a safari park, a dinosaur park and a wild frozen north. Plays offline. Free.</p>
{play_badge()}</div>
<div><h4>Game</h4><a href="/attractions.html">Attractions</a><a href="/features.html">Features</a><a href="/how-to-play.html">How to play</a><a href="/whats-new.html">What's new</a><a href="/about.html">About</a></div>
<div><h4>Guides</h4><a href="/guides.html">All guides</a><a href="/police-chase-guide.html">Police chases</a><a href="/earn-money-guide.html">Earn coins</a><a href="/crew-mates-guide.html">Crew mates</a><a href="/dinosaur-park-guide.html">Dinosaur park</a><a href="/frostfern-guide.html">Frostfern</a></div>
<div><h4>Help</h4><a href="/support.html">Support</a><a href="/privacy.html">Privacy Policy</a><a href="/terms.html">Terms of Use</a><a href="/delete-data.html">Delete your data</a><a href="/credits.html">Credits</a></div>
</div>
<div class="legal">© 2026 Feel Your City · made by Neetu Singh Rajput · A fictional game: places, people, shops and events are made up. Google Play is a trademark of Google LLC.</div>
</div></footer>
<script>(function(){{var e=document.querySelectorAll(".card,.place,.spot,.head,.box");if(!("IntersectionObserver"in window)){{e.forEach(function(x){{x.classList.add("on")}});return}}var o=new IntersectionObserver(function(a){{a.forEach(function(x){{if(x.isIntersecting){{x.target.classList.add("on");o.unobserve(x.target)}}}})}},{{rootMargin:"0px 0px -8% 0px"}});e.forEach(function(x){{x.classList.add("rv");o.observe(x)}})}})();</script>
<script>(function(){{var b=document.getElementById("snd");if(!b)return;var on=false,bed,t,A=function(n,v){{var a=new Audio("/audio/"+n+".mp3");a.volume=v;return a}};
function roar(){{if(!on)return;var s=A("step_giant_0",.8);s.play();setTimeout(function(){{if(on)A(Math.random()<.5?"rex_roar_0":"rex_roar_2",.9).play()}},450);t=setTimeout(roar,11000+Math.random()*9000)}}
b.addEventListener("click",function(){{on=!on;b.setAttribute("aria-pressed",on);b.querySelector("span").textContent=on?"Sound off":"Sound on";
if(on){{if(!bed){{bed=A("city_traffic",.35);bed.loop=true}}bed.play();roar()}}else{{if(bed)bed.pause();clearTimeout(t)}}}});
document.querySelectorAll('a[href$="#dino-park"]').forEach(function(x){{x.addEventListener("mouseenter",function(){{if(on)A("rex_roar_2",.7).play()}})}})}})();</script>
</body>
</html>
'''
    with open(os.path.join(ROOT, fname), "w", encoding="utf-8", newline="\n") as f:
        f.write(doc)
    return fname

def hero_media():
    v = os.path.join(ROOT, 'img', 'video', 'hero.mp4')
    if os.path.exists(v):
        return ('<video autoplay muted loop playsinline preload="auto" poster="/img/video/hero.webp" aria-label="A T-rex chases a car through the city and grabs it">'
                '<source src="/img/video/hero-m.mp4" type="video/mp4" media="(max-width: 900px)"><source src="/img/video/hero.mp4" type="video/mp4"></video>')
    alts = [(2, "The giant dinosaur walks between city buildings"), (3, "The giant dinosaur breaks through its wall"), (1, "The giant dinosaur stands over the road in front of a car")]
    out = '<div class="slides">'
    for n, (i, a) in enumerate(alts, 1):
        lz = ' fetchpriority="high"' if n == 1 else ' loading="lazy"'
        out += f'<img src="/img/hero/hero-{i}.webp" srcset="/img/hero/hero-{i}-m.webp 960w, /img/hero/hero-{i}.webp 1920w" sizes="100vw" width="1920" height="1080" alt="{a}"{lz}>'
    return out + '</div>'

PAGES = []
def add(*a, **k): PAGES.append(page(*a, **k))

# ---------------------------------------------------------------- HOME
places = [
 ("dino-park", "dino-chase", "big", "Primeval Ridge", "Dinosaur park and the giant Titan"),
 ("cruise-ship", "ship", "", "The Cruise Ship", "Pools, slides, party deck"),
 ("safari-park", "zoo-friends", "", "Wild Horizon Safari Park", "Ride a tiger"),
 ("frostfern", "fjord", "wide", "Frostfern Ranges", "Fjords, waterfalls, glacier lake"),
 ("city", "heli-city", "", "The City", "Streets, flyovers, police"),
 ("coast", "beach", "", "Sunset Beach", "Sand, pier, swimming"),
 ("ocean", "cove", "", "The Open Ocean", "Boats, dolphins, sharks"),
 ("jungle", "jungle", "", "Jungle & Mountains", "Trails and viewpoints"),
]
tiles = "".join(f'<a class="place {c}" href="/attractions.html#{a}">{img(i, t, big=(c=="big"))}<span>{t}<small>{s}</small></span></a>' for a, i, c, t, s in places)

feats = [
 ("missions", "mission-drive", "Story missions", "Meet the locals, take their jobs, chase stolen cars and earn big coin rewards."),
 ("police", "arrest", "Police chases", "Wanted stars, roadblocks and a police helicopter. Escape, or get cuffed for real."),
 ("jets", "jet", "Fighter jets", "Take off at over 1,000 km/h, fire rockets and roll between towers."),
 ("skydiving", "heli-city", "Skydiving", "Bail out high above the city, free-fall, open the chute and glide down."),
 ("helicopters", "heli-sea", "Helicopters", "Helipads all over the map. Fly over the sea, the ship and the park."),
 ("boats", "boat-race", "Boats", "Yachts, speedboats and sailboats that ride real waves."),
 ("crew", "rival", "AI crew mates", "Hire a crew that follows you, fights for you, rides with you and even swims."),
 ("damage", "crash", "Breakable cars", "Dents, fire, flips and explosions. Street lamps, benches and bins break too."),
 ("paint", "paint", "Paint shop & car wash", "Give your ride a new colour, then wash it by hand."),
 ("chaos", "fire", "Chaos events", "Snatchers, heists, riots, storms, rockfalls and fires. The city is never quiet."),
]
fcards = "".join(f'<a class="card" href="/features.html#{a}">{img(i, t)}<div class="in"><h3>{t}</h3><p>{d}</p></div></a>' for a, i, t, d in feats)
gal = "".join(img(n, a) for n, a in [("titan", "The giant Titan breaks out"), ("ship-pool", "Pool deck of the cruise ship"), ("waterfall", "Waterfall in Frostfern"),
      ("zoo-ride", "Riding a tiger in the safari park"), ("ship-stage", "The cruise ship at sea"), ("ship-party", "Party deck on the ship"),
      ("arch-bridge", "Arch bridge over a fjord"), ("raptor", "Raptor in the dinosaur park"), ("penguins", "Penguins in Frostfern"), ("race", "Street race in Frostfern")])

home = f'''
<section class="hero" style="padding:0">
{hero_media()}
<div class="wrap">
<img class="hero-logo" src="/img/logo-480.webp" width="240" height="240" alt="Feel Your City logo">
<h1>One open world. <span class="y">Drive it, fly it, survive it.</span></h1>
<p class="lead">A whole city on your phone: streets, sea, sky and wild land. Fly fighter jets, sail to a cruise ship, ride a tiger, outrun the police and run from a dinosaur. Plays offline.</p>
<div class="btns">{play_badge()}<a class="btn" href="/attractions.html">See the attractions</a><button class="btn snd" id="snd" type="button" aria-pressed="false">🔊 <span>Sound on</span></button></div>
<div class="facts"><span class="chip"><b>Free</b> to play</span><span class="chip"><b>Offline</b> after install</span><span class="chip"><b>No</b> account</span><span class="chip">Ads only when <b>you tap</b></span></div>
</div>
</section>

<section>
<div class="wrap">
<div class="head"><span class="kicker">Famous attractions</span><h2>Everything in one city</h2><p>No loading between places. Drive from downtown to the beach, take a boat to the cruise ship, fly to the dinosaur park, then cross the great bridge into the frozen north.</p></div>
<div class="places">{tiles}</div>
<p style="margin-top:20px"><a class="btn" href="/attractions.html">All attractions</a></p>
</div>
</section>

<section class="alt">
<div class="wrap">
<div class="head"><span class="kicker">What you can do</span><h2>Action everywhere you go</h2><p>Every vehicle you see can be driven, every street can turn into a chase.</p></div>
<div class="grid">{fcards}</div>
</div>
</section>

<section>
<div class="wrap">
<div class="head"><span class="kicker">Screenshots</span><h2>Real pictures from the game</h2><p>All pictures are taken in the game.</p></div>
<div class="strip"><div class="run">{gal}{gal}</div></div>
</div>
</section>

<section class="alt">
<div class="wrap grid two" style="align-items:center">
<div><span class="kicker">Made for phones</span><h2>Smooth, cool and offline</h2>
<p class="muted">Feel Your City is built in Unity and tuned for normal Android phones: a steady 30 fps, no overheating, and the whole map inside the app, so you can play without internet.</p>
<ul class="muted"><li>No sign-up, no account, your progress stays on your phone.</li><li>Ads never pop up by themselves. You choose when to watch one for a reward.</li><li>Your own button layout: classic, left-handed, steering wheel or your own.</li></ul></div>
<div class="box cta-band"><h3>Be the first to play</h3><p class="muted">The new open-world version is on its way to Google Play.</p><div class="btns">{play_badge()}</div><p style="margin:14px 0 0"><a href="/whats-new.html">What's new in this version</a></p></div>
</div>
</section>
'''
add("index.html", "Feel Your City · open-world city game for Android", "An open-world city game for Android: fighter jets, helicopters, boats, a cruise ship, a dinosaur park, a safari park, police chases and the wild Frostfern region. Free, offline.", home)

# ---------------------------------------------------------------- ATTRACTIONS
spots = [
 ("city", "The City", ["heli-city", "chase", "rival"], "Downtown towers, wide main roads, flyovers, shop streets and quiet neighbourhoods, full of traffic and people who react to what you do.",
  ["Drive anything on the road: supercars, muscle cars, taxis, buses, fire trucks", "Police that chase, block roads and arrest", "Street life: shops, crowds, snatchers and rival crews", "Helipads and locked cars to unlock"], "You start here. Tap the menu and pick <b>City</b> on the place screen any time."),
 ("coast", "Sunset Beach & the pier", ["beach", "coast-pier", "coast-village"], "A long sandy coast on the west side of the city with a wooden pier, umbrellas, a lifeguard tower, a beach village and people playing football.",
  ["Swim and dive (watch your air bar)", "Football on the sand", "Boats at the pier", "SOS rescue: a helicopter lifts you out of the sea"], "Drive west to the Coast Road, or pick <b>Beach</b> on the place screen."),
 ("ocean", "The Open Ocean", ["ocean", "boat-race", "sea"], "Deep blue water with islands, real waves and sea life: fish schools, turtles, leaping dolphins and a shark in the deep.",
  ["Yachts, speedboats and sailboats with wave physics and jumps", "Boat races against rivals", "Dolphins, turtles and fish", "A shark in deep water: punch free or swim fast"], "Take a boat from the pier, or fly out by helicopter."),
 ("cruise-ship", "The Cruise Ship", ["ship-air", "ship-pool", "ship-slides"], "A huge cruise ship anchored off the coast. Climb aboard and explore every deck.",
  ["Pool with a glass dome and water slides", "Pub with drinks and a barman", "Dance floor and party deck", "Badminton and billiards", "Helipad on deck, guards on duty"], "Swim or boat out to the ladders, land on the helipad, or pick <b>Cruise ship</b> on the place screen."),
 ("safari-park", "Wild Horizon Safari Park", ["zoo-gate", "zoo-ride", "zoo-friends"], "A big wildlife park with tigers, giraffes, bears, elk, elephants, wolves and more.",
  ["Feed the animals", "Animal friends who follow you: STAY or COME", "Ride a tiger", "Caged lorry to carry animals"], "Follow the paw sign on the minimap, or pick <b>Safari park</b> on the place screen."),
 ("dino-park", "Primeval Ridge Dinosaur Park", ["titan", "dino-chase", "raptor"], "Walled pens with a T-rex, a raptor pack, a horned dinosaur and the giant Titan. Open the gates if you dare.",
  ["OPEN GATE and OPEN TITAN GATE buttons, pressed by you", "The Titan breaks out, brings buildings down and eats cars", "Raptors hunt in packs; sleep darts stop them", "Hide from the T-rex, fight back from a helicopter"], "Follow the dino sign on the minimap. Read the <a href=\"/dinosaur-park-guide.html\">dinosaur park guide</a>."),
 ("jungle", "Jungle & Mountains", ["jungle", "mountains"], "Green jungle trails and rocky hills between the city and the sea, with viewpoints over the coast.",
  ["Off-road driving on dirt trails", "Wild plants and trees you can hide behind", "Hilltop views of the ocean"], "Drive out of the city towards the coast, or pick <b>Jungle</b> on the place screen."),
 ("frostfern", "Frostfern Ranges", ["fjord", "cove", "skywire"], "A wild northern land across the great Skywire Bridge: deep fjords, tall waterfalls, a glacier lake, golden beaches and mountain passes.",
  ["Skywire Bridge, a 424 m suspension bridge", "Whitecap Pass hairpin road up to Icemere Lake", "Amber Cove beach and Mistveil Sound", "Street races against four AI hypercars", "Penguins, sheep, elk, wolves at the camps, rockfalls"], "Locked at first: watch one short ad (your choice) to open it for 12 hours. Read the <a href=\"/frostfern-guide.html\">Frostfern guide</a>."),
 ("sky", "The Sky", ["jet", "heli-sea", "heli-rockets"], "The whole map is open from the air.",
  ["Fighter jets at over 1,000 km/h", "Helicopters from helipads, or call one to you", "Skydiving with a parachute", "Hot-air balloons you can jump from"], "Find a helipad, or use the helicopter button on the top bar."),
]
sp = ""
for a, t, ims, d, lst, how in spots:
    pics = "".join(img(n, f"{t} in Feel Your City", big=(k == 0)) for k, n in enumerate(ims[:3]))
    sp += f'<article class="spot" id="{a}"><div class="pics">{pics}</div><div><h2>{t}</h2><p class="muted">{d}</p><ul>{"".join(f"<li>{x}</li>" for x in lst)}</ul><p class="how"><b>How to get there:</b> {how}</p></div></article>\n'
att = f'''<section class="page" style="padding-bottom:20px"><div class="wrap" style="max-width:var(--w)"><span class="kicker">Attractions</span><h1>Famous places in the city</h1>
<p class="muted" style="max-width:720px;font-size:18px">One fictional city, one big open map. Here is every famous place and what you can do there. Use the place screen in the menu to jump straight to one.</p>
<div class="facts">{"".join(f'<a class="chip" href="#{a}" style="text-decoration:none;color:var(--t)">{t}</a>' for a, t, *_ in spots)}</div></div></section>
<div class="wrap">{sp}</div>
<section><div class="wrap"><div class="box cta-band"><h2>See it for yourself</h2><div class="btns">{play_badge()}<a class="btn" href="/features.html">All features</a></div></div></div></section>'''
add("attractions.html", "Attractions", "Every famous place in Feel Your City: the city, Sunset Beach, the ocean, the cruise ship, Wild Horizon Safari Park, Primeval Ridge dinosaur park, the jungle, Frostfern Ranges and the sky.", att, og="ship")

# ---------------------------------------------------------------- FEATURES
fdet = [
 ("missions", "Story missions", ["mission-drive", "chase"], "Locals have jobs for you. A harbour captain hands you her old car, a garage owner needs a stolen car back, and every job pays coins.", ["Talk to people with a job marker", "Drive, chase, ram and bring things back", "Retry any time if it goes wrong"]),
 ("police", "Police chases and real arrests", ["arrest", "chase"], "Break the law and the stars go up. Police cars chase you, set roadblocks and send a helicopter. If they catch you on foot, you are cuffed and taken in.", ["Wanted stars from 1 to 5", "Roadblocks, police helicopter, officers on foot", "Escape by losing them, or give up", "Police can be turned off in the menu for calm driving"]),
 ("jets", "Fighter jets", ["jet", "heli-city"], "Two fictional fighter jets. Climb above the clouds, break 1,000 km/h and fire rockets.", ["UP and LAND buttons", "20 rockets per flight", "Cockpit and chase cameras"]),
 ("skydiving", "Skydiving", ["heli-city", "sea"], "Jump from a helicopter or a hot-air balloon. Free-fall, then the parachute opens and you glide to the ground or into the sea.", ["Steer while you glide", "Land on roofs, roads or water"]),
 ("helicopters", "Helicopters", ["heli-sea", "heli-rockets"], "Helipads across the map, police and army choppers in the sky, and a button that calls a helicopter to you.", ["Rockets against chasing choppers", "Land on water, on the ship's helipad or on the street", "SOS rescue with a rope"]),
 ("boats", "Boats", ["boat-race", "frost-cruise"], "Yachts, speedboats and sailboats float on real waves, jump over swell and slam down.", ["Speedometer and spray", "Boat races and rivals at sea", "Step out onto the pier, the beach or into the water"]),
 ("crew", "AI crew mates and bodyguards", ["rival", "zoo-friends"], "Hire a crew. They follow you, get in your car, fight when you fight and swim after you. Tell them to STAY or COME.", ["Bodyguards who protect you", "Crew mates who join street fights", "Rival crews who steal cars and pick fights"]),
 ("damage", "Breakable cars and streets", ["crash", "dented"], "Cars dent where they hit, catch fire, flip and explode. Street lamps, benches, hydrants, bins and rails break when you drive through them.", ["Damage meter on the dashboard", "Repair with the mechanic", "Nothing is a ghost wall: if it looks solid, it is solid"]),
 ("paint", "Paint shop and car wash", ["paint", "dented"], "Drive into the paint shop for a new colour, then wash your car by hand with the hose until it shines.", ["Choose a colour", "Hand wash with a progress bar"]),
 ("chaos", "Chaos events", ["fire", "storm"], "The city reacts. Bag snatchers, robbers, heists, protests, beach brawls, petrol fires, storms, and in Frostfern rockfalls and wolves.", ["Help people or stay out of it", "Witnesses call the police", "Every trip is different"]),
]
fd = ""
for a, t, ims, d, lst in fdet:
    pics = "".join(img(n, t, big=(k == 0)) for k, n in enumerate(ims))
    fd += f'<article class="spot" id="{a}"><div class="pics">{pics}</div><div><h2>{t}</h2><p class="muted">{d}</p><ul>{"".join(f"<li>{x}</li>" for x in lst)}</ul></div></article>\n'
feat = f'''<section class="page" style="padding-bottom:20px"><div class="wrap" style="max-width:var(--w)"><span class="kicker">Features</span><h1>What you can do</h1>
<p class="muted" style="max-width:720px;font-size:18px">Walk, run, fight, swim, drive, sail and fly. Here is the action in the new open-world version.</p></div></section>
<div class="wrap">{fd}</div>
<section><div class="wrap"><div class="box cta-band"><h2>Ready for the city?</h2><div class="btns">{play_badge()}<a class="btn" href="/how-to-play.html">How to play</a></div></div></div></section>'''
add("features.html", "Features", "Missions, police chases with real arrests, fighter jets, skydiving, helicopters, boats, AI crew mates, breakable cars, paint shop, car wash and chaos events.", feat, og="jet")

# ---------------------------------------------------------------- HOW TO PLAY
htp = f'''<section class="page"><div class="wrap">
<span class="kicker">How to play</span><h1>How to play Feel Your City</h1>
<p class="muted">The left side of the screen is for moving. Every other button is on the right.</p>
<figure>{img("mission-drive", "The driving screen with buttons", big=True)}<figcaption>Driving: steering on the left, gas, brake, nitro and the car buttons on the right.</figcaption></figure>
<h2>Start</h2>
<p>Open the game, pick your character, and you are on the street. The minimap is at the top left, your coins and the menu are next to it. Tap the menu to change your place, your controls or the graphics.</p>
<h2>On foot</h2>
<div class="keys"><div><b>Stick</b> walk and run</div><div><b>JUMP</b> jump and climb</div><div><b>Fist</b> punch</div><div><b>ROLL</b> dodge roll</div><div><b>CROUCH / CRAWL / FLAT</b> stay low</div><div><b>IN</b> get into a car, helicopter or boat</div></div>
<p>When you are near something you can use, a button appears above the action pad: ride, climb, feed, open, drink, join. Tap it.</p>
<h2>Cars</h2>
<div class="keys"><div><b>◀ ▶</b> steer</div><div><b>▲</b> gas</div><div><b>BRAKE</b> brake</div><div><b>R</b> reverse</div><div><b>NITRO</b> boost</div><div><b>G1–G6</b> gears</div><div><b>CAM</b> chase, far or driver view</div><div><b>HORN</b> horn</div><div><b>OUT</b> get out</div></div>
<h2>Helicopters and jets</h2>
<div class="keys"><div><b>UP</b> climb</div><div><b>▼ ▲</b> slow down / speed up</div><div><b>LAND</b> land</div><div><b>Rocket</b> fire rockets</div></div>
<p>Jump out high up and the parachute opens by itself. Hold gas to glide.</p>
<h2>Boats and swimming</h2>
<p>Boats use the car buttons. In the water, the stick swims; watch the air bar when you dive and the tiredness bar on long swims. If you get stuck far out, tap <b>SOS</b> and a helicopter comes for you.</p>
<h2>Your own controls</h2>
<p>Menu → CONTROLS: classic, left-handed, steering wheel or your own layout. You can move and resize every button.</p>
<h2>Coins and rewards</h2>
<p>You earn coins from missions, races and jobs. Some offers let you watch a short ad for a reward, for example a repair, a helicopter, more rockets or to open Frostfern for 12 hours. Ads only start when you tap the offer. You can always say no.</p>
<p><a class="btn" href="/guides.html">More guides</a></p>
</div></section>'''
add("how-to-play.html", "How to play", "Controls and tips for Feel Your City: walking, fighting, driving, flying, boats, swimming and rewards.", htp, og="mission-drive")

# ---------------------------------------------------------------- GUIDES
guides = [
 ("police-chase-guide.html", "arrest", "Police chases", "How wanted stars work, and how to escape."),
 ("earn-money-guide.html", "mission-drive", "Earn coins", "Missions, races and other ways to get rich."),
 ("crew-mates-guide.html", "rival", "Crew mates", "Hire a crew and bodyguards, and make them follow you."),
 ("dinosaur-park-guide.html", "titan", "Dinosaur park", "Open the gates, survive the Titan."),
 ("frostfern-guide.html", "fjord", "Frostfern Ranges", "Unlock the wild north and find every spot."),
 ("attractions.html", "ship", "All attractions", "Every famous place in the city."),
]
gh = "".join(f'<a class="card" href="/{u}">{img(i, t)}<div class="in"><h3>{t}</h3><p>{d}</p></div></a>' for u, i, t, d in guides)
add("guides.html", "Guides", "Guides for Feel Your City: police chases, earning coins, crew mates, the dinosaur park and Frostfern.",
    f'<section class="page"><div class="wrap" style="max-width:var(--w)"><span class="kicker">Guides</span><h1>Guides</h1><p class="muted">Tips from the city streets.</p><div class="grid">{gh}</div></div></section>', og="arrest")

def guide(fname, title, desc, og, body):
    add(fname, title, desc, f'<section class="page"><div class="wrap"><span class="kicker">Guide</span><h1>{title}</h1><figure>{img(og, title, big=True)}</figure>{body}<p style="margin-top:30px"><a class="btn" href="/guides.html">All guides</a></p></div></section>', og=og)

guide("police-chase-guide.html", "Police chase guide", "How wanted stars, roadblocks, police helicopters and arrests work in Feel Your City, and how to escape.", "chase", '''
<p>Hit people, steal cars or start a fight in front of witnesses and the police come for you. The more you do, the more stars you get.</p>
<h2>Wanted stars</h2>
<ul><li><b>1–2 stars:</b> patrol cars follow you and officers chase you on foot.</li><li><b>3 stars:</b> roadblocks and more cars.</li><li><b>4–5 stars:</b> a police helicopter joins the chase.</li></ul>
<h2>How to escape</h2>
<ul><li>Get out of sight and keep moving until the stars fade.</li><li>Take side streets and flyovers; police cars are bad at sharp turns.</li><li>Switch vehicles: a boat or a helicopter is hard to follow.</li><li>Some chases offer a short ad (your choice) to make the police go away.</li></ul>
<h2>Getting arrested</h2>
<p>If officers catch you on foot, you are cuffed and taken in. You lose some coins but keep playing. If you just want to cruise, set <b>Police: OFF</b> in the menu.</p>''')

guide("earn-money-guide.html", "How to earn coins", "Ways to earn coins in Feel Your City: missions, races, jobs and rewards.", "mission-drive", '''
<ul><li><b>Story missions:</b> each job pays thousands of coins. Look for people with a job marker.</li>
<li><b>Races:</b> beat the AI hypercars in Frostfern or rivals at sea.</li>
<li><b>Stop the bad guys:</b> catch snatchers and stop stolen cars.</li>
<li><b>Pick up cash:</b> people drop coins in fights and chases.</li>
<li><b>Rewards:</b> some offers give coins for a short ad. You only see an ad if you tap the offer.</li></ul>
<h2>What coins buy</h2>
<p>Garage cars, repairs, the paint shop and more. Coins are game money only; they have no real value.</p>''')

guide("crew-mates-guide.html", "Crew mates and bodyguards", "How to hire AI crew mates and bodyguards in Feel Your City and give them orders.", "rival", '''
<p>You do not have to face the city alone.</p>
<h2>Bodyguards</h2>
<p>Walk up to a bodyguard and tap <b>FOLLOW</b>. They follow you on foot, jump into your car, swim after you and fight anyone who attacks you. Tap <b>STAY</b> to leave them somewhere and <b>COME</b> to call them back.</p>
<h2>Crew mates</h2>
<p>AI crew mates join street fights on your side, react when you get into trouble and help when rival crews show up.</p>
<h2>Rival crews</h2>
<p>Rivals punch people, steal cars and even race you on boats. Beat them for a reward.</p>''')

guide("dinosaur-park-guide.html", "Primeval Ridge dinosaur park guide", "Visit the Primeval Ridge dinosaur park in Feel Your City: T-rex, raptors, the horned dinosaur and the giant Titan.", "titan", '''
<p>Primeval Ridge is a walled park near the city with real-size dinosaurs. Follow the dinosaur sign on the minimap.</p>
<h2>Who lives there</h2>
<ul><li><b>T-rex:</b> big and fast. Hide behind buildings.</li><li><b>Raptors:</b> they hunt in packs. Sleep darts put them down.</li><li><b>Horned dinosaur:</b> it charges cars.</li><li><b>The Titan:</b> a giant locked in its own pen.</li></ul>
<h2>Open the gates</h2>
<p>The gates only open when you press <b>OPEN GATE</b> or <b>OPEN TITAN GATE</b>. Once the Titan is out, it breaks walls, brings buildings down, eats cars and can even rise from the sea.</p>
<h2>How to survive</h2>
<ul><li>Bullets barely hurt it. Rockets from a helicopter work best, but stay out of reach of its jaws.</li><li>Keep moving in a fast car and never stop on its path.</li><li>When things get really bad, the army arrives.</li></ul>''')

guide("frostfern-guide.html", "Frostfern Ranges guide", "How to unlock and explore Frostfern Ranges in Feel Your City: Skywire Bridge, Whitecap Pass, Icemere Lake, Amber Cove and street races.", "fjord", '''
<p>Frostfern is the wild north of the map, behind the storm at the end of the Coast Road.</p>
<h2>How to unlock</h2>
<p>At the storm gate, or on the place screen, tap <b>WATCH AD · 12 H</b>. After one short ad Frostfern is open for 12 hours.</p>
<h2>Places to find</h2>
<ul><li><b>Skywire Bridge:</b> a 424 m suspension bridge into the region.</li><li><b>Whitecap Pass:</b> hairpin road up into the snow.</li><li><b>Icemere Lake:</b> a glacier lake with ice and snowy peaks.</li><li><b>Amber Cove:</b> a golden beach with boats.</li><li><b>Mistveil Sound:</b> a fjord with a long bridge and jump ramps.</li><li><b>Waterfalls and cliffs</b> along the fjords, and lookouts with views.</li></ul>
<h2>Things to do</h2>
<ul><li>Street races against four AI hypercars, and a rally with checkpoints.</li><li>Cliff diving into the fjord.</li><li>Penguins, sheep and elk; wolves at the camps at night.</li><li>Watch out for rockfalls on steep roads.</li></ul>''')

# ---------------------------------------------------------------- WHAT'S NEW
wn = f'''<section class="page"><div class="wrap"><span class="kicker">What's new</span><h1>The new Feel Your City</h1><p class="date">December 2026</p>
<figure>{img("cove", "Amber Cove in Frostfern", big=True)}</figure>
<p>Feel Your City has been rebuilt from the ground up as a full open-world game. It is faster, cooler on your phone and much bigger.</p>
<h2>New engine</h2><p>The game now runs on the Unity engine. The whole map ships inside the app, so it plays offline, holds a steady frame rate and keeps your phone cool.</p>
<h2>One open world</h2><p>Instead of separate cities, there is now one big fictional city with everything inside it: downtown, beach, ocean, cruise ship, jungle, mountains, a safari park, a dinosaur park and the Frostfern Ranges.</p>
<h2>New in this version</h2>
<ul><li>Primeval Ridge dinosaur park with the giant Titan</li><li>Frostfern Ranges: fjords, waterfalls, glacier lake, bridges, races</li><li>Fighter jets and skydiving</li><li>Cruise ship with pool, slides, pub and party deck</li><li>Wild Horizon Safari Park: feed and ride animals</li><li>Boats with real wave physics, dolphins, turtles and sharks</li><li>Story missions</li><li>Police chases with real arrests</li><li>AI crew mates and bodyguards</li><li>Breakable cars and street objects</li><li>Paint shop and car wash</li><li>Chaos events all over the city</li><li>Street voices with subtitles</li></ul>
<h2>What's gone</h2><p>City selection, the radio guide and video recording are gone. The new version is one city, with no downloads.</p>
<div class="note">The new version is coming soon on Google Play.</div>
</div></section>'''
add("whats-new.html", "What's new", "The new open-world version of Feel Your City: rebuilt in Unity with a dinosaur park, fighter jets, cruise ship, safari park and the Frostfern Ranges.", wn, og="cove")

# ---------------------------------------------------------------- ABOUT
ab = f'''<section class="page"><div class="wrap"><span class="kicker">About</span><h1>About Feel Your City</h1>
<figure>{img("ship", "The cruise ship off the coast", big=True)}</figure>
<p>Feel Your City is an open-world action game for Android phones. You get one big city to explore on foot, by car, by boat and from the air, with a sea, a cruise ship, a safari park, a dinosaur park and a wild frozen north.</p>
<p>The city is fictional. The street layout is built from open map data, but every name, shop, company and person in the game is made up, and the game is made for players all over the world.</p>
<h2>Who makes it</h2><p>Feel Your City is made by <b>Neetu Singh Rajput</b>, an independent developer. It is a small project with no big studio behind it, so every message from players is read. Write to <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>Fair play</h2><ul><li>Free to play, no account.</li><li>Ads only when you tap an offer, never in the middle of the action.</li><li>Your progress stays on your phone.</li></ul>
<p><a href="/credits.html">Credits and licences</a></p>
</div></section>'''
add("about.html", "About", "About Feel Your City, an open-world action game for Android made by an independent developer.", ab, og="ship")

# ---------------------------------------------------------------- SUPPORT
faqs = [
 ("How do I start?", "Install the game, open it and pick a character. You start in the city. Open the menu to pick another place: city, beach, cruise ship, jungle, safari park or Frostfern."),
 ("Does the game need internet?", "No. The whole map is inside the app. Internet is only used to show ads when you choose to watch one."),
 ("How do I find a helicopter?", "Look for the H signs on the minimap, or tap the helicopter button on the top bar. One lands right next to you."),
 ("How do I open Frostfern?", "Drive to the storm at the end of the Coast Road, or open it from the place screen. Tap WATCH AD · 12 H and it stays open for 12 hours."),
 ("The police will not leave me alone", "Get out of sight and keep moving. Switch to a boat or a helicopter. You can also turn the police off in the menu."),
 ("How do I fly a fighter jet?", "Get in, hold gas, then tap UP to climb. LAND brings it down. The rocket button fires rockets."),
 ("Can I change the buttons?", "Yes. Menu → CONTROLS: classic, left-handed, steering wheel, or move and resize every button yourself."),
 ("The game is slow on my phone", "Use the graphics button to lower quality, and close other apps. Phones with 4 GB of RAM or more work best."),
 ("Is my progress saved?", "Yes, on your phone. Uninstalling the game or clearing its storage deletes it."),
 ("How do I delete my data?", 'See <a href="/delete-data.html">Delete your data</a>.'),
]
sup = f'''<section class="page"><div class="wrap"><span class="kicker">Support</span><h1>Support</h1>
<p>Stuck somewhere, found a bug, or have an idea? Write to us.</p>
<div class="box"><h3 style="margin:0">📧 <a href="mailto:{EMAIL}">{EMAIL}</a></h3><p class="muted" style="margin:6px 0 0">Please tell us your phone model and what happened. A screenshot or a short screen recording helps a lot.</p></div>
<h2>Questions and answers</h2>
{"".join(f'<details class="faq"><summary>{q}</summary><p>{a}</p></details>' for q, a in faqs)}
</div></section>'''
add("support.html", "Support", "Help and answers for Feel Your City. Contact the developer.", sup, og="heli-sea")

# ---------------------------------------------------------------- PRIVACY
pp = f'''<section class="page"><div class="wrap"><span class="kicker">Legal</span><h1>Privacy Policy</h1><p class="date">Effective date: 20 December 2026</p>
<p>This Privacy Policy explains how the mobile game <b>Feel Your City</b> (Android package <code>com.neetugamer.feelyourcity</code>, the "App") and the website <b>feelyourcity.in</b> handle information. The App is developed and published by Neetu Singh Rajput, an individual developer based in India ("we", "us").</p>
<div class="note"><b>In short:</b> there are no accounts and we do not collect your name, phone number, email, contacts or location. Your game progress stays on your phone. The game plays offline. If you choose to watch an ad, Google AdMob may use your device's advertising ID as described below.</div>
<h2>1. Information we do not collect</h2>
<p>The App and the website have no sign-up or login. We do not ask for or collect your name, email address, phone number, contacts, photos, precise or approximate location, or payment information. We do not run our own servers that receive information about you. The App does not use the camera or the microphone.</p>
<h2>2. Information stored only on your device</h2>
<p>To work, the App saves some data locally <b>on your phone</b>. It is not sent to us:</p>
<ul><li>Game progress and settings (in-game coins, unlocked cars and places, chosen character, control layout, graphics and police settings, and similar).</li></ul>
<p>The city map is part of the App itself; nothing is downloaded after install. Uninstalling the App, or clearing its storage in Android Settings, deletes all of this data.</p>
<h2>3. Internet connections the App makes</h2>
<p>The game itself works offline. The only internet connections are made by Google's advertising and consent services (see section 4), when you choose to watch an ad or when the consent message is shown. We have not turned on any analytics or crash-reporting services in the App.</p>
<h2>4. Advertising: Google AdMob</h2>
<p>The App is free. It offers optional rewarded ads through <b>Google AdMob</b>, a service of Google LLC. An ad only starts when you tap an offer or a "Watch ad" button, in exchange for an in-game reward (for example a repair, a helicopter, or opening the Frostfern region for 12 hours). Ads never start by themselves.</p>
<p>To show ads, measure them and prevent fraud, Google AdMob may collect and process:</p>
<ul><li>your device's advertising ID (Android Advertising ID);</li><li>your IP address and approximate location derived from it;</li><li>device information (model, operating system, language, screen size, mobile network);</li><li>information about the ads shown and your interactions with them;</li><li>diagnostic and crash information related to ads.</li></ul>
<p>Google may use this information to show personalised or non-personalised ads, depending on your settings and your consent. See <a href="https://policies.google.com/technologies/partner-sites" rel="noopener">How Google uses information from sites or apps that use its services</a> and the <a href="https://policies.google.com/privacy" rel="noopener">Google Privacy Policy</a>.</p>
<h3>Your choices</h3>
<ul><li>Users in the European Economic Area, the United Kingdom and Switzerland are asked for consent through Google's consent message before personalised ads are shown. You can change your choice later from the App.</li>
<li>On Android you can reset or delete your advertising ID at any time: <b>Settings → Google → Ads</b> (or <b>Settings → Privacy → Ads</b>, depending on your phone).</li>
<li>You can always decline to watch an ad. The game is fully playable without them.</li></ul>
<h2>5. Our website (feelyourcity.in) and cookies</h2>
<p>The website is a static website hosted on GitHub Pages. It has no forms or accounts. To understand how many people visit and which pages they read, it uses <b>Google Analytics</b>, which sets cookies and collects pseudonymous usage data (pages viewed, time on page, approximate region, device and browser type). We do not send your name, email or any other personal details to Google Analytics, and we do not use it for advertising. You can block it with your browser's cookie settings or the <a href="https://tools.google.com/dlpage/gaoptout" rel="noopener">Google Analytics opt-out add-on</a>. Like any web server, GitHub's servers see your IP address and browser details when you visit, as described in the <a href="https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement" rel="noopener">GitHub Privacy Statement</a>. The website loads its font from Google Fonts.</p>
<h3>Advertising on the website (Google AdSense)</h3>
<p>We may show ads on this website through <b>Google AdSense</b>, a service of Google LLC. When ads are shown:</p>
<ul><li>Third-party vendors, including Google, use cookies to serve ads based on your prior visits to this website or other websites.</li>
<li>Google's use of advertising cookies enables it and its partners to serve ads to you based on your visits to this site and/or other sites on the internet.</li>
<li>You can opt out of personalised advertising in Google's <a href="https://adssettings.google.com" rel="noopener">Ads Settings</a>, and opt out of some third-party vendors' cookies at <a href="https://www.aboutads.info" rel="noopener">www.aboutads.info</a>.</li>
<li>Visitors in the European Economic Area, the United Kingdom and Switzerland are asked for consent through a Google-certified consent message before personalised ads or advertising cookies are used.</li></ul>
<p>See <a href="https://policies.google.com/technologies/ads" rel="noopener">How Google uses cookies in advertising</a>. You can also block or delete cookies in your browser settings.</p>
<h2>6. Children</h2>
<p>The App is a general-audience game. It is not directed at children under 13, and we do not knowingly collect personal information from children. If you believe a child has provided personal information, please contact us and we will help remove it.</p>
<h2>7. Data sharing and selling</h2>
<p>We do not sell your personal information. We do not share it with anyone, except that the third-party services listed above (Google AdMob, Google Analytics, Google AdSense, Google Fonts, GitHub) receive the technical information described when they are used.</p>
<h2>8. Data retention and deletion</h2>
<p>We do not keep any personal information about you on our own systems. All game data lives on your device and is removed when you uninstall the App or clear its storage. Data handled by Google for advertising is kept according to Google's own policies. See also <a href="/delete-data.html">Delete your data</a>.</p>
<h2>9. Security</h2>
<p>Because we do not collect personal information, there is no account or personal data of yours on our side to protect or lose. Ad connections made by Google's services use encrypted HTTPS.</p>
<h2>10. Your rights</h2>
<p>Under India's Digital Personal Data Protection Act, 2023, and similar laws elsewhere (such as the GDPR in the EU), you may have the right to access, correct or erase personal data and to withdraw consent. Because we hold no personal data about you, most requests are answered by deleting the App's data on your device. For anything else, including questions about ads, contact us.</p>
<h2>11. Map, voice and other content</h2>
<p>The street layout is built from OpenStreetMap data © OpenStreetMap contributors, available under the Open Database License (ODbL). Terrain heights are produced using Copernicus WorldDEM™-90 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved. Shop, company and place names in the game are fictional. Street voices are generated in advance with an offline text-to-speech tool and are part of the App; your own voice is never recorded. See <a href="/credits.html">Credits</a>.</p>
<h2>12. Changes to this policy</h2>
<p>We may update this policy when the App changes. The effective date at the top shows the latest version. Important changes will also be mentioned in the App's store listing.</p>
<h2>13. Contact</h2>
<p>Developer: Neetu Singh Rajput, India<br>Email: <a href="mailto:{EMAIL}">{EMAIL}</a><br>Website: <a href="https://feelyourcity.in">feelyourcity.in</a></p>
</div></section>'''
add("privacy.html", "Privacy Policy", "Privacy Policy for the Feel Your City game and the feelyourcity.in website. No accounts, offline play, optional ads by Google AdMob.", pp)

# ---------------------------------------------------------------- TERMS
tt = f'''<section class="page"><div class="wrap"><span class="kicker">Legal</span><h1>Terms of Use</h1><p class="date">Effective date: 20 December 2026</p>
<p>These terms apply to the Feel Your City game (the "App") and the website feelyourcity.in, made by Neetu Singh Rajput ("we"). By installing or playing the App you agree to them.</p>
<h2>1. A game, not real life</h2><p>Feel Your City is entertainment. Its driving, chases, crashes, stunts, flying, skydiving, fights and dinosaurs are fictional and exaggerated. Never copy them in real life. On real roads, wear a helmet or seatbelt, follow traffic rules and speed limits, and never use your phone while driving.</p>
<h2>2. Fictional content</h2><p>The city is fictional. Its street layout is based on OpenStreetMap data, but places, shops, businesses, people, events and dialogue in the game are made up. Nothing in the game shows the opinion of, or a connection with, any real person, company, organisation, police force, army or government body. Vehicles, aircraft and animals are generic and not endorsed by any manufacturer.</p>
<h2>3. Licence to use the App</h2><p>We give you a personal, non-exclusive, non-transferable licence to install and play the App on your own devices for non-commercial use. You may not copy, sell, rent, reverse-engineer for redistribution, or publish modified versions of the App or its content. You may record and share videos of your own gameplay.</p>
<h2>4. In-game coins and rewards</h2><p>In-game coins, cars, unlocks, rockets, repairs and other rewards have no real-world value. They cannot be exchanged for real money and may be reset, for example when you clear the App's data.</p>
<h2>5. Ads</h2><p>The App is free and offers optional rewarded ads from Google AdMob. An ad only starts when you tap an offer; watching one is always your choice. Rewards are given when an ad is completed. Availability of ads is decided by Google and can vary. Some unlocks, such as the Frostfern region, last a limited time (for example 12 hours). See the <a href="/privacy.html">Privacy Policy</a>.</p>
<h2>6. Updates</h2><p>We may release updates to fix problems or add features. Content may change between versions.</p>
<h2>7. No warranty</h2><p>The App is provided "as is", without warranties of any kind. We do our best, but we do not guarantee that it will be free of bugs, always available, or work on every device.</p>
<h2>8. Limitation of liability</h2><p>To the extent allowed by law, we are not liable for any indirect or consequential loss arising from your use of the App, including lost data or device problems. Nothing in these terms limits rights you have under consumer law that cannot be excluded.</p>
<h2>9. Governing law</h2><p>These terms are governed by the laws of India.</p>
<h2>10. Contact</h2><p>Questions about these terms: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
</div></section>'''
add("terms.html", "Terms of Use", "Terms of Use for the Feel Your City game and website.", tt)

# ---------------------------------------------------------------- DELETE DATA
dd = f'''<section class="page"><div class="wrap"><span class="kicker">Legal</span><h1>Delete your data</h1>
<p class="muted">Feel Your City (com.neetugamer.feelyourcity), by Neetu Singh Rajput</p>
<p>Feel Your City has <b>no accounts</b>. We do not store any personal data about you on our servers, so there is no account to delete.</p>
<h2>Delete the game data on your phone</h2><p>Your progress and settings are stored only on your device. To delete all of it:</p>
<ul><li>Open <b>Android Settings → Apps → Feel Your City → Storage</b> and tap <b>Clear storage</b>, or</li><li>Uninstall the app.</li></ul>
<p>Both remove all data the game saved on your phone (progress, coins, unlocks, settings).</p>
<h2>Advertising data</h2><p>If you watched ads, Google AdMob may have processed your device's advertising ID. You can reset or delete it at any time in <b>Android Settings → Google → Ads</b> (or <b>Settings → Privacy → Ads</b>). For data held by Google, see <a href="https://policies.google.com/privacy" rel="noopener">Google's Privacy Policy</a>.</p>
<h2>Questions</h2><p>If you have any question about your data, write to <a href="mailto:{EMAIL}">{EMAIL}</a>. We reply within 30 days.</p>
</div></section>'''
add("delete-data.html", "Delete your data", "How to delete your Feel Your City game data. No accounts; all data is on your phone.", dd)

# ---------------------------------------------------------------- CREDITS (from the game's credits.txt)
cred_src = os.path.join(ROOT, "_tools", "credits.txt")
paras = [p.strip() for p in open(cred_src, encoding="utf-8").read().split("\n\n") if p.strip()]
cr = "".join(f"<p>{html.escape(p).replace(chr(10), '<br>')}</p>" for p in paras)
add("credits.html", "Credits", "Credits and licences for Feel Your City: map data, 3D models, sounds, voices and fonts. Thank you to every author.",
    f'<section class="page"><div class="wrap"><span class="kicker">Thank you</span><h1>Credits</h1><p class="muted">Feel Your City is built with the help of many generous creators. Every Creative Commons author is named here, as in the game.</p><div class="note">Website screenshots are taken from the game. Website font: Baloo 2 (SIL Open Font License). Website sounds (city traffic, dinosaur roar and steps) come from the game and are credited below.</div>{cr}</div></section>')

# ---------------------------------------------------------------- 404
add("404.html", "Page not found", "This page does not exist.", f'<section class="page"><div class="wrap" style="text-align:center"><h1>Wrong turn</h1><p class="muted">This page does not exist. Maybe the Titan ate it.</p>{img("titan", "The Titan", big=True)}<p style="margin-top:20px"><a class="btn" href="/">Back to the city</a></p></div></section>', noindex=True)

# ---------------------------------------------------------------- old URLs that now forward
old = {"friends-and-jadugar.html": "crew-mates-guide.html"}
for c in ["bhopal", "indore", "jabalpur", "jaipur", "kanpur", "kolkata", "prayagraj", "bengaluru"]:
    old[f"{c}-city-guide.html"] = "attractions.html"
for o, to in old.items():
    with open(os.path.join(ROOT, o), "w", encoding="utf-8", newline="\n") as f:
        f.write(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url=/{to}"><link rel="canonical" href="{SITE}/{to}"><title>Feel Your City</title></head><body><p><a href="/{to}">Continue</a></p></body></html>\n')

# ---------------------------------------------------------------- sitemap
today = datetime.date.today().isoformat()
urls = [p for p in PAGES if p != "404.html"]
with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8", newline="\n") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    for p in urls:
        f.write(f'<url><loc>{SITE}/{"" if p == "index.html" else p}</loc><lastmod>{today}</lastmod></url>\n')
    f.write('</urlset>\n')
print("built", len(PAGES), "pages +", len(old), "forwards")
