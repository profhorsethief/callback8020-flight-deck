#!/usr/bin/env python3
"""Original chamfered display lettering for the Callback cockpit.
The RGB mask cooperates with the existing SDL surface color modulation:
green for ordinary instruments, gold for the hyperwarp target.
"""
from pathlib import Path
from PIL import Image, ImageDraw

# Original single-stroke geometric letterforms, normalized to 10 x 16.
# Separate paths are indicated by semicolons.
paths = {
"0":"2,0 8,0 10,2 10,14 8,16 2,16 0,14 0,2 2,0;2,13 8,3",
"1":"1,4 5,0 5,16;1,16 9,16",
"2":"0,2 2,0 8,0 10,2 10,6 8,8 2,8 0,10 0,16 10,16",
"3":"0,0 8,0 10,2 10,6 8,8 3,8;8,8 10,10 10,14 8,16 0,16",
"4":"0,0 0,8 10,8;8,0 8,16",
"5":"10,0 0,0 0,8 8,8 10,10 10,14 8,16 0,16",
"6":"10,0 2,0 0,2 0,14 2,16 8,16 10,14 10,10 8,8 0,8",
"7":"0,0 10,0 10,2 4,16",
"8":"2,0 8,0 10,2 10,6 8,8 2,8 0,6 0,2 2,0;2,8 0,10 0,14 2,16 8,16 10,14 10,10 8,8",
"9":"0,16 8,16 10,14 10,2 8,0 2,0 0,2 0,6 2,8 10,8",
"A":"0,16 0,3 3,0 7,0 10,3 10,16;0,9 10,9",
"B":"0,16 0,0 7,0 10,3 10,6 7,8 0,8;7,8 10,10 10,13 7,16 0,16",
"C":"10,0 2,0 0,2 0,14 2,16 10,16",
"D":"0,0 7,0 10,3 10,13 7,16 0,16 0,0",
"E":"10,0 0,0 0,16 10,16;0,8 8,8",
"F":"10,0 0,0 0,16;0,8 8,8",
"G":"10,0 2,0 0,2 0,14 2,16 8,16 10,14 10,9 6,9",
"H":"0,0 0,16;10,0 10,16;0,8 10,8",
"I":"1,0 9,0;5,0 5,16;1,16 9,16",
"J":"10,0 10,14 8,16 2,16 0,14 0,11",
"K":"0,0 0,16;10,0 2,8 10,16",
"L":"0,0 0,16 10,16",
"M":"0,16 0,0 5,7 10,0 10,16",
"N":"0,16 0,0 10,16 10,0",
"O":"2,0 8,0 10,2 10,14 8,16 2,16 0,14 0,2 2,0",
"P":"0,16 0,0 8,0 10,2 10,6 8,8 0,8",
"Q":"2,0 8,0 10,2 10,14 8,16 2,16 0,14 0,2 2,0;6,12 10,16",
"R":"0,16 0,0 8,0 10,2 10,6 8,8 0,8;5,8 10,16",
"S":"10,0 2,0 0,2 0,6 2,8 8,8 10,10 10,14 8,16 0,16",
"T":"0,0 10,0;5,0 5,16",
"U":"0,0 0,14 2,16 8,16 10,14 10,0",
"V":"0,0 0,6 5,16 10,6 10,0",
"W":"0,0 0,16 5,9 10,16 10,0",
"X":"0,0 10,16;10,0 0,16",
"Y":"0,0 5,8 10,0;5,8 5,16",
"Z":"0,0 10,0 0,16 10,16",
"+":"0,8 10,8;5,3 5,13",
"-":"0,8 10,8",
"/":"0,16 10,0",
"\\":"0,0 10,16",
".":"5,15 5,16",
",":"6,14 4,17",
":":"5,4 5,5;5,12 5,13",
";":"5,4 5,5;6,12 4,15",
"?":"0,2 2,0 8,0 10,2 10,6 5,9 5,11;5,15 5,16",
"!":"5,0 5,11;5,15 5,16",
"=":"0,6 10,6;0,10 10,10",
"_":"0,16 10,16",
"*":"1,3 9,13;9,3 1,13;0,8 10,8",
"(":"8,0 4,4 4,12 8,16",
")":"2,0 6,4 6,12 2,16",
"[":"8,0 4,0 4,16 8,16",
"]":"2,0 6,0 6,16 2,16",
"<":"9,2 1,8 9,14",
">":"1,2 9,8 1,14",
"|":"5,0 5,16",
"~":"0,9 3,6 7,10 10,7",
"'":"5,0 5,4",
'"':"3,0 3,4;7,0 7,4",
"^":"1,6 5,0 9,6",
"#":"2,16 4,0;6,16 8,0;0,5 10,5;0,11 10,11",
"$":"10,2 2,2 0,4 0,7 2,8 8,8 10,9 10,12 8,14 0,14;5,0 5,16",
"%":"0,16 10,0;1,1 3,1 3,5 1,5 1,1;7,11 9,11 9,15 7,15 7,11",
"&":"10,16 2,8 0,5 2,0 7,0 9,3 8,5 1,11 0,14 2,16 7,16 10,12",
"@":"10,14 10,3 8,0 2,0 0,3 0,14 2,16 8,16;10,11 5,11 4,9 4,6 5,5 8,5 8,11",
"`":"4,0 6,3",
"{":"8,0 5,2 5,6 3,8 5,10 5,14 8,16",
"}":"2,0 5,2 5,6 7,8 5,10 5,14 2,16"
}

# Relative intensity is tuned for the accepted renderer's modulation colors.
PHOSPHOR = (230,255,85)
S=12

def mask_for(char,cw,ch):
    im=Image.new("L",(cw*S,ch*S))
    if char==" ":
        return im.resize((cw,ch))
    d=ImageDraw.Draw(im)
    # Leave a full inter-character gap and center the cap height.
    width,height=(11.4,21.0) if cw==16 else (5.0,10.5)
    stroke=2.2 if cw==16 else 1.05
    x0=(cw-width)/2
    y0=(ch-height)/2
    def p(point):
        x,y=map(float,point.split(","))
        return (round((x0+width*x/10)*S),round((y0+height*y/16)*S))
    for path in paths.get(char.upper(),paths["?"]).split(";"):
        pts=[p(point) for point in path.split()]
        d.line(pts,fill=255,width=round(stroke*S),joint="curve")
        radius=stroke*S/2
        for x,y in [pts[0],pts[-1]]:
            d.ellipse((round(x-radius),round(y-radius),round(x+radius),round(y+radius)),fill=255)
    # SDL's color key is RGB black. Binary mask prevents halos around
    # the ink and maintains crisp text on the small display.
    return im.resize((cw,ch),Image.Resampling.LANCZOS).point(lambda v:255 if v>=90 else 0)

def make_font(out, cw, ch):
    atlas=Image.new("RGB",(16*cw,6*ch))
    for i in range(95):
        mask=mask_for(chr(i+32),cw,ch)
        x,y=(i%16)*cw,(i//16)*ch
        atlas.paste(PHOSPHOR,(x,y,x+cw,y+ch),mask)
    atlas.save(out)

if __name__=="__main__":
    here=Path(__file__).resolve().parent
    make_font(here/"font-small.bmp",8,17)
    make_font(here/"font-large.bmp",16,31)
