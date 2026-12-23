# 2 is computer
# 1 is human
# import sys

# sys.setrecursionlimit(4000000)
from functools import lru_cache

def get_winner(board):
    wins = (
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6),
    )

    for a, b, c in wins:
        if board[a] == board[b] == board[c] != 0:
            return board[a]  # winner's symbol

    if not 0 in board:
        return 9

    return None

def get_overall_winner(l):
    final_board = [0] * 9
    for i in range(9):
        final_board[i] = get_winner(l[i])
    return get_winner(final_board)

def minimax_3x3(l: list, depth: int = 0, is_maximising: bool = True) -> int:

    # print(l)
    if w := get_winner(l):
        if w == 9:
            return 0
        if w == 2:
            return 1000000 - depth
        else: return depth - 1000000
    score = -1000000 if is_maximising else 1000000

    for i, v in enumerate(l):
        if v == 0:
            l[i] = 2 if is_maximising else 1
            sc = minimax_3x3(l, depth+1, not is_maximising)
            if (is_maximising and sc > score) or (not is_maximising and sc < score):
                score = sc
            l[i] = 0
    return score

def get_intermediate_results(l, depth, is_maximising):
    """
    get the overall results (big 3x3)
    and get the score by finding the same state in the original 3x3 minimax
    """
    final_board = [0] * 9
    for i in range(9):
        final_board[i] = get_winner(l[i])
    return minimax_3x3(final_board, depth, is_maximising)


INF = 1_000_000

def minimax(
    l: list,
    ll: int,
    depth: int = 0,
    alpha: int = -INF,
    beta: int = INF,
    is_maximising: bool = True,
) -> int:

    if depth == 10:
        return get_intermediate_results(l, depth, is_maximising)

    if w := get_overall_winner(l):
        if w == 9:
            return 0
        if w == 2:
            return INF - depth
        return depth - INF

    if get_winner(l[ll]):
        ll = -1

    if is_maximising:
        best = -INF

        for j in (range(9) if ll == -1 else range(ll, ll + 1)):
            if get_winner(l[j]):
                continue

            for i, v in enumerate(l[j]):
                if v != 0:
                    continue

                l[j][i] = 2

                score = minimax(
                    l,
                    i,
                    depth + 1,
                    alpha,
                    beta,
                    False,
                )

                l[j][i] = 0

                best = max(best, score)
                alpha = max(alpha, best)

                if alpha >= beta:
                    return best

        return best

    else:
        best = INF

        for j in (range(9) if ll == -1 else range(ll, ll + 1)):
            if get_winner(l[j]):
                continue

            for i, v in enumerate(l[j]):
                if v != 0:
                    continue

                l[j][i] = 1

                score = minimax(
                    l,
                    i,
                    depth + 1,
                    alpha,
                    beta,
                    True,
                )

                l[j][i] = 0

                best = min(best, score)
                beta = min(beta, best)

                if alpha >= beta:
                    return best

        return best

def best_move(l, played=-1) -> int:

    move = -1
    score = -100000000
    outer = played

    if get_winner(l[played]):
        played = -1
    INF = 1_000_000


    for j in (range(9) if played==-1 else range(played,played+1)):
        # print(j)
        if get_winner(l[played]):continue
        for i, v in enumerate(l[j]):
            if v == 0:
                l[j][i] = 2
                sc = minimax(
                    l,
                    j,
                    1,
                    -INF,
                    INF,
                    False,
                )

                l[j][i] = 0

                if sc > score:
                    # print('hi', j, i)
                    score = sc
                    move = i
                    outer = j
    # print(outer, move)
    return outer*9 + move

def print_board(l):
    def p(a):
        # return ' ' if p else p
        return ' ' if not a else 'X' if a==1 else 'O'

    for box_i in range(0,9,3):
        for box_j in range(0,9,3):
            for i in range(box_i, box_i + 3):
                for j in range(box_j, box_j + 3):
                    print(f" {p(l[i][j])} ", end='')
                print('|', end='')
            print('')
        print('----------------------------')


def main():
    l = [[0] * 9 for i in range(9)]
    # l = [
    #     [1,1,1,2,2,0,0,0,2],
    #     [1,1,1,2,2,0,0,0,2],
    #     [2,0,0,0,2,1,0,0,0],
    #     [0,0,0,0,0,0,0,0,0],
    #     [0,0,0,0,0,0,0,0,0],
    #     [0,0,0,0,0,0,0,0,0],
    #     [0,0,0,0,0,0,0,0,0],
    #     [0,0,0,0,0,0,0,0,0],
    #     [0,0,0,0,0,0,0,0,0],
    # ]
    # print_board(l)
    # exit()

    while True:
        if w := get_overall_winner(l):
            print_board(l)
            if w == 9:
                print('Draw')
                break
            if w == 2:
                print('Computer wins')
                break
            # therotically unreachable
            print('Player wins')
            break
        while True:
            try:
                i = int(input('> '))
            except KeyboardInterrupt:
                exit(0)
            except:
                continue
            if 0>i or i>80:
                continue
            l[i//9][i%9] = 1
            print_board(l)
            break
        # print(l)
        # break

        if w := get_overall_winner(l):
            if w == 9:
                print('Draw')
                break
            if w == 2:
                print('Computer wins')
                break
            # therotically unreachable
            print('Player wins')
            break
        move = best_move(l, i%9)
        l[move//9][move%9] = 2
        # print(l)
        print_board(l)

