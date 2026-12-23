#!/usr/bin/env python3
"""Original neutral instrument panels, not the author's personal artwork."""
from pathlib import Path
from PIL import Image, ImageDraw
here=Path(__file__).resolve().parent / 'generic'
here.mkdir(exist_ok=True)
for name in ('top','bottom'):
    im=Image.new('RGB',(480,140),(12,20,23))
    d=ImageDraw.Draw(im)
    if name=='top':
        d.polygon([(0,0),(52,0),(21,140),(0,140)],fill=(24,49,48))
        d.polygon([(480,0),(428,0),(459,140),(480,140)],fill=(24,49,48))
        d.line([(52,0),(21,140)],fill=(56,117,80),width=2)
        d.line([(428,0),(459,140)],fill=(56,117,80),width=2)
        d.rounded_rectangle((65,15,409,123),radius=8,fill=(5,12,13),outline=(38,67,59))
    else:
        d.rounded_rectangle((122,13,468,126),radius=7,fill=(5,12,13),outline=(38,67,59))
        d.ellipse((26,32,94,100),outline=(53,110,77),width=2)
        d.ellipse((38,44,82,88),outline=(29,66,53),width=1)
        d.line((60,25,60,107),fill=(37,75,60),width=1)
        d.line((19,66,101,66),fill=(37,75,60),width=1)
        d.polygon([(60,47),(70,75),(60,69),(50,75)],fill=(108,244,79))
    d.line((0,139,480,139),fill=(33,57,51))
    im.save(here/f'cockpit-{name}.bmp')
