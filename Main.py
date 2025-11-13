import tkinter as tk
from tkinter import messagebox

# --- Binary Win Masks ---
WIN_MASKS = [
    0b000000111,  # row 0 (0,1,2)
    0b000111000,  # row 1 (3,4,5)
    0b111000000,  # row 2 (6,7,8)
    0b001001001,  # col 0 (0,3,6)
    0b010010010,  # col 1 (1,4,7)
    0b100100100,  # col 2 (2,5,8)
    0b100010001,  # diag (2,4,6)
    0b001010100,  # diag (0,4,8)
]


class BinaryTicTacToe:
    def __init__(self, root):
        self.root = root
        self.root.title("Binary Tic-Tac-Toe ♟️")

        self.buttons = []
        self.x_mask = 0
        self.o_mask = 0
        self.turn = "X"
        self.moves = 0

        # --- Create UI ---
        self.frame = tk.Frame(root)
        self.frame.pack(pady=20)

        for i in range(9):
            btn = tk.Button(
                self.frame,
                text="",
                font=("Helvetica", 28, "bold"),
                width=4,
                height=2,
                command=lambda i=i: self.handle_move(i),
                bg="#fafafa",
                relief="raised",
            )
            btn.grid(row=i // 3, column=i % 3, padx=5, pady=5)
            self.buttons.append(btn)

        self.info_label = tk.Label(
            root, text="Turn: X", font=("Helvetica", 16), fg="#333"
        )
        self.info_label.pack(pady=10)

        self.binary_label = tk.Label(
            root,
            text="X mask: 000000000  |  O mask: 000000000",
            font=("Courier", 12),
        )
        self.binary_label.pack()

        self.reset_btn = tk.Button(
            root, text="Reset Game", command=self.reset, font=("Helvetica", 12)
        )
        self.reset_btn.pack(pady=10)

    # --- Check for Win ---
    def is_win(self, mask):
        for w in WIN_MASKS:
            if (mask & w) == w:
                return True
        return False

    # --- On Move Click ---
    def handle_move(self, idx):
        if self.buttons[idx]["text"] != "" or self.moves >= 9:
            return

        bit = 1 << idx

        if self.turn == "X":
            self.x_mask |= bit
            self.buttons[idx].config(text="X", fg="#2E86C1")
            if self.is_win(self.x_mask):
                self.end_game("X")
                return
            self.turn = "O"
        else:
            self.o_mask |= bit
            self.buttons[idx].config(text="O", fg="#E74C3C")
            if self.is_win(self.o_mask):
                self.end_game("O")
                return
            self.turn = "X"

        self.moves += 1
        self.update_labels()

        if self.moves == 9:
            self.end_game("Draw")

    # --- Update Label Texts ---
    def update_labels(self):
        self.info_label.config(text=f"Turn: {self.turn}")
        self.binary_label.config(
            text=f"X mask: {self.x_mask:09b}  |  O mask: {self.o_mask:09b}"
        )

    # --- End Game ---
    def end_game(self, winner):
        if winner == "Draw":
            messagebox.showinfo("Game Over", "It's a Draw!")
        else:
            messagebox.showinfo("Game Over", f"Player {winner} Wins! 🎉")

        for b in self.buttons:
            b.config(state="disabled")
        self.info_label.config(text=f"Winner: {winner}")

    # --- Reset Game ---
    def reset(self):
        self.x_mask = 0
        self.o_mask = 0
        self.turn = "X"
        self.moves = 0
        for b in self.buttons:
            b.config(text="", state="normal", bg="#fafafa")
        self.update_labels()
        self.info_label.config(text="Turn: X")


# --- Run the Game ---
if __name__ == "__main__":
    root = tk.Tk()
    game = BinaryTicTacToe(root)
    root.mainloop()
