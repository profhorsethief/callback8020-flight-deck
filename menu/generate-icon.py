#!/usr/bin/env python3
"""Original radar-inspired launcher icon for the Callback flight app."""
from pathlib import Path
from PIL import Image, ImageDraw
import math
base=Path(__file__).resolve().parent/'icons'
S=512
im=Image.new('RGBA',(S,S),(0,0,0,0))
d=ImageDraw.Draw(im)
d.rounded_rectangle((27,27,485,485),108,fill=(8,16,19,255),outline=(59,91,78,255),width=12)
d.rounded_rectangle((42,42,470,470),95,outline=(20,42,39,255),width=4)
# Radar/grid, not a representation of any existing game art.
green=(108,244,79,255)
dim=(45,99,69,255)
gold=(230,189,34,255)
d.ellipse((100,100,412,412),outline=dim,width=6)
d.ellipse((147,147,365,365),outline=(27,65,48,255),width=3)
for start in (0,90,180,270):
    d.arc((100,100,412,412),start+11,start+39,fill=green,width=10)
# Geometric vector marker with an illuminated central aperture.
d.polygon([(256,133),(343,319),(256,280),(169,319)],fill=green)
d.polygon([(256,184),(298,278),(256,259),(214,278)],fill=(8,16,19,255))
d.line((256,308,256,360),fill=green,width=10)
d.ellipse((251,367,261,377),fill=gold)
# Four small alignment markers and one navigation fix.
for x,y,x2,y2 in [(256,75,256,99),(256,413,256,437),(75,256,99,256),(413,256,437,256)]:
    d.line((x,y,x2,y2),fill=green,width=6)
d.ellipse((361,142,381,162),fill=gold)
for size in (86,108,128,172):
    p=base/f'{size}x{size}'
    p.mkdir(parents=True,exist_ok=True)
    im.resize((size,size),Image.Resampling.LANCZOS).save(p/'callback-star-raiders.png')
im.resize((256,256),Image.Resampling.LANCZOS).save(base.parent/'icon-preview.png')
