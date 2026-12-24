"""Two GLBs shot through the same non-baked WebGL camera at the same resolution."""
import argparse
import base64
import hashlib
import subprocess
import sys
from common import ROOT,browser,serve,listen
from playwright.sync_api import sync_playwright

BASE='591784261f260f44eb20d9c54380f49cdf016675'
BASE_SHA256='6aaa0cc48febcd388d79581acdf45d5b072bc4cf60d68013934ed10c63f2d93c'
VIEW_IDS=(15,1,4,11,12,8,13,2,7,14,16,17,18,19,20,21,22,23,24,3,9,25,26,27,28,29,30,31,32,33,34,35)

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--terrain',action='store_true',help='compare the hillside paths to bf84c65')
parser.add_argument('model',nargs='?',help='override the reference GLB')
args=parser.parse_args()
cameras={}
if args.terrain:
    BASE='bf84c652fa2e5b7d56a59da055abaa6a844cdd02'
    BASE_SHA256='83ccd4cc364ab59087c023d02350c899c14e7befe5812bb6456c68d20c8000a1'
    cameras={
        1: [78,26,136,-1.41,1.05,24,16],
        2: [330,22,234,.38,.86,32,22],
        3: [433,13,214,.115,.66,32,21],
        4: [102,17,383,1.103,.94,40,28],
    }
    VIEW_IDS=tuple(cameras)
CACHE=ROOT/'work'/'review'/f'{BASE[:7]}.glb'


def previous_model():
    if args.model:
        data=(ROOT/args.model).read_bytes()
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
out=ROOT/'previews'/('terrain' if args.terrain else 'compare')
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
            data=page.evaluate('''([i,view])=>{
              // Image 16 has a dedicated camera. Images 17–35 use scenes[16]–scenes[34].
              let cam=i===16?{x:(557-320)/4.8,y:8/4.8,z:(286-185)/4.8,a:-2.32,e:.42,w:33,h:19}:scenes[i>16?i-1:i]
              if(view){
                const [x,y,z,a,e,w,h]=view
                cam={x:(x-320)/4.8,y:y/4.8,z:(z-185)/4.8,a,e,w,h}
              }
              if(!cam) throw new Error('Missing camera for comparison '+i+'. Rebuild dist first.')
              checkView.draw(cam,1120,700,1)
              return cameraCanvas.toDataURL('image/webp',.87).split(',')[1]
            }''',[k,cameras.get(k)])
            (out/f'{key}-{k:02}.webp').write_bytes(base64.b64decode(data))
    assert not errors,errors
    print(f'{2*len(VIEW_IDS)} matched renders, {len(VIEW_IDS)} viewpoints, no external photographs.')
    b.close()
