import random

def get_five_numbers(player_name):
    while True:
        try:
            nums=list(map(int, input(f"{player_name} - Enter 5 numbers (1 to 100) separated by space: ").split()))
            if len(nums) != 5:
                print("Please enter exactly 5 numbers.")
                continue
            if all(1 <= n <= 100 for n in nums):
                return nums
            else:
                print("All numbers must be between 1 and 100.")
        except ValueError:
            print("Please enter valid integers only.")

def play_game():
    computer=[random.randint(1, 100) for _ in range(5)]
    print("Computer numbers:", computer)
    player1=get_five_numbers("Player 1")
    player2=get_five_numbers("Player 2")

    match_p1 =len(set(player1)&set(computer))
    match_p2 =len(set(player2)&set(computer))
    print("Computer numbers:",computer)
    print("Player 1 numbers:",player1)
    print("Player 2 numbers:",player2)
    print("Player 1 matches:",match_p1)
    print("Player 2 matches:",match_p2)

    if match_p1>match_p2:
        print("Player 1 Wins")
    elif match_p2>match_p1:
        print("Player 2 Wins")
    else:
        print("It's a Draw")

play_game()
