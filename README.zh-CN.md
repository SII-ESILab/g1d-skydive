<div align="center">
<h1>G1-D × Skydive</h1>
<p><strong>Skydive × G1-D 操作界面与接入说明。</strong></p>
<p>上海创智学院 · ESI LAB</p>
<p><a href="README.md">English</a> · <strong>简体中文</strong></p>
<p><a href="skills/g1d-skydive/SKILL.md">操作 Skill</a> · <a href="docs/SETUP.zh-CN.md">部署说明</a> · <a href="media/demo.mp4">演示视频</a> · <a href="docs/OBSERVATIONS.zh-CN.md">观察与反思</a></p>
</div>

[![G1-D × Skydive 真机演示](media/banner.jpg)](media/demo.mp4)

把 Skydive 接到可视化控制台上，完成 **导航到桌前 → 扶正横倒杯子 → 抓取红球入杯 → 双臂撤回**。Skydive 根据视频选择和衔接任务技能，机器人后端负责定位、运动规划与执行。

这个仓库围绕“**如何复现这套接入方法**”组织，入口是操作说明、可部署控制台、配置示例和后端接口约定，而不是整个实验工作目录的打包。

## 快速开始

```bash
git clone https://github.com/SII-ESILab/g1d-skydive.git
cd g1d-skydive
python3 scripts/serve.py
# http://127.0.0.1:8020 — 离线预览，Python 3.10+，无需安装依赖
```

接入已经调通的本机机器人后端：

```bash
cp configs/g1d.example.json configs/local.json
# 修改本机后端地址，以及头部／双腕相机地址。
python3 scripts/serve.py --config configs/local.json --live
```

控制台不会在启动时拉起机器人控制器、移动底盘或一键跑完整任务；只有点击可见技能才会向已有后端提交对应请求。本仓库不包含抓取、视觉定位、运动规划或底层控制算法源码；`SKILL.md` 仅是界面使用说明。外部依赖见[部署说明](docs/SETUP.zh-CN.md)，接入其他后端见[接口约定](docs/BACKEND.md)。

## 如何复现

1. 先调通自己 G1-D 的运动、导航、相机与抓放技能，按接口约定连接后端；本机标定与厂商资产在自己的设备上配置。
2. 打开控制台，让负责接入的助手读取 [SKILL.md](skills/g1d-skydive/SKILL.md)，并把[任务提示词](prompts/mobile-manipulation.zh-CN.txt)和控制窗口交给**实际运行的 Skydive 屏幕操作客户端**。
3. Skydive 选择可见技能、查看头部／腕部画面，等待每段结束后继续；放球前使用当前持球图像进行校正。
4. 导出操作回执，复查球是否留杯内。物理执行结果和代理自己的验收判断分别记录。

原始实测使用非官方 **Freefall 0.4.2** 客户端；仓库不分发 Skydive 账号、客户端登录信息或厂商 SDK。读取 Skill 文件本身不会启动 Skydive，也不会安装机器人控制器。

## 目录

```text
skills/g1d-skydive/   界面操作说明与按钮含义，不含算法实现
console/             三路相机、大字技能按钮、固定任务进度
scripts/serve.py     离线预览／已有后端连接入口
configs/             连接配置示例，不包含本机凭证
prompts/             中英文屏幕代理提示词
docs/                部署、接口、观察与反思、素材说明
evidence/take022/    单轮指标、原始提示词与剪辑时间轴
media/               演示视频、小红书封面与机构 Logo
```

## 这一轮实测

| 指标 | 本轮记录 |
|---|---:|
| 首个导航提交至最终动作回执 | 476.17 秒 |
| 抓球尝试 | 1 次 |
| 放球前视觉校正 | 1 次 |
| 执行中人工动作接管 | 0 次 |
| 物理结果 | 球留杯内，杯稳定，双臂撤回 |

这是一轮成功物理执行，不代表统计成功率。代理最后在低分辨率画面中未能确认球留杯内，仍标记失败；完整画面和现场人员确认物理成功。两种判断均保留在[记录](evidence/take022/metrics.json)中。

约89秒短片先展示启动时实际传入的语言任务目标摘要，再以**原速放大呈现 Skydive 的真实鼠标与按钮操作**，随后切回4—5倍速的同步三相机／执行记录。规划等待删节，原始录屏与展示重排分别标注；不添加虚假点击，也不伪造现场输入过程。原始录像本地保留，详见[视频说明](docs/VIDEO.md)。

## 参考与许可

参考了 [RoboTenon Galbot G1](https://github.com/Intelligent-Interaction/RoboTenon/tree/main/extensions/robots/galbot_g1) 的控制台／驱动／Skill 组织、[open-robot-skills](https://github.com/graph-robots/open-robot-skills) 的技能包结构，以及 [SkydivetoLab](https://github.com/HaochengWang23/SkydivetoLab) 的双语入口。它们不构成本项目驱动来源或测试结果背书。

代码采用 [MIT](LICENSE)；机构 Logo、厂商资产和第三方软件保留各自权利，见[素材说明](docs/CREDITS.md)。
