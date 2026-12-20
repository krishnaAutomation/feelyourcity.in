# Full HD website pictures captured from the game with no HUD (PC build, -siteshots). Run AFTER make_shots.py: it replaces those names.
# Sources: _src_hd/<name>.png (copied from D:/FeelYourCityUnity/Builds/site_shots; git-excluded). Out: img/shots/<name>.webp (1920), .jpg (1280), -s.webp (640).
import os, shutil, sys
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SRC = os.path.join(R, '_src_hd'); OUT = os.path.join(R, 'img', 'shots')
GAME = 'D:/FeelYourCityUnity/Builds/site_shots'
PICK = {'titan': 'dino/d_08c_titan_eats_car_0', 'dino-chase': 'dino/d_30_film', 'raptor': 'dino/d_12_raptor',
        'chase': 'city/story2_end', 'crash': 'city/chaos_chase', 'arrest': 'city/arrest_cuffs', 'fire': 'city/chaos_petrol_fire',
        'storm': 'city/chaos_storm', 'paint': 'city/paint_shop', 'beach': 'drive/c_beach', 'jungle': 'drive/c_jungle',
        'mountains': 'drive/c_stunt_air', 'heli-sea': 'drive/r_48_carry', 'coast-pier': 'drive/s_boat', 'sea': 'drive/s_swim',
        'fjord': 'nz/1_fjord', 'cove': 'nz/16_amber_cove_boats', 'frost-cruise': 'nz/17_frost_cruise', 'skywire': 'nz/13_skywire_bridge',
        'arch-bridge': 'nz/23_arch_bridge', 'race': 'nz/20_race_grid_cinematic', 'ocean': 'drive/r_36_carry', 'boat-race': 'nz/30_water_cove',
        'ship-air': '../../Assets/Resources/UI/places/hero_ship.jpg', 'zoo-gate': '../../Assets/Resources/UI/places/hero_zoo.jpg'}
os.makedirs(SRC, exist_ok=True)
for n, g in PICK.items():
    s = os.path.join(SRC, n + '.png')
    if '--copy' in sys.argv: shutil.copy(os.path.join(GAME, g if '.' in os.path.basename(g) else g + '.png'), s)
    im = Image.open(s).convert('RGB')
    w, h = im.size
    if w * 9 != h * 16:   # 1600x720 Frostfern pictures: centre 16:9 cut
        cw = h * 16 // 9; im = im.crop(((w - cw) // 2, 0, (w - cw) // 2 + cw, h))
    big = im if im.width >= 1920 else im.resize((1280, 720), Image.LANCZOS)
    big.save(os.path.join(OUT, n + '.webp'), quality=80, method=6)
    im.resize((1280, 720), Image.LANCZOS).save(os.path.join(OUT, n + '.jpg'), quality=82, optimize=True, progressive=True)
    im.resize((640, 360), Image.LANCZOS).save(os.path.join(OUT, n + '-s.webp'), quality=74, method=6)
print('full HD:', len(PICK))
