from random import choice
import sys


def play_odd_eve():
    player_choice = input("\nPlease enter..\nO for Odd,\nE for Eve\n")

    if (player_choice.lower() not in ["o", "e"]):
        play_odd_eve()

    def bat_first(runs):
        batting = input("\nPick a number from 1 to 6\n")

        if (batting not in ["1", "2", "3", "4", "5", "6"]):
            bat_first(runs)

        comp_bowl = choice("123456")

        print(f"\nYou chose: {batting}          Python chose: {comp_bowl}")

        if batting == comp_bowl:
            print(f"Total runs: {runs}")
            print("\nYou are OUT !!")
            print(
                f"\nYour turn to bowl !! Defend the target !! Target = {runs + 1}")
            c_chase(runs, 0)
        else:
            runs = runs + int(batting)
            print(f"Total runs: {runs}")
            bat_first(runs)

    def bowl_first(runs):
        bowling = input("\nPick a number from 1 to 6\n")

        if (bowling not in ["1", "2", "3", "4", "5", "6"]):
            bowl_first(runs)

        comp_bat = choice("123456")

        print(f"\nYou chose: {bowling}          Python chose: {comp_bat}")

        if bowling == comp_bat:
            print(f"Total runs: {runs}")
            print("\nPython is OUT !!")
            print(
                f"\nYour turn to bat !! Chase the target !! Target = {runs + 1}")
            u_chase(runs, 0)
        else:
            runs = runs + int(comp_bat)
            print(f"Total runs: {runs}")
            bowl_first(runs)

    def u_chase(target, u_runs):
        batting = input("\nPick a number from 1 to 6\n")

        if (batting not in ["1", "2", "3", "4", "5", "6"]):
            c_chase(target, u_runs)

        comp_bowl = choice("123456")

        print(f"\nYou chose: {batting}          Python chose: {comp_bowl}")

        if u_runs < target:
            if batting == comp_bowl:
                print(
                    f"Total runs: {u_runs}         Target: {target + 1}")
                print("\nYou are OUT !!")
                print("\nSorry !! You lose the match !!")
                if __name__ == "__main__":
                    sys.exit("\nBetter luck next time !!")
                else:
                    return
            else:
                u_runs = u_runs + int(batting)
                print(
                    f"Total runs: {u_runs}         Target: {target + 1}")
                if u_runs > target:
                    print("\nHurray !! You win the match !!")
                    if __name__ == "__main__":
                        sys.exit("\nSee you next time ! Bye !!!")
                    else:
                        return
                else:
                    u_chase(target, u_runs)

        else:
            if batting == comp_bowl:
                print(
                    f"Total runs: {u_runs}         Target: {target + 1}")
                print("\nYou are OUT !!")
                print(f"\nWOW !! It's a Tie game !!")
                if __name__ == "__main__":
                    sys.exit("\nSee you next time ! Bye !!!")
                else:
                    return
            else:
                u_runs = u_runs + int(batting)
                print(
                    f"Total runs: {u_runs}         Target: {target + 1}")
                if u_runs > target:
                    print("\nHurray !! You win the match !!")
                    if __name__ == "__main__":
                        sys.exit("\nSee you next time ! Bye !!!")
                    else:
                        return
                else:
                    u_chase(target, u_runs)

    def c_chase(target, c_runs):
        bowling = input("\nPick a number from 1 to 6\n")

        if (bowling not in ["1", "2", "3", "4", "5", "6"]):
            c_chase(target, c_runs)

        comp_bat = choice("123456")

        print(f"\nYou chose: {bowling}          Python chose: {comp_bat}")

        if c_runs < target:
            if bowling == comp_bat:
                print(
                    f"Total runs: {c_runs}         Target: {target + 1}")
                print("\nPython is OUT !!")
                print(
                    f"\nHurray !! You win the match by {target - c_runs} runs!!")
                if __name__ == "__main__":
                    sys.exit("\nSee you next time ! Bye !!!")
                else:
                    return
            else:
                c_runs = c_runs + int(comp_bat)
                print(
                    f"Total runs: {c_runs}         Target: {target + 1}")
                if c_runs > target:
                    print("\nSorry !! You lose the match !!")
                    if __name__ == "__main__":
                        sys.exit("\nBetter luck next time !!")
                    else:
                        return
                else:
                    c_chase(target, c_runs)

        else:
            if bowling == comp_bat:
                print(
                    f"Total runs: {c_runs}         Target: {target + 1}")
                print("\nPython is OUT !!")
                print(f"\nWOW !! It's a Tie game !!")
                if __name__ == "__main__":
                    sys.exit("\nSee you next time ! Bye !!!")
                else:
                    return
            else:
                c_runs = c_runs + int(comp_bat)
                print(
                    f"Total runs: {c_runs}         Target: {target + 1}")
                if c_runs > target:
                    print("\nSorry !! You lose the match !!")
                    if __name__ == "__main__":
                        sys.exit("\nBetter luck next time !!")
                    else:
                        return
                else:
                    c_chase(target, c_runs)

    def toss():
        nonlocal player_choice

        player_toss = input("\nPlease choose a number from 1 to 6\n")

        if (player_toss not in ["1", "2", "3", "4", "5", "6"]):
            toss()

        computer_toss = choice("123456")

        print(f"\nYou chose {player_toss}")
        print(f"Python chose {computer_toss}")

        decision = int(player_toss) + int(computer_toss)

        bat_or_bowl = "0"
        b_or_b = "0"

        while True:
            if decision % 2 == 0 and player_choice.lower() == "e":
                bat_or_bowl = input(
                    "\nIt's Eve !! You win the toss !!\n\nPlease enter..\n1 to bat first, or\n2 to bowl first\n")

                if (bat_or_bowl not in ["1", "2"]):
                    continue
                else:
                    break

            elif decision % 2 != 0 and player_choice.lower() == "o":
                bat_or_bowl = input(
                    "\nIt's Odd !! You win the toss !!\n\nPlease enter..\n1 to bat first, or\n2 to bowl first\n")

                if (bat_or_bowl not in ["1", "2"]):
                    continue
                else:
                    break

            elif decision % 2 == 0 and player_choice.lower() == "o":
                print("\nIt's Eve !! Python wins the toss!!")
                b_or_b = choice("12")
                break

            else:
                print("\nIt's Odd !! Python wins the toss!!")
                b_or_b = choice("12")
                break

        if bat_or_bowl == "1" or b_or_b == "2":
            print("\nYou are batting first !!")
            bat_first(0)
        else:
            print("\nYou are bowling first !!")
            bowl_first(0)

    return toss


if __name__ == "__main__":
    Odd_Even = play_odd_eve()
    Odd_Even()
