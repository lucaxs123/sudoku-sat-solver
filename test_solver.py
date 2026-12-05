
import unittest

from interface import EXAMPLE
from Solver_core.solver import solve_sudoku


class TestSudokuSolver(unittest.TestCase):

    # Teste 1: Sudoku com solução
    def test_sudoku_sat(self):

        result = solve_sudoku(EXAMPLE)

        self.assertEqual(result["status"], "SAT")
        self.assertIsNotNone(result["solution"])

    # Teste 2: Sudoku sem solução
    def test_sudoku_unsat(self):

        board = [row[:] for row in EXAMPLE]

        board[0][2] = 5

        result = solve_sudoku(board)

        self.assertEqual(result["status"], "UNSAT")
        self.assertIsNone(result["solution"])

    # Teste 3: Verificação das linhas
    def test_rows(self):

        solution = solve_sudoku(EXAMPLE)["solution"]

        for row in solution:

            self.assertEqual(
                set(row),
                set(range(1, 10))
            )

    # Teste 4: Verificação das colunas
    def test_columns(self):

        solution = solve_sudoku(EXAMPLE)["solution"]

        for col in range(9):

            values = {
                solution[row][col]
                for row in range(9)
            }

            self.assertEqual(
                values,
                set(range(1, 10))
            )

    # Teste 5: Verificação dos quadrantes
    def test_blocks(self):

        solution = solve_sudoku(EXAMPLE)["solution"]

        for br in range(0, 9, 3):

            for bc in range(0, 9, 3):

                values = {
                    solution[row][col]
                    for row in range(br, br + 3)
                    for col in range(bc, bc + 3)
                }

                self.assertEqual(
                    values,
                    set(range(1, 10))
                )

    # Teste 6: Preservação das pistas originais
    def test_original_numbers(self):

        solution = solve_sudoku(EXAMPLE)["solution"]

        for row in range(9):

            for col in range(9):

                if EXAMPLE[row][col] != 0:

                    self.assertEqual(
                        solution[row][col],
                        EXAMPLE[row][col]
                    )

    # Teste 7: Verificação das métricas
    def test_metrics(self):

        result = solve_sudoku(EXAMPLE)

        self.assertEqual(result["variables"], 729)
        self.assertEqual(result["clauses"], 11775)

        self.assertGreaterEqual(
            result["execution_time"], 0
        )

    # Teste 8: Execuções consecutivas
    def test_consecutive_calls(self):

        invalid = [row[:] for row in EXAMPLE]

        invalid[0][2] = 5

        first = solve_sudoku(EXAMPLE)
        second = solve_sudoku(invalid)
        third = solve_sudoku(EXAMPLE)

        self.assertEqual(first["status"], "SAT")
        self.assertEqual(second["status"], "UNSAT")
        self.assertEqual(third["status"], "SAT")

    # Teste 9: Tabuleiro com tamanho inválido
    def test_invalid_size(self):

        with self.assertRaises(ValueError):

            solve_sudoku([[0] * 8 for _ in range(8)])

    # Teste 10: Número inválido
    def test_invalid_number(self):

        board = [row[:] for row in EXAMPLE]

        board[0][2] = 10

        with self.assertRaises(ValueError):

            solve_sudoku(board)


if __name__ == "__main__":
    unittest.main()
