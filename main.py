"""Minimum Spanning Tree Blitz: fastest exact MST solver.

Reads one graph from /input/<id>.in (the only file in /input) and writes
the exact MST total weight, or -1 when disconnected, to /output/<id>.out.
Python 3.13, standard library only. Kruskal with union-find; all weights
are exact Python ints (weights reach 2**62 - 1, totals pass 2**63).
"""
import os

def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = None
    for entry in os.listdir(in_dir):
        if entry.endswith(".in"):
            name = entry
            break
    if name is None:
        name = os.listdir(in_dir)[0]
    case_id = name[:-3] if name.endswith(".in") else name
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read().split()
    nums = list(map(int, data))
    n = nums[0]
    m = nums[1]
    if n == 1:
        ans = 0
    else:
        us = nums[2::3]
        vs = nums[3::3]
        ws = nums[4::3]
        edges = sorted(zip(ws, us, vs))
        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1
        for w, u, v in edges:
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
        ans = total if taken == need else -1
    out_path = os.path.join(out_dir, case_id + ".out")
    with open(out_path, "w") as f:
        f.write(str(ans))
        f.write("\n")
    os.chmod(out_path, 0o644)

if __name__ == "__main__":
    main()
