import os
import random


DEBUG = False
BOARD_SIZE = [10, 10]


def is_bull(guess: tuple[int], position: tuple[int]) -> bool:
    """
    checks wheather guess matches position exactly
    """
    check = True
    if guess[0] != position[0]:
        check = False
    if guess[1] != position[1]:
        check = False
    return check


def is_close(guess: list[int], position: list[int], distance: int = 1) -> bool:
    """
    checks wheather guess is in range of distance from position
    """
    check = True
    if abs(guess[0] - position[0]) > distance:
        check = False
    if abs(guess[1] - position[1]) > distance:
        check = False
    return check


def is_interesting(guess: list[int], position: list[int]) -> bool:
    """
    checks wheather guess is in same col\row as position
    """
    check = False
    if guess[0] == position[0]:
        check = True
    if guess[1] == position[1]:
        check = True
    return check


def get_input() -> list[int]:
    return (int(input("Enter row: ")), int(input("Enter column: ")))


def play_submarine() -> int:
    """
    plays submarine, and returns the number of tries the user took
    Game overview: user tries to guess where the submarine is in a grid and gets hints
    """
    # didn't use choices because board can be rectangular
    sub_position = ()
    for size in BOARD_SIZE:
        sub_position = sub_position + (random.randrange(size),)
    if DEBUG:
        print(sub_position)

    tries = 0
    while True:
        tries += 1
        guess = get_input()
        if is_bull(guess, sub_position):
            print("Bull!")
            return tries
        elif is_close(guess, sub_position):
            print("Close")
        elif is_interesting(guess, sub_position):
            print("Interesting")
        else:
            print("Keep thinking")


def main() -> None:
    tries = play_submarine()
    print(f"You won in {tries} tries!")


if __name__ == "__main__":
    main()
