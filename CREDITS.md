# 素材与使用说明

**项目贡献者**　[Nu0TXer](https://github.com/Nu0TXer) 与 [OpenAI Codex](https://openai.com/codex/)（AI 编程助手）。[查看分工](README.md#贡献者)

《海关顶41号》取名自[汕头市金山中学礐石本部的校址](https://www.shantou.gov.cn/cnst/ztzl/ggqsydw/jiaoyu/stsjszx/)。本作以原有的礐石本部第二版建模工程为基础修订，属于校园艺术示意。街景、建筑、树木、水景、山坡、海湾、城市背景和站内图标均由代码绘制。模型没有引用远程网格或实拍贴图。源工程提供的旧图轮廓、部分建筑网格生成逻辑及深度光栅化算法继续使用。

门石、国英楼、二教、体艺馆和图书馆等处的字形使用 [Noto Serif SC](https://github.com/notofonts/noto-cjk) 的本地字体生成轮廓，字体采用 SIL Open Font License。项目不附字体文件。观海平台的双线“金中”为本项目重绘的空间线架，原作出处与作者见[实拍复核](docs/实拍复核.md)。外部资料的著作权属于原作者，仅用于参考，详见[逐项出处](docs/取景与证据.md)。

方位核对采用 © [OpenStreetMap 贡献者](https://www.openstreetmap.org/copyright) 的地图资料。[ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) 适用于该来源的数据库及本项目[历史轮廓](docs/footprints.json)、山路、宿舍、水池、车库生成器与复核脚本中的地图摘录数据。手绘图坐标和代码生成的校舍为艺术示意，没有在模型、贴图或网页中嵌入地图瓦片。

西校区相对朝向还对照了 Esri World Imagery 的局部影像，核对时标注为 Vantor Vivid Advanced Shantou，影像日期为 2025 年 6 月 10 日。东区与北侧另取局部影像辨认屋面，未核准这几处的拍摄日期。新版对照了校门车行桥、上游水塘和近岸的 2025 年 6 月图层记录，[山海与水岸](docs/山海与水岸.md)列出分处查询及地图路径编号。影像只作目视参照。[园名石与山路的照片、地图和文字来源](docs/山路与高差.md)另列。详见[建筑清单](docs/建筑清单.md)。参见[西区来源和判读限制](docs/西校区与山海.md)与[全校位置复核](docs/空间复核.md)。

2026 年 12 月复核运动场时参看了 [Esri World Imagery 来源图层](https://services.arcgisonline.com/arcgis/rest/services/World_Imagery/MapServer/4)所列的 Vantor 影像、[学校第三十一届创造节图文](https://mp.weixin.qq.com/s/Cn3_Yql3sqF4C66CsBhWFA)、[塔山航拍](https://www.bilibili.com/video/BV1ismtBdE7L/?t=263)与[礐石航拍](https://www.bilibili.com/video/BV1p4xt6UEmx/?t=54)。[运动场与影像](docs/运动场与影像.md)分列影像日期、场地反馈和模型推定。九组对照均用工程模型渲染，未收录现场照片、在线地图或视频帧。

[守素亭、图书馆和观海平台复核](docs/球场到守素亭.md)另参照[学校 2025 年护考报道](https://mp.weixin.qq.com/s/bZ3r8hjYoD-xw9dqpO-sZg)、[2026 年创造节图集](https://mp.weixin.qq.com/s/Cn3_Yql3sqF4C66CsBhWFA)与[2026 年 9 月发布的校园视频](https://www.bilibili.com/video/BV1FrYR6zEjN/)。五组对照图由本项目渲染。

三教靠一二九楼一侧的[二楼单杠平台](docs/公告栏与单双杠.md)参照现场提供的照片和位置说明绘制。照片拍摄日期未核实，原图未收入工程或发布包。

本作品为校友视角的独立创作，未使用学校官方徽标，不代表校方发布。项目未擅自对用户原有作品指定开源许可。正式公开仓库前，由权利人决定代码、模型和预览的许可范围。
