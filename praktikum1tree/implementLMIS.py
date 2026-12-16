"""
Program Pencarian Largest Monotonically Increasing Subsequence (LMIS)
Menggunakan Struktur Data Tree (dan Fallback Dynamic Programming untuk Input Besar).

"""

from __future__ import annotations

import argparse
import os
import random
import re
import sys
from dataclasses import dataclass, field
from typing import List, Optional, Tuple, Union

Number = Union[int, float]


@dataclass
class TreeNode:
    """Representasi simpul (vertex) pada tree untuk pencarian LMIS."""

    value: Optional[Number]
    index: int
    depth: int = 0
    children: List["TreeNode"] = field(default_factory=list)


class LMISTreeSolver:
    """Menyelesaikan permasalahan LMIS menggunakan tree (serta DP untuk input besar)."""

    def __init__(
        self,
        sequence: List[Number],
        strict: bool = True,
        max_tree_nodes: int = 50000,
    ) -> None:
        self.sequence = sequence
        self.strict = strict
        self.max_tree_nodes = max_tree_nodes
        self.root: Optional[TreeNode] = None
        self.node_count: int = 0
        self.tree_truncated: bool = False
        self.max_length: int = 0
        self.subsequences: List[List[Number]] = []

    def _is_valid_next(self, prev_val: Number, next_val: Number) -> bool:
        if self.strict:
            return next_val > prev_val
        return next_val >= prev_val

    def solve(self) -> Tuple[int, List[List[Number]]]:
        """Membangun tree (jika memungkinkan) dan mencari seluruh LMIS."""
        if not self.sequence:
            self.max_length = 0
            self.subsequences = []
            return 0, []

        # Coba bangun tree terlebih dahulu 
        built = self._build_tree()
        if built:
            self._extract_lmis_from_tree()
        else:
            # Jika tree terlalu besar (eksponensial), menggunakan DP
            self._solve_with_dp()

        return self.max_length, self.subsequences

    def _build_tree(self) -> bool:
        """
        Membangun tree dari urutan bilangan.
        Mengembalikan True jika selesai tanpa melewati batas max_tree_nodes,
        atau False jika terpotong karena ukuran terlalu besar.
        """
        self.root = TreeNode(value=None, index=-1, depth=0)
        self.node_count = 1
        self.tree_truncated = False

        # membangun secara DFS iteratif menggunakan stack agar aman dari batas rekursi Python
        stack: List[TreeNode] = [self.root]

        while stack:
            current = stack.pop()
            start_idx = current.index + 1
            children_to_add: List[TreeNode] = []

            for j in range(start_idx, len(self.sequence)):
                val_j = self.sequence[j]
                if current.value is None or self._is_valid_next(current.value, val_j):
                    self.node_count += 1
                    if self.node_count > self.max_tree_nodes:
                        self.tree_truncated = True
                        self.root = None
                        return False
                    child = TreeNode(
                        value=val_j,
                        index=j,
                        depth=current.depth + 1,
                    )
                    children_to_add.append(child)

            current.children = children_to_add
            # Push terbalik agar urutan DFS tetap dari kiri ke kanan
            for child in reversed(children_to_add):
                stack.append(child)

        return True

    def _extract_lmis_from_tree(self) -> None:
        """Menelusuri tree untuk mencari kedalaman maksimum dan semua jalur LMIS."""
        if self.root is None:
            return

        max_depth = 0
        paths: List[List[Number]] = []

        # DFS iteratif: (node, path_values)
        stack: List[Tuple[TreeNode, List[Number]]] = [(self.root, [])]
        while stack:
            node, path = stack.pop()
            if not node.children:
                if node.depth > max_depth:
                    max_depth = node.depth
                    paths = [path]
                elif node.depth == max_depth and max_depth > 0:
                    paths.append(path)
            else:
                for child in reversed(node.children):
                    assert child.value is not None
                    stack.append((child, path + [child.value]))

        self.max_length = max_depth
        self.subsequences = paths

    def _solve_with_dp(self) -> None:
        """
        Solusi Dynamic Programming O(n^2) sebagai fallback ketika tree terlalu besar
        untuk dibangun penuh di memori.
        """
        n = len(self.sequence)
        dp = [1] * n
        parents: List[List[int]] = [[] for _ in range(n)]

        for i in range(n):
            for j in range(i):
                if self._is_valid_next(self.sequence[j], self.sequence[i]):
                    if dp[j] + 1 > dp[i]:
                        dp[i] = dp[j] + 1
                        parents[i] = [j]
                    elif dp[j] + 1 == dp[i]:
                        parents[i].append(j)

        self.max_length = max(dp)
        results: List[List[Number]] = []
        max_paths_limit = 500  # Batasi rekonstruksi jika kombinasi sangat banyak

        def backtrack(idx: int, current_path: List[Number]) -> None:
            if len(results) >= max_paths_limit:
                return
            if not parents[idx]:
                results.append(list(reversed(current_path)))
                return
            for p in parents[idx]:
                backtrack(p, current_path + [self.sequence[p]])

        for i in range(n):
            if dp[i] == self.max_length:
                backtrack(i, [self.sequence[i]])

        self.subsequences = results

    def render_tree_ascii(self, max_lines: int = 200) -> str:
        """Menghasilkan representasi ASCII dari tree yang telah dibangun."""
        if self.tree_truncated or self.root is None:
            return (
                "[Visualisasi tree penuh dilewati karena jumlah simpul melebihi "
                f"batas {self.max_tree_nodes:,} simpul. Perhitungan tetap akurat "
                "menggunakan Dynamic Programming.]"
            )

        lines: List[str] = ["(ROOT)"]
        truncated_display = False

        def dfs_print(node: TreeNode, prefix: str) -> None:
            nonlocal truncated_display
            if len(lines) >= max_lines:
                truncated_display = True
                return

            total_children = len(node.children)
            for idx, child in enumerate(node.children):
                if len(lines) >= max_lines:
                    truncated_display = True
                    return
                is_last = idx == total_children - 1
                connector = "└── " if is_last else "├── "
                mark = " *" if (not child.children and child.depth == self.max_length) else ""
                lines.append(f"{prefix}{connector}{format_number(child.value)}{mark}")
                next_prefix = prefix + ("    " if is_last else "│   ")
                dfs_print(child, next_prefix)

        dfs_print(self.root, "")
        if truncated_display:
            lines.append(f"... (tampilan dipotong setelah {max_lines} baris)")
        else:
            lines.append("\nKeterangan: tanda '*' menandai daun dengan panjang maksimum (LMIS).")

        return "\n".join(lines)


def format_number(val: Optional[Number]) -> str:
    """Memformat angka agar bilangan bulat tidak tampil sebagai .0."""
    if val is None:
        return "ROOT"
    if isinstance(val, float) and val.is_integer():
        return str(int(val))
    return str(val)


def parse_sequence_text(raw_text: str) -> List[Number]:
    """
    Memparsing string input menjadi list angka (int atau float).
    Mendukung pemisah spasi, koma, titik koma, maupun baris baru.
    """
    cleaned = raw_text.strip()
    if not cleaned:
        raise ValueError("Input urutan bilangan tidak boleh kosong.")

    tokens = [tok for tok in re.split(r"[\s,;]+", cleaned) if tok]
    if not tokens:
        raise ValueError("Tidak ada angka yang terdeteksi pada input.")

    numbers: List[Number] = []
    for tok in tokens:
        try:
            if "." in tok or "e" in tok.lower():
                num = float(tok)
                numbers.append(int(num) if num.is_integer() else num)
            else:
                numbers.append(int(tok))
        except ValueError as exc:
            raise ValueError(f"Token '{tok}' bukan bilangan yang valid.") from exc

    return numbers


def load_sequence_from_file(filepath: str) -> List[Number]:
    """Membaca urutan bilangan dari file teks atau CSV."""
    if not os.path.isfile(filepath):
        raise FileNotFoundError(f"File '{filepath}' tidak ditemukan.")
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()
    return parse_sequence_text(content)


def generate_random_sequence(
    length: int, min_val: int, max_val: int, unique: bool = False
) -> List[Number]:
    """Menghasilkan urutan bilangan acak untuk pengujian."""
    if length <= 0:
        raise ValueError("Panjang urutan harus lebih dari 0.")
    if min_val > max_val:
        raise ValueError("Nilai minimum tidak boleh lebih besar dari nilai maksimum.")
    if unique:
        available = max_val - min_val + 1
        if length > available:
            raise ValueError(
                f"Tidak dapat membuat {length} angka unik pada rentang [{min_val}, {max_val}]."
            )
        return random.sample(range(min_val, max_val + 1), length)
    return [random.randint(min_val, max_val) for _ in range(length)]


def format_result_report(
    solver: LMISTreeSolver, show_tree: bool = True, max_tree_lines: int = 200
) -> str:
    """Menyusun laporan hasil analisis LMIS secara rapi."""
    seq_str = ", ".join(format_number(x) for x in solver.sequence)
    mode_str = "Strictly Increasing (a < b)" if solver.strict else "Non-Decreasing (a <= b)"

    out: List[str] = [
        "=" * 64,
        "HASIL ANALISIS LARGEST MONOTONICALLY INCREASING SUBSEQUENCE",
        "=" * 64,
        f"Urutan Input ({len(solver.sequence)} elemen) : [{seq_str}]",
        f"Mode Perbandingan         : {mode_str}",
        f"Panjang LMIS Maksimum     : {solver.max_length}",
        f"Jumlah Subsequence LMIS   : {len(solver.subsequences)}",
    ]

    if not solver.tree_truncated and solver.root is not None:
        edges = solver.node_count - 1
        out.append(
            f"Statistik Tree            : {solver.node_count} vertex, {edges} edge (Teorema 2-2: e = v - 1)"
        )

    out.append("\nDaftar Subsequence Terpanjang:")
    for idx, subseq in enumerate(solver.subsequences, start=1):
        sub_str = ", ".join(format_number(x) for x in subseq)
        out.append(f"  {idx}. [{sub_str}]")

    if show_tree:
        out.append("\nVisualisasi Tree:")
        out.append("-" * 64)
        out.append(solver.render_tree_ascii(max_lines=max_tree_lines))

    out.append("=" * 64)
    return "\n".join(out)


def save_report_to_file(report: str, filepath: str) -> None:
    """Menyimpan hasil laporan ke file teks."""
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(report + "\n")


def run_interactive_menu() -> None:
    """Menjalankan antarmuka menu interaktif di terminal."""
    strict_mode = True
    show_tree = True
    last_report: Optional[str] = None

    while True:
        mode_label = "Strictly Increasing (<)" if strict_mode else "Non-Decreasing (<=)"
        tree_label = "Aktif" if show_tree else "Nonaktif"

        print("\n" + "=" * 64)
        print(" LARGEST MONOTONICALLY INCREASING SUBSEQUENCE BERBASIS TREE ")
        print("=" * 64)
        print(f"  Pengaturan: Mode = {mode_label} | Tampil Tree = {tree_label}")
        print("-" * 64)
        print("  1. Input urutan bilangan secara manual")
        print("  2. Generate urutan bilangan acak (random)")
        print("  3. Baca urutan bilangan dari file (.txt / .csv)")
        print("  4. Ubah mode perbandingan (< atau <=)")
        print("  5. Ubah tampilan visualisasi tree (Aktif / Nonaktif)")
        print("  6. Simpan hasil terakhir ke file (.txt)")
        print("  0. Keluar")
        print("-" * 64)

        choice = input("Pilih menu [0-6]: ").strip()

        if choice == "0":
            print("Terima kasih. Program selesai.")
            break

        sequence: Optional[List[Number]] = None

        if choice == "1":
            raw = input(
                "Masukkan urutan bilangan (pisahkan dengan spasi atau koma):\n> "
            )
            try:
                sequence = parse_sequence_text(raw)
            except ValueError as err:
                print(f"[Error] {err}")
                continue

        elif choice == "2":
            try:
                length = int(input("Jumlah elemen: ").strip())
                min_val = int(input("Nilai minimum: ").strip())
                max_val = int(input("Nilai maksimum: ").strip())
                uniq_ans = input("Angka harus unik? (y/n) [n]: ").strip().lower()
                sequence = generate_random_sequence(
                    length, min_val, max_val, unique=(uniq_ans == "y")
                )
            except ValueError as err:
                print(f"[Error] {err}")
                continue

        elif choice == "3":
            filepath = input("Masukkan path file (.txt / .csv): ").strip()
            try:
                sequence = load_sequence_from_file(filepath)
            except (FileNotFoundError, ValueError, OSError) as err:
                print(f"[Error] {err}")
                continue

        elif choice == "4":
            strict_mode = not strict_mode
            print(
                "Mode diubah ke: "
                + ("Strictly Increasing (<)" if strict_mode else "Non-Decreasing (<=)")
            )
            continue

        elif choice == "5":
            show_tree = not show_tree
            print("Visualisasi tree: " + ("Aktif" if show_tree else "Nonaktif"))
            continue

        elif choice == "6":
            if last_report is None:
                print("[Info] Belum ada hasil yang bisa disimpan. Jalankan analisis terlebih dahulu.")
                continue
            out_path = input("Nama file tujuan (misal: hasil_lmis.txt): ").strip()
            if not out_path:
                out_path = "hasil_lmis.txt"
            try:
                save_report_to_file(last_report, out_path)
                print(f"[Sukses] Hasil berhasil disimpan ke '{out_path}'.")
            except OSError as err:
                print(f"[Error] Gagal menyimpan file: {err}")
            continue

        else:
            print("[Error] Pilihan tidak valid. Silakan pilih 0-6.")
            continue

        if sequence is not None:
            solver = LMISTreeSolver(sequence, strict=strict_mode)
            solver.solve()
            last_report = format_result_report(solver, show_tree=show_tree)
            print("\n" + last_report)


def build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Mencari Largest Monotonically Increasing Subsequence (LMIS) berbasis Tree."
    )
    # Izinkan angka negatif dengan tanda koma atau format campuran pada argumen CLI
    parser._negative_number_matcher = re.compile(r"^-\d")  # type: ignore[attr-defined]
    parser.add_argument(
        "-i",
        "--input",
        nargs="+",
        help="Urutan bilangan langsung via CLI, contoh: --input 4 1 13 7 0 2 8 11 3",
    )
    parser.add_argument(
        "-f",
        "--file",
        help="Path ke file .txt atau .csv berisi urutan bilangan.",
    )
    parser.add_argument(
        "-r",
        "--random",
        type=int,
        metavar="N",
        help="Generate N bilangan acak untuk diuji.",
    )
    parser.add_argument("--min", type=int, default=0, help="Nilai minimum untuk --random (default: 0).")
    parser.add_argument("--max", type=int, default=50, help="Nilai maksimum untuk --random (default: 50).")
    parser.add_argument(
        "--non-decreasing",
        action="store_true",
        help="Gunakan mode non-decreasing (<=) alih-alih strictly increasing (<).",
    )
    parser.add_argument(
        "--no-tree",
        action="store_true",
        help="Sembunyikan visualisasi ASCII tree pada output.",
    )
    parser.add_argument(
        "-o",
        "--output",
        help="Simpan hasil laporan ke file teks.",
    )
    return parser


def main() -> None:
    parser = build_arg_parser()
    args = parser.parse_args()

    # Jika tidak ada argumen sumber data, menjalankan mode menu interaktif
    if args.input is None and args.file is None and args.random is None:
        run_interactive_menu()
        return

    try:
        if args.input is not None:
            sequence = parse_sequence_text(" ".join(args.input))
        elif args.file is not None:
            sequence = load_sequence_from_file(args.file)
        else:
            sequence = generate_random_sequence(args.random, args.min, args.max)
    except (FileNotFoundError, ValueError, OSError) as err:
        print(f"[Error] {err}", file=sys.stderr)
        sys.exit(1)

    solver = LMISTreeSolver(sequence, strict=not args.non_decreasing)
    solver.solve()
    report = format_result_report(solver, show_tree=not args.no_tree)
    print(report)

    if args.output:
        try:
            save_report_to_file(report, args.output)
            print(f"\n[Sukses] Laporan disimpan ke '{args.output}'.")
        except OSError as err:
            print(f"[Error] Gagal menyimpan file: {err}", file=sys.stderr)
            sys.exit(1)


if __name__ == "__main__":
    main()