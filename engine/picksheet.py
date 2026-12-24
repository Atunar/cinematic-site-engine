import sys, os
from PIL import Image, ImageDraw, ImageFont
# usage: picksheet.py out.jpg file1 file2 ...
out, files = sys.argv[1], sys.argv[2:]
font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 24)
S = Image.new('RGB', (4 * 360, ((len(files) + 3) // 4) * 280), 'black')
for j, f in enumerate(files):
    im = Image.open(f).convert('RGB'); im.thumbnail((356, 276))
    x, y = (j % 4) * 360, (j // 4) * 280
    S.paste(im, (x, y))
    lab = os.path.basename(f)[:-4]
    d = ImageDraw.Draw(S); d.rectangle([x, y, x + 15 * len(lab) + 10, y + 32], fill='black'); d.text((x + 5, y + 3), lab, fill='yellow', font=font)
S.save(out, quality=85)
