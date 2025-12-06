"""Tic-Tac-Toe (Крестики-Нолики) — игра для 2 игроков на одном компьютере с GUI на Tkinter.
Запуск: python tic_tac_toe_tkinter.py

Функциональность:
- Поле 3x3, кликайте по ячейкам, чтобы поставить X или O.
- Поменяйте игроков по очереди.
- Отображается статус (ход, победа, ничья).
- Кнопки: НОВАЯ ИГРА (сброс поля), СБРОС СЧЁТА (обнуляет счёт).
"""

import tkinter as tk
from tkinter import messagebox


class TicTacToeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Крестики-Нолики — 2 игрока")
        self.root.resizable(False, False)

        self.current_player = "X"  # X начинает
        self.board = [None] * 9  # 0..8
        self.buttons = []
        self.scores = {"X": 0, "O": 0, "Draws": 0}
        
        self._build_ui()
        self._update_status()

    def _build_ui(self):
        top_frame = tk.Frame(self.root, padx=10, pady=10)
        top_frame.grid(row=0, column=0)

        # status label
        self.status_var = tk.StringVar()
        status_label = tk.Label(top_frame, textvariable=self.status_var, font=(None, 14))
        status_label.grid(row=0, column=0, columnspan=3, pady=(0, 8))

        # board buttons 3x3
        board_frame = tk.Frame(top_frame)
        board_frame.grid(row=1, column=0)

        for i in range(9):
            b = tk.Button(board_frame, text="", width=6, height=3,
                          font=(None, 24, 'bold'), command=lambda i=i: self.on_cell_click(i))
            r = i // 3
            c = i % 3
            b.grid(row=r, column=c, padx=4, pady=4)
            self.buttons.append(b)

        # control buttons
        ctrl_frame = tk.Frame(self.root, padx=10, pady=6)
        ctrl_frame.grid(row=1, column=0)

        new_game_btn = tk.Button(ctrl_frame, text="НОВАЯ ИГРА", command=self.new_game, width=12)
        new_game_btn.grid(row=0, column=0, padx=6)

        reset_scores_btn = tk.Button(ctrl_frame, text="СБРОС СЧЁТА", command=self.reset_scores, width=12)
        reset_scores_btn.grid(row=0, column=1, padx=6)

        quit_btn = tk.Button(ctrl_frame, text="ВЫХОД", command=self.root.quit, width=12)
        quit_btn.grid(row=0, column=2, padx=6)

        # score display
        score_frame = tk.Frame(self.root, padx=10, pady=8)
        score_frame.grid(row=2, column=0)

        self.score_var = tk.StringVar()
        score_label = tk.Label(score_frame, textvariable=self.score_var, font=(None, 12))
        score_label.grid(row=0, column=0)

    def on_cell_click(self, index: int):
        if self.board[index] is not None:
            return  # уже занято
        self.board[index] = self.current_player
        self.buttons[index].configure(text=self.current_player, state=tk.DISABLED)

        winner = self.check_winner()
        if winner:
            if winner == "Draw":
                self.scores["Draws"] += 1
                self.status_var.set("Ничья!")
                messagebox.showinfo("Ничья", "Ничья — никто не выиграл.")
            else:
                self.scores[winner] += 1
                self.status_var.set(f"Победил {winner}!")
                messagebox.showinfo("Победа", f"Игрок {winner} победил!")
            self._end_round()
            return

        # смена игрока
        self.current_player = "O" if self.current_player == "X" else "X"
        self._update_status()

    def check_winner(self):
        b = self.board
        lines = [
            (0, 1, 2), (3, 4, 5), (6, 7, 8),  # строки
            (0, 3, 6), (1, 4, 7), (2, 5, 8),  # столбцы
            (0, 4, 8), (2, 4, 6)              # диагонали
        ]
        for (i, j, k) in lines:
            if b[i] is not None and b[i] == b[j] == b[k]:
                return b[i]
        if all(cell is not None for cell in b):
            return "Draw"
        return None

    def _end_round(self):
        # отключаем все кнопки
        for btn in self.buttons:
            btn.configure(state=tk.DISABLED)
        self._update_score_label()

    def new_game(self):
        self.board = [None] * 9
        for btn in self.buttons:
            btn.configure(text="", state=tk.NORMAL)
        # следующий игрок — тот, кто потерял или если была ничья — тот, кто начинал ранее меняется
        # для простоты пусть всегда начинает X (можно изменить на чередование)
        self.current_player = "X"
        self._update_status()

    def reset_scores(self):
        if messagebox.askyesno("Сброс счёта", "Вы уверены, что хотите сбросить счёт?"):
            self.scores = {"X": 0, "O": 0, "Draws": 0}
            self._update_score_label()

    def _update_status(self):
        self.status_var.set(f"Ход игрока: {self.current_player}")
        self._update_score_label()

    def _update_score_label(self):
        self.score_var.set(f"Счёт — X: {self.scores['X']}  O: {self.scores['O']}  Ничьи: {self.scores['Draws']}")


if __name__ == '__main__':
    root = tk.Tk()
    app = TicTacToeApp(root)
    root.mainloop()
