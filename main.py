import os
from heapq import heappush, heappop


def solve(data):
    # One C-speed parse of every integer; maps are then walked by index.
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    pos = 1
    out = []
    for _ in range(nums[0]):
        n, m, s = nums[pos], nums[pos + 1], nums[pos + 2]
        pos += 3
        hubs = nums[pos:pos + s]
        pos += s
        adj = [[] for _ in range(n)]
        end = pos + 3 * m
        while pos < end:
            adj[nums[pos]].append((nums[pos + 1], nums[pos + 2]))
            pos += 3
        dist = [-1] * n
        heap = []
        for h in hubs:
            if dist[h] != 0:
                dist[h] = 0
                heappush(heap, h)
        count = 0
        total = 0
        while heap:
            p = heappop(heap)
            d = p >> 13
            u = p & 8191
            if d != dist[u]:
                continue
            count += 1
            total += d
            for v, w in adj[u]:
                nd = d + w
                dv = dist[v]
                if dv < 0 or nd < dv:
                    dist[v] = nd
                    heappush(heap, (nd << 13) | v)
        out.append(f"{count} {total}")
    return "\n".join(out) + "\n"


def main():
    names = os.listdir("/input")
    name = names[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    result = solve(data)
    out_name = name.rsplit(".", 1)[0] + ".out" if "." in name else name + ".out"
    with open("/output/" + out_name, "w") as f:
        f.write(result)


if __name__ == "__main__":
    main()
