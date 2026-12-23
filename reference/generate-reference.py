#!/usr/bin/env python3
"""Create the original 480x640 control reference from Flight Deck glyphs."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE=Path(__file__).resolve().parent
im=Image.new('RGB',(480,640),'#090f13')
d=ImageDraw.Draw(im)

GREEN=(108,244,79)
GOLD=(230,189,34)
PALE=(202,219,220)
DIM=(138,165,151)
BORDER=(43,67,58)
PANEL=(16,27,29)
font_path="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
normal=ImageFont.truetype(font_path,16)
small=ImageFont.truetype(font_path,12)
medium=ImageFont.truetype(font_path,14)
atlas=Image.open(HERE.parent/'assets'/'font-large.bmp').convert('RGB')

def flight(text,cx,y,color=GREEN,cell=16,height=31):
    x=cx-len(text)*cell//2
    for c in text.upper():
        i=ord(c)-32
        glyph=atlas.crop(((i%16)*16,(i//16)*31,(i%16+1)*16,(i//16+1)*31))
        mask=glyph.convert('L').point(lambda v:255 if v else 0)
        if (cell,height)!=(16,31):
            mask=mask.resize((cell,height),Image.Resampling.LANCZOS)
        im.paste(color,(x,y,x+cell,y+height),mask)
        x+=cell

def label(text,cx,y,color=PALE,font=normal):
    d.text((cx,y),text,anchor='mt',font=font,fill=color)

def panel(x,y,w,h):
    d.rounded_rectangle((x,y,x+w,y+h),radius=6,fill=PANEL,outline=BORDER,width=1)

# Title and a thin separator.
flight('FLIGHT CONTROLS',240,15)
d.line((16,55,464,55),fill=(67,126,70),width=1)

# Directional and fire keys.
for x,key,action in [(16,'D-PAD','STEER'),(248,'CENTER','FIRE')]:
    panel(x,66,216,67)
    flight(key,x+108,71,cell=12,height=24)
    label(action,x+108,101)
# Two top buttons retain their accepted in-game console actions.
for x,key,action in [(16,'LEFT SOFTKEY','SELECT'),(248,'RIGHT SOFTKEY','START')]:
    panel(x,143,216,52)
    label(key,x+108,149,color=DIM,font=small)
    label(action,x+108,168,color=PALE,font=medium)

commands=[
    ('1','DECELERATE'),('2','SHIELDS'),('3','ACCELERATE'),
    ('4','FRONT VIEW'),('5','ATTACK COMPUTER'),('6','REAR VIEW'),
    ('7','GALACTIC CHART'),('8','SECTOR SCAN'),('9','HYPERWARP'),
    ('*','SELECT TARGET'),('0','FULL STOP'),('#','TRACKING')
]
for i,(key,action) in enumerate(commands):
    x=16+(i%3)*152
    y=207+(i//3)*82
    panel(x,y,144,74)
    col=GOLD if key=='9' else GREEN
    flight(key,x+72,y+4,color=col)
    if action=='ATTACK COMPUTER':
        label('ATTACK',x+72,y+39,color=PALE,font=medium)
        label('COMPUTER',x+72,y+54,color=PALE,font=medium)
    else:
        label(action,x+72,y+43,color=PALE,font=medium)

# Footer is a navigation instruction, not part of game art.
d.line((16,548,464,548),fill=(67,126,70),width=1)
flight('RIGHT SOFTKEY',240,557,cell=13,height=25)
label('Continue now or wait 12 seconds',240,591,color=PALE,font=medium)
d.rounded_rectangle((16,618,463,625),radius=3,fill=(28,51,39))
im.save(HERE/'reference.png')
im.save(HERE/'reference.bmp')
print('Reference generated:',im.size)
