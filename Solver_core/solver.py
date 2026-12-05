
from itertools import combinations
from time import perf_counter
from pysat.solvers import Glucose4


# ==========================================
# VARIÁVEIS PROPOSICIONAIS
# ==========================================

mapping_to_int = {}
mapping_from_int = {}

counter = 1

for qi in range(1, 4):
    for qj in range(1, 4):
        for mi in range(1, 4):
            for mj in range(1, 4):
                for value in range(1, 10):

                    proposition = f"{value}_{mi}_{mj}_{qi}_{qj}"

                    mapping_to_int[proposition] = counter
                    mapping_from_int[counter] = proposition

                    counter += 1


def literal(row, col, value):

    qi = row // 3 + 1
    qj = col // 3 + 1

    mi = row % 3 + 1
    mj = col % 3 + 1

    proposition = f"{value}_{mi}_{mj}_{qi}_{qj}"

    return mapping_to_int[proposition]


# ==========================================
# CONSTRUÇÃO DA FÓRMULA CNF
# ==========================================

def build_formula():

    formula = []

    # Restrição 1:
    # Cada célula possui no máximo um número.

    for row in range(9):
        for col in range(9):

            literals = [
                literal(row, col, value)
                for value in range(1, 10)
            ]

            for a, b in combinations(literals, 2):
                formula.append([-a, -b])

    # Restrição 2:
    # Nenhum número se repete em uma linha.

    for row in range(9):
        for value in range(1, 10):

            literals = [
                literal(row, col, value)
                for col in range(9)
            ]

            for a, b in combinations(literals, 2):
                formula.append([-a, -b])

    # Restrição 3:
    # Nenhum número se repete em uma coluna.

    for col in range(9):
        for value in range(1, 10):

            literals = [
                literal(row, col, value)
                for row in range(9)
            ]

            for a, b in combinations(literals, 2):
                formula.append([-a, -b])

    # Restrição 4:
    # Nenhum número se repete em um bloco 3x3.

    for block_row in range(0, 9, 3):
        for block_col in range(0, 9, 3):
            for value in range(1, 10):

                literals = [
                    literal(row, col, value)

                    for row in range(
                        block_row, block_row + 3
                    )

                    for col in range(
                        block_col, block_col + 3
                    )
                ]

                for a, b in combinations(literals, 2):
                    formula.append([-a, -b])

    # Restrição 5:
    # Cada célula possui pelo menos um número.

    for row in range(9):
        for col in range(9):

            formula.append([
                literal(row, col, value)
                for value in range(1, 10)
            ])

    return formula


# Fórmula base, sem os números iniciais.
BASE_FORMULA = build_formula()


# ==========================================
# VALIDAÇÃO DO TABULEIRO
# ==========================================

def validate_board(board):

    if len(board) != 9:
        raise ValueError("O tabuleiro deve possuir 9 linhas.")

    for row in board:

        if len(row) != 9:
            raise ValueError(
                "Cada linha deve possuir 9 colunas."
            )

        for value in row:

            if type(value) is not int or not 0 <= value <= 9:

                raise ValueError(
                    "Os valores devem ser inteiros de 0 a 9."
                )


# ==========================================
# RESOLUÇÃO DO SUDOKU
# ==========================================

def solve_sudoku(board):

    start = perf_counter()

    validate_board(board)

    # Evita acumular cláusulas entre execuções.
    formula = list(BASE_FORMULA)

    # Adiciona os números preenchidos como
    # cláusulas unitárias.

    for row in range(9):
        for col in range(9):

            value = board[row][col]

            if value != 0:

                formula.append([
                    literal(row, col, value)
                ])

    solution = None

    # Executa o SAT Solver.
    with Glucose4(bootstrap_with=formula) as solver:

        satisfiable = solver.solve()

        if satisfiable:

            solution = [
                [0] * 9 for _ in range(9)
            ]

            model = solver.get_model()

            # Interpreta as variáveis verdadeiras.
            for number in model:

                if number <= 0:
                    continue

                proposition = mapping_from_int[number]

                value, mi, mj, qi, qj = map(
                    int,
                    proposition.split("_")
                )

                row = (qi - 1) * 3 + mi - 1
                col = (qj - 1) * 3 + mj - 1

                solution[row][col] = value

    elapsed = perf_counter() - start

    return {
        "status": "SAT" if satisfiable else "UNSAT",
        "solution": solution,
        "variables": len(mapping_to_int),
        "clauses": len(formula),
        "execution_time": elapsed
    }
