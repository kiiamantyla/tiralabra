"""Yksikkötestit 2048-pelin sovelluslogiikalla"""

import unittest

from game import merge_row, move_left, move_right, move_up, move_down

class TestGameLogic(unittest.TestCase):
    """Testiluokka siirtologiikalle"""
    def setUp(self):
        self.board = [
            [2, 2, 0, 0],
            [2, 2, 0, 4],
            [0, 0, 0, 0],
            [0, 4, 0, 4]
        ]
        self.expected_score = 16

    def test_merge_row(self):
        """Testaa rivin yhdistymisen"""
        row = [2, 2, 0, 0]
        new_row, score = merge_row(row)
        self.assertEqual(new_row, [4, 0, 0, 0])
        self.assertEqual(score, 4)

    def test_merge_full_row(self):
        """Testaa täyden rivin yhdistymisen ja muita reunatapauksia"""
        row_1 = [2, 2, 2, 2]
        row_2 = [2, 2, 2, 4]
        row_3 = [2, 2, 4, 4]
        row_4 = [2, 4, 8, 16]
        row_5 = [4, 4, 8, 16]
        new_row_1, score_1 = merge_row(row_1)
        new_row_2, score_2 = merge_row(row_2)
        new_row_3, score_3 = merge_row(row_3)
        new_row_4, score_4 = merge_row(row_4)
        new_row_5, score_5 = merge_row(row_5)
        self.assertEqual(new_row_1, [4, 4, 0, 0])
        self.assertEqual(new_row_2, [4, 2, 4, 0])
        self.assertEqual(new_row_3, [4, 8, 0, 0])
        self.assertEqual(new_row_4, row_4)
        self.assertEqual(new_row_5, [8, 8, 16, 0])
        self.assertEqual(score_1, 8)
        self.assertEqual(score_2, 4)
        self.assertEqual(score_3, 12)
        self.assertEqual(score_4, 0)
        self.assertEqual(score_5, 8)

    def test_move_left(self):
        """Testaa koko laudan siirtoa vasemmalle"""
        new_board, score = move_left(self.board)
        expected_board = [
            [4, 0, 0, 0],
            [4, 4, 0, 0],
            [0, 0, 0, 0],
            [8, 0, 0, 0]
        ]
        self.assertEqual(new_board, expected_board)
        self.assertEqual(score, self.expected_score)

    def test_move_right(self):
        """Testaa laudan siirtoa oikealle"""
        new_board, score = move_right(self.board)
        expected_board = [
            [0, 0, 0, 4],
            [0, 0, 4, 4],
            [0, 0, 0, 0],
            [0, 0, 0, 8]
        ]
        self.assertEqual(new_board, expected_board)
        self.assertEqual(score, self.expected_score)

    def test_move_up(self):
        """Testaa laudan siirtoa ylöspäin"""
        new_board, score = move_up(self.board)
        expected_board = [
            [4, 4, 0, 8],
            [0, 4, 0, 0],
            [0, 0, 0, 0],
            [0, 0, 0, 0]
        ]
        self.assertEqual(new_board, expected_board)
        self.assertEqual(score, self.expected_score)


    def test_move_down(self):
        """Testaa laudan siirtoa alaspäin"""
        new_board, score = move_down(self.board)
        expected_board = [
            [0, 0, 0, 0],
            [0, 0, 0, 0],
            [0, 4, 0, 0],
            [4, 4, 0, 8]
        ]
        self.assertEqual(new_board, expected_board)
        self.assertEqual(score, self.expected_score)
