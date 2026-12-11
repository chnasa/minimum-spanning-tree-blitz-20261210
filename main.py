import heapq
import os
import sys


def _pops(heap):
    pop = heapq.heappop
    while heap:
        yield pop(heap)


def _kruskal(n, edges):
    """One loop body for both orderings: `edges` is a sorted list, or a
    lazy heappop generator (dense case: pops stop once n-1 are taken)."""
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for p in edges:
        w = p >> 32
        u = (p >> 16) & 0xFFFF
        v = p & 0xFFFF
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w
            taken += 1
            if taken == need:
                break
    return total if taken == need else -1


def main():
    # The harness mounts the case at /input and reads /output; under the
    # process driver those mounts are temp dirs named by these env vars
    # (kit CLI MOUNT_POINTS: /input -> MAKEFUN_INPUT_DIR,
    # /output -> MAKEFUN_OUTPUT_DIR). Honor them, defaulting to /input.
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        names = sorted(os.listdir(in_dir))
    except OSError:
        names = []
    if names:
        in_name = names[0]
        in_path = in_dir + "/" + in_name
        out_name = in_name[:-3] + ".out" if in_name.endswith(".in") else in_name + ".out"
        out_path = out_dir + "/" + out_name
        with open(in_path, "rb") as f:
            data = f.read().split()
        to_file = True
    else:
        data = sys.stdin.buffer.read().split()
        to_file = False
        out_path = None

    if not data:
        ans = -1
    else:
        n = int(data[0])
        m = int(data[1]) if len(data) > 1 else 0
        if n <= 1:
            ans = 0
        elif m < n - 1:
            ans = -1
        else:
            nums = list(map(int, data))
            us = nums[2::3]
            vs = nums[3::3]
            ws = nums[4::3]
            edges = [(w << 32) | (u << 16) | v
                     for w, u, v in zip(ws, us, vs) if u != v]
            if m > 50 * n:
                # Dense: heapify in C, pop lazily; only ~n pops needed.
                heapq.heapify(edges)
                ans = _kruskal(n, _pops(edges))
            else:
                edges.sort()
                ans = _kruskal(n, edges)

    out = str(ans).encode() + b"\n"
    if to_file:
        os.makedirs(out_dir, exist_ok=True)
        with open(out_path, "wb") as f:
            f.write(out)
    else:
        sys.stdout.buffer.write(out)


if __name__ == "__main__":
    main()
