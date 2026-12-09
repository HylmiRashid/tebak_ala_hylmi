import tkinter as tk
from tkinter import messagebox
import random

class utama:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Tebak Kata ala Hylmi")
        self.root.geometry("900x600")
        self.root.configure(bg="black")
        self.panjang_kata = 5
        self.banyak_percobaan = 4
        try:
            with open("daftar_kata.txt", "r") as self.baca:
                self.daftar_kata= self.baca.read().splitlines()
        except FileNotFoundError:
            messagebox.showerror("Error", "file 'daftar_kata.txt' tidak ditemukan!")
            self.root.destroy()
        except Exception as a:
            messagebox.showerror("Error", f"file terjadi kesalahan: {str(a)}")
        self.target_kata = ""
        self.coba_coba = ""
        self.kesempatan_player = 1
        self.player1_kesempatan = []
        self.player2_kesempatan = []
        self.game_over = False
        self.player1_score = 0
        self.player2_score = 0
        self.pengaturan()
        self.start_new_game()

    def pengaturan(self):
        title_frame = tk.Frame(self.root, bg = "black")
        title_frame.pack(pady=10)
        tk.Label(title_frame, text="Tebak Kata Ala Hylmi", fg = "white",bg = "black", font=("Arial", 25, "bold")).pack(pady=10)
        score_frame = tk.Frame(self.root, bg = "black")
        score_frame.pack(pady=10)
        self.player1_score_label = tk.Label(
           score_frame, text =f"Player1\n{self.player1_score}", fg = "white",
           font = ("Arial", 16, "bold"), bg ="blue", width = 15, height = 5,
           relief="raised",bd = 3
        )
        self.player1_score_label.grid(row=0, column=0, padx = 20)
        self.player2_score_label = tk.Label(
            score_frame, text=f"Player2\n{self.player2_score}", fg = "white", font = ("Arial", 16, "bold"),
            bg="red", width= 15, height=5,relief="raised",bd=3
        )
        self.player2_score_label.grid(row = 0, column=1, padx=20)
        self.pesan_awal = tk.Label(
            self.root, text=f"Player 1 mulai, terdapat {self.panjang_kata} huruf dengan {self.banyak_percobaan} kesempatan",
            font=("Arial",16,"bold"), fg = "white", bg = "gray"
        )
        self.pesan_awal.pack(pady=8)
        self.board_frame = tk.Frame(self.root, bg = "black")
        self.board_frame.pack(pady=10)
        p1_kotak = tk.Frame(self.board_frame, bg = "blue",relief="ridge", bd = 3)
        p1_kotak.grid(row = 0, column=0, padx=15)
        p1_tulisatas_kotak = tk.Label(p1_kotak, text="PLAYER 1", font=("Arial", 18, "bold"), fg = "white", bg ="blue")
        p1_tulisatas_kotak.pack(pady=5)
        self.player1_board = []
        for i in range(self.banyak_percobaan):
            baris_frame =  tk.Frame(p1_kotak, bg = "blue")
            baris_frame.pack(pady=2)
            baris = []
            for j in range(self.panjang_kata):
                cell = tk.Label(baris_frame, text="", font=("Arial",20,"bold"), bg = "black", 
                                fg = "white",width=3, height=1)
                cell.pack(side = "left", padx=2)    
                baris.append(cell)
            self.player1_board.append(baris)
        p2_kotak = tk.Frame(self.board_frame, bg = "red",relief="ridge", bd = 3)
        p2_kotak.grid(row = 0, column=1, padx=15)
        p2_tulisatas_kotak = tk.Label(p2_kotak, text="PLAYER 2", font=("Arial", 18, "bold"), fg = "white", bg ="red")
        p2_tulisatas_kotak.pack(pady=5)
        self.player2_board = []
        for i in range(self.banyak_percobaan):
            baris_frame2 =  tk.Frame(p2_kotak, bg = "red")
            baris_frame2.pack(pady=2)
            baris2 = []
            for j in range(self.panjang_kata):
                cell2 = tk.Label(baris_frame2, text="", font=("Arial",20,"bold"), bg = "gray", 
                                fg = "white",width=3, height=1)
                cell2.pack(side = "left", padx=2)    
                baris2.append(cell2)
            self.player2_board.append(baris2)
        self.guess_label = tk.Label(self.root, text="", font=("Arial",18, "bold" ), bg = "gray", fg = "white")
        self.guess_label.pack(pady=5)
        self.tombolnew_game = tk.Button(self.root, text = "Ulang Game Ges", font=("Arial", 14,"bold"), 
                                         bg = "lightgreen", width=15, height=2,command = self.start_new_game,
                                         relief="raised", bd = 3)
        self.tombolnew_game.pack(pady=10)
        self.root.bind('<Key>', self.keyboard_input)

    def start_new_game(self):
        try:
            kata_valid = [x for x in self.daftar_kata if len(x) == self.panjang_kata]
            if not kata_valid:
                messagebox.showerror("Error", "Kata tersebut panjangnya tidak 5 huruf")
                return
            random.shuffle(kata_valid)
            self.target_kata = kata_valid[0].upper()
            print(f"kata terpilih : {self.target_kata}")
            self.coba_coba = ''
            self.kesempatan_player = 1
            self.player1_kesempatan = []
            self.player2_kesempatan = []
            self.game_over = False
            self.pesan_awal.config(text = f"Player 1 mulai terdapat {self.panjang_kata} huruf dengan {self.banyak_percobaan} kesempatan", fg = "yellow")
            self.guess_label.config(text = "")
            self.update_score_display()
            self.clear_board()
            self.highlightnya_player()
        except Exception as e:
            messagebox.showerror("Error", f"terjadi kesalahan: {str(e)}")

    def clear_board(self):
        for baris in self.player1_board:
            for cell in baris:
                cell.config(text="", bg="gray")
        for baris in self.player2_board:
            for cell in baris:
                cell.config(text="",bg="gray")
    
    def highlightnya_player(self):
        if self.kesempatan_player==1:
            self.player1_score_label.config(relief= "raised", bd = 5)
            self.player2_score_label.config(relief="raised", bd = 3)
        else:
            self.player1_score_label.config(relief="raised",bd=3)
            self.player2_score_label.config(relief="raised",bd=5 )

    def key_submitapus(self,key):
        if self.game_over:
            return
        
        if key == "ENTER":
            self.submit()
        elif key == "BACK":
            self.coba_coba = self.coba_coba[:-1]
            self.update_current_guess_display()
        elif len(self.coba_coba) < self.panjang_kata and key.isalpha():
            self.coba_coba += key.upper()
            self.update_current_guess_display()

    def keyboard_input(self, event):
        if self.game_over:
            return
        key = event.char.upper()
        if key.isalpha() and len(key)==1:
            self.key_submitapus(key)
        elif event.keysym == "Return":
            self.key_submitapus("ENTER")
        elif event.keysym == "BackSpace":
            self.key_submitapus("BACK")

    def update_current_guess_display(self):
        display = self.coba_coba + "_"*(self.panjang_kata-len(self.coba_coba))
        self.guess_label.config(text = f"Tebakan: {''.join(display)}")

    def submit(self):
        if len(self.coba_coba) != self.panjang_kata:
            self.pesan_awal.config(text=f"kata harus {self.panjang_kata} huruf", fg="orange")
            return
        tebakan = self.coba_coba.upper()
        tebakan_player = self.player1_kesempatan if self.kesempatan_player==1 else self.player2_kesempatan
        board = self.player1_board if self.kesempatan_player == 1 else self.player2_board
        tebakan_player.append(tebakan)
        indeks_baris = len(tebakan_player)-1
        for i, letter in enumerate(tebakan):
            cell = board[indeks_baris][i]
            cell.config(text=letter)

            if letter == self.target_kata[i]:
                cell.config(bg = "green")
            elif letter in self.target_kata:
                cell.config(bg = "navy")
            else:
                cell.config(bg="gray")

        if tebakan == self.target_kata:
            self.game_over = True
            if self.kesempatan_player==1:
                self.player1_score +=1
            else:
                self.player2_score +=1
            self.pesan_awal.config(text=f"Selamat Player {self.kesempatan_player} menang!! kata {self.target_kata}")
            self.update_score_display()
            return
        
        if len(tebakan_player) >= self.banyak_percobaan:
            tebakan_player_lain = self.player2_kesempatan if self.kesempatan_player ==1 else self.player1_kesempatan
            if len(tebakan_player_lain) >= self.banyak_percobaan:
                self.game_over = True
                self.pesan_awal.config(text = f"Game Over!, kata yang benar = {self.target_kata}, cupu amat lu!!", fg = "red")
                return
        
        self.kesempatan_player=2 if self.kesempatan_player ==1 else 1
        self.pesan_awal.config(text=f"player {self.kesempatan_player} masukan kata!!", fg = "gold")
        self.coba_coba = ""
        self.update_current_guess_display()
        self.highlightnya_player()

    def update_score_display(self):
        self.player1_score_label.config(text=f"PLAYER 1 SKOR : {self.player1_score}")
        self.player2_score_label.config(text=f"PLAYER 2 SKOR : {self.player2_score}")

    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    game = utama()
    game.run()