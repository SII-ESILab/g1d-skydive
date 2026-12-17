# 安装与复现

[English](SETUP.md) · [简体中文](SETUP.zh-CN.md)

## 1. 先看界面

Python 3.10+，在仓库根目录执行 `python3 scripts/serve.py`，打开 `http://127.0.0.1:8020`。不需要 pip、GPU、URDF 或机器人连接。头部区域显示明确标注的最终定格，腕部显示待接入；离线模式拒绝动作请求。

## 2. 接入自己的 G1-D

复制 `configs/g1d.example.json` 为 `configs/local.json`，设置已有本机服务的 `backend_url` 和三路相机 URL（MJPEG 或图片流）。运行：

```bash
python3 scripts/serve.py --config configs/local.json --live
```

连接层使用[后端接口约定](BACKEND.md)，不持有电机发布器，也不会再启动一个 resident。使用其他 G1-D 控制栈时，在自己的本机桥接中实现这些接口即可。

本仓库仅提供操作界面、连接配置、接口约定和文字使用说明，不提供实验室的抓取、视觉定位、运动规划与底层控制算法源码。`skills/` 目录里的文件是操作说明，不是这些技能的算法实现。

你需要自行准备已调通的机器人后端，包括导航、相机、标定、抓放与控制能力，再按照接口约定连接本界面。本仓库本身不能驱动一台未配置这些能力的机器人完成演示。

## 3. 交给 Skydive

使用自己有访问权限的 Skydive 屏幕操作客户端。原轮次使用非官方 Freefall 0.4.2。选中 `http://127.0.0.1:8020` 的浏览器窗口，把 `prompts/mobile-manipulation.zh-CN.txt` 作为任务目标，通过客户端自身界面／命令配置屏幕采集与录制。

接入助手读取 `skills/g1d-skydive/SKILL.md`；Skydive 服务接收屏幕流和目标，通过可见按钮选择技能。不要把其他代理代为决策、下发动作的时间混称为 Skydive 自主执行。

## 4. 保存结果

手机拍第三视角，同时录头部／腕部。`/api/export` 导出请求与回执，后端日志保留动作结束时间。最后分别核对杯稳定、球留杯内和空手收臂；报告区分准备、执行、等待、重试、人工介入。

## 本地检查

```bash
python3 -m unittest discover -s tests
node --check console/app.js
```

测试使用本机假后端，不导入机器人 SDK 或发送真机动作。重组后的界面／连接层只做离线验证；原成功轮次早于本次展示重排。
