import base64
s=open('src/src.html').read().replace('HERO','data:image/webp;base64,'+base64.b64encode(open('src/h.webp','rb').read()).decode())
open('index.html','w').write(s);print(len(s))
