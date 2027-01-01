# 素材与使用说明

**项目贡献者**　[Nu0TXer](https://github.com/Nu0TXer) 与 [OpenAI Codex](https://openai.com/codex/)（AI 编程助手）。[查看分工](README.md#贡献者)

## 许可范围

《海关顶41号》由 Nu0TXer 发起并维护。欢迎校友、师生和开发者一起参与建模、校园考证和交互设计，来信请寄 [3851388433@qq.com](mailto:3851388433@qq.com)。

本项目分别授权软件与原创内容。以下许可仅适用于项目方有权授权的部分，第三方材料保留原有权利。

| 内容 | 适用许可 |
| --- | --- |
| 自有软件，包括网页渲染、交互、模型生成算法、构建工具和测试程序 | [GNU GPL 第 3 版](LICENSE)（`GPL-3.0-only`）。允许商用，分发受许可软件或其修改版本时须按 GPL 第 3 版保留声明并提供相应源码。 |
| 自有三维模型、原创几何造型、场景美术、渲染截图、演示图及原创文档 | [CC BY-NC-SA 4.0](LICENSES/CC-BY-NC-SA-4.0.txt)（[中文说明](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.zh-hans)）。允许非商业使用。分享时请适当署名并附许可链接，标明修改，分享改编作品须以相同方式许可。商业使用需另获许可，法定例外除外。 |
| OpenStreetMap 数据摘录和受其约束的衍生数据库 | © OpenStreetMap 贡献者，适用 [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/)。包括历史轮廓及分散在源码、测试、图集中的相应地图数据，单独沿用原许可。 |

`stjz.glb` 与 `stjz.blend` 中的原创模型、`previews/` 中的原创画面及 `docs/` 中的原创内容均按上表区分。程序化建模脚本、离线网页及图集会把程序和内容放在同一个文件中。软件部分按 GPL 第 3 版授权，嵌入的模型、图片、地图数据各自保留许可。非商业条件只针对上表中的自有创作内容，不限制 GPL 软件或 ODbL 数据的商业使用。

**署名示例**　[《海关顶41号》](https://github.com/Nu0TXer/stjz) · Nu0TXer，使用 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)。地图数据 © [OpenStreetMap 贡献者](https://www.openstreetmap.org/copyright)。如有修改，请一并说明。

项目源码、地图摘录和生成脚本可在[仓库](https://github.com/Nu0TXer/stjz)取得。使用转载资料、第三方作品或其可识别元素前，请另行核实原作者权利，包括观海平台雕塑等校园艺术品。本项目的署名不代表校方或原作者背书。

## 资料来源

《海关顶41号》取名自[汕头市金山中学礐石本部的校址](https://www.shantou.gov.cn/cnst/ztzl/ggqsydw/jiaoyu/stsjszx/)。本作以原有的礐石本部第二版建模工程为基础修订，属于校园艺术示意。街景、建筑、树木、水景、山坡、海湾、城市背景和站内图标均由代码绘制。模型没有引用远程网格或实拍贴图。源工程提供的旧图轮廓、部分建筑网格生成逻辑及深度光栅化算法继续使用。

门石、国英楼、二教、体艺馆和图书馆等处的字形使用 [Noto Serif SC](https://github.com/notofonts/noto-cjk) 的本地字体生成轮廓，字体采用 SIL Open Font License。项目不附字体文件。观海平台的双线“金中”为本项目重绘的空间线架，原作出处与作者见[实拍复核](docs/实拍复核.md)。外部资料的著作权属于原作者，仅用于参考，详见[逐项出处](docs/取景与证据.md)。

方位核对采用 © [OpenStreetMap 贡献者](https://www.openstreetmap.org/copyright) 的地图资料。[ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) 适用于该来源的数据库及本项目[历史轮廓](docs/footprints.json)、山路、宿舍、水池、车库生成器与复核脚本中的地图摘录数据。手绘图坐标和代码生成的校舍为艺术示意，没有在模型、贴图或网页中嵌入地图瓦片。

西校区相对朝向还对照了 Esri World Imagery 的局部影像，核对时标注为 Vantor Vivid Advanced Shantou，影像日期为 2025 年 6 月 10 日。[东区五栋宿舍的屋面](docs/校门与东区.md)在两个取样点的图层日期也为 2025 年 6 月 10 日。其他未核准的北侧图块不沿用这个日期。新版对照了校门车行桥、上游水塘和近岸的 2025 年 6 月图层记录，[山海与水岸](docs/山海与水岸.md)列出分处查询及地图路径编号。影像只作目视参照。[园名石与山路的照片、地图和文字来源](docs/山路与高差.md)另列。详见[建筑清单](docs/建筑清单.md)。参见[西区来源和判读限制](docs/西校区与山海.md)与[全校位置复核](docs/空间复核.md)。

[从体艺馆到西区内院](docs/从体艺馆到西区内院.md)记录校方军训及创造节组图、校园实拍、礐石航拍和旧图步道节点。守素亭旁题石的部分文字据[学校公布的校训](https://www.stjszx.net/Column/Details/1/11)补齐。

[从校门到白帆台阶](docs/从校门到白帆台阶.md)列出 2025 年校方护考组图、2026 年两组招生实拍、塔山航拍与远眺视频的链接和取景时间点。九组对照图均由项目模型渲染，未将校方照片、视频画面或地图瓦片作为模型贴图。

[沿山路，走到看台](docs/沿山路到看台.md)列出图书馆、实验楼、七一广场、体艺馆前场、运动场及西区林坡的图源。对照页的画面均由模型生成。2025 年 2 月礐石航拍按拍摄日期标注，2026 年 9 月校园实拍按发布日期标注，两者均提供视频时间点。

2026 年 12 月复核运动场时参看了 [Esri World Imagery 来源图层](https://services.arcgisonline.com/arcgis/rest/services/World_Imagery/MapServer/4)所列的 Vantor 影像、[学校第三十一届创造节图文](https://mp.weixin.qq.com/s/Cn3_Yql3sqF4C66CsBhWFA)、[塔山航拍](https://www.bilibili.com/video/BV1ismtBdE7L/?t=263)与[礐石航拍](https://www.bilibili.com/video/BV1p4xt6UEmx/?t=54)。[运动场与影像](docs/运动场与影像.md)分列影像日期、场地反馈和模型推定。九组对照均用工程模型渲染，未收录现场照片、在线地图或视频帧。

[守素亭、图书馆和观海平台复核](docs/球场到守素亭.md)另参照[学校 2025 年护考报道](https://mp.weixin.qq.com/s/bZ3r8hjYoD-xw9dqpO-sZg)、[2026 年创造节图集](https://mp.weixin.qq.com/s/Cn3_Yql3sqF4C66CsBhWFA)与[2026 年 9 月发布的校园视频](https://www.bilibili.com/video/BV1FrYR6zEjN/)。五组对照图由本项目渲染。

三教靠一二九楼一侧的[二楼单杠平台](docs/公告栏与单双杠.md)参照现场提供的照片和位置说明绘制。照片拍摄日期未核实，原图未收入工程或发布包。

本作品为校友视角的独立创作，未使用学校官方徽标，不代表校方发布。
