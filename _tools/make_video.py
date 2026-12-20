# make_video.py <frames_dir> <name> [start] [count]: JPG/PNG frames (30 fps, from the game's -siteclip) -> img/video/<name>.mp4 (H.264, 1920x1080 Full HD)
# + <name>.jpg poster. The hero plays it muted and looping; phones get the same small file.
import os, sys, subprocess, glob, imageio_ffmpeg
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src, name = sys.argv[1], sys.argv[2]
start = int(sys.argv[3]) if len(sys.argv) > 3 else 0; count = int(sys.argv[4]) if len(sys.argv) > 4 else 100000
fs = sorted(glob.glob(os.path.join(src, 'f_*.*')))[start:start + count]
out = os.path.join(R, 'img', 'video'); os.makedirs(out, exist_ok=True)
lst = os.path.join(out, '_list.txt')
with open(lst, 'w') as f:
    for x in fs: f.write("file '%s'\nduration 0.0333333\n" % x.replace('\\', '/'))
ff = imageio_ffmpeg.get_ffmpeg_exe()
subprocess.run([ff, '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-vf', 'scale=%s:-2:flags=lanczos,format=yuv420p' % os.environ.get('W', '1920'), '-r', '30',
                '-c:v', 'libx264', '-preset', 'slow', '-crf', os.environ.get('CRF', '29'), '-movflags', '+faststart', '-an', os.path.join(out, name + '.mp4')], check=True)
os.remove(lst)
Image.open(fs[int(os.environ.get('POSTER', len(fs) // 3))]).convert('RGB').resize((1920, 1080), Image.LANCZOS).save(os.path.join(out, name + '.jpg'), quality=80)
print(name, len(fs), 'frames', os.path.getsize(os.path.join(out, name + '.mp4')) // 1024, 'KB')
