
import tkinter as tk
from tkinter import messagebox
from time import perf_counter

from Solver_core.solver import solve_sudoku


# Sudoku de exemplo
EXAMPLE = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9]
]


# Cores da interface
BACKGROUND = "#F1F5F9"
PRIMARY = "#0F766E"
DARK = "#134E4A"
TEXT = "#1E293B"
WHITE = "#FFFFFF"
GRAY = "#E2E8F0"
BORDER = "#94A3B8"
GREEN = "#15803D"
RED = "#DC2626"
SELECTED = "#CCFBF1"


class SudokuInterface:

    def __init__(self, root):

        self.root = root

        self.root.title("Sudoku - Lógica para Computação")
        self.root.geometry("760x800")
        self.root.minsize(600, 720)
        self.root.configure(bg=BACKGROUND)

        self.cells = []
        self.values = []
        self.selected = (0, 2)
        self.updating = False

        self.original = [
            row[:] for row in EXAMPLE
        ]

        # Variáveis da interface
        self.status = tk.StringVar()
        self.counter = tk.StringVar()
        self.result = tk.StringVar(value="—")
        self.time = tk.StringVar(value="—")
        self.variables = tk.StringVar(value="—")
        self.clauses = tk.StringVar(value="—")

        # Construção da interface
        self.create_header()
        self.create_board()
        self.create_legend()
        self.create_buttons()
        self.create_metrics()

        self.load_example()

    # ==========================================
    # CABEÇALHO
    # ==========================================

    def create_header(self):

        header = tk.Frame(
            self.root,
            bg=DARK,
            pady=15
        )

        header.pack(fill="x")

        tk.Label(
            header,
            text="SUDOKU",
            font=("Arial", 27, "bold"),
            bg=DARK,
            fg=WHITE
        ).pack()

        tk.Label(
            header,
            text="Lógica para Computação | Glucose4",
            font=("Arial", 11),
            bg=DARK,
            fg="#CCFBF1"
        ).pack(pady=3)

    # ==========================================
    # TABULEIRO 9x9
    # ==========================================

    def create_board(self):

        tk.Label(
            self.root,
            text="Complete o tabuleiro",
            font=("Arial", 15, "bold"),
            bg=BACKGROUND,
            fg=TEXT
        ).pack(pady=(12, 2))

        tk.Label(
            self.root,
            textvariable=self.counter,
            font=("Arial", 10),
            bg=BACKGROUND,
            fg=TEXT
        ).pack(pady=(0, 8))

        # Estrutura externa do tabuleiro
        board = tk.Frame(
            self.root,
            bg=DARK,
            padx=3,
            pady=3
        )

        board.pack()

        validation = (
            self.root.register(self.validate_input),
            "%P"
        )

        # Criação dos nove quadrantes
        blocks = {}

        for block_row in range(3):

            for block_col in range(3):

                block = tk.Frame(
                    board,
                    bg=BORDER
                )

                block.grid(
                    row=block_row,
                    column=block_col,
                    padx=(0, 3 if block_col < 2 else 0),
                    pady=(0, 3 if block_row < 2 else 0)
                )

                blocks[(block_row, block_col)] = block

        # Criação das 81 células
        for row in range(9):

            cell_row = []
            value_row = []

            for col in range(9):

                color = self.cell_background(row, col)

                variable = tk.StringVar()

                # Identifica o quadrante da célula
                block = blocks[(row // 3, col // 3)]

                # Frame individual para garantir
                # bordas visíveis em todas as células
                cell_frame = tk.Frame(
                    block,
                    bg=BORDER,
                    width=43,
                    height=43
                )

                cell_frame.grid(
                    row=row % 3,
                    column=col % 3,
                    padx=(0, 1),
                    pady=(0, 1)
                )

                cell_frame.grid_propagate(False)

                cell_frame.rowconfigure(0, weight=1)
                cell_frame.columnconfigure(0, weight=1)

                cell = tk.Entry(
                    cell_frame,
                    textvariable=variable,
                    font=("Arial", 20, "bold"),
                    justify="center",
                    bg=color,
                    readonlybackground=color,
                    fg=TEXT,
                    relief="flat",
                    borderwidth=0,
                    highlightthickness=0,
                    insertbackground=TEXT,
                    validate="key",
                    validatecommand=validation
                )

                cell.grid(
                    row=0,
                    column=0,
                    sticky="nsew"
                )

                # Seleção pelo teclado
                cell.bind(
                    "<FocusIn>",
                    lambda e, r=row, c=col:
                    self.select_cell(r, c)
                )

                # Seleção pelo mouse
                cell.bind(
                    "<Button-1>",
                    lambda e, r=row, c=col:
                    self.select_cell(r, c)
                )

                # Navegação pelas setas
                directions = {
                    "<Up>": (-1, 0),
                    "<Down>": (1, 0),
                    "<Left>": (0, -1),
                    "<Right>": (0, 1)
                }

                for key, (dr, dc) in directions.items():

                    cell.bind(
                        key,
                        lambda e, r=row, c=col,
                               a=dr, b=dc:
                        self.move_focus(r + a, c + b)
                    )

                # Apagar com a tecla Delete
                cell.bind(
                    "<Delete>",
                    self.delete_key
                )

                # Detecta alterações nos números
                variable.trace_add(
                    "write",
                    lambda *args, r=row, c=col:
                    self.on_edit(r, c)
                )

                cell_row.append(cell)
                value_row.append(variable)

            self.cells.append(cell_row)
            self.values.append(value_row)

    def cell_background(self, row, col):

        if (row // 3 + col // 3) % 2 == 0:
            return WHITE

        return GRAY

    # ==========================================
    # VALIDAÇÃO DOS NÚMEROS
    # ==========================================

    def validate_input(self, value):

        return (
            value == ""
            or (
                len(value) == 1
                and value in "123456789"
            )
        )

    # ==========================================
    # SELEÇÃO E NAVEGAÇÃO
    # ==========================================

    def select_cell(self, row, col):

        old_row, old_col = self.selected

        old_cell = self.cells[old_row][old_col]

        old_color = self.cell_background(
            old_row,
            old_col
        )

        # Remove o destaque da célula anterior
        old_cell.configure(
            bg=old_color,
            readonlybackground=old_color
        )

        self.selected = (row, col)

        cell = self.cells[row][col]

        # Destaca a célula selecionada
        cell.configure(
            bg=SELECTED,
            readonlybackground=SELECTED
        )

        cell.selection_range(0, tk.END)

    def move_focus(self, row, col):

        if 0 <= row < 9 and 0 <= col < 9:

            self.cells[row][col].focus_set()

            self.select_cell(row, col)

        return "break"

    def delete_key(self, event=None):

        self.clear_cell()

        return "break"

    # ==========================================
    # ALTERAÇÃO DAS RESPOSTAS
    # ==========================================

    def on_edit(self, row, col):

        if self.updating:
            return

        # Remove a cor somente da célula alterada
        self.cells[row][col].configure(fg=TEXT)

        self.update_counter()
        self.reset_metrics()

        self.set_status(
            "Clique em Verificar respostas."
        )

    # ==========================================
    # LEGENDA
    # ==========================================

    def create_legend(self):

        frame = tk.Frame(
            self.root,
            bg=BACKGROUND
        )

        frame.pack(pady=8)

        items = [
            ("● Originais", TEXT),
            ("● Corretos", GREEN),
            ("● Incorretos", RED)
        ]

        for label, color in items:

            tk.Label(
                frame,
                text=label,
                font=("Arial", 10, "bold"),
                bg=BACKGROUND,
                fg=color
            ).pack(
                side="left",
                padx=10
            )

    # ==========================================
    # BOTÕES
    # ==========================================

    def create_buttons(self):

        frame = tk.Frame(
            self.root,
            bg=BACKGROUND
        )

        frame.pack(pady=5)

        buttons = [
            (
                "Verificar respostas",
                self.verify_board,
                PRIMARY,
                WHITE
            ),
            (
                "Limpar célula",
                self.clear_cell,
                GRAY,
                TEXT
            ),
            (
                "Reiniciar",
                self.load_example,
                GRAY,
                TEXT
            )
        ]

        for col, (label, action, bg, fg) in enumerate(buttons):

            tk.Button(
                frame,
                text=label,
                command=action,
                font=("Arial", 11, "bold"),
                bg=bg,
                fg=fg,
                activebackground=bg,
                activeforeground=fg,
                relief="flat",
                cursor="hand2",
                padx=12,
                pady=9
            ).grid(
                row=0,
                column=col,
                padx=4
            )

    # ==========================================
    # PAINEL DE MÉTRICAS
    # ==========================================

    def create_metrics(self):

        panel = tk.Frame(
            self.root,
            bg=WHITE,
            padx=12,
            pady=8,
            highlightbackground=GRAY,
            highlightthickness=1
        )

        panel.pack(
            fill="x",
            padx=30,
            pady=10
        )

        tk.Label(
            panel,
            text="Informações do SAT Solver",
            font=("Arial", 13, "bold"),
            bg=WHITE,
            fg=DARK
        ).pack(pady=4)

        metrics = tk.Frame(
            panel,
            bg=WHITE
        )

        metrics.pack(fill="x")

        items = [
            ("Resultado", self.result),
            ("Tempo total", self.time),
            ("Variáveis", self.variables),
            ("Cláusulas CNF", self.clauses)
        ]

        for col, (label, variable) in enumerate(items):

            metrics.columnconfigure(col, weight=1)

            frame = tk.Frame(
                metrics,
                bg=WHITE
            )

            frame.grid(
                row=0,
                column=col,
                sticky="ew",
                padx=4
            )

            tk.Label(
                frame,
                text=label,
                font=("Arial", 10),
                bg=WHITE,
                fg=TEXT
            ).pack()

            tk.Label(
                frame,
                textvariable=variable,
                font=("Arial", 15, "bold"),
                bg=WHITE,
                fg=DARK
            ).pack(pady=3)

        tk.Frame(
            panel,
            bg=GRAY,
            height=1
        ).pack(
            fill="x",
            pady=6
        )

        self.status_label = tk.Label(
            panel,
            textvariable=self.status,
            font=("Arial", 11),
            bg=WHITE,
            fg=PRIMARY,
            wraplength=510
        )

        self.status_label.pack(pady=6)

    # ==========================================
    # LEITURA DO TABULEIRO
    # ==========================================

    def get_board(self):

        return [
            [
                int(self.values[r][c].get() or 0)
                for c in range(9)
            ]
            for r in range(9)
        ]

    # ==========================================
    # CONTADOR DE CÉLULAS
    # ==========================================

    def update_counter(self):

        filled = sum(
            bool(value)
            for row in self.get_board()
            for value in row
        )

        self.counter.set(
            f"{filled}/81 células preenchidas"
        )

    # ==========================================
    # RESET DAS MÉTRICAS
    # ==========================================

    def reset_metrics(self):

        self.result.set("—")
        self.time.set("—")
        self.variables.set("—")
        self.clauses.set("—")

    def reset_colors(self):

        for row in self.cells:

            for cell in row:

                cell.configure(fg=TEXT)

    def set_status(self, text, color=PRIMARY):

        self.status.set(text)

        self.status_label.configure(fg=color)

    # ==========================================
    # CARREGAR E REINICIAR O SUDOKU
    # ==========================================

    def load_example(self):

        self.updating = True

        for row in range(9):

            for col in range(9):

                cell = self.cells[row][col]

                value = self.original[row][col]

                color = self.cell_background(
                    row,
                    col
                )

                cell.configure(
                    state="normal",
                    fg=TEXT,
                    bg=color,
                    readonlybackground=color
                )

                self.values[row][col].set(
                    str(value) if value else ""
                )

                # Bloqueia os números originais
                if value:

                    cell.configure(
                        state="readonly"
                    )

        self.updating = False

        self.update_counter()
        self.reset_metrics()

        self.set_status(
            "Sudoku carregado. Complete as células vazias."
        )

        # Seleciona a primeira célula vazia
        for row in range(9):

            for col in range(9):

                if self.original[row][col] == 0:

                    self.move_focus(row, col)

                    return

    # ==========================================
    # LIMPAR SOMENTE A CÉLULA SELECIONADA
    # ==========================================

    def clear_cell(self):

        row, col = self.selected

        # Impede apagar números originais
        if self.original[row][col] != 0:

            self.set_status(
                "Os números originais não podem ser apagados.",
                RED
            )

            return

        self.values[row][col].set("")

        self.cells[row][col].configure(
            fg=TEXT
        )

        self.cells[row][col].focus_set()

        self.update_counter()
        self.reset_metrics()

        self.set_status(
            "Célula apagada."
        )

    # ==========================================
    # VERIFICAR RESPOSTAS
    # ==========================================

    def verify_board(self):

        try:

            start = perf_counter()

            board = self.get_board()

            self.reset_colors()
            self.reset_metrics()

            # Verifica o tabuleiro atual
            result = solve_sudoku(board)

            # Obtém a solução de referência
            reference = solve_sudoku(self.original)

            if reference["status"] != "SAT":

                self.set_status(
                    "O desafio original não possui solução.",
                    RED
                )

                return

            solution = reference["solution"]

            correct = 0
            incorrect = 0

            # Verifica os números inseridos
            for row in range(9):

                for col in range(9):

                    original = self.original[row][col]
                    value = board[row][col]
                    cell = self.cells[row][col]

                    # Ignora pistas e células vazias
                    if original != 0 or value == 0:

                        continue

                    # Número correto
                    if (
                        result["status"] == "SAT"
                        or value == solution[row][col]
                    ):

                        cell.configure(fg=GREEN)

                        correct += 1

                    # Número incorreto
                    else:

                        cell.configure(fg=RED)

                        incorrect += 1

            # Tempo total de verificação
            elapsed = perf_counter() - start

            # Atualiza as métricas
            self.result.set(result["status"])

            self.time.set(
                f"{elapsed * 1000:.2f} ms"
            )

            self.variables.set(
                str(result["variables"])
            )

            self.clauses.set(
                str(result["clauses"])
            )

            filled = sum(
                bool(value)
                for row in board
                for value in row
            )

            # Existem respostas incorretas
            if incorrect > 0:

                self.set_status(
                    f"{correct} correta(s) e "
                    f"{incorrect} incorreta(s). "
                    "Corrija os números vermelhos.",
                    RED
                )

            # Tabuleiro incompatível
            elif result["status"] == "UNSAT":

                self.set_status(
                    "As respostas não são compatíveis.",
                    RED
                )

            # Sudoku completo
            elif filled == 81:

                self.set_status(
                    "Parabéns! Sudoku completo!",
                    GREEN
                )

                messagebox.showinfo(
                    "Parabéns!",
                    "Você resolveu o Sudoku corretamente!"
                )

            # Nenhuma resposta inserida
            elif correct == 0:

                self.set_status(
                    "Preencha as células vazias para jogar."
                )

            # Respostas corretas
            else:

                self.set_status(
                    f"{correct} resposta(s) correta(s). "
                    "Continue jogando!",
                    GREEN
                )

        except Exception as error:

            self.set_status(
                "Erro durante a verificação.",
                RED
            )

            messagebox.showerror(
                "Erro no solver",
                str(error)
            )


# ==============================================
# EXECUÇÃO DO PROGRAMA
# ==============================================

if __name__ == "__main__":

    root = tk.Tk()

    app = SudokuInterface(root)

    root.mainloop()
