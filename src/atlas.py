"""Generate the local location index from the exact poster camera and view links."""
import json
import sys
from pathlib import Path

base = Path(__file__).resolve().parents[1]
out = base / 'previews'
views = json.loads((out / 'cameras.json').read_text(encoding='utf8'))
plan = views[10]
assert plan['name'] == '俯视对照' and abs(plan['e'] - 1.5707963) < 1e-6 and not plan['a']
height = max(plan['w'] / 1.6, plan['h']) * 1.04

# Position of the subject, distinct from the camera target. The two dining
# buildings share a frame. Secondary features use the nearest context view.
sites = [
    (1, '正门', 334, 283, 527767805, '面朝校门，题石在宽阶左侧，金字从右往左读作「廣東金中」。从宽阶上到门前弯道，穿过两侧有红砖格栅墙的黄瓦门柱。沿黄虚线上坡，左侧有圆冠树，右侧是棕榈。坡上左转去图书馆，沿路继续上行到仲和堂。'),
    (33, '校门侧坡', 306, 274, 573023074, '面向校园，左侧车道从题石绿岛外侧绕到阶顶，与正门宽阶在入口处会合。坡度为估计。'),
    (34, '仲和堂前坡道', 348, 231, 575215368, '从图书馆雨篷旁沿坡道上行，到仲和堂门前转为平地，再接景观天桥。高差由影像估计。'),
    (2, '图书馆', 286, 231, 524896183, '从球场看向弧窗，贴近转角百叶窗的「友善」下方是上行梯，旁边另有下沉入口。绕到溪边，绿色玻璃雨篷旁竖写「圖書館」。从雨篷下沿砖地向右平走可到饶园，前庭两侧的短阶通向木台。馆内有三乐书斋和学术报告厅，进入图书馆视角可切换到报告厅。'),
    (9, '日月之歌', 214, 173, -5130269786, '球形雕塑在二教一侧，后方是假山与大树。旧地图把雕塑标为“日月晖”，这里沿用校方图注。'),
    (35, '硕洞', 216, 190, None, '二教旁，「日月之歌」后方的大树下有一座假山。题石的红字从右往左读作「碩洞」。'),
    (11, '二教', 181, 154, 527044092, '临广场的短翼有两列红字。楼后高处靠五一楼的两片篮球场旁有单双杠。与国英楼共用一条历史轮廓，模型按照片分开表现。'),
    (18, '实验楼', 86, 181, 527044104, '位于一教与二教之间，两端错开。近侧球形建筑为书锐天象厅。斯忠地质标本馆的旧地图点位落在实验楼轮廓内，楼层待核。'),
    (31, '书锐天象厅', 84, 157, 1238839944, '实验楼旁可辨银灰色分格球壳、圆座和黑色入口。五字题名依校方照片，入口朝向和铺地为估计。'),
    (4, '一教', 5, 155, 527044105, '从体艺馆面向一教，左边是篮球场，右边是沿石墙布置的排球场。公告栏在树下，绕过排球场沿坡往下可见单双杠。'),
    (16, '体艺馆', 12, 59, 527044106, '一楼设游泳馆。从一教一侧走来，三球灯在宽阶左边。沿两道绿篱之间的台阶上到二楼，进门正对篮球场，两个篮架一近一远。左边是舞台，右边是两片羽毛球场。可在馆外和两层剖视之间切换。'),
    (17, '观海平台', 74, 104, 527767781, '从短阶登台，沿粉色六角砖间的灰色砖带走向「金中」。左侧大树旁的假山上长着几丛绿叶，石面横刻红字「梦之谷」。池心另有一块露石。山石形状与植被为推绘。'),
    (25, '百步梯', 59, 149, 527044156, '从一教球场旁沿绿篱和球灯逐段登上红色平台，中段接实验楼侧桥。此处暂按百步梯表现，五段共 84 级是造型估计，名称对应待核。'),
    (22, '五一楼', 104, 106, 527044094, '小楼邻近观海平台和上层球场。旧照可辨相邻两面各有一座三角山花门廊，现状细节待考。'),
    (26, '国英楼', 169, 126, 527044092, '暂将二教背面的四层楼翼对应到国英楼。圆柱和橙色栏墙朝向七一广场，楼顶校名面向另一侧。'),
    ('square', '七一广场', 202, 121, 527044128, '从五一楼旁两片球场往上，沿国英楼靠宿舍的一端走坡路或台阶，抵达较高的七一广场。对面宽阶通往七一楼。'),
    (3, '七一楼', 258, 104, 527044089, '正门前的宽阶通往七一广场。从二楼后门沿小路平走，能到一二九楼梯道的中间平台。门的位置和外观按影像推定。'),
    (23, '一二九楼', 332, 57, 527044100, '从三教后山路分段拾级而上，穿过平台才到楼前。旧图标为 A 栋。三面楼翼围出小院，路程和高差按影像估算。'),
    (12, '三教', 352, 111, 524896526, '后山路高过三教二楼的单杠区。沿树下的台阶下到中间平台，平走到白帆，转向球场再下台阶。单杠区从二楼进，临场一端有栏杆。'),
    (5, '主篮球场', 324, 170, 527767748, '四片场地共用一块高台。面向三教，挡墙上写着「一起向未来」，右侧的宽阶通向白帆水池。图书馆前另有两处较低的场地。'),
    (32, '旗杆', 345.34, 169.8, None, '三教宽阶左侧，球场石墙和围网后方立有三根银色旗杆。中央略高，黄绿两侧旗按校方照片表现。'),
    (6, '仲和堂', 379, 182, 527044088, '仲和堂是学校的礼堂，位于三教和景观天桥之间。从外侧能看到灰色长屋脊、侧窗和门前平台。'),
    (20, '食堂 · 临水侧', 430, 144, 527044101, '沿水岸的长翼。摄影者称其为第一食堂，地图只标食堂。两栋共用一个观察机位。'),
    (20, '食堂 · 靠山侧', 411, 89, 527044102, '后方的斜向建筑，暂按第二食堂表现。圆弧挑台归属和两楼分界仍待核实。'),
    (7, '景观天桥', 429, 204, 527767770, '从仲和堂出发，跨过临水公路和车库坡道，下到平台后再转向，沿最后一段台阶走到跑道边。平台转角和台阶级数为推定。'),
    (8, '运动场', 520, 252, 527044175, '校门端的篮球场有两座双面篮架，另一端并排两块排球场。两处单双杠分在山路弯道和对面篮球场端的内侧角落。面向天桥，左侧水池止于横墙，车道向右下到车库。'),
    (19, '守素亭', 196, 232, 527767759, '从球场看，左侧草坡上有校训石，右侧台阶沿弧形石基上行。抬头可见绿底金字的匾额。石上红字据校训补全。2026 年 5 月，校方等在亭旁种下博士树。树与石桌的方位依照片推定。'),
    (13, '人行天梯', 229, 270, None, '此处只标示模型中的摆位。照片能确认露岩、横杆和转折，尚不能确认上下口。'),
    (24, '九三楼', 186, 274, 527044115, '两层白柱廊靠近原学生活动中心与教工宿舍。柱距和背面为推定。'),
    (37, '饶园', 326, 218, None, '图书馆弧墙边，石上题有「饒園」。饶宗颐校友坐在山石上，手捧书卷。塑像依照片意绘，园界为推定。'),
    (38, '翘苑', 375, 223, None, '仲和堂门前的木平台上，蔡翘校友半身像背后是圆洞木屏和棕榈。路旁草坡上可见「翘苑」题石。塑像依照片意绘，木平台另一端的朗读亭位置为推定。'),
    (36, '克伦科教楼', 161, 238, 527044116, '原学生活动中心。站在球场看向守素亭，大树右侧是石砌门廊。白边拱门内，几级台阶通向深色门厅。门廊角度依照片推定。'),
    ('staff', '绍唐楼（推定）', 118, 299, 527044114, '林坡旁的教师公寓。两翼在中庭前收成圆端，背面另有两道平行屋顶。位置按俯视影像与绍唐楼照片比对，尚缺楼牌同框确认。'),
    (27, '东区宿舍', 187, 57, 527044099, '五栋宿舍沿山坡前后错开。靠五一楼的两栋临院有凸台，靠树林一头的屋顶有浅色分格。链接指向其中标作 C 栋的一处，现用楼号与其余楼栋层数未核定。'),
    ('annex', '体艺馆旁宿舍', 70, 50, 527044107, '位于白色椭圆顶和东区成排宿舍之间。按旧图另建一栋，外廊和屋面细节为推定。'),
    (28, '北侧宿舍', -68, 168, 527044109, '一教外侧的两级林坡上共有四道屋顶。旧图中两条较长的外轮廓同属一组教工宿舍，当前用途未核实。'),
    (29, '昭清亭（推定）', 401, 32, 527767779, '小亭位于食堂上方林间。旧图邻近处标有昭清园，尚不能用可读匾额确认亭名。'),
    ('inscription', '正门题石', 316.63, 287.3, None, '右起「廣東金中」。按校方照片校正繁体字与读序，字库轮廓接近刻字，未摹写原书法。'),
    (30, '春涛园', 82, 130, None, '石上竖刻「春濤園」，旁边有日晷、矮墙、球灯与短阶。日晷的具体形制为推绘。参照校友记述，暂放在百步梯上方的红色平台一侧，园界和石刻朝向待考。'),
    (14, '西校区', 46, 462, None, '浅色六层新楼暂作 M 栋候选。北翼临湖一端接较低的折角楼体，暂作 K 栋候选。两处楼号均待核。'),
]
# These close-ups are atlas-only views. Their links use the free
# camera (0), so an unrelated building name never appears on screen.
extra = {
    # Detail plate for the photo comparison in docs/校门与东区.md.
    'court-mural': (332,34.4,150,-.083,.172,9.35,5.84375),
    'inscription': (316.63,8.64,287.3,.03,.155,5.02,3.14),
    'square': (205,44,115,.11,.97,31,20),
    'annex': (70,35,50,-.36,.68,12,8),
    'staff': (116.5,29.8,280.8,2.78,0.338,18.3,11.4375),
    'rao-garden': (325,20.55,222,.267,.327,5.72,3.575),
    'qiao-garden': (375,26.5,223,-2.42,.278,4.96,3.1),
    'west-bend': (151,13,441,.36,.52,20,12.5),
    'west-court': (60,17,473,.3,.755,23,14.375),
}
cameras = {name: dict(x=(x-320)/4.8,y=y/4.8,z=(z-185)/4.8,a=a,e=e,w=w,h=h)
           for name,(x,y,z,a,e,w,h) in extra.items()}
if '--capture' in sys.argv:
    import base64
    sys.path.insert(0,str(base/'tests'))
    from common import browser, listen, serve
    from playwright.sync_api import sync_playwright
    with serve() as url, sync_playwright() as pw:
        engine=browser(pw)
        page=engine.new_page()
        errors=listen(page)
        page.goto(url)
        page.wait_for_function('!!g && !flat')
        for name, cam in cameras.items():
            data=page.evaluate('''o=>{
                g.draw(o,1120,700,1)
                return land.toDataURL('image/webp',.87).split(',')[1]
            }''',cam)
            (out/(name+'.webp')).write_bytes(base64.b64decode(data))
        # Keep the legacy activity.webp link in earlier copies of the index alive.
        (out/'activity.webp').write_bytes((out/'36.webp').read_bytes())
        # A larger orthographic plate keeps the outlines crisp at 3x zoom.
        plate=page.evaluate('''()=>{
            g.draw(scenes[10],3840,2400,1)
            return land.toDataURL('image/webp',.92).split(',')[1]
        }''')
        (out/'plan-zoom.webp').write_bytes(base64.b64decode(plate))
        assert not errors, errors
        engine.close()
def project(x, z):
    return [50 + 100*((x-320)/4.8-plan['x'])/(1.6*height),
            51 + 100*((z-185)/4.8-plan['z'])/height]

items = []
for camera, name, x, z, osm, note in sites:
    v = cameras[camera] if camera in cameras else views[camera]
    pic = camera if camera in cameras else f'{camera:02}'
    assert (out / (pic + '.webp')).is_file()
    pos = project(x, z)
    assert all(1 < k < 99 for k in pos)
    preset = 44 if camera == 'staff' else (0 if camera in cameras else camera)
    params = [preset, 1, *(round(v[field], 6) for field in 'xyzaewh')]
    items.append([name, *[round(k, 3) for k in pos], note, pic,
                  ','.join(map(str, params)), osm])
template = (base / 'src' / 'atlas.html').read_text(encoding='utf8')
(out / 'locations.html').write_text(
    template.replace('/*SITES*/', json.dumps(items, ensure_ascii=False)), encoding='utf8')

# Project the documented historical rings into the same orthographic plate.
# The camera is a context view. One view may contain several nearby blocks.
features = json.loads((base/'docs'/'footprints.json').read_text('utf8'))['features']
table = (base/'docs'/'建筑清单.md').read_text('utf8').splitlines()
rows = [s.split('|') for s in table if s.startswith('| ') and s.split('|')[1].strip().isdigit()]
assert len(features) == len(rows) == len(set(r['way'] for r in features)) == 32
links = {item[4]: item[5] for item in items}
for i,(feature,row) in enumerate(zip(features,rows),1):
    assert int(row[1]) == i and f"[{feature['way']}]" in row[2], row
    feature.update(note=row[3].strip().replace('**',''), group=row[4].strip(),
                   view=links[feature['picture']])
    ring = [project(*pt) for pt in feature['ring']]
    feature['ring'] = [[round(x*14.4,2),round(z*9,2)] for x,z in ring]
template = (base/'src'/'buildings.html').read_text('utf8')
data = json.dumps(features,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')
(out/'buildings.html').write_text(template.replace('/*BUILDINGS*/',data), encoding='utf8')
