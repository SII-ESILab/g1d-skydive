# Visible skill map

| Button / module | Backend action | Observe before continuing |
|---|---|---|
| 前进一段 / `forward` | Short current navigation segment | Camera and docking distance |
| 确认停靠 / `dock` | Confirm current dock, no hidden whole-task execution | Backend docked feedback |
| 抓杯并提起 / `cup_pick` | Prepare, approach, grasp and lift prone cup | Cup actually held, module no longer busy |
| 扶正放稳并收左臂 / `cup_upright` | Reorient, settle, release, retreat left arm | Cup upright and stable |
| 抓球并提起 / `ball_pick` | Fresh localization, reused relative grasp and new path | Ball moves with the hand |
| 抓空重试 / `ball_retry` | Re-observe and retry reachable tabletop ball | Not for a held or fallen ball |
| 持球移至杯口 / `ball_transfer` | Carry the held ball above the rim | Ball still held |
| 放球前拍照并校正 / `ball_align` | Fresh image-based horizontal correction | Ball over the opening; not fresh depth sensing |
| 松球、上抬并收右臂 / `ball_release` | Release, move upward, retreat | Ball remains in cup; cup stable |

The console's persistent progress bar is a display of backend state. It does not independently certify a successful grasp or placement.
