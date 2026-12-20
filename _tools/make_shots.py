# make_shots.py: game screenshots (in _src_shots, not in git) -> img/shots/*.webp/.jpg for the website.
# Pictures with the game HUD are cut to the clean middle of the view (no buttons, map or money box on the site).
import os
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(R, '_src_shots'); OUT = os.path.join(R, 'img', 'shots')
TILE = {'jet': (0, 0), 'heli-sea': (0, 2), 'mission-drive': (1, 0)}   # 2x3 / 2x3 sheets of 800x360 tiles
C = (391, 165, 1209, 625)   # default HUD-free 16:9 cut, in 1600x720 space
CUT = {
 'hero': C, 'titan': C, 'dino-chase': C, 'raptor': C, 'heli-city': C, 'chase': C, 'fire': C, 'storm': C, 'crash': C, 'dented': C, 'rival': C, 'boat-race': C,
 'jet': (330, 160, 1110, 599), 'heli-sea': (360, 160, 1140, 599), 'heli-rockets': (391, 200, 1209, 660),
 'arrest': (380, 170, 1180, 620), 'paint': (340, 170, 1130, 614), 'mission-drive': (300, 150, 1118, 610),
}
CLEAN = ['ship', 'ship-pool', 'ship-slides', 'zoo-ride', 'zoo-friends', 'zoo-air', 'fjord', 'cove', 'waterfall', 'arch-bridge', 'frost-cruise', 'race',
         'beach', 'jungle', 'mountains', 'sea', 'ship_party', 'ship_pub', 'ship_stage', 'zoo_bear', 'zoo_lorry', 'coast_village', 'coast_pier', 'skywire', 'penguins']
os.makedirs(OUT, exist_ok=True)
for f in os.listdir(OUT): os.remove(os.path.join(OUT, f))
def find(n): return os.path.join(SRC, [x for x in os.listdir(SRC) if os.path.splitext(x)[0] == n][0])
for n in list(CUT) + CLEAN:
    im = Image.open(find(n)).convert('RGB')
    if n in TILE:
        c, r = TILE[n]; im = im.crop((c*800, r*360, c*800+800, r*360+360))
    im = im.resize((1600, 720), Image.LANCZOS)
    if n in CUT: im = im.crop(CUT[n])
    else: im = im.crop((160, 0, 1440, 720))
    name = n.replace('_', '-')
    big = im.resize((1280, 720), Image.LANCZOS)
    big.save(os.path.join(OUT, name + '.webp'), quality=74, method=6)
    big.save(os.path.join(OUT, name + '.jpg'), quality=78, optimize=True, progressive=True)
    im.resize((640, 360), Image.LANCZOS).save(os.path.join(OUT, name + '-s.webp'), quality=70, method=6)
print('shots:', len(os.listdir(OUT)) // 3)
