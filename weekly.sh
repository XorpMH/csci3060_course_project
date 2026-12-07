#!/bin/bash
# Runs one simulated week of transactions.
# Saves data after each day of backend processing.
# Requires daily script to function.

set -e


ROOT="$(cd "$(dirname "$0")" && pwd)"

DAILY_SCRIPT="$ROOT/daily.sh"

if [ "$#" -lt 2 ]; then
    echo "Usage: bash weekly.sh output_folder day1_directory [day2_directory.txt ...]"
    exit 1
fi

OUTPUT_DIR="$1"
shift

mkdir -p "$OUTPUT_DIR"
DAY=1

# Run each day using the daily script

for INPUT_DIR in "$@"
do
    echo "Running day $DAY..."

    DAY_OUTPUT_DIR="$OUTPUT_DIR/day${DAY}"

    bash "$DAILY_SCRIPT" "$DAY_OUTPUT_DIR" "$INPUT_DIR"/*.txt

    DAY=$((DAY+1))
done

echo "=== WEEKLY SCRIPT COMPLETED ==="
echo "Results saved in: $OUTPUT_DIR"