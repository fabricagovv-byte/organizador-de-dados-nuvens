import base64, io
from PIL import Image
F='/home/user/organizador-de-dados-nuvens/pesquisa/fotos-amazonia/'; I='../foco-img/'
def img(p, w=2000):
    im=Image.open(p).convert('RGB'); im.thumbnail((w,w)); b=io.BytesIO(); im.save(b,'JPEG',quality=88)
    return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
h=open('tpl.html').read()
M={'%ONCA%':F+'foto-040.jpg','%ARARA%':F+'foto-025.jpg','%PREGUICA%':F+'foto-026.jpg','%SAPO%':F+'foto-039.jpg','%ARARA2%':F+'foto-046.jpg','%RIO%':F+'foto-000.jpg','%COPA%':F+'foto-029.jpg','%SAT%':I+'amazonia.jpg','%FISH%':I+'fishbone.jpg','%FUMACA%':I+'sat-vertical.jpg'}
for k,v in M.items(): h=h.replace(k,img(v))
open('video.html','w').write(h)
