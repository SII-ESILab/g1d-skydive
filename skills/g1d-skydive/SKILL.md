---
name: g1d-skydive
description: Connect a Skydive screen-operating client to the G1-D skill console and reproduce navigation, cup righting and ball-into-cup task sequencing using an existing robot backend.
---

# G1-D × Skydive

This file documents interface use and task sequencing only. It does not contain or distribute the laboratory’s grasping, perception, planning or robot-control algorithms.

Use this skill for deploying the visible control workflow or running that task with an already commissioned G1-D backend. The integration assistant handles setup; Skydive receives the screen stream and goal and selects visible controls.

## Connect

Locate the `g1d-skydive` checkout. Run `python3 scripts/serve.py` for offline preview. For the existing robot backend, configure `configs/local.json`, then use `python3 scripts/serve.py --config configs/local.json --live`. Setup and external hardware requirements are documented in the checkout's `docs/SETUP.md`; robot algorithms and the WLA backend implementation are not distributed.

Open the console at `http://127.0.0.1:8020` in the screen client's captured window. Give Skydive the task goal in `prompts/mobile-manipulation.en.txt` or `.zh-CN.txt`. The recorded client was unofficial Freefall0.4.2; this bundle does not provide service authentication.

## Operate

1. Approach in visible short segments and confirm docking before cup manipulation.
2. Select cup pickup; after completion inspect that it is held. Then upright, settle, release and retreat the left arm.
3. Pick the red ball and inspect head and right-wrist video. A ball hanging below the fingers may be held correctly. When uncertain, retain the grip and inspect another view. Retry only after clearly seeing an empty hand and the ball independently supported on the reachable table; a fallen ball requires scene reset.
4. Move the held ball above the cup. Invoke pre-release image alignment, wait, then inspect alignment; repeat correction if visibly needed. Do not release merely because the transfer receipt succeeded.
5. Release through the existing skill that raises the empty hand before retreat. Verify ball retention, cup stability and empty arms after completion.

Wait while a skill is busy; do not duplicate its submission. Actual contact/fault feedback is handled through the commissioned backend's stop/hold behavior. The [control map](references/controls.md) defines button meanings and observations.

## Report

Save original streams and exported receipts. Distinguish physical outcome, agent verdict, preparation, execution, waiting, retries and human motion takeover. Do not represent a presentation reflow as an untouched UI recording or a trajectory receipt as physical success.
