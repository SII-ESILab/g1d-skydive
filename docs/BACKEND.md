# Local backend contract

The browser console is a small client of an already commissioned controller. `scripts/serve.py` forwards only the endpoints below; it never starts arm/base publishers.

| Request | Backend behavior |
|---|---|
| `GET /api/state` | Return a fresh snapshot and an ephemeral `token` |
| `POST /api/module` | Accept `{ "module": "cup_pick" }`, validate the current robot/task state, return a submission receipt |
| `POST /api/stop` | Request the backend's exercised stop/hold behavior, retaining a held object |

POSTs use `X-Console-Token` from the backend's current state. The public console has a separate ephemeral token; the backend token is not sent to its frontend. The configured backend must be on loopback.

Minimal state:

```json
{
  "token": "ephemeral-local-value",
  "busy": false,
  "navigation": {
    "stage": "ball_alignment_review",
    "docked": true,
    "active_action": "ball_align",
    "message": "Alignment completed; inspect ball over rim"
  }
}
```

State/phase labels must reflect actual backend feedback; a receipt alone does not certify physical success. Use `navigation.busy` or top-level `busy` while a module is still running. Camera URLs are configured independently and should keep streaming while requests are pending.

Supported modules: `forward`, `turn_left`, `turn_right`, `dock`, `cup_pick`, `cup_upright`, `ball_pick`, `ball_retry`, `ball_transfer`, `ball_align`, `ball_release`. The shipped screen has the straight-approach task controls; turn support is an adapter capability and is not used in the take022 goal.

For the precise skill meanings, read [the button map](../skills/g1d-skydive/references/controls.md). The backend is responsible for state transitions, current calibration, single ownership, motion validation and physical fault handling; this connector does not replace those controller responsibilities.
