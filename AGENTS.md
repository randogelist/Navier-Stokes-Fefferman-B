# Repository operating rules

## Initialization

Before acting on this repository:

1. resolve the repository and current branch;
2. read `WORKFLOW_PROVIDER.json`;
3. read provider `README.md`, `GPT.txt`, and `INDEX-WORTHY.txt` at the exact pinned commit;
4. read local `README.md`, `GPT.txt`, and `INDEX-WORTHY.txt`;
5. recover project, branch, graph, evidence, binary, seal, admission, and reach state;
6. treat unknown or contradictory evidence as an obstruction, never as a pass.

## Execution boundary

Do not run Lean or Lake locally, assistant-side, or in GitHub Actions. Do not perform local kernel audits. Lean execution is authorized only on the persistent Netcup server using the pinned toolchain and dependency cache. If Netcup is unavailable, preserve the candidate and report the obstruction; do not use a local fallback.

Prepared source is not a verified proof. A mutable Netcup work pass is not a Netcup final pass. A Netcup final pass is not a published binary. A published binary is not a frozen bridge without the exact bridge contract. Frozen bridges do not by themselves constitute a sealed Spine.

## Scope and goal

The project goal is stored in `PROJECT_STATE.json`. Initialization, workflow synchronization, compilation requests, and micro-step updates do not change it. Only an explicit `CHANGE <goal>` command may replace it.

Use `MESO` local target when present, otherwise the nonempty `MACRO` project goal, otherwise the explicit task. Record assistant-selected next work only as `MICRO`.

## Branch use

Keep `main` limited to architecture, registries, frozen interfaces, integrated status, and released artifacts. Put exploratory B-tier routes on `observer/...`, canonical node and endpoint construction on `spine/...`, exactly one bridge signature on each `bridge_assembler/...` branch, and integrated composition audits on `seal/...`.

## Evidence discipline

At the first unresolved derivation edge, record `BLOCKED_EDGE`, `CAUSE`, and `UNRESOLVED_REQUIREMENT`, then stop the remaining derivation. Do not infer the root conclusion from an incomplete chain. Do not emit closure signals without matching authenticated evidence.

GitHub Actions may statically validate files, verify authenticated receipts and hashes, and publish unchanged Netcup binary packages. It must not compile Lean.
