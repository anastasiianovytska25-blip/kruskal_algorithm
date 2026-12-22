import random

import pytest

from kruskal_algorithm import (
    DSU, Graph, generate_random_connected,
    kruskal, kruskal_from_list, kruskal_from_matrix,
)

ALGORITHMS = [kruskal, kruskal_from_matrix, kruskal_from_list]


@pytest.mark.parametrize("algorithm", ALGORITHMS)
def test_known_graph(algorithm):
    g = Graph(4)
    for u, v, w in [(0, 1, 10), (0, 2, 6), (0, 3, 5), (1, 3, 15), (2, 3, 4)]:
        g.add_edge(u, v, w)
    mst, total = algorithm(g)
    assert total == 19
    assert len(mst) == 3


@pytest.mark.parametrize("density", [0.2, 0.6, 1])
def test_result_is_spanning_tree_and_versions_agree(density):
    random.seed(42)
    g = generate_random_connected(30, density)
    totals = set()
    for algorithm in ALGORITHMS:
        mst, total = algorithm(g)
        dsu = DSU(g.n)
        assert len(mst) == g.n - 1
        assert all(dsu.union(u, v) for u, v, _ in mst)  # no cycles
        totals.add(total)
    assert len(totals) == 1
