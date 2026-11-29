# A conditional composition law for operations

Status: **[FRAME] mathematical model and executable finite witness**, not a
native derivation. `[FRAME]` includes conditional mathematical consequences
proved within the stated finite-set model; it is not promoted to `[FORM]` of
the native ground. `[OPEN]` denotes an unsupplied field interface or proof
obligation. `[HYPER]` would require an explicit cross-level map; none is
claimed here. These are epistemic classifications, not certification.

## Ancestry and scope

The governing author declaration is quoted in
[hyperphysics' field stack](https://github.com/TimeLordRaps/hyperphysics/blob/08ef93f6134548fdfd14775e25684093f4e5a875/FIELD_STACK.md):
hyperchemistry is “the operation of operations within hyperphysics.” The
[published `electrical.hm`](https://github.com/TimeLordRaps/hyperphysics/blob/08ef93f6134548fdfd14775e25684093f4e5a875/electrical.hm)
states that its ground, graduation criterion 5 (GC-5), is unwritten. The seven
electrical laws and `SERIES_RLC_CONSTITUENTS` describe a
physical citation and dependency surface. Their composition of law forms is a
useful case to investigate later, but a law name or equation string is not yet a
hyperphysical operation. No equation is silently cast to an operation here.

The phrase *operation of operations* is retained as the field's subject. The
finite relations below supply one candidate mechanism, not its definition by
fiat. This public module does not import Hyperstructure, Hypermechanics, or
Hyperdynamics. Feedback here is a simultaneous constraint, not time evolution.
In the separate work-in-progress field architecture, structural composition,
rule realization, and path/coupling checks belong to those respective fields;
their local finite handoff is not a native derivation or a published dependency
of this repository.

## Finite model

Let `I` be a finite set of component indices and `P_i` a finite set of port
names for component `i` in `I`. A port `p` in `P_i` has a finite, nonempty value
domain `D_(i,p)`. Each component operation is represented by a relation
`R_i` contained in the Cartesian product of its port domains: the set of
admissible assignments to its ports. A relation may be empty. These values are symbols without physical
units; the Boolean examples use `0` and `1`, dimensionless tokens, not volts or
seconds. Port direction, causation and scheduling are deliberately absent.

A wiring `W` is a finite set of pairs of ports whose domains are **exactly
equal**. Each pair demands equality of values. An exposed ordered port list
`E = (e_1, ..., e_m)` names the interface visible to a caller. The composite
relation is

```text
C_W,E(R_i : i in I) = {
  (a[e_1], ..., a[e_m]) :
  for every i, a restricted to P_i belongs to R_i,
  and for every (u,v) in W, a[u] = a[v]
}.
```

Here `a` is a joint assignment of values to every qualified component port;
`restricted to` means selecting that component's ports. Exposing `E` is
existential projection of hidden ports. `compatible_assignments` counts full
joint assignments before projection; duplicate visible tuples are collapsed in
the resulting relation. All sets and products are finite. The executable model
enumerates candidates up to an explicit bound; exceeding it raises
`EnumerationLimit`, not a false `UNSAT` (unsatisfiable) or a scientific
`UNKNOWN` verdict.

`compose_with_witnesses` is an optional loss-aware companion to `compose`.
It returns the same projected result plus every compatible **full port
assignment**, in canonical endpoint order, up to an explicit
`max_witnesses` limit. Hitting that limit raises `EnumerationLimit` instead
of returning an incomplete ledger. A visible row can therefore be traced to
multiple distinct hidden assignments. The ledger preserves those finite
assignments; it does not supply causal order, physical time, a Hypermath
`DerivationPath` or trace level, or a Hyperlogic derivation. A caller making
such a claim must bind additional source data and prove its own map.

**[FRAME, proved within this model]** Composition is invariant under permuting
the order in which component predicates and wire equalities are conjoined:
logical conjunction is associative and commutative. This does **not** permit hiding an
interface port before a later wiring needs it. Existential projection generally
cannot be moved across a constraint mentioning the hidden variable. Thus a
valid decomposition carries every future connection as an exposed interface.

**[FRAME, proved within this model]** Domain mismatch is rejected, an empty
composite has zero admissible joint assignments, and a satisfiable composite
may have more joint assignments than distinct exposed rows. These are consequences of the
set construction, not claims about nature.

## Witness and counterexamples

Let `B = {0, 1}` and `N = {(0,1), (1,0)}` contained in `B × B` be a Boolean
negation relation with `input` and `output` ports. The two ports have no
physical unit. With two copies `N_1` and `N_2`:

| Wiring | Exposed ports | Composite rows | Consequence |
|---|---|---|---|
| `N1.output = N2.input` | `N1.input`, `N2.output` | `(0,0)`, `(1,1)` | serial double negation is identity |
| the above plus `N2.output = N1.input` | `N1.input`, `N2.input` | `(0,1)`, `(1,0)` | same components, two compatible joint states |
| one negation with `output = input` | its `input` | none | no fixed assignment, explicitly `UNSAT` |

These results falsify the rule “component inventory alone determines the
composite.” They do not prove that all wiring creates a novel operation or that
these constraints represent physical feedback. The identity self-loop is a
nearby negative control: it has two assignments, so a cycle alone does not
imply impossibility.

## Exact hyperphysics case to which the model must answer

The source repo's
[electrical-law definitions](https://github.com/TimeLordRaps/hyperphysics/blob/08ef93f6134548fdfd14775e25684093f4e5a875/src/hyperphysics/electrical.py)
declare that the series resistor–inductor–capacitor (RLC) equation composes
Ohm's resistor law, the Faraday–Lenz inductor law, the capacitor law, and
Kirchhoff's loop voltage law. This is a **documented source case**, not a
hyperphysics ground or a proof that the finite model applies to differential
equations. For an idealized lumped circuit with constant parameters, the
simultaneous constraints are:

```text
V_R = R I                    resistor
V_L = L dI/dt                inductor
V_C = Q/C                   capacitor
V_applied = V_R + V_L + V_C loop balance
I = dQ/dt                   shared state relation
```

`Q` is electric charge in coulombs; `I` is current in amperes; `t` is physical
time in seconds; `R` is resistance in ohms; `L` is inductance in henries; `C`
is capacitance in farads; and each `V` is a voltage in volts. Substitution
under those stated assumptions yields
`L d²Q/dt² + R dQ/dt + Q/C = V_applied`, with every term in volts. The
composition identifies shared quantities and conjoins constraints. It must
also inherit each constituent law's validity envelope and failure modes;
`SERIES_RLC_CONSTITUENTS` names those four constituents in the source. A
finite symbolic port-domain match alone does not perform that inheritance,
derive the differential equation, check units, or validate a transport.

This case supplies a concrete falsification target for future integration:
if a proposed hyperchemistry composition map loses the shared state relation,
permits adding unlike dimensions, or drops a constituent failure mode, it does
not preserve even the available hyperphysics citation surface. Passing that
case would still leave GC-5 and the field-level operation map open.

## Order of projections: a second witness

**[FRAME, proved within this model by exhaustive enumeration]** `compose` uses only
existential projection, and existential projections commute with one another. With
the other quantifier added (`finite_projection_order.py`), the same two projections
applied to the same relation in a different order can differ. Over all sixteen
relations on `B x B`, `B = {0, 1}`:

- `exists y, forall x` implies `forall x, exists y` for every relation;
- the converse fails for **exactly two** relations: the identity relation and the
  negation relation `N` used in the witness above;
- `exists, exists` and `forall, forall` commute for every relation.

So the two relations this contract already uses are exactly those on `B x B` for
which the order of two projections is observable. The effect is not an artifact of
two-element domains: on `{a, b, c}` the relation "different values" gives `forall x,
exists y` true and `exists y, forall x` false. A constant column, the empty relation
and the full relation agree in both orders, as negative controls.

**Consequence within the model.** "Same components, wired differently" includes the
order in which ports are projected. Once projections do not all share one quantifier,
neither the component inventory nor the wiring graph determines the composite.

**[OPEN] Relation to limits.** A limit statement is a quantifier prefix over `epsilon`
and `N`, and an exchange of limits is an exchange of quantifiers, so this finite model
shows the *shape* of the failure that makes an exchange of limits fail. It does **not**
model limits: they need infinite domains, which lie outside this model's envelope, and
outside the envelope the claim is `UNKNOWN` or `OUT_OF_BOUNDS`, never a theorem
extrapolated from finite enumeration. The numerical counterpart is the
[`hyperphysics.limits`](https://github.com/TimeLordRaps/hyperphysics/blob/d34561dc694d9344dde5044450d2d5b860fa391c/src/hyperphysics/limits.py)
module, at a commit on an unmerged branch: for the Curie-Weiss ferromagnet below its
critical temperature, taking the thermodynamic limit first and the zero-field limit
second gives `0.9577`; the other order gives `0`. That module's estimator certifies a
limit only under an assumption it states, and its loop-quantum-gravity instance is not
implemented.

## Binding obligations and promotion gates

**[OPEN] Typed source-to-model handoff.** Identify an exact source version and
bind component identity and kinds (Hyperstructure), guarded realized operations
(Hypermechanics), and admissible paths/coupling (Hyperdynamics, when claimed)
to a typed relation and interface in this finite model. Check that no dynamic
step or chemistry row is invented by translation and that invalidating source
changes degrade the claim. The current electrical-law strings cannot fill this
slot by naming them operations. A local finite witness exercises one such
chain, but native adequacy and complete field coverage remain open.

**[OPEN] Hyperphysics ground.** GC-5's separate question is whether
hyperphysics has its own ground from which circuit theory follows. The generic
three-field handoff cannot supply a physical constitutive law, units, empirical
scope, or GC-5 by itself. Whether GC-5 needs re-scoping after the field split
is an author-level question; this document does not silently change it.

**[OPEN] Preservation.** For each proposed source-operation-to-relation map,
state which compositions and distinctions it preserves and which it
forgets. A finite truncation of an infinite domain needs an explicit envelope;
outside it the field claim is `UNKNOWN` or `OUT_OF_BOUNDS` as its contract
requires, never a theorem extrapolated from finite enumeration.

**[OPEN] Physical application.** Supply a measurement/units map, constitutive
law applicability, boundary exchanges and applicable mass, momentum, energy,
charge and species balances before interpreting a composite physically. Domain
equality of symbolic tokens is insufficient for dimensional soundness.

**[OPEN] Hyperbiology handoff.** A composite relation is not a comprehended
whole. Hyperbiology must independently specify the observer, quotient/whole
criterion and what information is retained or lost. The finite witness in
`hyperbiology/research/COMPREHENSION_WITNESS.md` is related research, not proof
that this interface binds to that field.

**[OPEN] Verifier Standard (VSTD) claims.** A test result about this finite
model is not a VSTD grounded certificate or evidence that graduation criterion
4 (GC-4), transport soundness, is resolved. Any later verification receipt needs the exact claim,
artifact digest, source coordinate, translation, mechanism, assumptions,
exclusions, invalidators and a supported `PASS`/`FAIL`/`UNKNOWN` judgment.

**[OPEN] Limit-to-prefix map.** State, for a finite truncation with an explicit
envelope, a typed map from a word of limits (`hyperphysics.limits.Word`) to a
quantifier prefix over a finite relation, and check which distinctions it preserves.
Until then the relation between order of limits and order of projections is an
analogy of shape, not a derivation, and no hyperphysics operation is claimed to be a
projection.
