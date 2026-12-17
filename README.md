<div align="center">
<h1>G1-D × Skydive</h1>
<p><strong>A screen-operation interface and integration guide for G1-D.</strong></p>
<p>Shanghai Innovation Institute · ESI LAB</p>
<p><strong>English</strong> · <a href="README.zh-CN.md">简体中文</a></p>
<p><a href="skills/g1d-skydive/SKILL.md">Skill</a> · <a href="docs/SETUP.md">Setup</a> · <a href="media/demo.mp4">Demo</a> · <a href="docs/OBSERVATIONS.md">Findings</a></p>
</div>

[![G1-D × Skydive real-robot demonstration](media/banner.jpg)](media/demo.mp4)

Connect Skydive to a visible robot console: **approach the table → upright a fallen cup → pick and place a red ball into the cup → retreat both arms**. The model observes video and selects existing task skills; the robot backend performs localization, motion planning and execution.

This repository is organized around **reproducing that integration**, rather than distributing an entire lab workspace. Start with the Skill, connect your commissioned G1-D backend, and use the supplied goal prompt.

## Quick start

```bash
git clone https://github.com/SII-ESILab/g1d-skydive.git
cd g1d-skydive
python3 scripts/serve.py
# http://127.0.0.1:8020 — offline preview, Python 3.10+, no dependencies
```

For live use, configure a local bridge that already controls your robot:

```bash
cp configs/g1d.example.json configs/local.json
# Set your local backend URL and head / wrist camera URLs.
python3 scripts/serve.py --config configs/local.json --live
```

The console does **not** start a robot controller, navigate on startup, or run the whole task automatically. An explicit visible skill selection is forwarded to the existing backend. Grasping, perception, motion-planning and low-level control implementations are not distributed. `SKILL.md` contains interface-use instructions only. See [setup](docs/SETUP.md) for its external dependencies and the [backend contract](docs/BACKEND.md) for other implementations.

## Reproduce the workflow

1. Commission your G1-D motion, navigation, cameras and grasp/place skills. Connect them through the backend contract; keep robot-specific calibration on your machine.
2. Open the console and load [the operating Skill](skills/g1d-skydive/SKILL.md) into your integration assistant. Give the **screen-operating Skydive client** the [goal prompt](prompts/mobile-manipulation.en.txt) and the console window.
3. Skydive selects each visible skill, watches head/wrist video and continues after completion. It performs a fresh held-ball alignment before release.
4. Export the console receipts and independently verify the ball remains in the cup. The recorded physical outcome and the agent's verdict are separate fields.

The original take used the unofficial **Freefall 0.4.2** client. Skydive access/client authentication and vendor SDKs are not included. Loading `SKILL.md` alone neither starts Skydive nor installs a robot controller.

## What is included

```text
skills/g1d-skydive/   Written interface-use instructions and button map
console/             Three-camera UI, persistent progress, task skill buttons
scripts/serve.py     Offline preview / existing-backend connector
configs/             Editable connection example, no machine credentials
prompts/             Chinese and English screen-agent goals
docs/                Setup, backend contract, observations and credits
evidence/take022/    One recorded trial: metrics, prompt and editing timeline
media/               Demo, social cover and institution logos
```

## Recorded trial

| Metric | This take |
|---|---:|
| First navigation submission → final motion receipt | 476.17 s |
| Ball pickup attempts | 1 |
| Pre-release visual corrections | 1 |
| Human motion takeover during execution | 0 |
| Physical outcome | Ball in cup, cup stable, arms retreated |

This is one successful physical take, not a success-rate estimate. The agent's final low-resolution review remained uncertain and marked failure; full-resolution footage and the on-site operator confirmed physical success. Both are retained in [the record](evidence/take022/metrics.json).

The approximately 89-second video opens with a summary of the actual language goal passed at startup, then shows **real Skydive cursor/button operations at 1×**, alternating with synchronized camera/log views at 4–5×. Planning/waiting gaps are omitted. Enlarged original UI footage and redesigned camera panels are labeled separately; no synthetic clicks or live typing are invented. Raw recordings are preserved locally. See [editing details](docs/VIDEO.md).

## References and license

The repository layout draws on [RoboTenon Galbot G1](https://github.com/Intelligent-Interaction/RoboTenon/tree/main/extensions/robots/galbot_g1), [open-robot-skills](https://github.com/graph-robots/open-robot-skills) and the bilingual entry of [SkydivetoLab](https://github.com/HaochengWang23/SkydivetoLab). These references do not imply shared drivers or endorsement.

Code: [MIT](LICENSE). Institution logos, vendor assets and third-party software retain their own rights. [Credits](docs/CREDITS.md).
