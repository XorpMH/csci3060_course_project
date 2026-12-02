import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path[0] = str(Path(__file__).resolve().parent.parent)

from backend import backend


def main():
    """
    Receives four file paths from the frontend and
    passes them to the backend transaction processor.
    """

    if len(sys.argv) != 5:
        print("Error: Expected four file paths.")
        print("Usage: python main.py user_accounts_file "
              "available_games_file game_collection_file "
              "daily_transaction_file")
        return 1

    user_accounts_file = sys.argv[1]
    available_games_file = sys.argv[2]
    game_collection_file = sys.argv[3]
    daily_transaction_file = sys.argv[4]

    backend.applyTransactions(
        daily_transactions_filepath=daily_transaction_file,
        current_users_filepath=user_accounts_file,
        available_games_filepath=available_games_file,
        games_collection_filepath=game_collection_file
    )

    return 0


if __name__ == "__main__":
    sys.exit(main())
