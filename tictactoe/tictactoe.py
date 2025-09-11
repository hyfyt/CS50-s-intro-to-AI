"""
Tic Tac Toe Player
"""

import math
import copy # Used for deep copy.

X = "X"
O = "O"
EMPTY = None


def initial_state():
    """
    Returns starting state of the board.
    """
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):
    """
    Returns player who has the next turn on a board.
    """
    # In the intial game state, X plays first.
    x_cnt = sum(row.count(X) for row in board)
    o_cnt = sum(row.count(O) for row in board)

    if x_cnt <= o_cnt:
        return X
    return O


def actions(board):
    """
    Returns set of all possible actions (i, j) available on the board.
    """
    n = len(board)
    possible_actions = set()

    for i in range(n):
        for j in range(n):
            if board[i][j] == EMPTY:
                possible_actions.add((i, j))
    return possible_actions


def result(board, action):
    """
    Returns the board that results from making move (i, j) on the board.
    """
    row, col = action[0], action[1]
    n = len(board)

    # If action is not valid, raise exception.
    if row >= n or col >= n or board[row][col] != EMPTY or row < 0 or col < 0:
        raise IndexError("Invalid action.")

    # The original board should be left unmodified due to the strategy MinMax.
    # Make a deep copy of the original one and make some changes to it, then return it.    
    new_board = copy.deepcopy(board)
    if player(board) == X:
        new_board[row][col] = X
    else:
        new_board[row][col] = O
    
    return new_board


def winner(board):
    """
    Returns the winner of the game, if there is one.
    """
    for row in board:
        if row[0] == row[1] == row[2] != EMPTY:
            return row[0]
    
    n = len(board)
    for j in range(n):
        if board[0][j] == board[1][j] == board[2][j] != EMPTY:
            return board[0][j]
    
    if board[0][0] == board[1][1] == board[2][2] != EMPTY:
        return board[0][0]
    
    if board[0][2] == board[1][1] == board[2][0] != EMPTY:
        return board[0][2]
    
    return None

def terminal(board):
    """
    Returns True if game is over, False otherwise.
    """
    # If all cells have been filled, the game is over.
    n = len(board)
    for i in range(n):
        for j in range(n):
            if board[i][j] == EMPTY:
                return False
    
    # If someone has won the game, the game is also over.
    if utility(board) == 0:
        return False

    return True


def utility(board):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    """
    if winner(board) == X:
        return 1
    elif winner(board) == O:
        return -1
    else:
        return 0


def minimax(board):
    """
    Returns the optimal action for the current player on the board.
    """
    if terminal(board):
        return None
    
    def max_value(board):
        if terminal(board):
            return utility(board)
        val = -1
        for action in actions(board):
            val = max(val, min_value(result(board, action)))
        return val
    
    def min_value(board):
        if terminal(board):
            return utility(board)
        val = 1
        for action in actions(board):
            val = min(val, max_value(result(board, action)))
        return val

    if player(board) == X:
        optimal_score = -math.inf
        optimal_action = None
        for action in actions(board):
            score = max_value(result(board, action))
            if optimal_score < score:
                optimal_score = score
                optimal_action = action
        return optimal_action
    else:
        optimal_score = math.inf
        optimal_action = None
        for action in actions(board):
            score = min_value(result(board, action))
            if optimal_score > score:
                optimal_score = score
                optimal_action = action
        return optimal_action
