"""Two GLBs shot through the same non-baked WebGL camera at the same resolution."""
import base64
import hashlib
import subprocess
import sys
from common import ROOT,browser,serve,listen
from playwright.sync_api import sync_playwright

BASE='9bd7d30'
BASE_SHA256='700c60c7384f19a6724c60cd50333a10a89a6c26d56a3a549b18ed6e8dc12e97'
VIEW_IDS=(15,1,4,11,12,8,13,2,7,14,16,17,18,19,20,21,22)

def previous_model():
    if len(sys.argv)>1:
        return (ROOT/sys.argv[1]).read_bytes()
    cached=ROOT/'work'/'before.glb'
    if cached.is_file():
        data=cached.read_bytes()
        if hashlib.sha256(data).hexdigest()==BASE_SHA256:
            return data
    try:
        return subprocess.check_output(['git','show',f'{BASE}:stjz.glb'],cwd=ROOT)
    except (OSError,subprocess.CalledProcessError) as exc:
        raise SystemExit(f'Provide stjz.glb from {BASE} as work/before.glb or a command-line path.') from exc

old=previous_model()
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
        for k in VIEW_IDS:
            data=page.evaluate('''i=>{
              // Image 16 predates scenes[16] and keeps its own reverse grandstand view.
              const cam=i===16?{x:(557-320)/4.8,y:8/4.8,z:(286-185)/4.8,a:-2.32,e:.42,w:33,h:19}:scenes[i>16?i-1:i]
              if(!cam) throw new Error('Missing camera for comparison '+i+'. Rebuild dist first.')
              checkView.draw(cam,1120,700,1)
              return cameraCanvas.toDataURL('image/webp',.87).split(',')[1]
            }''',k)
            (out/f'{key}-{k:02}.webp').write_bytes(base64.b64decode(data))
    assert not errors,errors
    print(f'{2*len(VIEW_IDS)} matched renders, {len(VIEW_IDS)} viewpoints, no external photographs.')
    b.close()
