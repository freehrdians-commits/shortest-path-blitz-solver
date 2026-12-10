"""Shortest Path Blitz: fastest exact solver.

Reads one case from /input/<id>.in and writes the answers to
/output/<id>.out. Standard input/output are not used.

Input:  N M Q, then M lines "u v w" (directed edge u -> v, weight w),
then Q lines "s t" (query). Output: one exact integer per query, the
least total weight from s to t, or -1 when t is unreachable (0 when
s == t). Weights are non-negative integers up to 10**12, so exact
Python ints are used throughout (never floats).

Method: Dijkstra with a binary heap, once per distinct query source,
stopping as soon as every target of that source is settled. Queries
sharing a source share one run; repeated (s, t) pairs are answered
once. Distance and target-marker arrays are reused across sources with
stamp arrays, so no O(N) clearing is paid per source, and the hot loop
uses only list indexing (no dict lookups per popped node).
"""

import os
from heapq import heappop, heappush


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    names = sorted(n for n in os.listdir(in_dir) if n.endswith(".in"))
    name = names[0]
    case_id = name[:-3]

    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))

    n = nums[0]
    m = nums[1]
    q = nums[2]

    ans = [-1] * q

    if m == 0:
        # No edges: only s == t is reachable, at distance 0.
        pos = 3
        for i in range(q):
            if nums[pos] == nums[pos + 1]:
                ans[i] = 0
            pos += 2
    else:
        graph = [[] for _ in range(n)]
        pos = 3
        for _ in range(m):
            u = nums[pos]
            v = nums[pos + 1]
            w = nums[pos + 2]
            pos += 3
            graph[u].append((v, w))

        # Group queries by source, then by target (dedupe repeats).
        by_source = {}
        for i in range(q):
            s = nums[pos]
            t = nums[pos + 1]
            pos += 2
            tgt = by_source.get(s)
            if tgt is None:
                by_source[s] = {t: [i]}
            else:
                idxs = tgt.get(t)
                if idxs is None:
                    tgt[t] = [i]
                else:
                    idxs.append(i)

        dist = [0] * n
        seen = [0] * n
        tmark = [0] * n
        tpos = [0] * n
        stamp = 0
        hpush = heappush
        hpop = heappop

        for s, tgt in by_source.items():
            if len(tgt) == 1 and s in tgt:
                # Every query from this source asks s -> s.
                for i in tgt[s]:
                    ans[i] = 0
                continue

            stamp += 1
            tvals = [-1] * len(tgt)
            for k, t in enumerate(tgt):
                tmark[t] = stamp
                tpos[t] = k
            dist[s] = 0
            seen[s] = stamp
            heap = [(0, s)]
            remaining = len(tgt)

            while heap:
                d, u = hpop(heap)
                if dist[u] != d or seen[u] != stamp:
                    continue
                if tmark[u] == stamp:
                    tvals[tpos[u]] = d
                    remaining -= 1
                    if remaining == 0:
                        break
                for v, w in graph[u]:
                    nd = d + w
                    if seen[v] != stamp:
                        seen[v] = stamp
                        dist[v] = nd
                        hpush(heap, (nd, v))
                    elif nd < dist[v]:
                        dist[v] = nd
                        hpush(heap, (nd, v))

            for k, (t, idxs) in enumerate(tgt.items()):
                val = tvals[k]
                for i in idxs:
                    ans[i] = val

    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, case_id + ".out")
    with open(out_path, "wb") as f:
        f.write("\n".join(map(str, ans)).encode("ascii"))
        f.write(b"\n")


if __name__ == "__main__":
    main()
