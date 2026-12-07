# Technical debt and open dependencies

| ID | Status | Location and evidence | Consequence | Revisit gate |
|---|---|---|---|---|
| HC-001 | OPEN | `COMPOSITION_CONTRACT.md`: hyperphysics graduation criterion 5 (GC-5) is unwritten; the relation carrier is conditional | No grounded hyperchemistry layer or derivation claim | Revisit when hyperphysics defines its operation carrier |
| HC-002 | OPEN | `finite_composition.py`: exact Cartesian enumeration is bounded but exponential | Large systems stop with `EnumerationLimit` | Optimize only when a real bounded application requires it, preserving the same relation semantics and negative controls |
| HC-003 | OPEN | `COMPOSITION_CONTRACT.md`: no source-to-relation map, physical units, or conservation argument | No physical or cross-field soundness claim | Revisit with a specific hyperphysics operation and application envelope |
| HC-004 | OPEN | `COMPOSITION_CONTRACT.md`, "Order of projections": no typed map from a limit word to a quantifier prefix over a finite truncation | Order of limits and order of projections are related by analogy of shape only | Revisit with an explicit envelope and a hyperphysics operation |
| HC-005 | OPEN | The contract cites `hyperphysics.limits` at a commit on the unmerged branch `claude/order-of-limits` | The citation resolves only while that commit stays reachable | Re-cite the merge commit once the hyperphysics branch is merged |

Local check on 2026-09-27: thirteen `unittest` cases pass under the current Python
environment after an initial absent-module RED and a corrected port-name error.
No package build, alternate platform, or hyperphysics integration check has run.

Local check on 2026-10-03: twenty-three `unittest` cases pass on Python 3.11 (thirteen
earlier plus ten for `finite_projection_order.py`) after an initial absent-module RED.
Four mutants of the new module (swapped quantifiers, ignored order, always-existential,
skipped port-coverage check) each failed at least one test. The CI matrix (3.12, 3.13)
and any hyperphysics integration check have not run.

## Cross-field continuation — 2026-09-28 UTC

| ID | Status | Location and evidence | Consequence | Revisit gate |
|---|---|---|---|---|
| HC-006 | ADDRESSED in the finite model; native bridge OPEN | `compose_with_witnesses` retains canonical compatible full assignments alongside the projected result. A 256-case two-node independent oracle and finite branch test passed; bounds raise rather than return partial evidence. | Hidden finite middle choices are recoverable from the optional ledger, but no Hypermath DerivationPath/trace-level or Hyperlogic proof follows. | Require a source-bound typed path map and logical consequence rule, including negative controls from `hyperstratum/docs/HYPEREMERGENCE_CROSSFIELDS.md`. |

HC-006 was written as HC-004 on 2026-09-28. It was renumbered on 2026-11-28,
when this work was merged with main, because main had given HC-004 and HC-005
to the projection-order rows above.

HC-001 through HC-003 remain OPEN. No field-ground or physical interpretation
is inferred from the new ledger.
