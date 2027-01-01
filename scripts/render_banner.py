"""Render the profile banner with deterministic pixel art. Requires Pillow."""
from PIL import Image, ImageDraw, ImageFont
from random import Random
from pathlib import Path

rng = Random(34)
W, H, WATER = 420, 105, 75
im = Image.new("RGB", (W, H))
d = ImageDraw.Draw(im)

def blend(a, b, t):
    return tuple(round(x + (y-x)*t) for x,y in zip(a,b))
def color(s):
    return tuple(bytes.fromhex(s.lstrip("#")))
def poly(points, fill):
    d.polygon(points, fill=fill)

# Three quiet bands of morning light.
for y in range(WATER):
    if y < 43:
        c = blend(color("83b6ce"), color("c6dce0"), y/43)
    else:
        c = blend(color("c6dce0"), color("f5dfb8"), (y-43)/32)
    d.line((0,y,W,y), fill=c)

# The sun and a few horizontal cloud shelves.
for r,c in [(15,"a9cbd2"),(12,"c5d9d6"),(9,"e7dfc5"),(6,"ffe9b6")]:
    d.ellipse((182-r,19-r,182+r,19+r),fill="#"+c)
for x,y,w in [(18,39,47),(108,16,36),(205,29,36),(346,13,44),(369,36,39)]:
    poly([(x,y+2),(x+5,y),(x+12,y),(x+16,y-3),(x+24,y-3),
          (x+28,y-1),(x+w-4,y-1),(x+w,y+1),(x+w-5,y+3),(x+3,y+3)],"#d9e2db")
    d.line((x+4,y,x+w-5,y),fill="#f5ead1")

# Two mountain masses, built from flat, hand-placed facets.
poly([(0,66),(26,60),(51,48),(74,45),(91,48),(119,39),(145,42),
      (168,50),(193,56),(218,64),(251,70),(0,74)],"#7297aa")
poly([(51,49),(74,45),(91,48),(119,39),(145,42),(168,50),(145,47),
      (131,49),(119,43),(105,50),(92,52),(76,48)],"#c9d9d8")
poly([(119,40),(130,48),(145,52),(167,62),(139,55),(124,51),(107,57)],"#527d96")
poly([(0,69),(38,64),(69,61),(95,63),(132,56),(164,60),(195,67),
      (220,72),(0,76)],"#547f91")

poly([(159,70),(184,64),(207,56),(233,46),(254,32),(270,29),
      (286,20),(299,22),(310,18),(323,25),(337,28),(350,39),(368,43),
      (388,56),(420,64),(420,75),(155,75)],"#365f7b")
# Sun-facing and shadow faces, with sparse snow strips.
poly([(184,64),(208,56),(233,46),(254,32),(270,29),(286,20),(299,22),
      (310,18),(300,32),(287,36),(273,43),(254,45),(235,56),(218,60)],"#6997ad")
poly([(254,32),(270,29),(286,20),(299,22),(310,18),(319,24),(308,24),
      (299,29),(292,27),(285,30),(278,31),(269,35),(262,35)],"#d6e3df")
poly([(286,21),(292,27),(287,36),(273,43),(261,51),(248,54),(268,43)],"#47758e")
poly([(310,19),(323,25),(337,28),(350,39),(368,43),(388,56),(359,49),
      (344,43),(334,37),(324,35)],"#557e96")
poly([(310,20),(315,25),(321,27),(329,32),(319,30),(312,27),(302,32)],"#e2e8dc")
poly([(300,32),(311,26),(321,33),(334,44),(349,52),(331,47),(315,39)],"#254d68")
poly([(240,55),(260,48),(273,43),(259,54),(237,61),(216,64)],"#88afba")
poly([(325,38),(336,43),(346,47),(358,49),(345,49),(335,45)],"#9bb9c1")
poly([(259,34),(267,31),(274,31),(268,33)],"#edf0e1")
# A few designed rock seams, not photographic noise.
for pts in [[(233,50),(243,47),(251,42)],[(270,37),(280,32),(284,29)],
            [(290,40),(299,36),(304,32)],[(334,40),(342,44),(351,46)],
            [(205,60),(216,57),(224,54)]]:
    d.line(pts,fill="#88a9b8",width=1)

# Shore and individual conifers.
poly([(0,70),(26,68),(54,69),(84,67),(115,70),(153,68),(183,70),
      (217,67),(249,69),(283,67),(316,69),(352,66),(384,69),(420,67),
      (420,76),(0,76)],"#385d58")
d.line([(0,73),(65,72),(129,73),(198,72),(258,73),(328,72),(378,72),(420,73)],
       fill="#78977a",width=1)
def pine(x, y, h, ink, lit):
    w=max(2,round(h*.32))
    d.line((x,y-h,x,y+1),fill=ink,width=1)
    for k in range(4):
        top=y-h+round(k*h*.18); bottom=top+round(h*.39)
        span=round(w*(.45+k*.19))
        poly([(x,top),(x+span,bottom),(x+1,bottom-1),(x-span,bottom)],ink)
        d.line((x-1,top+2,x-span+1,bottom-1),fill=lit,width=1)
for x in sorted(rng.sample(range(-2,W+3), 82)):
    h=rng.randrange(4,13)
    pine(x,71+rng.randrange(-1,2),h,rng.choice(["#244e50","#315a58","#2b5352"]),"#547567")

# Reflect the landscape in a calm, slightly broken lake.
upper=im.crop((0,0,W,WATER))
reflection=upper.transpose(Image.Transpose.FLIP_TOP_BOTTOM).resize((W,H-WATER),Image.Resampling.NEAREST)
water=Image.new("RGB",(W,H-WATER),"#39768a")
reflection=Image.blend(reflection,water,.43)
im.paste(reflection,(0,WATER)); d=ImageDraw.Draw(im)
d.line((0,WATER,W,WATER),fill="#b4c7b5",width=1)
for _ in range(170):
    y=rng.randrange(WATER+2,H); x=rng.randrange(W)
    length=rng.randrange(2,13) if y<WATER+13 else rng.randrange(3,20)
    c=rng.choice(["#5c91a0","#74a3ad","#3c7285","#8db3b6"])
    d.line((x,y,min(W-1,x+length),y),fill=c,width=1)

# A close, sunlit bank and two tiny travellers for scale.
poly([(0,86),(9,85),(22,86),(36,87),(51,89),(64,91),(75,94),
      (91,97),(106,104),(0,104)],"#385f55")
poly([(0,85),(13,84),(27,86),(43,87),(57,89),(69,91),(79,94),
      (67,93),(53,92),(37,90),(17,88),(0,89)],"#7d9d72")
d.line([(0,85),(14,84),(28,86),(43,87),(57,89),(69,91)],fill="#b3bc86")
def traveller(x,y,coat,pack):
    d.rectangle((x-1,y-10,x+1,y-8),fill="#d5a97d")
    d.line((x-2,y-11,x+2,y-11),fill="#554a43")
    poly([(x-2,y-7),(x+1,y-7),(x+3,y-3),(x+2,y-1),(x-3,y-1)],coat)
    d.rectangle((x-3,y-6,x-2,y-3),fill=pack)
    d.line((x-1,y-1,x-2,y+2),fill="#273e46")
    d.line((x+1,y-1,x+2,y+2),fill="#273e46")
traveller(43,86,"#b28352","#74583f")
traveller(54,88,"#437b83","#385763")

# A small personal wordmark, kept separate from the illustration.
try:
    face=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf",15)
except OSError:
    face=ImageFont.load_default()
d.text((17,7),"Min & Dot",font=face,fill="#23465b")
out=Path(__file__).resolve().parents[1] / "assets" / "alpine-lake-code.png"
out.parent.mkdir(parents=True, exist_ok=True)
im.resize((1680,420),Image.Resampling.NEAREST).save(out,optimize=True)
print(out)
