# PCB 双层结构板｜OLED 显示与 Flash 存储

**原理图与双层布线 · Altium Designer · I²C · SPI · W25Q64JV**

为 [STM32 智能灌溉与环境监测系统](https://github.com/zxinyi467-jpg/stm32-irrigation-environment) 设计一块双层接口板，集中连接 OLED 与外部 Flash，使用排针作为测量点。

[下载可编辑板图](EnvIO.PcbDoc) · [物料表](BOM.csv) · [引脚与网络表](pins.csv) · [最终 AD 检查报告](EnvIO.drc)

![由板文件生成的顶视图，红色为顶层铜线，蓝色为底层铜线](preview.svg)

板框 40 × 30 mm，9 个元件、32 个焊盘、9 个过孔、10 个网络。板图由脚本辅助生成，使用 Altium Designer Enterprise 25.0.2 在本机加载并执行 DRC。首轮 4 处违例，调整过孔和丝印后复检为 0，未豁免。此版本为 PCB 布线练习，未完成独立原理图、ERC、打样或上电验证。

## 系统功能与通信接口

J1 接 STM32F103C8T6 开发板，J2 接 OLED。板上 Flash 保存启停阈值和运行日志。接口采用 3.3 V 逻辑，以下为默认映射下的设计分配。

|J1 脚位|网络|连接目标|
|---|---|---|
|1、2|3V3、GND|电源与公共地|
|3、4|PB6、PB7|OLED SCL、SDA|
|5|PA4|Flash /CS|
|6|PA5|Flash CLK|
|7|PA6|Flash DO / MISO|
|8|PA7|Flash DI / MOSI|

## 设计与验证

- [电路连接和双层板布局步骤](layout.md)
- [上电前后检查清单](checks.md)

重点核对 OLED 排针方向、I²C 上拉和 Flash 片选默认电平。先检查电气规则与板级间距，再验证各接口。实测后记录板卡版本、输入条件及测量结果。
