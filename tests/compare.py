"""Two GLBs shot through the same non-baked WebGL camera at the same resolution."""
import argparse
import base64
import hashlib
import json
import subprocess
import sys
from common import ROOT,browser,serve,listen
from playwright.sync_api import sync_playwright

BASE='591784261f260f44eb20d9c54380f49cdf016675'
BASE_SHA256='6aaa0cc48febcd388d79581acdf45d5b072bc4cf60d68013934ed10c63f2d93c'
VIEW_IDS=(15,1,4,11,12,8,13,2,7,14,16,17,18,19,20,21,22,23,24,3,9,25,26,27,28,29,30,31,32,33,34,35)

parser=argparse.ArgumentParser(description=__doc__)
series=parser.add_mutually_exclusive_group()
series.add_argument('--approach',action='store_true',help='compare nine views from the sports hall to the west court to e5fa7c8')
series.add_argument('--steps',action='store_true',help='compare the inner gate, hall, hillside and west lane to 116ab2b')
series.add_argument('--walkways',dest='terrace', action='store_true',help='compare nine courtyard, slope and stand details to 420888f')
series.add_argument('--links',action='store_true',help='compare the library, west bridge and hill junctions with 79f7440')
series.add_argument('--paths',action='store_true',help='compare the two entrances, hill road, hall and tunnel against 23dfb74')
series.add_argument('--hillside',action='store_true',help='compare the May First courts, square and upper dormitory with 7df0934')
series.add_argument('--west',action='store_true',help='compare Shaotang, the wooded walk and lakeside residences to 93a6dc8')
series.add_argument('--gym',action='store_true',help='compare the gym, court pair and campus approaches to e3e78c5')
series.add_argument('--terraces',action='store_true',help='compare the forecourt and library walks to 7f7ace0')
series.add_argument('--terrain',action='store_true',help='compare the hillside paths to bf84c65')
series.add_argument('--access',action='store_true',help='compare campus entrances and connecting paths to c1b6cc9')
series.add_argument('--grade',action='store_true',help='compare court grade, garage and pool details')
series.add_argument('--track',action='store_true',help='compare the athletics field and approaches to f650c79')
series.add_argument('--coast',action='store_true',help='compare campus and coastal views to e7e549c')
parser.add_argument('model',nargs='?',help='override the reference GLB')
args=parser.parse_args()
cameras={}
if args.terraces:
    BASE='7f7ace02524825c224cdac295557736164fdfa1d'
    BASE_SHA256='d97a06a3db7d3dc5b0d6c674d673f2f4d757010652b6d13f3745b9113f0e18df'
    cameras={
        1: [193,28.92,230.95,1.773,.256,8.74,5.4625],
        2: [270,24.3,206.3,-3.09,.87,6.21,3.88125],
        3: [75,36.7,103,.89,.23,5.87,3.66875],
        4: [198,23,207,.35,1.32,18,11.25],
        5: [249,22,223,-.77,.92,12,7.5],
    }
elif args.terrain:
    BASE='bf84c652fa2e5b7d56a59da055abaa6a844cdd02'
    BASE_SHA256='83ccd4cc364ab59087c023d02350c899c14e7befe5812bb6456c68d20c8000a1'
    cameras={
        1: [78,26,136,-1.41,1.05,24,16],
        2: [330,22,234,.38,.86,32,22],
        3: [433,13,214,.115,.66,32,21],
        4: [102,17,383,1.103,.94,40,28],
    }
elif args.access:
    BASE='c1b6cc997a8310c0932e0103c63c625d0d05cbbb'
    BASE_SHA256='a81afe096dcf3276a373ad6d98942afd95bbe3c3551030ab5b146a747c9bfc14'
    # Keep these image numbers stable for direct links in the field notes.
    cameras={
        1: [349,31,166,-.27,.585,20,13],       # Third teaching block, main stair
        2: [367,27.8,181,-1.84,.64,18,11.25], # Zhonghe Hall, two side doors
        3: [314,30,144,.12,.68,16,10],         # Court to upper landing
        4: [283,26,206,3.18,.645,21,14],       # Library, both ends of the curved facade
        5: [237,40,108,-1.35,.65,23,14],       # Qiyi entrance and square
        6: [372.5,38,54,-.23,.85,10,6.25],     # Upper pavilion path
        7: [194,20,238,-.5,.68,11,7],          # Shousu Pavilion and courtyard
        8: [113,26,299,.1,.92,34,20],          # Staff residence and surrounding paths
        9: [166,26,382,.655,.93,73,43],        # Staff residence to west campus
        10: [78,15,471,.25,.67,22,12],         # Lakeside steps
    }
elif args.approach or args.steps or args.terrace or args.coast or args.grade or args.track or args.gym or args.west or args.links or args.paths or args.hillside:
    BASE='e7e549ccc802b15f480b33d64913a2c660ca647c'
    BASE_SHA256='3ebbd2fe10d04b5500588fb69b6b2157e3de0184fa58831033312c481b97ea1b'
    # Use the same camera data as the offline "start here" links.
    if args.grade:
        BASE='pre-grade'
        BASE_SHA256='c577a82e5d713340afcc8ca42c79116572afd99f2428d9b40a76167a0ea12b0d'
    if args.track:
        BASE='f650c79c90642e64ecbb6006f4975e29f82b5951'
        BASE_SHA256='781851ffb3151903ae1ab6014a7a131fa5e3cd5ad8cb6e8f4f8ac6333f26aefb'
    if args.gym:
        BASE='e3e78c51a08e0c86ac537e60103a0dbf176dc433'
        BASE_SHA256='baaa114b7660857d78b1a025213de0b800b4f8ab122662dd264c8e11f1cf6e48'
    if args.hillside:
        BASE='7df0934347575e25f184feab147e46326776aee2'
        BASE_SHA256='e1038e18dd767eee608e4e78e5ff1d06ca52e02bbc826b08a7e079cfa74676e9'
    if args.west:
        BASE='93a6dc8887d9d20dd131c006e66706156224aadf'
        BASE_SHA256='1034181fa2f5e4a79fe814fe82beeb231691d10011874c233094b08e84cc9a7c'
    if args.paths:
        BASE='23dfb7484694499953c3031c9803c015584af601'
        BASE_SHA256='6fa5e5b4454414d627f792fb3700c333bb80a95d084086a99489d4dc52e538ed'
    if args.links:
        BASE='79f7440a9e0e33564dcbff6c98b0d3a69402f616'
        BASE_SHA256='b55249a2b1d7cb787ef8fde28d098e2b566898d49ffb11410309166af6e676a8'
    if args.approach:
        BASE='e5fa7c8ea6cd6d79bf9ad2c37f0c56103d89ea9c'
        BASE_SHA256='bebb6bf0dce247ed31c78e9aaa3cea1dd9db6ff3250ec02fc10506b6019ced65'
    elif args.steps:
        BASE='116ab2b858e575d9278e05125f073b2f7cd86814'
        BASE_SHA256='52b50ad5fabfe33e59f27c9210a0a3b26ca9f6ec39736efdff37f7cf7b7df25c'
    elif args.terrace:
        BASE='420888f70ea98b0e6d541e744c832b3d34f02875'
        BASE_SHA256='6320cf807426c97d31fbbacd1369443a75a6647cbd1a3ac242a7367f8b879609'
    counts = dict(approach=9,steps=9,terrace=9,links=9,paths=7,west=5,hillside=5,grade=6,track=9,coast=10,gym=5)
    gallery = next(name for name in counts if getattr(args,name))
    html=(ROOT/'previews'/gallery/'index.html').read_text('utf8')
    data=html.split('<script type="application/json" id="views">')[1].split('</script>')[0]
    cameras={int(i):values for i,values in json.loads(data).items()}
    assert list(cameras)==list(range(1,counts[gallery]+1)) and all(len(values)==7 for values in cameras.values())
if cameras:
    VIEW_IDS=tuple(cameras)
else:
    # The close sculpture study sits inside a tree on the 5917842 hillside.
    # Use a common, raised viewpoint that includes both platform positions.
    cameras[18]=[74,38.9,103,.95,.56,17,10.64]
CACHE=ROOT/'work'/('coast' if args.coast else 'review')/f'{BASE[:7]}.glb'
if args.gym:
    CACHE=ROOT/'work'/'ridge30'/'before.glb'
if args.access:
    CACHE=ROOT/'work'/'refine41'/'stjz.glb'
if args.track:
    CACHE=ROOT/'work'/'track26'/'f650c79.glb'


def previous_model():
    if args.grade:
        # This is a local pre-edit snapshot, not a Git commit. A clean checkout
        # retains the two supplied originals when refreshing the current views.
        source=ROOT/args.model if args.model else ROOT/'work/fixes/start.glb'
        if not args.model and not source.exists():
            return None
        data=source.read_bytes()
        if hashlib.sha256(data).hexdigest()!=BASE_SHA256:
            raise SystemExit('The slope comparison requires the original pre-edit model.')
        return data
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
    if (args.approach or args.steps or args.terrace or args.track or args.terraces or args.gym or args.west or args.links or args.paths or args.hillside) and not (ROOT/'.git').exists():
        # An unpacked archive may sit inside another repo. Never read the
        # enclosing history. Keep the bundled baseline and retake the new views.
        return None
    try:
        data=subprocess.check_output(['git','show',f'{BASE}:stjz.glb'],cwd=ROOT)
    except (OSError,subprocess.CalledProcessError) as exc:
        raise SystemExit(f'Provide stjz.glb from {BASE} at {CACHE} or pass a command-line path.') from exc
    if hashlib.sha256(data).hexdigest()!=BASE_SHA256:
        raise SystemExit(f'Unexpected SHA-256 for {BASE}:stjz.glb')
    return data

def garage_baseline():
    cached=ROOT/'work/pools/start.glb'
    digest='b51558d46e4a5c870a0779da739b822262654bda103c6208e31806075b8d1e41'
    if cached.is_file() and hashlib.sha256(cached.read_bytes()).hexdigest()==digest:
        return cached.read_bytes()
    try:
        data=subprocess.check_output(['git','show','2d4ef6532e2280124b7a67c912d9d1668d02bfa7:stjz.glb'],
                                     cwd=ROOT,stderr=subprocess.DEVNULL)
    except (OSError,subprocess.CalledProcessError):
        return None  # A ZIP checkout keeps its packaged originals.
    assert hashlib.sha256(data).hexdigest()==digest
    return data


old=previous_model()
new=(ROOT/'stjz.glb').read_bytes()
folder='compare'
if args.access:folder='access'
if args.terrain:folder='terrain'
if args.terraces:folder='terraces'
if args.gym:folder='gym'
if args.hillside:folder='hillside'
if args.west:folder='west'
if args.paths:folder='paths'
if args.links:folder='links'
if args.terrace:folder='terrace'
if args.steps:folder='steps'
if args.approach:folder='approach'
if args.coast:folder='coast'
if args.grade:folder='grade'
if args.track:folder='track'
out=ROOT/'previews'/folder
out.mkdir(exist_ok=True,parents=True)
with serve() as url, sync_playwright() as p:
    b=browser(p)
    page=b.new_page()
    errors=listen(page)
    page.goto(url)
    page.wait_for_function('!!g')
    if not page.evaluate("scenes[22]?.name==='五一楼' && scenes[23]?.name==='一二九楼'"):
        raise SystemExit('Rebuild dist with the 五一楼 and 一二九楼 cameras before replacing any comparison images.')
    if (args.access or args.coast or args.track) and not page.evaluate("document.title.startsWith('海关顶41号') && scenes[6]?.name==='仲和堂'"):
        raise SystemExit('Rebuild dist with the current campus and Zhonghe Hall names before capturing these views.')
    batches=([('before',old,VIEW_IDS[:2]),('before',garage_baseline(),VIEW_IDS[2:])]
             if args.grade else [('before',old,VIEW_IDS)])
    for key,model,indices in [*batches,('after',new,VIEW_IDS)]:
        if model is None:
            assert all((out/f'before-{i:02}.webp').is_file() for i in indices)
            continue
        page.evaluate('''data=>{
          window.cameraCanvas=document.createElement('canvas')
          window.checkView=viewer.create(cameraCanvas,Uint8Array.from(atob(data),x=>x.charCodeAt(0)).buffer,false)
        }''',base64.b64encode(model).decode())
        for k in indices:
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
    rendered=len(VIEW_IDS)+sum(len(ids) for _,mesh,ids in batches if mesh is not None)
    print(f'{rendered} matched renders, {len(VIEW_IDS)} viewpoints, no external photographs.')
    b.close()
