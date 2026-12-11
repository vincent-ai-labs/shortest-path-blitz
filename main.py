#!/usr/bin/env python3
"""Exact single-source shortest-path solver for make.fun's Shortest Path Blitz.

Reads one case from /input/<id>.in (the only file in /input) and writes one
answer per query to /output/<id>.out. Standard input is closed and standard
output is not read by the grader, so the file paths are the interface. When
/input does not exist (local runs), stdin/stdout are used instead.

Input format: first line N M Q, then M lines "u v w" (directed edge u -> v
of weight w), then Q lines "s t" (query). Nodes are 0..N-1, weights are
non-negative integers (0 <= w <= 10^12). Output: one line per query, the
exact minimum total weight from s to t, or -1 when unreachable; s == t
answers 0.

Method: Dijkstra with a binary heap, once per distinct source, stopping as
soon as every target asked from that source is settled. Identical (s, t)
pairs are answered once. When every edge weight is at most 2, Dial's
bucket algorithm replaces the heap (same exact answers, no log factor).
Distances are exact Python integers (paths can pass 2**53). A single
distance array is reused across sources and only touched nodes are reset,
so many-source cases pay no O(N) per source. Standard library only.
"""

import os
import sys
from heapq import heappop, heappush

INF = 1 << 62  # above any possible path: (N-1) * 10**12 <= ~2.5e16


def _dijkstra_heap(s, targets, adj, dist, touched):
    """Heap Dijkstra from s; stops when every node in targets is settled.

    targets is a set, mutated (settled nodes removed). Returns nothing;
    dist holds the distances of every node reached so far.
    """
    dist[s] = 0
    touched.append(s)
    heap = [(0, s)]
    push = heappush
    pop = heappop
    remaining = len(targets)
    if s in targets:
        targets.discard(s)
        remaining -= 1
        if remaining == 0:
            return
    while heap:
        d, u = pop(heap)
        if d != dist[u]:
            continue
        if u in targets:
            targets.discard(u)
            remaining -= 1
            if remaining == 0:
                return
        for v, w in adj[u]:
            nd = d + w
            if nd < dist[v]:
                if dist[v] == INF:
                    touched.append(v)
                dist[v] = nd
                push(heap, (nd, v))


def _dijkstra_dial(s, targets, adj, dist, touched):
    """Dial's bucket Dijkstra for weights 0..2, from s.

    Pending distances always lie within [d, d+2] of the distance d now
    being settled: every queued node was relaxed from a node at distance
    at most d, over an edge of weight at most 2. So three circular
    buckets hold every pending node, no O(n) bucket array is allocated
    per source, and there is no scan over empty buckets. Buckets are
    processed in increasing distance order, so a node popped from its
    bucket with a matching distance is settled. A stale bucket entry
    (a node later reached shorter) is skipped by the distance check.
    Same early-stop contract as the heap version.
    """
    dist[s] = 0
    touched.append(s)
    buckets = ([s], [], [])
    remaining = len(targets)
    if s in targets:
        targets.discard(s)
        remaining -= 1
        if remaining == 0:
            return
    d = 0
    while True:
        bucket = buckets[d % 3]
        while bucket:
            u = bucket.pop()
            if dist[u] != d:
                continue
            if u in targets:
                targets.discard(u)
                remaining -= 1
                if remaining == 0:
                    return
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    if dist[v] == INF:
                        touched.append(v)
                    dist[v] = nd
                    buckets[nd % 3].append(v)
        if buckets[(d + 1) % 3] or buckets[(d + 2) % 3]:
            d += 1
            while not buckets[d % 3]:
                d += 1
        else:
            return


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    n = nums[0]
    m = nums[1]
    q = nums[2]
    idx = 3

    adj = [[] for _ in range(n)]
    max_w = 0
    for _ in range(m):
        u = nums[idx]
        v = nums[idx + 1]
        w = nums[idx + 2]
        idx += 3
        adj[u].append((v, w))
        if w > max_w:
            max_w = w

    # Group queries by source; identical (s, t) pairs share one answer.
    by_source = {}
    for qi in range(q):
        s = nums[idx]
        t = nums[idx + 1]
        idx += 2
        per_src = by_source.get(s)
        if per_src is None:
            by_source[s] = {t: [qi]}
        elif t in per_src:
            per_src[t].append(qi)
        else:
            per_src[t] = [qi]

    answers = [-1] * q
    dist = [INF] * n
    touched = []
    use_dial = max_w <= 2
    for s, per_src in by_source.items():
        targets = set(per_src)
        if use_dial:
            _dijkstra_dial(s, targets, adj, dist, touched)
        else:
            _dijkstra_heap(s, targets, adj, dist, touched)
        for t, qids in per_src.items():
            d = dist[t]
            if d != INF:
                for qi in qids:
                    answers[qi] = d
        for node in touched:
            dist[node] = INF
        touched.clear()

    return "\n".join(map(str, answers)) + ("\n" if answers else "")


def main():
    in_path = None
    out_path = None
    if os.path.isdir("/input"):
        ins = sorted(f for f in os.listdir("/input") if f.endswith(".in"))
        if ins:
            name = ins[0]
            in_path = os.path.join("/input", name)
            base = name[:-3]
            os.makedirs("/output", exist_ok=True)
            out_path = os.path.join("/output", base + ".out")
    if in_path is not None:
        with open(in_path, "rb") as f:
            data = f.read()
        result = solve(data)
        with open(out_path, "w") as f:
            f.write(result)
    else:
        data = sys.stdin.buffer.read()
        sys.stdout.write(solve(data))


if __name__ == "__main__":
    main()
