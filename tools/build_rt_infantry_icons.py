"""Build the illustrated first frame of the Runeterra infantry counters."""
from pathlib import Path
import re
from PIL import Image, ImageDraw, ImageFilter

game = Path("E:/SteamLibrary/steamapps/common/Hearts of Iron IV")
out = Path("gfx/interface/rt_infantry")
out.mkdir(parents=True, exist_ok=True)
import numpy as np
from scipy.ndimage import distance_transform_edt, gaussian_filter

# Sample the centre of the stock rook, from its upper lip to the flat base.
templates = game / "gfx/interface/counters/division_templates_large"
rook = np.asarray(Image.open(templates / "custom_template_006.dds"))
ramp = rook[9:22,38,:3].astype(float)
highlight = rook[8,38,:3].astype(float)
shade = rook[29,38,:3].astype(float)
S = 6
y,x = np.mgrid[:42*S,:76*S] / S

def emblem(role, size, white):
    face = np.zeros((*x.shape,4),float)
    def layer(shape, holes=(), tone=1):
        mask = Image.new("L",(76*S,42*S))
        d = ImageDraw.Draw(mask)
        def draw(path, color):
            if isinstance(path,tuple):
                d.ellipse(tuple(v*S for v in path),color)
            else:
                d.polygon([int(float(v)*S) for v in path.split()],color)
        draw(shape,255)
        for hole in holes:
            draw(hole,0)
        inside = np.asarray(mask)>0
        dist = distance_transform_edt(inside)/S
        dy,dx = np.gradient(gaussian_filter(dist,2)*S)
        bevel = np.clip(1.35-dist,0,1)*np.clip(dy+.55*dx,-1,1)
        rgb = ramp[np.clip(y.astype(int)-9,0,len(ramp)-1)]*tone
        edge = np.where((bevel>0)[...,None],highlight+15,shade*.6)
        rgb += (edge-rgb)*np.abs(bevel[...,None])
        face[inside,:3] = rgb[inside]
        face[inside,3] = 255
    # Free-standing weapon silhouettes for the automatic battalion counters.
    if role in ("infantry","owb_infantry"):
        layer("15 31 29 24 31 28 17 35")
        layer((12,30,18,36))
        layer("28 22 52 10 65 7 55 15 31 28")
        layer("30 25 64 7 55 15 31 28",tone=.76)
        layer("21 17 25 18 36 31 36 35 32 33 21 20")
    elif role=="owb_militia":
        layer("9 32 46 16 48 19 10 35")
        layer("44 15 53 10 68 8 56 17 47 20")
        layer("46 18 67 8 56 17 47 20",tone=.72)
        layer("41 16 44 14 48 21 45 22")
    elif role=="heavy_infantry":
        # Hooked pike, with a projecting side hook beneath the point.
        layer("13 33 47 13 49 16 15 36")
        layer("39 14 46 10 63 5 53 16 49 17 50 22 45 27 46 20 41 19")
        layer("39 18 63 5 53 16 44 19",tone=.79)
        layer("35 17 38 15 42 22 39 24")
    elif role=="spec_ops":
        layer("13 33 16 26 20 19 26 14 33 11 41 8 49 7 56 8 61 10 53 11 47 11 41 12 34 15 28 18 23 22 18 29")
        layer("14 32 61 9 61 10.5 14 33.5")
        layer("27 7 31 9 46 32 44 33 29 11")
        layer("25 4 34 9 27 13")
        layer("40 28 40 33 46 37 46 31 43 28")
    else:
        layer("16 31 46 14 49 18 19 35")
        layer((14,30,20,36))
        layer("39 12 45 8 55 6 62 12 60 19 52 24 44 23")
        layer("40 12 55 6 57 9 43 17",tone=1.1)
        layer("44 18 60 10 61 14 46 22",tone=.88)
        layer("35 15 39 13 45 23 41 25")
        if role=="power_armour_support":
            layer("15 7 20 7 20 12 25 12 25 17 20 17 20 22 15 22 15 17 10 17 10 12 15 12")
    if white:
        face[:,:,:3]=255
    else:
        alpha=gaussian_filter(face[:,:,3],1.65*S)
        face[:,:,3]=np.maximum(face[:,:,3],np.minimum(205,alpha*1.5))
    im=Image.fromarray(np.clip(face,0,255).astype("uint8"))
    if size[1]<42:
        im=im.crop(im.getbbox())
    im.thumbnail(size,Image.Resampling.LANCZOS)
    return im

sheet=Image.new("RGB",(152,6*42),"#242821")
roles=["infantry","owb_militia","heavy_infantry","spec_ops","power_armour","power_armour_support"]
def build(role,kind,src,dst,n):
    strip=Image.open(src).convert("RGBA")
    w,h=strip.width//n,strip.height
    art=emblem(role,(w,h),kind=="medium_white")
    strip.paste((0,0,0,0),(0,0,w,h))
    strip.paste(art,((w-art.width)//2,(h-art.height)//2))
    dst.parent.mkdir(parents=True,exist_ok=True)
    strip.save(dst)
    assert Image.open(dst).tobytes()==strip.tobytes()
    if role in roles and kind=="medium":
        y=roles.index(role)*42
        sheet.paste(art,(0,y),art)
        sheet.paste("#ebce95",(76,y,152,y+42))
        sheet.paste(art,(76,y),art)


for kind,path in zip(["medium","medium_white","small","category"],[
    "interface/counters/divisions_large/unit_infantry_icon.dds",
    "interface/counters/divisions_small/onmap_unit_infantry_icon.dds",
    "texticons/unit_infantry_icon_small.dds",
    "texticons/unit_category_frontline_battalions_icon_small.dds"]):
    dst=Path("gfx")/path
    build("infantry",kind,game/dst,dst,2)

for file in map(Path,["interface/owb_doctrine_counters.gfx","interface/owb_support_counters.gfx"]):
    def bind(m):
        prefix,role,kind,path,suffix,n=m.groups()
        dst=out/f"{role}_{kind}.dds"
        # Retain the original path in a comment for subsequent rebuilds.
        src=Path(path)
        if src==dst:
            src=Path(re.search(r'# original (\S+)',suffix)[1])
        else:
            suffix=suffix.replace('"','" # original '+path,1)
        build(role,kind,src,dst,int(n))
        return prefix+dst.as_posix()+suffix
    data=file.read_bytes().decode()
    data=re.sub(r'(GFX_unit_(owb_infantry|owb_militia|power_armour_support|heavy_infantry|spec_ops|power_armour)_icon_(\w+)"\s+texture[Ff]ile\s*=\s*")([^"]+)("[^}]*?noOfFrames\s*=\s*(\d+))',bind,data)
    file.write_bytes(data.encode())
sheet.save("diagnostics/infantry-preview.png")
