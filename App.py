def play(board):
    """
    Simple rule-based AI to play Tic-Tac-Toe.
    The AI always plays as 'O' and assumes the opponent is 'X'.
    """

    # Winning combinations
    win_positions = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # columns
        [0, 4, 8], [2, 4, 6]              # diagonals
    ]

    # Helper function to find a winning move
    def can_win(player):
        for a, b, c in win_positions:
            line = [board[a], board[b], board[c]]
            if line.count(player) == 2 and line.count('') == 1:
                return [a, b, c][line.index('')]
        return None

    # Determine whose turn it is
    x_count = board.count('x')
    o_count = board.count('o')
    player = 'o' if x_count > o_count else 'x'
    opponent = 'x' if player == 'o' else 'o'

    # 1. Take the center if board is empty
    if not ('x' in board or 'o' in board):
        return 4

    # 2. Try to win
    if player == 'o':
        win_move = can_win('o')
        if win_move is not None:
            return win_move

    # 3. Block opponent's winning move
    block_move = can_win('x')
    if block_move is not None:
        return block_move

    # 4. Take the center if available
    if board[4] == '':
        return 4

    # 5. Take a corner if available
    for i in [0, 2, 6, 8]:
        if board[i] == '':
            return i

    # 6. Take a side if available
    for i in [1, 3, 5, 7]:
        if board[i] == '':
            return i

    # 7. Board full
    return -1


# Test cases to confirm output
boards = [
    ['', '', '', '', '', '', '', '', ''],                 # empty board
    ['x', 'x', '', '', 'o', '', '', '', ''],             # block X
    ['x', 'x', 'o', '', 'o', '', '', 'x', ''],           # win opportunity
    ['x', '', '', '', 'x', '', '', '', 'o'],             # random mid game
    ['x', 'o', 'x', 'x', 'o', 'o', 'o', 'x', 'x']        # full board
]

for i, b in enumerate(boards, 1):
    print(f"Test {i}: Board = {b}")
    print("AI plays position:", play(b))
    print()
