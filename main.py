"""Exact minimum vertex cover size for batches of small undirected graphs.

The cover size is N minus the size of a maximum independent set.  Each
graph is split into connected components; inside a component, isolated
vertices and leaves are stripped first (some maximum independent set
contains every leaf, so a leaf and its parent can both leave the graph
for one counted vertex).  The remaining core is solved as a maximum
clique problem on the complement graph with a bitmask branch and bound
whose upper bound is a greedy colouring of the candidate set.
"""

from os import environ, listdir
from os.path import isdir, join
from sys import stdin, stdout


def colour_sort(candidates, cadj):
    """Greedily colour the candidate mask in the complement graph.

    Returns parallel lists: vertices in colour order and, for each, the
    colour class it was placed in.  Vertices sharing a colour form an
    independent set in the complement graph, so a clique can take at
    most one vertex per colour and the colour number bounds how much
    any clique inside the prefix ending at that vertex can still grow.
    """
    order = []
    bounds = []
    colour = 0
    rest = candidates
    while rest:
        colour += 1
        avail = rest
        while avail:
            bit = avail & -avail
            vertex = bit.bit_length() - 1
            order.append(vertex)
            bounds.append(colour)
            rest ^= bit
            avail ^= bit
            avail &= ~cadj[vertex]
    return order, bounds


def core_independent_size(mask, adj):
    """Maximum independent set size of the induced subgraph on mask."""
    # Complement adjacency restricted to the core: every other core
    # vertex that is not a neighbour in the original graph.
    cadj = [0] * len(adj)
    rest = mask
    while rest:
        bit = rest & -rest
        vertex = bit.bit_length() - 1
        cadj[vertex] = mask & ~adj[vertex] & ~bit
        rest ^= bit

    # Greedy lower bound: take low-degree vertices first whenever none
    # of their neighbours has been taken.
    best = 0
    taken_neighbours = 0
    by_degree = []
    rest = mask
    while rest:
        bit = rest & -rest
        vertex = bit.bit_length() - 1
        by_degree.append(((adj[vertex] & mask).bit_count(), vertex))
        rest ^= bit
    by_degree.sort()
    for _, vertex in by_degree:
        if not (taken_neighbours >> vertex) & 1:
            best += 1
            taken_neighbours |= adj[vertex] | (1 << vertex)

    def expand(depth, candidates):
        nonlocal best
        order, bounds = colour_sort(candidates, cadj)
        for index in range(len(order) - 1, -1, -1):
            if depth + bounds[index] <= best:
                return
            vertex = order[index]
            deeper = candidates & cadj[vertex]
            if deeper:
                expand(depth + 1, deeper)
            elif depth + 1 > best:
                best = depth + 1
            candidates ^= 1 << vertex

    expand(0, mask)
    return best


def component_independent_size(mask, adj):
    """Maximum independent set size of one connected component."""
    counted = 0
    # Strip isolated vertices and leaves until the core has minimum
    # degree at least two (or nothing is left).
    changed = True
    while changed and mask:
        changed = False
        rest = mask
        while rest:
            bit = rest & -rest
            vertex = bit.bit_length() - 1
            neighbours = adj[vertex] & mask
            degree = neighbours.bit_count()
            if degree == 0:
                counted += 1
                mask ^= bit
                changed = True
            elif degree == 1:
                counted += 1
                mask &= ~(bit | neighbours)
                changed = True
            rest &= rest - 1
            rest &= mask
    if mask:
        counted += core_independent_size(mask, adj)
    return counted


def cover_size(n, adj):
    """Exact minimum vertex cover size of one graph."""
    remaining = 0
    for vertex in range(n):
        if adj[vertex]:
            remaining |= 1 << vertex
    independent = n - remaining.bit_count()  # isolated vertices
    while remaining:
        # Grow one connected component by repeated neighbour expansion.
        seed = remaining & -remaining
        component = seed
        frontier = seed
        while frontier:
            reached = 0
            rest = frontier
            while rest:
                bit = rest & -rest
                reached |= adj[bit.bit_length() - 1]
                rest ^= bit
            frontier = reached & remaining & ~component
            component |= frontier
        independent += component_independent_size(component, adj)
        remaining &= ~component
    return n - independent


def solve_batch(data):
    """Answer every graph in one input batch, one integer per line."""
    numbers = list(map(int, data.split()))
    if not numbers:
        return ""
    pos = 1
    answers = []
    for _ in range(numbers[0]):
        n = numbers[pos]
        m = numbers[pos + 1]
        pos += 2
        adj = [0] * n
        for _ in range(m):
            u = numbers[pos]
            v = numbers[pos + 1]
            pos += 2
            if u != v:
                adj[u] |= 1 << v
                adj[v] |= 1 << u
        answers.append(str(cover_size(n, adj)))
    return "\n".join(answers) + "\n"


def main():
    in_dir = environ.get("MAKEFUN_INPUT_DIR", "/input")
    if isdir(in_dir):
        names = [name for name in listdir(in_dir) if name.endswith(".in")]
        if names:
            name = sorted(names)[0]
            with open(join(in_dir, name), "rb") as handle:
                data = handle.read()
            out_dir = environ.get("MAKEFUN_OUTPUT_DIR", "/output")
            with open(join(out_dir, name[:-2] + "out"), "w") as handle:
                handle.write(solve_batch(data))
            return
    # Local sample runs pipe the batch on standard input instead.
    stdout.write(solve_batch(stdin.buffer.read()))


if __name__ == "__main__":
    main()
