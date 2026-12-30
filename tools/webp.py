import glob,os,sys
from PIL import Image
# usage: webp.py [names...]  builds small web versions of img/*.jpg into img/w/
os.makedirs('img/w',exist_ok=True)
names=sys.argv[1:] or [os.path.basename(f)[:-4] for f in glob.glob('img/*.jpg')]
for n in names:
    im=Image.open(f'img/{n}.jpg').convert('RGB')
    for w in ((800,1200) if n=='hero' else (480,720,min(im.width,960))):
        h=round(im.height*w/im.width)
        im.resize((w,h),Image.LANCZOS).save(f'img/w/{n}-{w}.webp',quality=76,method=6)
