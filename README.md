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

## How to Run Frontend
To run your own frontend session, first make sure your terminal supports g++ AND Python. We will not provide an explanation for how to set this up, but the following documentation may be helpful:

g++: https://code.visualstudio.com/docs/cpp/config-mingw 
Python: https://packaging.python.org/en/latest/tutorials/installing-packages/ 

After entering the terminal, make sure you are located in src/frontend/ inside the project folder. You can change your current directory with cd <directory name>.

Once you are in the correct folder, run the following command to construct the executable:

g++ -std=c++17 -o distribution-system *.cpp

Now, you are able to run the program. Use this format to start it:

./distribution-system <user_accounts_file> <available_games_file> <game_collection_file> <daily_transaction_file>

Where the arguments are the paths to the respective files. Our example run that you can run is:

./distribution-system ../../data/current_users.txt ../../data/available_games.txt ../../data/games_collection.txt ../../data/daily_transactions.txt

If it’s compiled correctly, you should now be in the program! Write login to attempt to log in to the program. Once logged in, the available commands are as follows:

logout: Exit the frontend session and apply daily transactions once the program has been fully exited.

create: Create a new user account.

delete: Delete an existing account.

list: List existing accounts and games.

search: Search through existing accounts and games.

sell: Put a game up for sale.

buy: Purchase a game.

addcredit: Grant a user credit.

refund: Refund a game that you own.

After logging out, wrap up your days by writing exit. This will apply your transactions to the files you gave in the arguments.


## How to Run Daily/Weekly Scripts
To run the scripts, make sure you are in a bash terminal that supports both c++ (g++) and Python.

From the project’s root directory, run the following command to run the scripts respectively with our dummy data:

bash daily.sh outputs/day1 sessions/day1/session1.txt sessions/day1/session2.txt

bash weekly.sh outputs sessions/day1 sessions/day2 sessions/day3 sessions/day4 sessions/day5

You can replace the filepaths with any filepaths of your choosing, so long as they contain valid session files:

bash daily.sh outputs/day1 <session .txt file> <session .txt file> … etc.

bash weekly.sh outputs <folder containing session .txt files> <folder containing session .txt files> … etc.
