import unittest
import tkinter as tk
from unittest.mock import Mock, patch, mock_open, MagicMock
import sys
sys.path.append("C:\\Users\\LENOVO\\OneDrive\\Documents\\FOLDER HYLMI\\folder tugas akhir pemrograman")

class TestTebakAlaHylmi(unittest.TestCase):
    def setUp(self):
        self.list_kata = "HYLMI\nADMIN\nSISWA\nHIDUP\nCINTA\nMAKAN\nMINUM\nTIDUR\nDUDUK\nMALAS\nJELEK\nSURGA\nCATUR\nKELAR\nSURAT\nKASUR\nBAKAR\nPANAS\nLOKER\nSTUDI\nBADUT\nNIKAH"
        self.mockopen = mock_open(read_data=self.list_kata)
        self.patchajaa = patch("builtins.open", self.mockopen)
        self.patchajaa.start()
        
        self.patcher_tk = patch("tkinter.Tk")
        self.mock_tk = self.patcher_tk.start()
        self.magic_root = MagicMock()
        self.mock_tk.return_value = self.magic_root
        
    def tearDown(self):
        self.patchajaa.stop()
        self.patcher_tk.stop()

    @patch('tkinter.Frame')
    @patch('tkinter.Label')
    @patch('tkinter.Button')
    def test_berhasil(self, mock_button, mock_label, mock_frame):
        from tebakalahylmi import utama
        game = utama()

        self.assertEqual(game.panjang_kata, 5)
        self.assertEqual(game.banyak_percobaan, 4)
        self.assertEqual(game.kesempatan_player, 1)
        self.assertEqual(game.player1_score, 0)
        self.assertEqual(game.player2_score, 0)
        self.assertFalse(game.game_over)
        self.assertEqual(len(game.daftar_kata), 22)

    @patch("tkinter.messagebox.showerror")
    @patch("builtins.open", side_effect=FileNotFoundError)
    def test_file_tidak_ada(self, mock_open, mock_error):
        from tebakalahylmi import utama
        game = utama()
        self.assertTrue(mock_error.called)
        panggilan_pertama = mock_error.call_args_list[0]
        takda = panggilan_pertama[0]
        
        self.assertEqual(takda[0], "Error")
        self.assertIn("tidak ditemukan", takda[1])

    @patch("tkinter.Frame")
    @patch("tkinter.Label")
    @patch("tkinter.Button")
    def test_start_new_game(self, mock_button, mock_label, mock_frame):
        from tebakalahylmi import utama
        game = utama()
        game.start_new_game()

        self.assertEqual(game.kesempatan_player, 1)
        self.assertEqual(len(game.player1_kesempatan), 0)
        self.assertEqual(len(game.player2_kesempatan), 0)
        self.assertEqual(game.coba_coba, "")
        self.assertFalse(game.game_over)
        self.assertIsNotNone(game.target_kata)
        self.assertEqual(len(game.target_kata), game.panjang_kata)

    @patch("tkinter.Frame")
    @patch("tkinter.Label")
    @patch("tkinter.Button")
    def test_key_submitapus(self, mock_button, mock_label, mock_frame):
        from tebakalahylmi import utama
        game = utama()
        game.start_new_game()

        game.key_submitapus("H")
        self.assertEqual(game.coba_coba, "H")

        game.key_submitapus("Y")
        self.assertEqual(game.coba_coba, "HY")

    @patch("tkinter.Frame")
    @patch("tkinter.Label")
    @patch("tkinter.Button")
    def test_key_submitapus_dua(self, mock_button, mock_label, mock_frame):
        from tebakalahylmi import utama
        game = utama()
        game.start_new_game()
        game.coba_coba = "HYLMI"
        game.key_submitapus("BACK")
        self.assertEqual(game.coba_coba, "HYLM")

    @patch("tkinter.Frame")
    @patch("tkinter.Label")
    @patch("tkinter.Button")
    def test_key_submitapus_tiga(self, mock_button, mock_label, mock_frame):
        from tebakalahylmi import utama
        game = utama()
        game.start_new_game()
        game.coba_coba = "HYLMI"
        game.key_submitapus("X")
        self.assertEqual(game.coba_coba, "HYLMI")

    @patch("tkinter.Frame")
    @patch("tkinter.Label")
    @patch("tkinter.Button")
    def test_kata_kurang_huruf(self, mock_button, mock_label, mock_frame):
        from tebakalahylmi import utama
        game = utama()
        game.start_new_game()
        game.coba_coba = "HYL"
        game.submit()
        self.assertEqual(game.kesempatan_player, 1)

    @patch("tkinter.Frame")
    @patch("tkinter.Label")
    @patch("tkinter.Button")
    def test_submit_benar(self, mock_button, mock_label, mock_frame):
        from tebakalahylmi import utama
        game = utama()
        game.start_new_game()
        target = game.target_kata
        game.coba_coba = target
        game.player1_board = [[Mock() for _ in range(game.panjang_kata)] for i in range(game.banyak_percobaan)]
        game.submit()
        self.assertTrue(game.game_over)
        self.assertEqual(game.player1_score, 1)

    @patch("tkinter.Frame")
    @patch("tkinter.Label")
    @patch("tkinter.Button")
    def test_submit_salah(self, mock_button, mock_label, mock_frame):
        from tebakalahylmi import utama
        game = utama()
        game.start_new_game()
        game.target_kata = "HYLMI"
        game.coba_coba = "GAJAH"
        game.player1_board = [[Mock() for _ in range(game.panjang_kata)] for i in range(game.banyak_percobaan)]
        game.player2_board = [[Mock() for _ in range(game.panjang_kata)] for i in range(game.banyak_percobaan)]
        game.submit()

        self.assertEqual(game.kesempatan_player, 2)
        self.assertEqual(game.coba_coba, '')
        self.assertEqual(len(game.player1_kesempatan), 1)

    @patch("tkinter.Frame")
    @patch("tkinter.Label")
    @patch("tkinter.Button")
    def test_game_over(self, mock_button, mock_label, mock_frame):
        from tebakalahylmi import utama
        game = utama()
        game.start_new_game()
        game.target_kata = "HYLMI"
        
        game.player1_board = [[Mock() for _ in range(game.panjang_kata)] for i in range(game.banyak_percobaan)]
        game.player2_board = [[Mock() for _ in range(game.panjang_kata)] for i in range(game.banyak_percobaan)]

        for i in range(game.banyak_percobaan):
            game.kesempatan_player = 1
            game.coba_coba = "GAJAH"
            game.submit()

        for i in range(game.banyak_percobaan):
            if not game.game_over:
                game.kesempatan_player = 2
                game.coba_coba = "LOKER"
                game.submit()

        self.assertTrue(game.game_over)

    @patch("tkinter.Frame")
    @patch("tkinter.Label")
    @patch("tkinter.Button")
    def test_highlightnya_player(self, mock_button, mock_label, mock_frame):
        from tebakalahylmi import utama
        game = utama()
        game.player1_score_label = Mock()
        game.player2_score_label = Mock()

        game.kesempatan_player = 1
        game.highlightnya_player()
        game.player1_score_label.config.assert_called_with(relief="raised", bd=5)

        game.kesempatan_player = 2
        game.highlightnya_player()
        game.player2_score_label.config.assert_called_with(relief="raised", bd=5)
    
    @patch("tkinter.Frame")
    @patch("tkinter.Label")
    @patch("tkinter.Button")
    def test_update_score_display(self, mock_button, mock_label, mock_frame):
        from tebakalahylmi import utama
        game = utama()
        game.player1_score_label = Mock()
        game.player2_score_label = Mock()
        game.player1_score = 3
        game.player2_score = 2
        game.update_score_display()

        game.player1_score_label.config.assert_called_with(text="PLAYER 1 SKOR : 3")
        game.player2_score_label.config.assert_called_with(text="PLAYER 2 SKOR : 2")

    @patch("tkinter.Frame")
    @patch("tkinter.Label")
    @patch("tkinter.Button")
    def test_clear_board(self, mock_button, mock_label, mock_frame):
        """Test clear board"""
        from tebakalahylmi import utama
        game = utama()
        game.player1_board = [[Mock() for _ in range(game.panjang_kata)] for i in range(game.banyak_percobaan)]
        game.player2_board = [[Mock() for _ in range(game.panjang_kata)] for i in range(game.banyak_percobaan)]
        game.clear_board()
        
        for baris in game.player1_board:
            for cell in baris:
                cell.config.assert_called_with(text="", bg="gray")

    @patch("tkinter.Frame")
    @patch("tkinter.Label")
    @patch("tkinter.Button")
    def test_keyboard_input(self, mock_button, mock_label, mock_frame):
        from tebakalahylmi import utama
        game = utama()
        game.start_new_game()
        event = Mock()
        event.char = 'H'
        event.keysym = 'H'
        game.keyboard_input(event)
        self.assertEqual(game.coba_coba, 'H')


class TestIntegrasiTebakKata(unittest.TestCase):
    @patch("tkinter.Tk")
    @patch("tkinter.Frame")
    @patch("tkinter.Label")
    @patch("tkinter.Button")
    def test_permainan_selesai(self, mock_button, mock_label, mock_frame, mock_tk):
        mock_data = "HYLMI\nADMIN\nSISWA\nHIDUP\nCINTA\nMAKAN\nMINUM\nTIDUR\nDUDUK\nMALAS\nJELEK\nSURGA\nCATUR\nKELAR\nSURAT\nKASUR\nBAKAR\nPANAS\nLOKER\nSTUDI\nBADUT\nNIKAH"
        
        with patch("builtins.open", mock_open(read_data=mock_data)):
            from tebakalahylmi import utama
            game = utama()
            game.target_kata = "HYLMI"
            game.player1_board = [[Mock() for _ in range(game.panjang_kata)] for i in range(game.banyak_percobaan)]
            game.player2_board = [[Mock() for _ in range(game.panjang_kata)] for i in range(game.banyak_percobaan)]
            
            game.coba_coba = "ADMIN"
            game.submit()
            self.assertEqual(game.kesempatan_player, 2)
            self.assertFalse(game.game_over)

            game.coba_coba = "SISWA"
            game.submit()
            self.assertEqual(game.kesempatan_player, 1)
            self.assertFalse(game.game_over)

            game.coba_coba = "HYLMI"
            game.submit()
            
            self.assertTrue(game.game_over)
            self.assertEqual(game.player1_score, 1)
            self.assertEqual(game.player2_score, 0)


if __name__ == '__main__':
    unittest.main(verbosity=2)