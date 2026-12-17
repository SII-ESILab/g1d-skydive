# Observations from the recorded experiment

The successful physical take used Skydive screen video and task-level buttons, not direct joint prediction. Grasping, localization, planning and low-level control are supplied by the laboratory backend; their implementations are not distributed here.

- **Continuous observation does not make every backend stage fast.** Planning, robot motion, waiting and result verification remain separate sources of wall time.
- **Skill reuse and fresh observation can coexist.** Reuse the successful grasp convention, obtain the current object/robot state and correct held-ball alignment before release.
- **A grasp verdict can cause a failure.** In an earlier trial the ball was already lifted; an empty-grasp verdict led the retry path to change the hand shape, dropping it. The revised workflow preserves the grip when uncertain and checks the wrist view.
- **Withdrawal matters.** Earlier failures included a missed cup opening and fingers hooking the cup. The successful combination used pre-release image alignment and an upward retreat before returning the arm. No single-factor ablation was performed.
- **Physical completion and agent acceptance can disagree.** In take022 the ball remained in the stable upright cup and both arms returned, while the agent's final low-resolution review remained uncertain and marked failure. Keep both observations.

Pre-release alignment and upward withdrawal were invoked through existing backend skills. The experiment used a fixed prepared scene and short-range docking; it does not establish open-environment navigation, generalization or a statistical success rate.

[Chinese detailed notes](OBSERVATIONS.zh-CN.md) · [Trial metrics](../evidence/take022/metrics.json)
