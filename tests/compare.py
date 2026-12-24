"""Two GLBs shot through the same non-baked WebGL camera at the same resolution."""
import base64
import hashlib
import subprocess
import sys
from common import ROOT,browser,serve,listen
from playwright.sync_api import sync_playwright

BASE='591784261f260f44eb20d9c54380f49cdf016675'
BASE_SHA256='6aaa0cc48febcd388d79581acdf45d5b072bc4cf60d68013934ed10c63f2d93c'
CACHE=ROOT/'work'/'review'/f'{BASE[:7]}.glb'
VIEW_IDS=(15,1,4,11,12,8,13,2,7,14,16,17,18,19,20,21,22,23,24,3,9,25,26,27,28,29,30)

def previous_model():
    if len(sys.argv)>1:
        data=(ROOT/sys.argv[1]).read_bytes()
        if hashlib.sha256(data).hexdigest()!=BASE_SHA256:
            print(f'Custom baseline differs from {BASE[:7]}. Update the comparison labels before publication.',file=sys.stderr)
        return data
    for cached in (CACHE,ROOT/'work'/'before.glb'):
        if cached.is_file():
            data=cached.read_bytes()
            if hashlib.sha256(data).hexdigest()==BASE_SHA256:
                return data
    try:
        data=subprocess.check_output(['git','show',f'{BASE}:stjz.glb'],cwd=ROOT)
    except (OSError,subprocess.CalledProcessError) as exc:
        raise SystemExit(f'Provide stjz.glb from {BASE} at {CACHE} or pass a command-line path.') from exc
    if hashlib.sha256(data).hexdigest()!=BASE_SHA256:
        raise SystemExit(f'Unexpected SHA-256 for {BASE}:stjz.glb')
    return data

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
    if not page.evaluate("scenes[22]?.name==='五一楼' && scenes[23]?.name==='一二九楼'"):
        raise SystemExit('Rebuild dist with the 五一楼 and 一二九楼 cameras before replacing any comparison images.')
    for key,model in [('before',old),('after',new)]:
        page.evaluate('''data=>{
          window.cameraCanvas=document.createElement('canvas')
          window.checkView=viewer.create(cameraCanvas,Uint8Array.from(atob(data),x=>x.charCodeAt(0)).buffer,false)
        }''',base64.b64encode(model).decode())
        for k in VIEW_IDS:
            data=page.evaluate('''i=>{
              // Image 16 has a dedicated camera. Images 17–30 use scenes[16]–scenes[29].
              const cam=i===16?{x:(557-320)/4.8,y:8/4.8,z:(286-185)/4.8,a:-2.32,e:.42,w:33,h:19}:scenes[i>16?i-1:i]
              if(!cam) throw new Error('Missing camera for comparison '+i+'. Rebuild dist first.')
              checkView.draw(cam,1120,700,1)
              return cameraCanvas.toDataURL('image/webp',.87).split(',')[1]
            }''',k)
            (out/f'{key}-{k:02}.webp').write_bytes(base64.b64decode(data))
    assert not errors,errors
    print(f'{2*len(VIEW_IDS)} matched renders, {len(VIEW_IDS)} viewpoints, no external photographs.')
    b.close()
