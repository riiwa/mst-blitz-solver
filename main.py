import os


def solve_mst(data: bytes) -> int:
    """Total weight of a minimum spanning tree, or -1 if disconnected."""
    numbers = list(map(int, data.split()))
    vertex_count = numbers[0]
    edge_count = numbers[1]
    if vertex_count == 1:
        return 0
    if edge_count < vertex_count - 1:
        return -1

    ends_u = numbers[2::3]
    ends_v = numbers[3::3]
    weights = numbers[4::3]

    # Cheapest-first edge order; the key calls are C-level list lookups.
    order = sorted(range(edge_count), key=weights.__getitem__)

    # Union-find: a root holds its negative component size, any other
    # entry holds its parent index.
    parent = [-1] * vertex_count
    total = 0
    components = vertex_count

    for i in order:
        u = ends_u[i]
        v = ends_v[i]
        if u == v:
            continue
        # Find u's root, halving the path on the way up.
        while parent[u] >= 0:
            grand = parent[parent[u]]
            if grand < 0:
                u = parent[u]
                break
            parent[u] = grand
            u = grand
        # Find v's root the same way.
        while parent[v] >= 0:
            grand = parent[parent[v]]
            if grand < 0:
                v = parent[v]
                break
            parent[v] = grand
            v = grand
        if u == v:
            continue
        # Union by size: the smaller tree hangs under the larger root.
        if parent[u] > parent[v]:
            u, v = v, u
        parent[u] += parent[v]
        parent[v] = u
        total += weights[i]
        components -= 1
        if components == 1:
            return total

    return -1


def main() -> None:
    """Read the one graph in /input, write its MST weight to /output."""
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    names = sorted(name for name in os.listdir(input_dir) if name.endswith(".in"))
    if not names:
        raise SystemExit("no .in file in input directory")
    input_name = names[0]
    with open(os.path.join(input_dir, input_name), "rb") as f:
        data = f.read()

    answer = solve_mst(data)

    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, input_name[:-3] + ".out"), "wb") as f:
        f.write(f"{answer}\n".encode("ascii"))


if __name__ == "__main__":
    main()
