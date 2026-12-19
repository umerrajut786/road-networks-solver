#!/usr/bin/env python3
"""32 Road Networks: multi-source shortest paths, fastest Python.

Reads the single /input/<id>.in file (T maps; each 'N M S', S hubs,
then M one-way roads 'u v w' with 0 <= w <= 1,000,000) and writes
/output/<id>.out with, per map, '<reachable> <sum of distances>'.

Method: one Dijkstra per map seeded with all hubs at distance 0.
Non-negative weights (zero included) keep the heap valid. Self-loops
can never shorten a path and are dropped while parsing; on dense maps
parallel roads are collapsed to their minimum first, so the heap never
pushes a road that a cheaper twin already dominates. Parsing is a
single split-and-map over the file bytes, and only heapq/os are
imported, keeping per-run compile time minimal.
"""
# Design notes: a radix heap was considered for the long-road maps, but
# in pure Python its per-edge bookkeeping costs more than heapq's C
# sift operations at these sizes (<=80k roads per test), so the binary
# heap stays. The settled counter lets a fully reached map stop as
# soon as its last node is final instead of draining stale entries.
import os
from heapq import heappop, heappush

INF = 10 ** 18


def solve_map(nums, i):
    n, m, s = nums[i], nums[i + 1], nums[i + 2]
    i += 3
    hubs = nums[i:i + s]
    i += s
    end = i + 3 * m
    adj = [[] for _ in range(n)]
    if m > 20 * n and m > 2000:
        # Dense map: keep only the cheapest road per ordered pair.
        best = {}
        while i < end:
            u, v, w = nums[i], nums[i + 1], nums[i + 2]
            i += 3
            if u != v:
                key = u * n + v
                old = best.get(key)
                if old is None or w < old:
                    best[key] = w
        for key, w in best.items():
            u, v = divmod(key, n)
            adj[u].append((w, v))
    else:
        while i < end:
            u, v, w = nums[i], nums[i + 1], nums[i + 2]
            i += 3
            if u != v:
                adj[u].append((w, v))
    dist = [INF] * n
    heap = []
    for h in hubs:
        if dist[h]:
            dist[h] = 0
            heap.append((0, h))
    # heap of distinct zero entries is already a valid heap.
    settled = 0
    while heap:
        d, u = heappop(heap)
        if d != dist[u]:
            continue
        settled += 1
        if settled == n:
            break
        for w, v in adj[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                heappush(heap, (nd, v))
    reachable = 0
    total = 0
    for d in dist:
        if d != INF:
            reachable += 1
            total += d
    return f"{reachable} {total}", end


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = next(f for f in os.listdir(input_dir) if f.endswith(".in"))
    with open(os.path.join(input_dir, name), "rb") as fh:
        nums = list(map(int, fh.read().split()))
    t = nums[0]
    i = 1
    lines = []
    for _ in range(t):
        line, i = solve_map(nums, i)
        lines.append(line)
    os.makedirs(output_dir, exist_ok=True)
    out_name = name[:-3] + ".out"
    with open(os.path.join(output_dir, out_name), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
