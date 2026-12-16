import random
import time

BOARD_SIZE = 8
KNIGHT_MOVES = [
    (2, 1), (1, 2), (-1, 2), (-2, 1),
    (-2, -1), (-1, -2), (1, -2), (2, -1)
]


def is_valid(x: int, y: int, board: list[list[int]]) -> bool:
    return 0 <= x < BOARD_SIZE and 0 <= y < BOARD_SIZE and board[x][y] == 0


def attacks_square(x1: int, y1: int, x2: int, y2: int) -> bool:
    dx = abs(x1 - x2)
    dy = abs(y1 - y2)
    return (dx == 2 and dy == 1) or (dx == 1 and dy == 2)


def count_onward_moves(x: int, y: int, board: list[list[int]]) -> int:
    count = 0
    for dx, dy in KNIGHT_MOVES:
        nx, ny = x + dx, y + dy
        if is_valid(nx, ny, board):
            count += 1
    return count


def get_sorted_next_moves(
    x: int,
    y: int,
    step: int,
    board: list[list[int]],
    start_x: int,
    start_y: int,
    closed: bool
) -> list[tuple[int, int]]:
    candidates = []
    for dx, dy in KNIGHT_MOVES:
        nx, ny = x + dx, y + dy
        if is_valid(nx, ny, board):
            degree = count_onward_moves(nx, ny, board)
            priority_bonus = 0
            if closed and step == BOARD_SIZE * BOARD_SIZE - 1:
                priority_bonus = -10 if attacks_square(nx, ny, start_x, start_y) else 10
            elif closed and step >= BOARD_SIZE * BOARD_SIZE - 6:
                dist = abs(nx - start_x) + abs(ny - start_y)
                priority_bonus = -1 if dist <= 3 else 0
            candidates.append((priority_bonus, degree, random.random(), nx, ny))
    candidates.sort(key=lambda item: (item[0], item[1], item[2]))
    return [(nx, ny) for _, _, _, nx, ny in candidates]


def solve_tour_backtrack(
    x: int,
    y: int,
    step: int,
    board: list[list[int]],
    path: list[tuple[int, int]],
    start_x: int,
    start_y: int,
    closed: bool,
    nodes_visited: list[int],
    max_nodes: int
) -> bool:
    nodes_visited[0] += 1
    if nodes_visited[0] > max_nodes:
        return False

    if step == BOARD_SIZE * BOARD_SIZE:
        if not closed:
            return True
        return attacks_square(x, y, start_x, start_y)

    next_moves = get_sorted_next_moves(x, y, step, board, start_x, start_y, closed)
    for nx, ny in next_moves:
        board[nx][ny] = step + 1
        path.append((nx, ny))
        if solve_tour_backtrack(
            nx, ny, step + 1, board, path, start_x, start_y, closed, nodes_visited, max_nodes
        ):
            return True
        path.pop()
        board[nx][ny] = 0

    return False


def find_knights_tour(
    start_x: int,
    start_y: int,
    closed: bool = False,
    retries: int = 500,
    max_nodes_per_try: int = 1500
) -> tuple[list[list[int]], list[tuple[int, int]]] | None:
    for _ in range(retries):
        board = [[0 for _ in range(BOARD_SIZE)] for _ in range(BOARD_SIZE)]
        board[start_x][start_y] = 1
        path = [(start_x, start_y)]
        nodes_visited = [0]
        if solve_tour_backtrack(
            start_x, start_y, 1, board, path, start_x, start_y, closed, nodes_visited, max_nodes_per_try
        ):
            return board, path
    return None


def print_board(board: list[list[int]]) -> None:
    print("\nMatriks Urutan Kunjungan (1..64):")
    print("-" * 41)
    for row in board:
        print(" | ".join(f"{cell:2d}" for cell in row))
        print("-" * 41)


def print_path_summary(path: list[tuple[int, int]], closed: bool) -> None:
    coords = [f"({x},{y})" for x, y in path]
    if closed:
        coords.append(f"({path[0][0]},{path[0][1]}) [menyerang awal]")
    print("\nRute Perjalanan (baris, kolom):")
    print(" -> ".join(coords))
    print(f"Total langkah tercatat: {len(path)} kotak")
    if closed:
        can_attack = attacks_square(path[-1][0], path[-1][1], path[0][0], path[0][1])
        print(f"Kotak akhir menyerang kotak awal (Closed Tour): {can_attack}")


def plot_tour(path: list[tuple[int, int]], closed: bool, filename: str = "knights_tour_route.png") -> None:
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("\n[Info] 'matplotlib' belum terpasang. Lewati penyimpanan gambar rute.")
        print("Install dengan: pip install matplotlib")
        return

    fig, ax = plt.subplots(figsize=(7, 7))

    for r in range(BOARD_SIZE):
        for c in range(BOARD_SIZE):
            color = "#F0D9B5" if (r + c) % 2 == 0 else "#B58863"
            rect = plt.Rectangle((c, BOARD_SIZE - 1 - r), 1, 1, facecolor=color, edgecolor="gray", linewidth=0.5)
            ax.add_patch(rect)

    xs = [c + 0.5 for _, c in path]
    ys = [BOARD_SIZE - 1 - r + 0.5 for r, _ in path]

    ax.plot(xs, ys, color="#111111", linewidth=1.6, zorder=3, label="Jalur Kuda")
    if closed and len(xs) > 1:
        ax.plot(
            [xs[-1], xs[0]],
            [ys[-1], ys[0]],
            color="#D62828",
            linewidth=1.6,
            linestyle="--",
            zorder=3,
            label="Penutup Closed Tour"
        )

    ax.scatter([xs[0]], [ys[0]], color="#0077B6", s=80, zorder=4, label="Start (1)")
    ax.scatter([xs[-1]], [ys[-1]], color="#E63946", s=80, zorder=4, label=f"End ({len(path)})")

    for idx, (px, py) in enumerate(zip(xs, ys), start=1):
        ax.text(px, py, str(idx), ha="center", va="center", fontsize=7.5, fontweight="bold", color="#1A1A1A", zorder=5)

    ax.set_xlim(0, BOARD_SIZE)
    ax.set_ylim(0, BOARD_SIZE)
    ax.set_xticks([i + 0.5 for i in range(BOARD_SIZE)])
    ax.set_xticklabels(range(BOARD_SIZE))
    ax.set_yticks([i + 0.5 for i in range(BOARD_SIZE)])
    ax.set_yticklabels(reversed(range(BOARD_SIZE)))
    ax.set_aspect("equal")
    tour_type = "Closed Tour" if closed else "Open Tour"
    ax.set_title(f"Knight's Tour ({tour_type}) - Papan 8x8")
    ax.legend(loc="upper right", fontsize=8)
    plt.tight_layout()
    plt.savefig(filename, dpi=200)
    plt.close(fig)
    print(f"\nGambar rute tersimpan di: {filename}")


def parse_coord(prompt: str) -> int:
    while True:
        raw = input(prompt).strip()
        if raw.isdigit():
            val = int(raw)
            if 0 <= val < BOARD_SIZE:
                return val
        print(f"Masukkan angka bulat antara 0 sampai {BOARD_SIZE - 1}.")


def main() -> None:
    print("=== THE KNIGHT'S TOUR (8x8) ===")
    start_x = parse_coord("Masukkan baris awal (0-7): ")
    start_y = parse_coord("Masukkan kolom awal (0-7): ")

    while True:
        mode = input("Pilih jenis tour (a = Open Tour, b = Closed Tour): ").strip().lower()
        if mode in ("a", "b"):
            break
        print("Pilihan tidak valid. Ketik 'a' atau 'b'.")

    is_closed = mode == "b"
    print("Sedang mencari rute, harap tunggu...")
    t0 = time.perf_counter()
    result = find_knights_tour(start_x, start_y, closed=is_closed)
    elapsed = time.perf_counter() - t0

    if result is None:
        print(f"Rute belum ditemukan dalam {elapsed:.2f} detik. Coba jalankan ulang.")
        return

    board, path = result
    print(f"Rute ditemukan dalam {elapsed:.3f} detik.")
    print_board(board)
    print_path_summary(path, is_closed)

    save_img = input("\nSimpan gambar visualisasi rute ke PNG? (y/n): ").strip().lower()
    if save_img == "y":
        out_name = "closed_tour.png" if is_closed else "open_tour.png"
        plot_tour(path, closed=is_closed, filename=out_name)


if __name__ == "__main__":
    main()