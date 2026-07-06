import random


PLAYER = "John"
BOT = "Jack"


def get_pencils_count() -> int:
    """Ask the user for the initial number of pencils."""
    print("How many pencils would you like to use:")

    while True:
        pencils_input = input()

        if not pencils_input.isdigit():
            print("The number of pencils should be numeric")
        elif int(pencils_input) == 0:
            print("The number of pencils should be positive")
        else:
            return int(pencils_input)


def get_first_player() -> str:
    """Ask the user who should make the first move."""
    print(f"Who will be the first ({PLAYER}, {BOT}):")

    while True:
        player = input()

        if player not in [PLAYER, BOT]:
            print(f"Choose between '{PLAYER}' and '{BOT}'")
        else:
            return player


def get_human_move(pencils_count: int) -> int:
    """Ask the human player how many pencils to take."""
    while True:
        move = input()

        if move not in ["1", "2", "3"]:
            print("Possible values: '1', '2' or '3'")
        elif int(move) > pencils_count:
            print("Too many pencils were taken")
        else:
            return int(move)


def get_bot_move(pencils_count: int) -> int:
    """Calculate the bot's move using a winning strategy."""
    if pencils_count == 1:
        return 1

    remainder = pencils_count % 4

    if remainder == 0:
        return 3
    if remainder == 3:
        return 2
    if remainder == 2:
        return 1

    return random.randint(1, 3)


def switch_player(current_player: str) -> str:
    """Switch the current player."""
    return BOT if current_player == PLAYER else PLAYER


def run_game() -> None:
    """Run the Last Pencil game."""
    pencils_count = get_pencils_count()
    current_player = get_first_player()

    while pencils_count > 0:
        print("|" * pencils_count)
        print(f"{current_player}'s turn:")

        if current_player == BOT:
            move = get_bot_move(pencils_count)
            print(move)
        else:
            move = get_human_move(pencils_count)

        pencils_count -= move

        if pencils_count == 0:
            winner = switch_player(current_player)
            print(f"{winner} won!")
            break

        current_player = switch_player(current_player)