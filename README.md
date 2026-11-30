# Course Project (CSCI-3060U)

## How to Use
Call applyTransactions() with changeable values
    daily_transactions_filepath, 
    current_users_filepath,
    available_games_filepath,
    games_collection_filepath,
    log_filepath

To run a baseline test, write python -m src.main in a terminal that contains the project. The data folder holds the example files and will hold the log after running. This is not indicative of the final product and only runs the example .txt files. Dummy data is taken from the frontend.

## How to Run Test Suite
In a terminal supporting python (make sure the current directory is in the folder outside of src), install pytest. To cleanly install pytest, run the following install, or a variation of it that is supported by your terminal.

`pip install -U pytest`

After installing pytest, or if it is already installed, run the tests.

`python -m pytest src/tests`
