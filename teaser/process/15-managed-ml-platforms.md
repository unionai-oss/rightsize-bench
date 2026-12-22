# Round 15: Vertex AI, Azure ML and Databricks are supported

## Request

Show Vertex AI, Azure ML and Databricks as supported on the platforms shot, not planned.

## Why the change is honest

Round 13 marked the three as planned because the rightsizer spec listed them for a later
milestone. rightsizer has since added them (unionai-oss/rightsizer#11, "add Vertex AI,
Azure ML, and Databricks support"): `rsz recommend|apply -p vertex|azureml|databricks`,
`rsz history import` for each, and the `rightsizer[vertex|azureml|databricks]` extras. The
README lists them under supported platforms.

The models are still trained and measured only on Kubernetes Jobs and Flyte tasks, so the
three join the violet tier (supported, no measured results), not the mint one.

## Changes

- `src/scenes.js`: the three nodes are state `p` with category `MANAGED ML`. They light in
  the same 0.75-beat sequence as the other violet nodes (the last now at beat 11.25; the
  legend still lands at beat 13). The `planned` state, its dashed lines and nodes, its
  legend entry and its beat-11 `line` SFX are removed.
- `src/scene.html`: the `s-x` styles are removed.

## Check

Still at 109 s: all 15 nodes lit, legend shows two entries, no clipping.
