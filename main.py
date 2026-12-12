import os
from heapq import heappop, heappush

INF = 10 ** 30


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        nums = list(map(int, f.read().split()))

    n, m, q = nums[0], nums[1], nums[2]
    adj = [[] for _ in range(n)]
    i = 3
    end = 3 + 3 * m
    while i < end:
        u = nums[i]
        v = nums[i + 1]
        if u != v:  # a self-loop can never shorten a path (weights >= 0)
            adj[u].append((v, nums[i + 2]))
        i += 3

    ans = ["-1"] * q
    by_source = {}
    for idx in range(q):
        s = nums[i]
        t = nums[i + 1]
        i += 2
        if s == t:
            ans[idx] = "0"
        else:
            targets = by_source.get(s)
            if targets is None:
                by_source[s] = {t: [idx]}
            elif t in targets:
                targets[t].append(idx)
            else:
                targets[t] = [idx]

    # One shared dist array for every source; a touched list resets only
    # the entries a search actually set, so many-source cases never pay
    # for a fresh size-N list per source.
    dist = [INF] * n
    push = heappush
    pop = heappop
    for s, targets in by_source.items():
        dist[s] = 0
        touched = [s]
        heap = [(0, s)]
        remaining = len(targets)
        while heap:
            d, u = pop(heap)
            if d != dist[u]:
                continue
            hit = targets.pop(u, None)
            if hit is not None:
                text = str(d)
                for idx in hit:
                    ans[idx] = text
                remaining -= 1
                if remaining == 0:
                    break
            for v, w in adj[u]:
                nd = d + w
                dv = dist[v]
                if nd < dv:
                    if dv == INF:
                        touched.append(v)
                    dist[v] = nd
                    push(heap, (nd, v))
        for v in touched:
            dist[v] = INF

    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write("\n".join(ans))
        f.write("\n")


if __name__ == "__main__":
    main()
