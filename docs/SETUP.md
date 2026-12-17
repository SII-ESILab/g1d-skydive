# Setup / installation

[English](SETUP.md) · [简体中文](SETUP.zh-CN.md)

## 1. Preview

Use Python 3.10+ and run `python3 scripts/serve.py` from the repository root. No pip installation, GPU, URDF or robot connection is needed. The initial head image is a labeled final still; wrist placeholders are shown until streams are connected. Motion requests are rejected in preview mode.

## 2. Connect a commissioned G1-D backend

Copy `configs/g1d.example.json` to `configs/local.json`. Set `backend_url` to an existing loopback service and set three camera URLs (MJPEG or image streams). Start with `python3 scripts/serve.py --config configs/local.json --live`.

The connection layer expects the [backend contract](BACKEND.md). It neither owns motor publication nor starts another resident. For a different controller, implement the small contract in your own local bridge.

This repository distributes the console, connection configuration, backend contract and written usage instructions only. Laboratory grasping, perception, motion-planning and low-level control algorithms are not included. Files under `skills/` describe interface use; they are not implementations of robot skills.

Supply your own commissioned backend for navigation, cameras, calibration, grasp/place and control, then connect it using the interface contract. This repository alone cannot reproduce the physical task on an uncommissioned robot.

## 3. Run Skydive

Use your authorized Skydive screen-operating client. In the recorded experiment this was the unofficial Freefall 0.4.2 client. Select the browser window at `http://127.0.0.1:8020`, provide `prompts/mobile-manipulation.en.txt`, and allow it to operate the visible skill buttons. Configure client screen capture/recording through that client's normal UI/CLI; no client credentials are stored here.

The integration assistant reads `skills/g1d-skydive/SKILL.md`; the Skydive service receives the goal and screen stream. Do not substitute another agent's decisions while describing the run as Skydive execution.

## 4. Capture evidence

Record the third-person phone view and the head/wrist streams. Export `/api/export` for submissions/receipts; keep backend logs for completion timestamps. Verify cup stability, ball retention and empty-arm retreat after the last action. Separate setup, execution, waiting, retries and human interventions in the report.

## Local checks

```bash
python3 -m unittest discover -s tests
node --check console/app.js
```

Tests use a local fake backend and never import the robot SDK or issue physical actions. The reorganized interface/connector is checked offline; the original take predates the presentation reflow.
