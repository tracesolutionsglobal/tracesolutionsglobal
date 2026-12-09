import sys
from PIL import Image, ImageFilter
src=Image.open(sys.argv[1]).convert('RGB'); w,h=src.size
W=int(round(h*4/5)) if w/h<0.8 else w
bg=src.resize((W,int(h*W/w))).crop((0,0,W,h)).filter(ImageFilter.GaussianBlur(40))
bg.paste(src,((W-w)//2,0))
bg=bg.resize((1080,1350),Image.LANCZOS)
bg.save(sys.argv[2],'JPEG',quality=92,optimize=True); print(sys.argv[2],src.size,'->',bg.size)
