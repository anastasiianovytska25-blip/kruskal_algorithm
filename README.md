# Kruskal's Algorithm: Adjacency Matrix vs Adjacency List

A Python implementation of Kruskal's minimum spanning tree algorithm with Union-Find, plus a benchmark of how the graph representation affects running time.

## Results

The benchmark covers 10 graph sizes (20-200 vertices) and 5 densities (0.2-1.0), with 20 random graphs per combination: 1,000 graphs in total.

![Benchmark](docs/benchmark.png)

Mean time at 200 vertices:

| Density | Matrix, ms | List, ms | Faster |
|---|---|---|---|
| 0.2 | 1.437 | 1.223 | List, 1.18x |
| 0.4 | 2.630 | 2.457 | List, 1.07x |
| 0.6 | 3.807 | 3.761 | List, 1.01x |
| 0.8 | 5.101 | 5.169 | Matrix, 1.01x |
| 1.0 | 5.977 | 6.328 | Matrix, 1.06x |

- **Sparse graphs:** the list is faster, because the matrix version checks every pair of vertices, including those with no edge.
- **Dense graphs:** the difference almost disappears, and the matrix is slightly ahead.
- **Correctness:** both versions produced the same average MST weight in every combination.

## Run

```bash
pip install -r requirements.txt
python main.py           # run the benchmark (overwrites the results files)
python plot_results.py   # rebuild the chart
python -m pytest         # run the tests
```

## Structure

| Path | Purpose |
|---|---|
| `kruskal_algorithm/dsu.py` | Union-Find with path compression and union by rank |
| `kruskal_algorithm/graph.py` | Graph stored as a matrix, a list and an edge list |
| `kruskal_algorithm/kruskal.py` | Kruskal's algorithm for each representation |
| `kruskal_algorithm/generator.py` | Random connected graphs of a given density |
| `main.py` | Benchmark |
| `tests/` | Tests |

## Complexity

Sorting dominates: O(E log E). Collecting the edges takes O(V²) from a matrix and O(V + E) from a list.

## Credits

University project, Kyiv School of Economics. The Union-Find class is adapted from a public online source.
