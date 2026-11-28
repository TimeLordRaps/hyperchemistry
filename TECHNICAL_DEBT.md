# Technical debt and open dependencies

| ID | Status | Location and evidence | Consequence | Revisit gate |
|---|---|---|---|---|
| HC-001 | OPEN | `COMPOSITION_CONTRACT.md`: hyperphysics graduation criterion 5 (GC-5) is unwritten; the relation carrier is conditional | No grounded hyperchemistry layer or derivation claim | Revisit when hyperphysics defines its operation carrier |
| HC-002 | OPEN | `finite_composition.py`: exact Cartesian enumeration is bounded but exponential | Large systems stop with `EnumerationLimit` | Optimize only when a real bounded application requires it, preserving the same relation semantics and negative controls |
| HC-003 | OPEN | `COMPOSITION_CONTRACT.md`: no source-to-relation map, physical units, or conservation argument | No physical or cross-field soundness claim | Revisit with a specific hyperphysics operation and application envelope |

Local check on 2026-09-27: thirteen `unittest` cases pass under the current Python
environment after an initial absent-module RED and a corrected port-name error.
No package build, alternate platform, or hyperphysics integration check has run.

## Cross-field continuation — 2026-09-28 UTC

| ID | Status | Location and evidence | Consequence | Revisit gate |
|---|---|---|---|---|
| HC-004 | ADDRESSED in the finite model; native bridge OPEN | `compose_with_witnesses` retains canonical compatible full assignments alongside the projected result. A 256-case two-node independent oracle and finite branch test passed; bounds raise rather than return partial evidence. | Hidden finite middle choices are recoverable from the optional ledger, but no Hypermath DerivationPath/trace-level or Hyperlogic proof follows. | Require a source-bound typed path map and logical consequence rule, including negative controls from `hyperstratum/docs/HYPEREMERGENCE_CROSSFIELDS.md`. |

HC-001 through HC-003 remain OPEN. No field-ground or physical interpretation
is inferred from the new ledger.
