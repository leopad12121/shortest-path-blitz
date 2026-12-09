"""Fastest exact single-source shortest path solver.

Reads one case from /input/<id>.in and writes its answers to
/output/<id>.out (standard input/output are not used in grading).
For local testing it also accepts: python3 main.py <infile> <outfile>.

Algorithm: Dijkstra with a binary heap (heapq), once per distinct query
source, stopping as soon as every target asked from that source is
settled. Exact Python integers throughout (path totals can exceed 2**53),
non-negative weights including 0, parallel edges and self-loops kept as
given. Queries sharing a (source, target) pair are answered once.

Speed notes: one C-level parse of the whole file (map(int, split)),
adjacency as plain lists of (neighbour, weight) tuples, distances kept in
two flat lists reused across sources via a generation stamp (no O(N)
re-initialisation per source), heap push/pop bound to locals.
"""

import os
import sys
from heapq import heappop, heappush


def solve_file(in_path, out_path):
    with open(in_path, "rb") as f:
        data = f.read()
    a = list(map(int, data.split()))
    n = a[0]
    m = a[1]
    q = a[2]

    adj = [[] for _ in range(n)]
    idx = 3
    for _ in range(m):
        u = a[idx]
        v = a[idx + 1]
        w = a[idx + 2]
        idx += 3
        adj[u].append((v, w))

    # Group queries by source: source -> {target: [query indices]}
    by_source = {}
    for qi in range(q):
        s = a[idx]
        t = a[idx + 1]
        idx += 2
        tgt = by_source.get(s)
        if tgt is None:
            by_source[s] = {t: [qi]}
        else:
            lst = tgt.get(t)
            if lst is None:
                tgt[t] = [qi]
            else:
                lst.append(qi)

    ans = [-1] * q
    dist = [0] * n
    seen = [0] * n
    gen = 0
    push = heappush
    pop = heappop

    for s, targets in by_source.items():
        # A query from a node to itself is 0 without any search.
        self_q = targets.pop(s, None)
        if self_q is not None:
            for qi in self_q:
                ans[qi] = 0
        if not targets:
            continue

        gen += 1
        dist[s] = 0
        seen[s] = gen
        heap = [(0, s)]
        remaining = len(targets)
        while heap:
            d, u = pop(heap)
            if seen[u] != gen or d != dist[u]:
                continue
            hit = targets.pop(u, None)
            if hit is not None:
                for qi in hit:
                    ans[qi] = d
                remaining -= 1
                if remaining == 0:
                    break
            for v, w in adj[u]:
                nd = d + w
                if seen[v] != gen or nd < dist[v]:
                    dist[v] = nd
                    seen[v] = gen
                    push(heap, (nd, v))

    with open(out_path, "w") as f:
        f.write("\n".join(map(str, ans)))
        f.write("\n")


def main(argv):
    if len(argv) >= 3:
        solve_file(argv[1], argv[2])
        return
    # Prefer the mounted /input, but only when it actually holds a case:
    # an empty /input can exist on a dev machine, and must not shadow ./input.
    in_dir = None
    for cand in ("/input", "input"):
        if os.path.isdir(cand) and any(
            n.endswith(".in") for n in os.listdir(cand)
        ):
            in_dir = cand
            break
    if in_dir is None:
        in_dir = "/input"
    out_dir = "/output" if in_dir == "/input" else "output"
    os.makedirs(out_dir, exist_ok=True)
    for name in os.listdir(in_dir):
        if name.endswith(".in"):
            solve_file(
                os.path.join(in_dir, name),
                os.path.join(out_dir, name[:-3] + ".out"),
            )


if __name__ == "__main__":
    main(sys.argv)
