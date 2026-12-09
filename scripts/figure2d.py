# v2 silhouette: natural proportions (head 1/7.5 with neck hidden, sloped shoulders, tapered limbs, hands),
# plus an astronaut variant (helmet + backpack). 2D test only, not the Blender model.
import math
from PIL import Image, ImageDraw
U=400  # px per metre (supersample)
def poly_cap(d,a,b,ra,rb,c):
    (x1,y1),(x2,y2)=a,b; L=math.hypot(x2-x1,y2-y1) or 1; nx,ny=-(y2-y1)/L,(x2-x1)/L
    d.polygon([(x1+nx*ra,y1+ny*ra),(x2+nx*rb,y2+ny*rb),(x2-nx*rb,y2-ny*rb),(x1-nx*ra,y1-ny*ra)],fill=c)
    d.ellipse([x1-ra,y1-ra,x1+ra,y1+ra],fill=c); d.ellipse([x2-rb,y2-rb,x2+rb,y2+rb],fill=c)
def person(astro=False, stride=12, arm=10):
    W,H=int(1.3*U),int(2.0*U); im=Image.new("L",(W,H),0); d=ImageDraw.Draw(im); c=255
    m=lambda x,y:(W/2+x*U,H-0.04*U-y*U)
    k=1.15 if astro else 1.0  # suit is bulkier
    s=math.radians(stride)
    # legs: thigh + shin, knee slightly bent on the back leg
    for sg,bend in((-1,0.03),(1,-0.01)):
        hip=m(sg*0.09*k,0.90); knee=m(sg*(0.09+0.45*math.sin(s))*k+bend,0.48); ank=m(sg*(0.09+0.88*math.sin(s))*k,0.07)
        poly_cap(d,hip,knee,0.085*U*k,0.06*U*k,c); poly_cap(d,knee,ank,0.06*U*k,0.042*U*k,c)
        x,y=ank; d.ellipse([x-0.07*U*k+sg*8,y-0.035*U,x+0.07*U*k+sg*8,y+0.04*U],fill=c)  # foot
    # torso: hips -> waist -> chest -> sloped shoulders
    d.polygon([m(-0.17*k,0.86),m(0.17*k,0.86),m(0.15*k,1.05),m(0.20*k,1.30),m(0.19*k,1.42),m(0.08,1.50),
               m(-0.08,1.50),m(-0.19*k,1.42),m(-0.20*k,1.30),m(-0.15*k,1.05)],fill=c)
    a=math.radians(arm)
    for sg in(-1,1):  # arm: upper + forearm + hand
        sh=m(sg*0.18*k,1.40); el=m(sg*(0.18*k+0.30*math.sin(a)),1.40-0.30*math.cos(a))
        wr=m(sg*(0.18*k+0.56*math.sin(a)*1.1),1.40-0.56*math.cos(a)); poly_cap(d,sh,el,0.055*U*k,0.045*U*k,c)
        poly_cap(d,el,wr,0.045*U*k,0.035*U*k,c); x,y=wr; d.ellipse([x-0.045*U,y-0.02*U,x+0.045*U,y+0.09*U],fill=c)
    if astro:
        d.rounded_rectangle([*m(-0.20,1.48)[:1],m(0,1.48)[1],*m(0.20,0.98)[:1],m(0,0.98)[1]],radius=0.05*U,fill=c)  # backpack seen behind
        x,y=m(0,1.63); r=0.155*U; d.ellipse([x-r,y-r,x+r,y+r],fill=c)                  # helmet
    else:
        poly_cap(d,m(0,1.47),m(0,1.55),0.05*U,0.05*U,c)                                  # short neck
        x,y=m(0,1.64); d.ellipse([x-0.085*U,y-0.115*U,x+0.085*U,y+0.115*U],fill=c)      # head ~0.23 m
    return im
ppl=[person(False,0,6),person(False,12,12),person(True,12,12)]
sheet=Image.new("L",(sum(p.width for p in ppl)+80,ppl[0].height),0); x=0
for p in ppl: sheet.paste(p,(x,0)); x+=p.width+40
sheet.resize((sheet.width//3,sheet.height//3),Image.LANCZOS).save("figure_shapes.png")
import sys
if len(sys.argv) < 2:
    sys.exit("usage: figure2d.py BACKGROUND.png  (a 1080x1920 frame; feet are placed at y=1205)")
bg=Image.open(sys.argv[1]).convert("RGB")
dark=(30,22,18)
for p,(x,feet,h) in zip(ppl,[(660,1205,29),(760,1205,29),(860,1205,29)]):
    f=p.resize((round(p.width*h/p.height),h),Image.LANCZOS); bg.paste(Image.new("RGB",f.size,dark),(x-f.width//2,feet-h),f)
big=ppl[2].resize((round(ppl[2].width*120/ppl[2].height),120),Image.LANCZOS); bg.paste(Image.new("RGB",big.size,dark),(560-big.width//2,1210-120),big)
c=bg.crop((500,1060,920,1225)).resize((1260,495),Image.LANCZOS); c.save("figure_closeup.png")
