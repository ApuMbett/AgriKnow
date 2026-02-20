from __future__ import annotations

import math
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Iterable, List, Sequence, Set, Tuple

import matplotlib.pyplot as plt
import numpy as np
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[2]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.append(str(PROJECT_ROOT))

from constraint import Problem

from src.config.settings import (
    CSP_BENCHMARK_FILENAME,
    CSP_BENCHMARK_SIZES,
    CSP_TIMEOUT_SECONDS,
    GRID_COLS,
    GRID_ROWS,
    KB_PATH,
    RESULTS_DIR,
)
from src.core.reasoner import CropReasoner

GridPos = Tuple[int, int]
ParcelId = str


@dataclass
class SolverStats:
    solution: Dict[ParcelId, str] | None
    nodes_expanded: int
    elapsed_ms: float
    timed_out: bool


def build_grid_positions(
    rows: int = GRID_ROWS, cols: int = GRID_COLS, limit: int | None = None
) -> List[GridPos]:
    positions = [(r, c) for r in range(rows) for c in range(cols)]
    if limit is None:
        return positions
    return positions[:limit]


def parcel_id(position: GridPos) -> ParcelId:
    return f"p_{position[0]}_{position[1]}"


def build_adjacency_edges(
    rows: int = GRID_ROWS, cols: int = GRID_COLS, limit: int | None = None
) -> List[Tuple[ParcelId, ParcelId]]:
    edges: List[Tuple[ParcelId, ParcelId]] = []
    positions_list = build_grid_positions(rows, cols, limit=limit)
    positions = set(positions_list)

    for r, c in positions_list:
        current = parcel_id((r, c))
        right = (r, c + 1)
        down = (r + 1, c)

        if right in positions:
            edges.append((current, parcel_id(right)))
        if down in positions:
            edges.append((current, parcel_id(down)))

    return edges


def flatten_crops(domains: Dict[ParcelId, Sequence[str]]) -> Set[str]:
    return {crop for crop_list in domains.values() for crop in crop_list}


def build_incompatible_pair_set(
    reasoner: CropReasoner, crops: Iterable[str]
) -> Set[Tuple[str, str]]:
    return {tuple(sorted(pair)) for pair in reasoner.incompatible_pairs(crops)}


def are_compatible(
    crop_a: str, crop_b: str, incompatible_pairs: Set[Tuple[str, str]]
) -> bool:
    return tuple(sorted((crop_a, crop_b))) not in incompatible_pairs


def grid_shape_for_n(n: int) -> Tuple[int, int]:
    rows = int(math.sqrt(n))
    cols = math.ceil(n / rows)
    while rows * cols < n:
        rows += 1
    return rows, cols


def build_neighbors(
    edges: List[Tuple[ParcelId, ParcelId]],
) -> Dict[ParcelId, Set[ParcelId]]:
    neighbors: Dict[ParcelId, Set[ParcelId]] = {}
    for left, right in edges:
        neighbors.setdefault(left, set()).add(right)
        neighbors.setdefault(right, set()).add(left)
    return neighbors


def is_consistent(
    variable: ParcelId,
    value: str,
    assignment: Dict[ParcelId, str],
    neighbors: Dict[ParcelId, Set[ParcelId]],
    incompatible_pairs: Set[Tuple[str, str]],
) -> bool:
    for neighbor in neighbors.get(variable, set()):
        if neighbor in assignment and not are_compatible(
            value, assignment[neighbor], incompatible_pairs
        ):
            return False
    return True


def solve_backtracking_base(
    variables: List[ParcelId],
    domains: Dict[ParcelId, List[str]],
    neighbors: Dict[ParcelId, Set[ParcelId]],
    incompatible_pairs: Set[Tuple[str, str]],
    timeout_seconds: float = CSP_TIMEOUT_SECONDS,
) -> SolverStats:
    assignment: Dict[ParcelId, str] = {}
    nodes_expanded = 0
    start = time.perf_counter()
    timed_out = False

    def dfs(index: int) -> Dict[ParcelId, str] | None:
        nonlocal nodes_expanded, timed_out
        if time.perf_counter() - start > timeout_seconds:
            timed_out = True
            return None
        if index == len(variables):
            return assignment.copy()

        variable = variables[index]
        for value in domains[variable]:
            nodes_expanded += 1
            if is_consistent(
                variable, value, assignment, neighbors, incompatible_pairs
            ):
                assignment[variable] = value
                solution = dfs(index + 1)
                if solution is not None:
                    return solution
                if variable in assignment:
                    del assignment[variable]
            if timed_out:
                return None

        return None

    solution = dfs(0)
    elapsed_ms = (time.perf_counter() - start) * 1000.0
    return SolverStats(
        solution=solution,
        nodes_expanded=nodes_expanded,
        elapsed_ms=elapsed_ms,
        timed_out=timed_out,
    )


def select_unassigned_variable_mrv(
    unassigned: List[ParcelId],
    domains: Dict[ParcelId, List[str]],
    neighbors: Dict[ParcelId, Set[ParcelId]],
) -> ParcelId:
    return min(
        unassigned,
        key=lambda var: (
            len(domains[var]),
            -len([n for n in neighbors.get(var, set()) if n in unassigned]),
            var,
        ),
    )


def solve_forward_checking_mrv(
    variables: List[ParcelId],
    domains: Dict[ParcelId, List[str]],
    neighbors: Dict[ParcelId, Set[ParcelId]],
    incompatible_pairs: Set[Tuple[str, str]],
    timeout_seconds: float = CSP_TIMEOUT_SECONDS,
) -> SolverStats:
    nodes_expanded = 0
    start = time.perf_counter()
    timed_out = False

    def dfs(
        assignment: Dict[ParcelId, str],
        current_domains: Dict[ParcelId, List[str]],
    ) -> Dict[ParcelId, str] | None:
        nonlocal nodes_expanded, timed_out
        if time.perf_counter() - start > timeout_seconds:
            timed_out = True
            return None
        if len(assignment) == len(variables):
            return assignment.copy()

        unassigned = [var for var in variables if var not in assignment]
        variable = select_unassigned_variable_mrv(
            unassigned, current_domains, neighbors
        )

        for value in list(current_domains[variable]):
            nodes_expanded += 1
            if not is_consistent(
                variable, value, assignment, neighbors, incompatible_pairs
            ):
                continue

            new_assignment = assignment.copy()
            new_assignment[variable] = value
            new_domains = {var: list(vals) for var, vals in current_domains.items()}
            new_domains[variable] = [value]

            domain_wipeout = False
            for neighbor in neighbors.get(variable, set()):
                if neighbor in new_assignment:
                    continue
                filtered = [
                    candidate
                    for candidate in new_domains[neighbor]
                    if are_compatible(value, candidate, incompatible_pairs)
                ]
                new_domains[neighbor] = filtered
                if not filtered:
                    domain_wipeout = True
                    break

            if domain_wipeout:
                continue

            result = dfs(new_assignment, new_domains)
            if result is not None:
                return result
            if timed_out:
                return None

        return None

    initial_domains = {var: list(values) for var, values in domains.items()}
    solution = dfs({}, initial_domains)
    elapsed_ms = (time.perf_counter() - start) * 1000.0
    return SolverStats(
        solution=solution,
        nodes_expanded=nodes_expanded,
        elapsed_ms=elapsed_ms,
        timed_out=timed_out,
    )


def generate_ml_like_domains(variables: List[ParcelId]) -> Dict[ParcelId, List[str]]:
    patterns = [
        ["rice", "maize", "chickpea"],
        ["maize", "lentil", "rice"],
        ["tea", "rice", "lentil"],
        ["chickpea", "lentil", "maize"],
        ["rice", "tea", "maize"],
        ["lentil", "chickpea", "tea"],
    ]
    domains: Dict[ParcelId, List[str]] = {}
    for idx, variable in enumerate(variables):
        domains[variable] = list(patterns[idx % len(patterns)])
    return domains


def benchmark_csp_solvers(
    reasoner: CropReasoner,
    sizes: Sequence[int] = CSP_BENCHMARK_SIZES,
    timeout_seconds: float = CSP_TIMEOUT_SECONDS,
) -> List[Dict[str, str]]:
    rows_out: List[Dict[str, str]] = []

    for size in sizes:
        rows, cols = grid_shape_for_n(size)
        positions = build_grid_positions(rows, cols, limit=size)
        variables = [parcel_id(pos) for pos in positions]
        edges = build_adjacency_edges(rows, cols, limit=size)
        neighbors = build_neighbors(edges)
        domains = generate_ml_like_domains(variables)
        incompatible_pairs = build_incompatible_pair_set(
            reasoner, flatten_crops(domains)
        )

        base_stats = solve_backtracking_base(
            variables=variables,
            domains=domains,
            neighbors=neighbors,
            incompatible_pairs=incompatible_pairs,
            timeout_seconds=timeout_seconds,
        )
        optimized_stats = solve_forward_checking_mrv(
            variables=variables,
            domains=domains,
            neighbors=neighbors,
            incompatible_pairs=incompatible_pairs,
            timeout_seconds=timeout_seconds,
        )

        if base_stats.timed_out:
            base_time_str = "Timeout > 60s"
            base_nodes_str = "Overflow"
            speedup = "N/A"
        else:
            base_time_str = f"{base_stats.elapsed_ms:.2f}"
            base_nodes_str = str(base_stats.nodes_expanded)
            speedup = (
                f"{base_stats.elapsed_ms / optimized_stats.elapsed_ms:.2f}x"
                if optimized_stats.elapsed_ms > 0
                else "N/A"
            )

        opt_time_str = (
            f"{optimized_stats.elapsed_ms:.2f}"
            if not optimized_stats.timed_out
            else "Timeout > 60s"
        )
        opt_nodes_str = (
            str(optimized_stats.nodes_expanded)
            if not optimized_stats.timed_out
            else "Overflow"
        )

        rows_out.append(
            {
                "Dimensione Problema (N)": str(size),
                "Algoritmo Base (Time ms)": base_time_str,
                "Algoritmo Base (Nodes)": base_nodes_str,
                "Algoritmo Ottimizzato (Time ms)": opt_time_str,
                "Algoritmo Ottimizzato (Nodes)": opt_nodes_str,
                "Speedup Factor": speedup,
            }
        )

    return rows_out


def save_benchmark_csv(rows: List[Dict[str, str]], output_path: Path) -> Path:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    headers = [
        "Dimensione Problema (N)",
        "Algoritmo Base (Time ms)",
        "Algoritmo Base (Nodes)",
        "Algoritmo Ottimizzato (Time ms)",
        "Algoritmo Ottimizzato (Nodes)",
        "Speedup Factor",
    ]

    with output_path.open("w", encoding="utf-8", newline="") as fp:
        fp.write(",".join(headers) + "\n")
        for row in rows:
            fp.write(",".join(row[h] for h in headers) + "\n")

    return output_path


def plot_csp_benchmark(benchmark_rows: list, output_path: Path) -> Path:
    if not benchmark_rows:
        raise ValueError("Nessun dato benchmark disponibile per il grafico CSP.")

    n_values: List[int] = []
    base_times: List[float] = []
    optimized_times: List[float] = []

    for row in benchmark_rows:
        n_val = int(row["Dimensione Problema (N)"])

        base_time_raw = row["Algoritmo Base (Time ms)"]
        if base_time_raw.startswith("Timeout"):
            base_time = float(CSP_TIMEOUT_SECONDS * 1000)
        else:
            base_time = float(base_time_raw)

        opt_time_raw = row["Algoritmo Ottimizzato (Time ms)"]
        if opt_time_raw.startswith("Timeout"):
            opt_time = float(CSP_TIMEOUT_SECONDS * 1000)
        else:
            opt_time = float(opt_time_raw)

        n_values.append(n_val)
        base_times.append(base_time)
        optimized_times.append(opt_time)

    x = np.arange(len(n_values))
    width = 0.36

    plt.figure(figsize=(10, 5.5))
    plt.bar(x - width / 2, base_times, width=width, label="Algoritmo Base")
    plt.bar(
        x + width / 2,
        optimized_times,
        width=width,
        label="Algoritmo Ottimizzato",
    )
    plt.xticks(x, [str(n) for n in n_values])
    plt.xlabel("Dimensione Problema (N)")
    plt.ylabel("Tempo (ms)")
    plt.title("Benchmark CSP: Algoritmo Base vs Algoritmo Ottimizzato")
    plt.yscale("log")
    plt.legend()
    plt.tight_layout()

    output_path.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(output_path, dpi=150)
    plt.close()
    return output_path


def solve_allocation(
    ml_domains: Dict[ParcelId, Sequence[str]],
    reasoner: CropReasoner,
    rows: int = GRID_ROWS,
    cols: int = GRID_COLS,
) -> Dict[ParcelId, str] | None:
    expected_vars = {parcel_id(pos) for pos in build_grid_positions(rows, cols)}
    missing = expected_vars.difference(ml_domains.keys())
    if missing:
        raise ValueError(f"Domini mancanti per le parcelle: {sorted(missing)}")

    for var_name, domain in ml_domains.items():
        if len(domain) == 0:
            raise ValueError(f"Dominio vuoto per la variabile {var_name}")

    incompatible_pairs = build_incompatible_pair_set(
        reasoner, flatten_crops(ml_domains)
    )

    problem = Problem()

    for var_name in sorted(expected_vars):
        problem.addVariable(var_name, list(ml_domains[var_name]))

    for var_a, var_b in build_adjacency_edges(rows, cols):
        problem.addConstraint(
            lambda a, b, pairs=incompatible_pairs: are_compatible(a, b, pairs),
            (var_a, var_b),
        )

    return problem.getSolution()


def example_ml_domains_3x3() -> Dict[ParcelId, List[str]]:
    return {
        "p_0_0": ["rice", "maize", "chickpea"],
        "p_0_1": ["maize", "lentil", "rice"],
        "p_0_2": ["tea", "rice", "lentil"],
        "p_1_0": ["chickpea", "lentil", "maize"],
        "p_1_1": ["rice", "tea", "maize"],
        "p_1_2": ["lentil", "chickpea", "tea"],
        "p_2_0": ["maize", "rice", "lentil"],
        "p_2_1": ["tea", "chickpea", "rice"],
        "p_2_2": ["lentil", "maize", "chickpea"],
    }


def print_solution(
    solution: Dict[ParcelId, str] | None, rows: int = GRID_ROWS, cols: int = GRID_COLS
) -> None:
    if solution is None:
        print("Nessuna soluzione trovata per i vincoli correnti.")
        return

    print("\nAssegnazione CSP trovata:")
    for r in range(rows):
        row_values = []
        for c in range(cols):
            pid = parcel_id((r, c))
            row_values.append(f"{pid}:{solution[pid]}")
        print(" | ".join(row_values))


def main() -> None:
    reasoner = CropReasoner(KB_PATH)

    ml_domains = example_ml_domains_3x3()
    solution = solve_allocation(ml_domains, reasoner, rows=GRID_ROWS, cols=GRID_COLS)

    print("Variabili (parcelle):", len(ml_domains))
    print("Vincoli adiacenza:", len(build_adjacency_edges(GRID_ROWS, GRID_COLS)))
    print_solution(solution, rows=GRID_ROWS, cols=GRID_COLS)

    print("\n=== Benchmark CSP: Backtracking vs Forward Checking + MRV ===")
    benchmark_rows = benchmark_csp_solvers(
        reasoner, sizes=CSP_BENCHMARK_SIZES, timeout_seconds=CSP_TIMEOUT_SECONDS
    )
    for row in benchmark_rows:
        print(
            f"N={row['Dimensione Problema (N)']} | "
            f"Base: {row['Algoritmo Base (Time ms)']} ms, Nodes={row['Algoritmo Base (Nodes)']} | "
            f"Ottimizzato: {row['Algoritmo Ottimizzato (Time ms)']} ms, Nodes={row['Algoritmo Ottimizzato (Nodes)']} | "
            f"Speedup={row['Speedup Factor']}"
        )

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    csv_path = RESULTS_DIR / CSP_BENCHMARK_FILENAME
    saved_csv = save_benchmark_csv(benchmark_rows, csv_path)
    print(f"\nCSV benchmark salvato in: {saved_csv}")

    plot_path = plot_csp_benchmark(
        benchmark_rows,
        RESULTS_DIR / "csp_benchmark.png",
    )
    print(f"Grafico benchmark salvato in: {plot_path}")


if __name__ == "__main__":
    main()
