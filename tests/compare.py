"""Two GLBs shot through the same non-baked WebGL camera at the same resolution."""
import sys,base64,zipfile
from common import ROOT,browser,serve,listen
from playwright.sync_api import sync_playwright

archive=ROOT/'山上见_礐石本部_建模工程.zip'
old=(ROOT/sys.argv[1]).read_bytes() if len(sys.argv)>1 else zipfile.ZipFile(archive).read('stjz.glb')
new=(ROOT/'stjz.glb').read_bytes()
out=ROOT/'previews'/'compare'
out.mkdir(exist_ok=True,parents=True)
with serve() as url, sync_playwright() as p:
    b=browser(p)
    page=b.new_page()
    errors=listen(page)
    page.goto(url)
    page.wait_for_function('!!g')
    for key,model in [('before',old),('after',new)]:
        page.evaluate('''data=>{
          window.cameraCanvas=document.createElement('canvas')
          window.checkView=viewer.create(cameraCanvas,Uint8Array.from(atob(data),x=>x.charCodeAt(0)).buffer,false)
        }''',base64.b64encode(model).decode())
        for k in [15,1,4,11,12,8,13,2,7,14,16]:
            data=page.evaluate('''i=>{
              const cam=i===16?{x:(557-320)/4.8,y:8/4.8,z:(286-185)/4.8,a:-2.32,e:.42,w:33,h:19}:scenes[i]
              checkView.draw(cam,1120,700,1)
              return cameraCanvas.toDataURL('image/webp',.87).split(',')[1]
            }''',k)
            (out/f'{key}-{k:02}.webp').write_bytes(base64.b64decode(data))
    assert not errors,errors
    print('22 matched renders, 11 viewpoints, no external photographs.')
    b.close()
