# STM32 智能灌溉扩展底板 · v1.1

把面包板上的土壤采集、温湿度监测和水泵控制电路整理到一块双层 PCB 上。STM32F103C8T6 蓝板可以拔下调试，DHT11、OLED 和 ESP-01S 直接插接，土壤探头和继电器通过线束连接。

**2026-12-15 已下单，实物在途，尚未点亮。** 5 片中 2 片代焊、3 片裸板。原理图 ERC、PCB DRC 和未布线数均为 0。

[嘉立创工程](hardware/v1.1/source/STM32-Irrigation-v1.1.epro2) · [14 页复核手册](hardware/v1.1/docs/STM32-Irrigation-v1.1-Review.pdf) · [完整复核包](hardware/v1.1/downloads/STM32-Irrigation-v1.1-Review-Pack.zip) · [文件索引](hardware/v1.1/) · [配套固件与台架实测](https://github.com/zxinyi467-jpg/stm32-irrigation-environment)

<p align="center">
  <a href="hardware/v1.1/images/overview.jpg"><img src="hardware/v1.1/images/overview.jpg" width="640" alt="蓝色双层底板三维渲染，左侧是蓝板排母，右侧是电源和负载端子"></a><br>
  <sub>底板装配渲染 · 49 件代焊器件 · 未装入可插拔模块</sub>
</p>

## 原理图与双层布线

**嘉立创 EDA 专业版** · 98.0 × 86.0 mm · 双层 · 1.6 mm · 蓝色阻焊 · OSP

[![原理图，分区展示蓝板、Flash、无线、电源与负载接口](hardware/v1.1/images/schematic-editor.png)](hardware/v1.1/images/schematic-HD.png)

**双层布线** · 下图均从元件面观察，便于对照同一位置。另可查看 [PCB 编辑器截图](hardware/v1.1/images/pcb-editor.png)、[板正面](hardware/v1.1/images/pcb-Top.png) 和 [翻转后的背面](hardware/v1.1/images/pcb-Bottom.png)。

| 顶层铜 · 红色 | 底层铜 · 蓝色 |
| :---: | :---: |
| [![嘉立创顶层布线](hardware/v1.1/images/EDA-Top.png)](hardware/v1.1/images/EDA-Top.png) | [![嘉立创底层布线](hardware/v1.1/images/EDA-Bottom.png)](hardware/v1.1/images/EDA-Bottom.png) |

## 插座与供电

蓝板 USB 朝左，右侧留出 SWD 调试空间。板边的 J8 接入一路 5 V 电源，经自恢复保险丝和反接保护后分配给各支路。AMS1117-3.3 单独给外设供电，外设与蓝板共地，两路 3.3 V 输出不并联。

| 接口 | 信号 | 设计用途 |
| --- | --- | --- |
| J1、J2 | 2 × 20 针，排距 15.24 mm | STM32F103C8T6 蓝板插座 |
| J3、J4 | PA0、PB1 | 土壤模拟量采集、DHT11 单总线 |
| J6 | PB6 / PB7 | OLED 时钟、数据，针序为 GND、3V3、SCL、SDA |
| J7 | PA9 → RX，PA10 ← TX | ESP-01S 串口，天线朝板外 |
| U2 | PA4–PA7 | W25Q64JV SPI Flash，预留参数与日志存储 |
| J5、J10、J9 | PB0 → AHCT 缓冲 → 外接继电器 | 高电平触发，常开触点控制直流水泵，泵端有续流二极管 |

## 看装配，查连接

| 查看模块位置 | 追踪一个信号 |
| :--- | :--- |
| [![装配预览，蓝板、DHT11、OLED、ESP-01S 的占位示意](hardware/v1.1/images/module-view.png)](hardware/v1.1/images/module-view.png) | [![查线工具中 PB1_DHT 连接到温湿度插座及上拉电阻](hardware/v1.1/images/net-view.png)](hardware/v1.1/images/net-view.png) |
| [下载 3D 查看器](hardware/v1.1/viewers/STM32-3D.html) · 旋转板子，切换插接模块，查看天线朝向和端子位置。 | [下载 PCB 查线工具](hardware/v1.1/viewers/PCB-check.html) · 搜索位号或点选焊盘，例如从 J4 的 DAT 脚追踪到 PB1。 |

点击图片放大。交互工具可从 GitHub 文件页选择 **Download raw file**，保存 HTML 后用浏览器离线打开。两份工具也在完整复核包根目录。插接模块按外形估算，实际高度与间隙待复核。

## 设计检查与打样

[装配 BOM](hardware/v1.1/manufacturing/BOM-49.csv) · [EDA 原始 BOM](hardware/v1.1/manufacturing/BOM-EDA.xlsx) · [贴装坐标](hardware/v1.1/manufacturing/CPL-EDA-49.csv) · [Gerber 与钻孔](hardware/v1.1/manufacturing/Gerber-Drill-v1.1.zip) · [全部图片](hardware/v1.1/images/)

**31 个网络全部布通。** 165 个电气焊盘中，140 个接入网络，另外 25 个为蓝板预留脚和跳帽停放脚。4 个安装孔单独统计。按生产铜层复算，未发现断路或异网短接。

[![原生检查数据汇总，ERC、DRC、未布线及重叠均为零](hardware/v1.1/images/ERC-DRC.png)](hardware/v1.1/checks/ERC-DRC.json)

上图由嘉立创 API 返回值整理。[逐脚核对表](hardware/v1.1/checks/pin-audit.csv) · [板信息](hardware/v1.1/checks/BoardInfo.txt) · [检查记录包](hardware/v1.1/checks/ERC-DRC-v1.1.zip)

本次选用经济型顶面装配，**2 片 SMT 费用共 ¥291.27**，含插件代焊。每片计划装 37 件贴片和 12 件插件。TP1–TP5 只留孔。复核手册记录下单前的设计与试算，订单进度以本节为准。

<details>
<summary>查看 SMT 核料界面、嘉立创 3D 预览和端子方向</summary>

下单前的核料界面，显示顶面装配配置及位号分布。

![SMT 顶层核料与板图预览](hardware/v1.1/images/smt-preview.png)

| 嘉立创装配预览 | 接线端子侧视 |
| :---: | :---: |
| ![嘉立创三维预览](hardware/v1.1/images/EDA-3D.png) | ![电源、继电器与水泵接线端子](hardware/v1.1/images/board-ends.png) |

</details>

## 实测进度

[面包板原型](https://github.com/zxinyi467-jpg/stm32-irrigation-environment/blob/main/docs/irrigation.md)已验证本地灌溉闭环。探头在空气中和入水时的 ADC 参考值分别为 3370 和 1947。相对湿度 ≤30% 开泵、≥45% 停泵，中间保持上次状态。DHT11 当次读数为 15 °C、46% RH。OLED 显示待验证，ESP8266 联网开发中。

**v1.1 首板待验证。** 到货后先核对插座方向、针序和电源，再测试泵启动压降、稳压器温升及各外设通信。实物照片和点亮记录待补充。

---

张鑫溢 · 武汉华夏理工学院　｜　[早期 Altium 双层接口板练习](archive/altium/AD-README.md)
