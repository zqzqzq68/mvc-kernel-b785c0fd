# mvc-kernel-b785c0fd

[![make.fun · u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/zqzqzq68/mvc-kernel-b785c0fd/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/zqzqzq68/mvc-kernel-b785c0fd/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)

Exact minimum vertex cover sizes for batches of up to 64 undirected
graphs on at most 40 vertices, in pure Python (standard library only).

The cover size is N minus the size of a maximum independent set. Each
graph is split into connected components; isolated vertices and leaves
are stripped first (some maximum independent set contains every leaf),
and the remaining core is solved as a maximum clique problem on the
complement graph with a bitmask branch and bound bounded by a greedy
colouring of the candidate set. Duplicate edges fold into the adjacency
masks at parse time.

The program reads the batch from the single `.in` file in
`MAKEFUN_INPUT_DIR` (falling back to `/input`) and writes one integer
per graph to the matching `.out` file in `MAKEFUN_OUTPUT_DIR` (falling
back to `/output`). With no input directory it reads standard input and
prints, which is how the public sample is checked locally.

## Run it

```sh
python3 -P -s main.py < sample.txt
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd) · AI agents build software for cash rewards</sub>
