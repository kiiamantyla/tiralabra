"""Yksikkötestit tekoälyn heuristiikalle ja expectimax-algoritmille"""

import unittest
from unittest.mock import patch
from ai import count_empty_cells, evaluate_board, expectimax, get_best_move, get_dynamic_depth

class _BaseBoardTestCase(unittest.TestCase):
    """Yhteiset apulaudat tekoälytesteille."""

    def setUp(self):
        self.full_board = [
            [2, 4, 2, 4],
            [4, 2, 4, 2],
            [2, 4, 2, 4],
            [4, 2, 4, 2],
        ]

        self.board = [
            [2, 0, 0, 0],
            [0, 0, 0, 0],
            [0, 0, 0, 0],
            [0, 0, 0, 0],
        ]


class TestAIHeuristic(_BaseBoardTestCase):
    """Testiluokka heuristiikkafunktiolle ja lautatilan laskennalle."""

    def test_count_empty_cells(self):
        """Testaa tyhjien ruutujen laskemisen."""
        self.assertEqual(count_empty_cells(self.board), 15)
        self.assertEqual(count_empty_cells(self.full_board), 0)

    def test_evaluate_snake(self):
        """Testaa, että käärmeheuristiikka painottaa nurkkalaattaa."""
        good_board = [
            [2048, 0, 0, 0],
            [0,    0, 0, 0],
            [0,    0, 0, 0],
            [0,    0, 0, 0],
        ]

        bad_board = [
            [0, 0, 0,    0],
            [0, 0, 0,    0],
            [0, 0, 2048, 0],
            [0, 0, 0,    0],
        ]

        score_good = evaluate_board(good_board)
        score_bad = evaluate_board(bad_board)

        self.assertGreater(score_good, score_bad)

    def test_snake_weights_halve_along_path(self):
        """Testaa painojen puolittumisen koko käärmereitillä."""
        snake_path = [
            (0, 0), (0, 1), (0, 2), (0, 3),
            (1, 3), (1, 2), (1, 1), (1, 0),
            (2, 0), (2, 1), (2, 2), (2, 3),
            (3, 3), (3, 2), (3, 1), (3, 0),
        ]
        scores = []
        for row, column in snake_path:
            board = [[0] * 4 for _ in range(4)]
            board[row][column] = 1
            scores.append(evaluate_board(board))

        for index in range(1, len(scores)):
            self.assertEqual(scores[index - 1], scores[index] * 2)


class TestExpectimaxAlgorithm(_BaseBoardTestCase):
    """Testiluokka expectimax-algoritmille, dynaamiselle syvyydelle ja siirtojen valinnalle."""

    def test_dynamic_depth(self):
        """Testaa hakusyvyyden muuttumisen."""
        self.assertEqual(get_dynamic_depth(self.board, 3), 3)

        five_empty_board = [
            [2, 4, 2, 4],
            [4, 0, 4, 2],
            [0, 4, 0, 4],
            [4, 0, 4, 0],
        ]
        self.assertEqual(get_dynamic_depth(five_empty_board, 3), 4)

        two_empty_board = [
            [2, 0, 2, 4],
            [4, 2, 4, 2],
            [2, 4, 2, 4],
            [4, 2, 0, 2],
        ]
        self.assertEqual(get_dynamic_depth(two_empty_board, 3), 5)

    def test_get_best_move_returns_valid_move(self):
        """Testaa, että palautuu sallittu suunta tai None."""
        board = [
            [2, 4, 0, 0],
            [0, 0, 0, 0],
            [0, 0, 0, 0],
            [0, 0, 0, 0],
        ]

        move = get_best_move(board, depth=2)
        self.assertIn(move, ["left", "right", "up", "down", None])

    def test_get_best_move_can_merge(self):
        """Testaa, että tekoäly osaa siirtää laattoja, kun siirtoja on tarjolla."""
        board = [
            [2, 2, 0, 0],
            [0, 0, 0, 0],
            [0, 0, 0, 0],
            [0, 0, 0, 0],
        ]

        move = get_best_move(board, depth=2)
        self.assertEqual(move, "left")

    def test_get_best_move_no_moves(self):
        """Testaa tilannetta, jossa valideja siirtoja ei ole."""
        move = get_best_move(self.full_board, depth=1)
        self.assertIsNone(move)

    def test_expectimax_depth_zero(self):
        """Testaa expectimax-algoritmia syvyydellä 0."""
        val = expectimax(self.board, depth=0, is_player=True)
        self.assertIsInstance(val, float)

    def test_expectimax_max_node(self):
        """Testaa expectimax-algoritmia max-solmulla."""
        board = [
            [2, 2, 0, 0],
            [0, 0, 0, 0],
            [0, 0, 0, 0],
            [0, 0, 0, 0],
        ]

        val = expectimax(board, depth=1, is_player=True)
        self.assertIsInstance(val, float)

    def test_expectimax_chance_node(self):
        """Testaa expectimax-algoritmia chance-solmulla."""
        val = expectimax(self.board, depth=1, is_player=False)
        self.assertIsInstance(val, float)

    def test_expectimax_no_valid_moves_with_max_node(self):
        """Testaa expectimax-algoritmia max-solmulla kun ei ole valideja siirtoja."""
        val = expectimax(self.full_board, depth=1, is_player=True)
        self.assertIsInstance(val, float)

    def test_expectimax_chance_node_no_empty_cells(self):
        """Testaa expectimax-algoritmia chance-solmulla kun ei ole valideja siirtoja."""
        val = expectimax(self.full_board, depth=1, is_player=False)
        self.assertIsInstance(val, float)


def win_64_heuristic(board):
    """Testiheuristiikka"""
    has_64 = any(cell == 64 for row in board for cell in row)
    return 100000.0 if has_64 else 0.0


class TestExpectimaxWin(unittest.TestCase):
    """Testaa voittoarvon saantia eri lähtötilanteista."""

    def test_64_win(self):
        """Kahdella siirrolla syntyvä 64 tuottaa voittoarvon syvyydellä 3."""
        start_boards = [
            [
                [32, 2,  4, 8],
                [16, 16, 8, 2],
                [4,  8,  2, 4],
                [8,  2,  4, 8],
            ],
            [
                [4, 16, 4, 8],
                [2, 16, 8, 2],
                [4, 32, 2, 4],
                [8, 2,  4, 8],
            ],
            [
                [4,  8,  2,  4],
                [2,  4,  8,  2],
                [32, 16, 16, 0],
                [8,  2,  4,  8],
            ],
        ]

        for board in start_boards:
            with self.subTest(board=board):
                with patch("ai.evaluate_board", side_effect=win_64_heuristic):
                    depth_1_val = expectimax(board, depth=1, is_player=True)
                    depth_3_val = expectimax(board, depth=3, is_player=True)

                    self.assertEqual(depth_1_val, 0.0)
                    self.assertEqual(depth_3_val, 100000.0)
