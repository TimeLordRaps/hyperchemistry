"""Full-assignment evidence must survive optional finite projection."""

import unittest
from itertools import combinations, product

from finite_composition import (
    Endpoint,
    EnumerationLimit,
    Relation,
    Wire,
    compose,
    compose_with_witnesses,
)


DOMAIN = ("start", "left", "right", "end")


class WitnessedCompositionTests(unittest.TestCase):
    def test_two_source_paths_share_endpoint_but_keep_distinct_middle(self):
        first = Relation(
            (("before", DOMAIN), ("after", DOMAIN)),
            (("start", "left"), ("start", "right")),
        )
        second = Relation(
            (("before", DOMAIN), ("after", DOMAIN)), (("left", "end"), ("right", "end"))
        )
        nodes = {"first": first, "second": second}
        wires = (Wire(Endpoint("first", "after"), Endpoint("second", "before")),)
        exposed = (Endpoint("first", "before"), Endpoint("second", "after"))
        witnessed = compose_with_witnesses(nodes, wires, exposed)
        self.assertEqual(witnessed.result, compose(nodes, wires, exposed))
        self.assertEqual(witnessed.result.relation.rows, (("start", "end"),))
        self.assertEqual(witnessed.result.compatible_assignments, 2)
        self.assertEqual(len(witnessed.witnesses), 2)
        middle = {
            dict(witness.assignments)[Endpoint("first", "after")]
            for witness in witnessed.witnesses
        }
        self.assertEqual(middle, {"left", "right"})
        self.assertTrue(
            all(w.exposed_values == ("start", "end") for w in witnessed.witnesses)
        )
        for witness in witnessed.witnesses:
            assignment = dict(witness.assignments)
            self.assertEqual(
                assignment[Endpoint("first", "after")],
                assignment[Endpoint("second", "before")],
            )
            self.assertIn(
                (
                    assignment[Endpoint("first", "before")],
                    assignment[Endpoint("first", "after")],
                ),
                first.rows,
            )
            self.assertIn(
                (
                    assignment[Endpoint("second", "before")],
                    assignment[Endpoint("second", "after")],
                ),
                second.rows,
            )

    def test_witness_order_does_not_depend_on_mapping_insertion_order(self):
        identity = Relation(
            (("input", ("0", "1")), ("output", ("0", "1"))), (("0", "0"), ("1", "1"))
        )
        exposed = (Endpoint("a", "input"),)
        forward = compose_with_witnesses({"a": identity, "b": identity}, (), exposed)
        reverse = compose_with_witnesses({"b": identity, "a": identity}, (), exposed)
        self.assertEqual(forward, reverse)

    def test_unsat_has_no_witnesses_and_limit_does_not_return_partial_result(self):
        negation = Relation(
            (("input", ("0", "1")), ("output", ("0", "1"))), (("0", "1"), ("1", "0"))
        )
        nodes = {"one": negation}
        wire = (Wire(Endpoint("one", "input"), Endpoint("one", "output")),)
        result = compose_with_witnesses(nodes, wire, (Endpoint("one", "input"),))
        self.assertEqual(result.result.status, "UNSAT")
        self.assertEqual(result.witnesses, ())
        with self.assertRaisesRegex(ValueError, "max_witnesses"):
            compose_with_witnesses(
                nodes, wire, (Endpoint("one", "input"),), max_witnesses=0
            )
        with self.assertRaises(EnumerationLimit):
            compose_with_witnesses(
                nodes, (), (Endpoint("one", "input"),), max_witnesses=1
            )

    def test_exhaustive_two_node_oracle_for_projection_and_full_assignments(self):
        bit = ("0", "1")
        possible = tuple(product(bit, repeat=2))
        subsets = tuple(
            combinations(possible, size) for size in range(len(possible) + 1)
        )
        row_sets = tuple(rows for group in subsets for rows in group)
        wire = (Wire(Endpoint("a", "out"), Endpoint("b", "in")),)
        exposed = (Endpoint("a", "in"), Endpoint("b", "out"))
        for left_rows, right_rows in product(row_sets, repeat=2):
            left = Relation((("in", bit), ("out", bit)), left_rows)
            right = Relation((("in", bit), ("out", bit)), right_rows)
            result = compose_with_witnesses({"a": left, "b": right}, wire, exposed)
            oracle = tuple(
                (a, b) for a, b in product(left_rows, right_rows) if a[1] == b[0]
            )
            self.assertEqual(result.result.compatible_assignments, len(oracle))
            self.assertEqual(
                set(result.result.relation.rows), {(a[0], b[1]) for a, b in oracle}
            )
            actual = {
                (
                    dict(w.assignments)[Endpoint("a", "in")],
                    dict(w.assignments)[Endpoint("a", "out")],
                    dict(w.assignments)[Endpoint("b", "in")],
                    dict(w.assignments)[Endpoint("b", "out")],
                )
                for w in result.witnesses
            }
            self.assertEqual(actual, {(a[0], a[1], b[0], b[1]) for a, b in oracle})


if __name__ == "__main__":
    unittest.main()
