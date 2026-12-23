# 山上见 · 汕头市金山中学

[离线打开](dist/index.html) · [同机位修订对照](previews/compare/index.html) · [实拍复核与位置判断](docs/实拍复核.md) · [逐项出处](docs/取景与证据.md) · [测试记录](docs/验收记录.md)

![礐石本部与西校区](previews/desktop.png)

这是基于山地台地、校园照片和航拍片段创作的**校园艺术示意**。保留本部的入门方向，补入已建成状态的西校区和山海背景。22 个机位可自由接管，21 站导览最后返回全景。没有测量底图，不能用于导航。西区的天井、实验楼的立面、食堂的分界、天梯走向和各处高度仍含推定。

## 这一版改了什么

- 沿着[近期航拍](docs/近期航拍.md)从临水红顶小楼看到高层宿舍，重建了[西校区](docs/西校区与山海.md)临水弯道和折翼外廊。
- 用主球场、礼堂、前阶和帆形雕塑辨认出三教。把一教移到体艺馆一侧的独立球场，补了二教后翼、实验楼、守素亭和两处食堂。详见[教学楼与食堂](docs/教学楼.md)。
- 从[观海平台](previews/17.webp)看红色镂空雕塑、白色弧顶和内海湾。打开[临湾鸟瞰](previews/21.webp)，从相反方向看整座校园。

![从观海平台看向内海湾](previews/17.webp)

## 直接浏览

双击 `dist/index.html`，不用安装依赖。当前版本把模型、环境遮蔽数据、图标、脚本与 22 张回退图都放在这一个文件里。有 WebGL 2 和 DecompressionStream 时显示三维画面，缺少支持时显示可切换的预渲染图。通过 localhost 或 HTTPS 打开并成功缓存后，支持断网刷新。

- 单指或鼠标左键拖动环绕，双指或滚轮缩放，双指同向拖动、右键或 Shift 拖动平移。点击楼体、地标或“全部机位”可聚焦。地标只在全景、临湾鸟瞰、远眺和俯视出现。
- “上山导览”可暂停、前后跳站、继续或退出，拖动或缩放直接接管。跟随系统减少动态效果的偏好。点击右侧复位按钮或按 0 回到全景。1–9 切换常用视角，方向键旋转，M 打开俯视，空格在画布模式控制播放。
- 俯视可叠合 2017 年图集中的手绘轮廓。只用于比较相对位置。入口朝图幅下方，方向没有经过地理校准。
- 相机导出不含界面与标注的画面。在线分享复制带 `#v3/` 的视角链接，本地文件显示可粘贴到地址末尾的视角代码。沿用第二版编号 0–10 并接受 `#v2/`，渲染透视已经改变。旧版没有后端，链接不会自动上传文件。

## PowerShell 复现

以下命令从仓库根目录运行。保留现有 GLB 与预渲染图时，只需 Python 3.12 和 Node.js 22 或更高版本即可构建。自带测试服务器只提供 dist 下的两个公开资源。按 Ctrl+C 停止。

```powershell
Set-Location -LiteralPath 'F:\stjz\150'
python src/build.py
python src/check.py
node --check src/renderer.js
node --check src/control.js
node --check src/worker.js
node tests/frames.cjs
node tests/render.cjs
python tests/common.py
```

然后打开 [http://127.0.0.1:8177/stjz/](http://127.0.0.1:8177/stjz/)。不想启动服务可运行 `Start-Process -FilePath (Resolve-Path -LiteralPath '.\dist\index.html').Path`。

### 修改场景与复拍

以 `src/model.py` 为可再生成的主版本。模型命令会覆盖同名 GLB，Blender 命令会重写 .blend，手工修改请另存。使用本机 Noto Serif SC 可变字体，或把路径换成 NotoSerifCJK-Bold.ttc，需支持简体字形。下列复拍及回归使用本机 Chrome 与 Python Playwright。首次生成需先构建可渲染的三维页，再将复拍图嵌入终版。

```powershell
$env:PYTHONUTF8 = '1'
python -m pip install -r requirements.txt
python src/model.py 'C:\Windows\Fonts\NotoSerifSC-VF.ttf'
python tests/mesh.py
python tests/landmarks.py
python src/build.py
python tests/capture.py
python src/build.py
python src/check.py
node tests/frames.cjs
node tests/render.cjs
python tests/browser.py
python tests/views.py
python tests/tour.py
python tests/catalog.py
python src/package.py
```

重拍修订对照时，在运行 catalog.py 前执行 `python tests/compare.py`。脚本校验本地缓存，找不到时从本地 Git 历史读取 `9bd7d30:stjz.glb`。只有工程压缩包时，可以保留已附的对照图，或运行 `python tests/compare.py D:\models\previous.glb` 指定对照模型。对照输出与正式网页分离。回归缓存和截图写入 work，不对外发布。

### Blender

已附带 [stjz.blend](stjz.blend) 和 [stjz.glb](stjz.glb)。Blender 场景将建筑、园地和远景分成三个集合，并配置相机和太阳灯。重建可用 Blender 4.5 的 `blender -b --python-exit-code 1 -P src/blender_scene.py`，或在独立的 Python 3.11 环境中使用 bpy。本机采用后者。

```powershell
uv venv work/bpy --python 3.11
uv pip install --python work/bpy/Scripts/python.exe bpy==4.5.9 "numpy<2"
$env:BLENDER_USER_RESOURCES = Join-Path (Resolve-Path .) 'work/bpy-profile'
.\work\bpy\Scripts\python.exe src/blender_scene.py
```

网页加载脚本生成的非索引三角网格及线性顶点色。Blender 内的手改场景不会反写生成器。更换为通用导出器前需同步处理索引、节点变换、属性布局及分组编号。WebGL 的色调和雾效由网页实现，Blender 物理渲染会有差异。

## 仓库结构

| 路径 | 用途 |
|---|---|
| src/model.py、academy.py、upper.py | 地形、校门、天梯、图书馆、广场、七一楼、三教群和礼堂 |
| src/ridge.py | 体艺馆、观海平台、实验楼、守素亭与连接步道 |
| src/courts.py、sports.py、context.py | 桥与球场、田径场、西区宿舍、教师公寓、山海与城市 |
| src/renderer.js、control.js、site.css、template.html | WebGL 2、机位、拾取、导览、手势和页面 |
| src/shade.cjs、build.py、worker.js | 离线计算环境遮蔽、GZip 合包、同路径缓存 |
| tests、src/check.py | 结构、相机净空、资源、桌面及移动端交互测试 |
| previews | 22 个无控件机位、四时光线、移动端截图与前后对照 |
| docs | 取景证据、分项判断、模型限制及实测记录 |

## GitHub Pages

仓库为 [Nu0TXer/stjz](https://github.com/Nu0TXer/stjz)，默认分支为 `main`。预留的 Pages 地址为 `https://nu0txer.github.io/stjz/`，首次推送未启用 Pages。纯静态页面使用相对路径，无需 Vite、API、CDN 或服务器端逻辑。

若将来获得发布授权，在 Settings → Pages 的 Source 选择 GitHub Actions。普通 main 推送和拉取请求只执行检查。要部署，在 Actions 中选择 Campus checks and manual Pages release，对 main 手动运行。工作流只上传 dist。也可解开静态包，把 index.html 和 sw.js 一同放在站点目录下。更改网页后重跑构建以更新缓存版本。

只准备网页时使用静态包。完整项目包另含源码和参考链接，不含实拍原件、原始交接文件、临时环境或本地测试缓存。请参阅[素材说明](CREDITS.md)。
