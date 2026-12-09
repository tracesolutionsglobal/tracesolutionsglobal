"""Gives a generated photo a natural phone-camera look: 4:5 crop at 1080x1350, slightly warm, softer contrast, light grain and vignette."""
import sys, random
from PIL import Image, ImageEnhance, ImageFilter, ImageChops
im = Image.open(sys.argv[1]).convert('RGB')
w, h = im.size; tw = min(w, int(h * 4 / 5)); th = int(tw * 5 / 4)
l = (w - tw) // 2 + random.randint(-w // 60, w // 60); l = max(0, min(w - tw, l)); t = max(0, (h - th) // 2)
im = im.crop((l, t, l + tw, t + th)).resize((1080, 1350), Image.LANCZOS)
im = ImageEnhance.Contrast(im).enhance(0.94)
im = ImageEnhance.Color(im).enhance(0.93)
r, g, b = im.split(); r = r.point(lambda v: min(255, int(v * 1.03 + 2))); b = b.point(lambda v: int(v * 0.97))
im = Image.merge('RGB', (r, g, b))
noise = Image.effect_noise((1080, 1350), 14).convert('RGB')
im = Image.blend(im, ImageChops.overlay(im, noise), 0.10)
vig = Image.radial_gradient('L').resize((1080, 1350)).point(lambda v: 255 - int(v * 0.28))
im = ImageChops.multiply(im, Image.merge('RGB', (vig, vig, vig)))
im = im.filter(ImageFilter.UnsharpMask(radius=1, percent=40, threshold=3))
im.save(sys.argv[2], 'JPEG', quality=86, subsampling=2)
print(sys.argv[2], im.size)
