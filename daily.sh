#!/bin/bash
# Runs one simulated day of transactions.
# Saves data before and after backend processing.

set -e

ROOT="$(cd "$(dirname "$0")" && pwd)"

DATA_DIR="$ROOT/data"
FRONTEND_DIR="$ROOT/src/frontend"
BACKEND_DIR="$ROOT/src/backend"

if [ "$#" -lt 2 ]; then
    echo "Usage: bash daily.sh output_folder session1.txt [session2.txt ...]"
    exit 1
fi

OUTPUT_DIR="$1"
shift

mkdir -p "$OUTPUT_DIR"
OUTPUT_DIR="$(cd "$OUTPUT_DIR" && pwd)"

BEFORE_DIR="$OUTPUT_DIR/before"
AFTER_DIR="$OUTPUT_DIR/after"
TRANSACTION_DIR="$OUTPUT_DIR/transactions"

mkdir -p "$BEFORE_DIR"
mkdir -p "$AFTER_DIR"
mkdir -p "$TRANSACTION_DIR"

USER_FILE="$DATA_DIR/current_users.txt"
GAME_FILE="$DATA_DIR/available_games.txt"
COLLECTION_FILE="$DATA_DIR/games_collection.txt"

MERGED_FILE="$TRANSACTION_DIR/merged_daily_transactions.txt"

echo "=== DAILY SCRIPT STARTED ==="

# Save copies of the data before processing

echo "Saving initial data files..."

cp "$USER_FILE" "$BEFORE_DIR/"
cp "$GAME_FILE" "$BEFORE_DIR/"
cp "$COLLECTION_FILE" "$BEFORE_DIR/"

# Compile the frontend

echo "Building frontend..."

g++ -std=c++17 -static "$FRONTEND_DIR"/*.cpp \
    -o "$OUTPUT_DIR/distribution-system"

# Create an empty merged transaction file

> "$MERGED_FILE"

SESSION_NUMBER=1

# Run each transaction session separately

for INPUT_FILE in "$@"
do
    echo "Running session $SESSION_NUMBER..."

    TRANSACTION_FILE="$TRANSACTION_DIR/session${SESSION_NUMBER}.txt"

    cp "$INPUT_FILE" "$TRANSACTION_DIR/input${SESSION_NUMBER}.txt"

    rm -f "$TRANSACTION_FILE"

    "$OUTPUT_DIR/distribution-system" \
        "$BEFORE_DIR/current_users.txt" \
        "$BEFORE_DIR/available_games.txt" \
        "$BEFORE_DIR/games_collection.txt" \
        "$TRANSACTION_FILE" \
        --frontend-only \
        < "$INPUT_FILE" \
        > "$TRANSACTION_DIR/output${SESSION_NUMBER}.txt"

    if [ ! -f "$TRANSACTION_FILE" ]; then
        echo "Error: Session $SESSION_NUMBER produced no transaction file."
        exit 1
    fi

    cat "$TRANSACTION_FILE" >> "$MERGED_FILE"

    SESSION_NUMBER=$((SESSION_NUMBER + 1))
done

# Run the backend once using the merged file

echo "Running backend..."

python "$BACKEND_DIR/main.py" \
    "$USER_FILE" \
    "$GAME_FILE" \
    "$COLLECTION_FILE" \
    "$MERGED_FILE"

# Save copies of the updated data

echo "Saving updated data files..."

cp "$USER_FILE" "$AFTER_DIR/"
cp "$GAME_FILE" "$AFTER_DIR/"
cp "$COLLECTION_FILE" "$AFTER_DIR/"

echo "=== DAILY SCRIPT COMPLETED ==="
echo "Results saved in: $OUTPUT_DIR"
