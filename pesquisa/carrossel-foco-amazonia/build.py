import base64, io
from PIL import Image
I='../foco-img/'
def img(n, w=1600):
    im=Image.open(I+n).convert('RGB'); im.thumbnail((w,w)); b=io.BytesIO(); im.save(b,'JPEG',quality=85)
    return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
LOGO='data:image/png;base64,'+base64.b64encode(open('../cards/logo.png','rb').read()).decode()
h=open('tpl.html').read()
for k,v in {'%SAT%':img('sat-vertical.jpg',1800),'%FISH%':img('fishbone.jpg'),'%F24%':img('fumaca24.jpg'),'%F25%':img('fumaca25.jpg'),'%AGORA%':img('agora.jpg'),'%LOGO%':LOGO}.items(): h=h.replace(k,v)
open('video.html','w').write(h)
