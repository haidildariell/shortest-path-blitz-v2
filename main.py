import os
import heapq

INF = 1 << 62


def main():
    in_dir = "/input"
    out_dir = "/output"
    names = [n for n in os.listdir(in_dir) if n.endswith(".in")]
    if not names:
        return
    name = names[0]
    stem = name[:-3]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    q = nums[2]
    ans = [-1] * q
    if q == 0:
        with open(os.path.join(out_dir, stem + ".out"), "w") as f:
            f.write("")
        return
    qs = nums[3 + 3 * m::2]
    ts = nums[4 + 3 * m::2]
    if m == 0:
        # W4: no edges at all, answer directly.
        for i in range(q):
            if qs[i] == ts[i]:
                ans[i] = 0
    else:
        # W1: stepped C-level slices + one zip loop building adjacency.
        us = nums[3:3 + 3 * m:3]
        vs = nums[4:3 + 3 * m:3]
        ws = nums[5:3 + 3 * m:3]
        adj = [[] for _ in range(n)]
        for u, v, w in zip(us, vs, ws):
            adj[u].append((v, w))
        # Group queries per source.
        by_src = {}
        for i in range(q):
            s = qs[i]
            t = ts[i]
            if s == t:
                ans[i] = 0
            else:
                lst = by_src.get(s)
                if lst is None:
                    by_src[s] = [(i, t)]
                else:
                    lst.append((i, t))
        if by_src:
            dist = [INF] * n
            touched = []
            tgt = bytearray(n)
            inf = INF
            heappush = heapq.heappush
            heappop = heapq.heappop
            for s, qlist in by_src.items():
                # Mark distinct targets in a bytearray; count them once.
                remaining = 0
                for _, t in qlist:
                    if not tgt[t]:
                        tgt[t] = 1
                        remaining += 1
                if remaining == 1 and tgt[s]:
                    # W5: every distinct target is the source itself.
                    for i, _ in qlist:
                        ans[i] = 0
                    tgt[s] = 0
                    continue
                dist[s] = 0
                touched.append(s)
                heap = [(0, s)]
                adj_local = adj
                dist_local = dist
                while heap and remaining:
                    du, u = heappop(heap)
                    if du != dist_local[u]:
                        continue
                    if tgt[u]:
                        remaining -= 1
                        tgt[u] = 0
                    # W2: iterate (v, w) tuples directly.
                    for v, w in adj_local[u]:
                        nd = du + w
                        if nd < dist_local[v]:
                            if dist_local[v] == inf:
                                touched.append(v)
                            dist_local[v] = nd
                            heappush(heap, (nd, v))
                for i, t in qlist:
                    d = dist_local[t]
                    if d != inf:
                        ans[i] = d
                    tgt[t] = 0
                for node in touched:
                    dist_local[node] = inf
                touched.clear()
    out = "\n".join(map(str, ans)) + "\n"
    with open(os.path.join(out_dir, stem + ".out"), "w") as f:
        f.write(out)


if __name__ == "__main__":
    main()
