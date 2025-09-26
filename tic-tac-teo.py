li = [1,2,3,4,5,6,7,8,9]
count = 0

def board(li):
    print("-"*13)
    for i in range(9):
        print(f"| {li[i]} ", end="")
        if (i+1) % 3 == 0:
            print("|\n"+"-"*13)

def play(li, x):
    global count
    if li[x-1] in ['x','o']:
        print("This spot is already taken, try again.")
        return False
    if count % 2 == 0:
        li[x-1] = 'x'
    else:
        li[x-1] = 'o'
    count += 1
    return True

def chek_win(li):
    wins = [(0,1,2) ,(3,4,5) ,(6,7,8),
            (0,3,6),(1,4,7),(2,5,8),
            (0,4,8) ,(2,4,6)]
    for a, b, c in wins:
        if li[a] == li[b] == li[c]:
            return li[a]
    return None

board(li)
for i in range(9):
    while True:
        x = int(input("please enter your number (1-9): "))
        if 1 <= x <= 9 and play(li, x):
            break
        else:
            print("Invalid move, try again.")
    board(li)
    winner = chek_win(li)
    if winner:
        print(f"{winner} wins!")
        break
else:
    print("It's a draw!")