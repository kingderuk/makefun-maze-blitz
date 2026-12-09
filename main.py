import os


_WALL_ROW = b"\x03" * 256
_trans = bytearray([3] * 256)
_trans[46] = 0  # '.'
_trans[83] = 0  # 'S'
_trans[69] = 0  # 'E'
_TRANS_TABLE = bytes(_trans)


def _solve_maze(grid: bytearray, w: int, s_idx: int, e_idx: int) -> int:
    grid[s_idx] = 1
    grid[e_idx] = 2
    q_s = [s_idx]
    q_e = [e_idx]
    steps = 0

    while q_s and q_e:
        steps += 1
        if len(q_s) <= len(q_e):
            cur = q_s
            nxt = q_s = []
            m = 1
            o = 2
        else:
            cur = q_e
            nxt = q_e = []
            m = 2
            o = 1

        append = nxt.append
        for u in cur:
            v = u + 1
            val = grid[v]
            if val == 0:
                grid[v] = m
                append(v)
            elif val == o:
                return steps

            v = u - 1
            val = grid[v]
            if val == 0:
                grid[v] = m
                append(v)
            elif val == o:
                return steps

            v = u + w
            val = grid[v]
            if val == 0:
                grid[v] = m
                append(v)
            elif val == o:
                return steps

            v = u - w
            val = grid[v]
            if val == 0:
                grid[v] = m
                append(v)
            elif val == o:
                return steps

    return -1


def main() -> None:
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    entries = os.listdir(in_dir)
    fname = entries[0] if len(entries) == 1 else next(f for f in entries if f.endswith(".in"))
    in_path = os.path.join(in_dir, fname)
    base = fname[:-3] if fname.endswith(".in") else os.path.splitext(fname)[0]
    out_path = os.path.join(out_dir, base + ".out")

    with open(in_path, "rb") as f:
        data = f.read()

    if b"\r" in data:
        data = data.replace(b"\r", b"")
    if not data.endswith(b"\n"):
        data += b"\n"

    pos = data.find(b"\n")
    t = int(data[:pos])
    pos += 1

    wall_row = _WALL_ROW
    trans_table = _TRANS_TABLE
    out = []

    for _ in range(t):
        nl = data.find(b"\n", pos)
        r_b, c_b = data[pos:nl].split()
        r = int(r_b)
        c = int(c_b)
        pos = nl + 1

        w = c + 1
        end_pos = pos + r * w
        chunk = data[pos:end_pos]
        pos = end_pos

        s_idx = chunk.index(83) + w
        e_idx = chunk.index(69) + w

        pad = wall_row[:w] if w <= 256 else b"\x03" * w
        grid = bytearray(pad)
        grid += chunk.translate(trans_table)
        grid += pad

        out.append(str(_solve_maze(grid, w, s_idx, e_idx)))

    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "wb") as f:
        f.write(("\n".join(out) + "\n").encode("ascii"))


if __name__ == "__main__":
    main()
