import keyboard
import random
from math import log


SIZE = 4
cont = False
l = [[0] * SIZE for i in range(SIZE)]
l = [
    [
        4,
        0,
        0,
        0,
    ],
    [
        32,
        8,
        0,
        0,
    ],
    [
        32,
        8,
        64,
        8,
    ],
    [
        2048,
        0,
        0,
        0,
    ],
]


def clear(x):
    global l
    for i in l:
        for j in range(len(i)):
            if i[j] < x:
                i[j] = 0


def spawn(check_end=False):
    global cont
    open = []
    m = 2
    for i in range(len(l)):
        for j in range(len(l[i])):
            m = max(m, l[i][j])
            if l[i][j] == 0:
                open.append((i, j))
    if not open:
        return -1
    if check_end:
        return
    if not cont and m == 2048:
        ans = input("Game Won!! would you like to continue? (Y/n)")
        if ans.lower() == "n":
            exit()
        else:
            cont = True
    i, j = random.choice(open)
    high = max(2, int(2 ** (log(m, 2) - 6)))
    high_2 = max(2, high // 2)
    high_4 = max(2, high // 4)
    clear(high_4)
    l[i][j] = random.choice([high_4] * 15 + [high_2 * 2] * 3 + [high])


def flip(l):
    l2 = [[0] * len(l) for i in range(len(l[0]))]
    for i in range(len(l[0])):
        for j in range(len(l)):
            l2[i][j] = l[j][i]

    return l2


def handle_move(l, e):
    if e in ["up", "down"]:
        l = flip(l)
    for i in range(len(l)):
        a = []
        for j in l[i]:
            if j != 0:
                a.append(j)
        if e == "right" or e == "down":
            j = len(a) - 1
            while 0 < j:
                if a[j] == a[j - 1]:
                    a.pop(j)
                    a[j - 1] *= 2
                    j -= 1
                j -= 1
            l[i] = [0] * (SIZE - len(a)) + a
        else:
            j = 0
            while len(a) - 1 > j:
                if a[j] == a[j + 1]:
                    a.pop(j)
                    a[j] *= 2
                j += 1
            l[i] = a + [0] * (SIZE - len(a))
    if e in ["up", "down"]:
        l = flip(l)


def p(l):
    print(
        f"\033[{SIZE * 2 + 1}A\033[J", end="", flush=True
    )  # {n} lines up and J for clearing
    print("--------" * SIZE + "-", flush=True)
    for i in l:
        print("| ", end="")
        for j in i:
            print(j if j != 0 else " ", end="\t| ")
        print("\n" + "--------" * SIZE + "-")
    # print()


def exit_game(msg):
    print(msg)
    print(f"score:{sum([sum(i) for i in l])}")
    exit()


def deep_copy(l):
    return [i.copy() for i in l]


def is_game_ended():
    ended = True
    for i in ["up", "down", "left", "right"]:
        before = deep_copy(l)
        handle_move(before, i)
        if before != l:
            ended = False
            break


# main
print("\n" * (SIZE * 2))
spawn()

before = []
import time

# moves = ["down", "left", "down", "down", "down"] * 24
# for i in range(len(moves)):
#     p(l)
#     time.sleep(0.01)
#     if spawn() == -1:
#         print("fail")
#         print(i)
#         exit()
#     handle_move(moves[i])
while True:
    p(l)
    while True:
        try:
            event = keyboard.read_event()
        except KeyboardInterrupt:
            exit()
        if event.event_type == keyboard.KEY_DOWN:
            if event.name not in ["up", "down", "left", "right"]:
                continue
            new_l = deep_copy(l)
            handle_move(new_l, event.name)
            if new_l != l:
                l = new_l
                break
    if is_game_ended():
        exit_game("game end: lose:(")
    spawn()
