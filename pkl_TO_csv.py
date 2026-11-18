"""
This programm is fully generated with Claude, 
    to read the dictionary.pkl file
"""

import csv
import pickle

# ---------- settings: change these two names ----------
PICKLE_FILE = "dictionary.pkl"        # the file your AI saved
CSV_FILE = "qtable_export.csv"    # the readable file this script creates

# Most boards an X-first agent can ever meet, by number of pieces on the board
# (game not finished, X to move). The total is 2423.
MAX_ROWS = {0: 1, 2: 72, 4: 756, 6: 1372, 8: 222}

def LoadTable(filename):
    # Only open pickle files that you created yourself.
    with open(filename, "rb") as file:
        return pickle.load(file)

def BoardToText(board):
    # 1 -> X, -1 -> O, 0 -> "."      example: "X.O.X...."
    symbols = {1: "X", -1: "O", 0: "."}
    return "".join(symbols[cell] for cell in board)

def MakeRecord(key, row):
    # Turns one table entry into a small dictionary.
    # Returns None if the entry is not a normal board row (like a leftover test entry).
    if not isinstance(key, tuple) or len(key) != 9:
        return None
    try:
        board = [int(cell) for cell in key]
        values = [float(value) for value in row]
    except (ValueError, TypeError):
        return None
    if len(values) != 9 or any(cell not in (-1, 0, 1) for cell in board):
        return None

    legal = [i for i in range(9) if board[i] == 0]
    if len(legal) == 0:
        return None    # a full board never needs a move, so it should not be here

    # Only the legal cells count (occupied cells always stay at 0)
    legal_values = [values[i] for i in legal]
    best_value = max(legal_values)
    best_moves = [i for i in legal if values[i] == best_value]

    shown = []
    for i in range(9):
        if board[i] == 0:
            shown.append(values[i])
        else:
            shown.append(None)    # occupied cell: no Q-value to show

    return {
        "board": BoardToText(board),
        "pieces": 9 - len(legal),
        "values": shown,
        "best_value": best_value,
        "worst_value": min(legal_values),
        "best_moves": best_moves,
        "untouched": all(v == 0 for v in legal_values),
    }

def SortKey(record):
    # fewer pieces first, then highest best value first
    return (record["pieces"], -record["best_value"])

def BestValueKey(record):
    return record["best_value"]

def WorstValueKey(record):
    return record["worst_value"]

def SaveCsv(records, filename):
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)
        header = ["board", "pieces"]
        header += ["q" + str(i) for i in range(9)]
        header += ["best_value", "best_moves", "untouched"]
        writer.writerow(header)

        for record in records:
            cells = []
            for value in record["values"]:
                if value is None:
                    cells.append("")                  # occupied cell: leave blank
                else:
                    cells.append(round(value, 3))
            moves = " ".join(str(m) for m in record["best_moves"])
            untouched = "yes" if record["untouched"] else "no"
            writer.writerow([record["board"], record["pieces"]] + cells
                            + [round(record["best_value"], 3), moves, untouched])

def PrintSummary(total_rows, records, odd_keys):
    print("Rows in the file :", total_rows)
    print("Rows exported   :", len(records))
    print("Odd entries     :", len(odd_keys))
    for key in odd_keys[:5]:
        print("   odd entry:", key)

    print()
    print("Pieces | rows found | most possible")
    counts = {}
    for record in records:
        pieces = record["pieces"]
        counts[pieces] = counts.get(pieces, 0) + 1
    for pieces in sorted(set(counts) | set(MAX_ROWS)):
        found = counts.get(pieces, 0)
        most = MAX_ROWS.get(pieces, "not expected")
        print(f"{pieces:>6} | {found:>10} | {most}")

    untouched = sum(1 for record in records if record["untouched"])
    print()
    print("Rows never updated (all legal values still 0):", untouched)

    print()
    print("Highest best values:")
    for record in sorted(records, key=BestValueKey, reverse=True)[:3]:
        print("  ", record["board"], "best", round(record["best_value"], 3),
            "-> move", record["best_moves"])
    print("Lowest worst values:")
    for record in sorted(records, key=WorstValueKey)[:3]:
        print("  ", record["board"], "worst", round(record["worst_value"], 3))

def Main():
    table = LoadTable(PICKLE_FILE)

    records = []
    odd_keys = []
    for key, row in table.items():
        record = MakeRecord(key, row)
        if record is None:
            odd_keys.append(key)
        else:
            records.append(record)

    records.sort(key=SortKey)
    SaveCsv(records, CSV_FILE)
    PrintSummary(len(table), records, odd_keys)
    print()
    print("Saved:", CSV_FILE)

Main()