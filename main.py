"""MST Blitz entry: exact minimum spanning tree weight, fast.

Input contract (from the kit): a single file /input/<id>.in holds
"n m" followed by m lines "u v w". Vertices are 0-indexed in the file
as given to the solver. The answer is the exact total weight of a
minimum spanning tree, or -1 if the graph is disconnected, written
to /output/<id>.out. Weights can reach 2**62 - 1 and totals can pass
2**63, so every weight stays a Python int end to end.

Algorithm: Kruskal. Edges are sorted once by weight; union-find uses
union by size with path halving inlined in the scan loop, which keeps
the per-edge work to a handful of list lookups. The scan stops as
soon as n - 1 edges are taken, so dense graphs with a light spanning
tree never pay for the heavy tail of the sorted list.
"""
import os


def solve(nums):
    n = nums[0]
    if n == 1:
        return 0
    if nums[1] < n - 1:
        # Too few edges to connect n vertices; skip the sort entirely.
        return -1
    # Column views of the flat token stream: u, v, w repeating.
    edges = sorted(zip(nums[4::3], nums[2::3], nums[3::3]))
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        # Find with path halving, inlined for both endpoints.
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru == rv:
            continue
        if size[ru] < size[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        size[ru] += size[rv]
        total += w
        taken += 1
        if taken == need:
            return total
    return -1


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
    with open(os.path.join(in_dir, name), "rb") as fh:
        nums = list(map(int, fh.read().split()))
    answer = solve(nums)
    out_path = os.path.join(out_dir, case_id + ".out")
    with open(out_path, "w") as fh:
        fh.write(str(answer))
        fh.write("\n")
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
