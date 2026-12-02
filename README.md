# Navier–Stokes Fefferman B

Use [CI_ROUTING.json](CI_ROUTING.json) for new provider work on WSL-Leaner. The native cache on E: holds generated binaries. GitHub artifact uploads and Netcup dispatch are disabled.

This repository is a governed downstream proof program for the periodic three-dimensional Navier–Stokes regularity problem. It is initialized under the exact-commit workflow authority of `randogelist/workflows-paradise`.

## Formal current state

| Field | Value |
|---|---|
| Repository | `randogelist/Navier-Stokes-Fefferman-B` |
| Governed branch | `main` |
| Project ID | `NSE_FEFFERMAN_B_0001` |
| Project goal | `Proving NSE-B` |
| Workflow provider | `randogelist/workflows-paradise` |
| Provider version | `1.0.0` |
| Exact provider commit | `911540d4d2909ed1a99291b609a07e242167a61a` |
| Structural phase | `SPINE_CONSTRUCTION` |
| Active Spine | `NONE` |
| Selected mode | `B_TIER_PREPARATION` |
| Evidence status | `NONE` |
| Netcup work passes | `0` |
| Netcup final passes | `0` |
| CI-published binaries | `0` |
| Frozen unconditional bridges | `0` |
| Sealed Spines | `0` |
| Local Lean/Lake execution | `FORBIDDEN` |
| Current provider runner | WSL-Leaner on E: |
| Lean execution | Separate authorization required |
| GitHub Actions Lean compilation | `FORBIDDEN` |

## Project goal

**Proving NSE-B.**

Its formal scope is the periodic Fefferman-B regularity statement for the unforced three-dimensional incompressible Navier–Stokes equations: for every viscosity `ν > 0` and every smooth mean-zero divergence-free datum

```text
a ∈ C∞_{σ,0}(T³; R³),
```

the system

```text
∂ₜu + (u · ∇)u + ∇p = νΔu,
∇ · u = 0,
u(0) = a
```

admits a unique global smooth solution.

This is the repository's mathematical goal and formal scope, not a claim that the goal has been achieved.

## Evidence boundary

Initialization establishes architecture only. No mathematical proof payload, Lean source candidate, external compiler receipt, theorem-type audit, axiom audit, binary package, frozen bridge, or integrated seal has been imported or certified.

The pinned historical provider classified evidence using this ladder:

```text
SOURCE_CANDIDATE
  -> NETCUP_WORK_PASS
  -> TRIGGER_READY
  -> NETCUP_FINAL_PASS
  -> CI_PUBLISHED_BINARY
  -> FROZEN_UNCONDITIONAL
  -> SPINE_FRAGMENT_VERIFIED
  -> SPINE_SEALED
```

None of these promotions is inferred from prepared text, a Git commit, a workflow file, or an unverified report.

## Workflow authority

`WORKFLOW_PROVIDER.json` pins the exact provider revision. Every `Init` operation must:

1. resolve the repository and branch;
2. read `WORKFLOW_PROVIDER.json`;
3. read provider `README.md`, `GPT.txt`, and `INDEX-WORTHY.txt` at the exact pinned commit;
4. read this repository's `README.md`, `GPT.txt`, and `INDEX-WORTHY.txt`;
5. recover targets, phase, Spine, nodes, bridges, evidence, binaries, seals, admissions, and reach;
6. report unknown or contradictory evidence as an obstruction;
7. select the working mode without changing the project goal.

A moving provider branch is not evidence. Provider synchronization does not change the project goal or promote evidence.

## Execution policy

New provider work targets the private WSL2 distribution Leaner on E:. If the runner is unavailable, the work stays pending. Netcup dispatch and fallback are retired. This routing change does not authorize Lean, Lake or kernel execution.

Perform static checks on E: and verify historical receipts offline.

## Branch discipline

`main` contains architecture, registries, frozen interfaces, integrated status, and released artifacts. Active unfinished route research belongs on `observer/...`; canonical endpoint construction belongs on `spine/...`; one exact bridge belongs on one `bridge_assembler/...` branch; integrated audits belong on `seal/...`.

No active Spine or bridge has yet been registered. The first mathematical construction step is therefore to define an ordered candidate route with exact node meanings, explicit premises, and its first blocked edge. Until that is recorded, the project remains architecture-only.

## State surfaces

- `PROJECT_STATE.json` — macro goal and structural phase.
- `BRANCH_STATE.json` — branch role, active scope, local target, and evidence floor.
- `NODES.json`, `BRIDGES.json`, `SPINE.json` — canonical proof-graph state.
- `REGISTRIES.json` — endpoint, identity, adapter, binary, trigger, seal, and admission registries.
- `EVIDENCE.json` — evidence counters and certification records.
- `INIT_REPORT.md` — initialization receipt and recovered state.
- `GPT.txt`, `INDEX-WORTHY.txt`, `AGENTS.md` — downstream operating controls.

## Current conclusion

The repository is governed with MACRO goal `Proving NSE-B` and is ready for B-tier route construction. It contains no verified proof of Navier–Stokes regularity.

From a checkout on E:, run `python3 -I -B ci/validate_static.py` to validate the governed state and exact provider pin.
