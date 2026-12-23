# 2 is computer
# 1 is human

l = [0] * 9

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

def minimax(l: list, depth: int = 0, is_maximising: bool = True) -> int:

    # print(l)
    if w := get_winner(l):
        if w == 9:
            return 0
        if w == 2:
            return 10 - depth
        else: return depth - 10
    score = -1000 if is_maximising else 1000

    for i, v in enumerate(l):
        if v == 0:
            l[i] = 2 if is_maximising else 1
            sc = minimax(l, depth+1, not is_maximising)
            if (is_maximising and sc > score) or (not is_maximising and sc < score):
                score = sc
            l[i] = 0
    return score

def best_move(l) -> int:
    move = -1
    score = -1000

    for i, v in enumerate(l):
        if v == 0:
            l[i] = 2

            sc = minimax(l, 1, False)

            l[i] = 0

            if sc > score:
                score = sc
                move = i

    return move

def print_board(l):
    print(f" {l[0] if l[0] != 0 else ' '} | {l[1] if l[1] != 0 else ' '} | {l[2] if l[2] != 0 else ' '}")
    print("---+---+---")
    print(f" {l[3] if l[3] != 0 else ' '} | {l[4] if l[4] != 0 else ' '} | {l[5] if l[5] != 0 else ' '}")
    print("---+---+---")
    print(f" {l[6] if l[6] != 0 else ' '} | {l[7] if l[7] != 0 else ' '} | {l[8] if l[8] != 0 else ' '}")

def main():
    global l
    while True:
        if w := get_winner(l):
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
                i = int(input('>'))
            except KeyboardInterrupt:
                exit(0)
            except:
                continue
            if 0>i or i>9:
                continue
            l[i] = 1
            break

        if w := get_winner(l):
            if w == 9:
                print('Draw')
                break
            if w == 2:
                print('Computer wins')
                break
            # therotically unreachable
            print('Player wins')
            break
        l[best_move(l)] = 2
        print_board(l)

