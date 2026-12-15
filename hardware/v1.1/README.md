# v1.1 文件索引

[返回底板首页](../../README.md) · [系统固件与实测](https://github.com/zxinyi467-jpg/stm32-irrigation-environment) · [下载完整复核包](downloads/STM32-Irrigation-v1.1-Review-Pack.zip)

2026-12-15 已下单，实板尚未点亮。复核手册和检测包保留检查时的原始记录，手册中的费用估算早于本次下单。

| 用途 | 文件 |
| --- | --- |
| 编辑原理图和 PCB | [嘉立创 EDA 专业版工程](source/STM32-Irrigation-v1.1.epro2) |
| 核对接口和外形 | [14 页手册](docs/STM32-Irrigation-v1.1-Review.pdf) · 第 6 页针序，第 7 页 1:1 纸样，第 8 页接线。打印后先量两条 50 mm 标尺 |
| 查网络与焊盘 | [PCB 查线工具](viewers/PCB-check.html) · [逐脚表](checks/pin-audit.csv) · [IPC-D-356A 网表](manufacturing/board.356a) |
| 查看装配 | [3D 查看器](viewers/STM32-3D.html) · [49 件 GLB 模型](viewers/Irrigation-49.glb) · [图片目录](images/) |
| 生产图复核 | [Gerber 与钻孔](manufacturing/Gerber-Drill-v1.1.zip) · [板信息](checks/BoardInfo.txt) |
| 核料与坐标 | [原生 BOM](manufacturing/BOM-EDA.xlsx) · [实装清单](manufacturing/BOM-49.csv) · [顶面坐标](manufacturing/CPL-EDA-49.csv) · [不装清单](manufacturing/DNP.csv) |
| 核对规则检查 | [原生结果汇总](checks/ERC-DRC.json) · [完整检测包](checks/ERC-DRC-v1.1.zip) · [独立复核](checks/independent-check.json) |
| 校验下载 | [SHA-256 文件清单](SHA256SUMS.txt) · 完整复核包内另附包内文件清单 |

## 离线查看

下载两个 HTML 文件，分别用近期版本的 Edge 或 Chrome 打开。也可解压完整复核包，打开根目录的同名文件。

| [底板装配](viewers/STM32-3D.html) | [插接模块示意](images/module-view.png) |
| :---: | :---: |
| ![裸底板与代焊器件](images/assembly-view.png) | ![四个插接模块的空间示意](images/module-view.png) |

在 3D 页面选择“显示插接模块”查看占位，实际净空要用到货模块核对。原生 STEP 在完整包内，包含 5 个测试点的库占位。代焊以 49 件清单为准。包内两种坐标表表示同一批位号，任选一种，不能合并。

## 版本与校验

本次公开工程删除了文档头的嘉立创账户资料并替换了客户端标识。发布前逐行比较了工程记录，图元、网络和板框保持一致。公开副本尚未单独在 EDA 中重新导入、复跑 ERC 和 DRC。图片加了来源水印，界面截图已裁去账号、联系方式和订单信息。

- 检测 JSON 中记录的原工程 SHA-256 为 `aac0d9f4109964279143431594ba64b0ab92487f024e172bb4aac93ef0d3f0fe`。
- 公开工程 SHA-256 为 `1a117de6823217e903b993bb285a8dd61afeac161fdf357e564d559730730f99`。
- Gerber、BOM、坐标、原始检测 JSON 和手册与复核时一致。完整包中的图片和校验清单已更新。
