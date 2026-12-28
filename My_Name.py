ROWS = 7
COLS = 5


def cell(letter, r, c):
    if letter == "B":
        return (
            c == 0
            or (r in (0, 3, 6) and c < COLS - 1)
            or (c == COLS - 1 and r not in (0, 3, 6))
        )
    if letter == "A":
        return (
            (r == 0 and 0 < c < COLS - 1)
            or (r > 0 and c in (0, COLS - 1))
            or r == 3
        )
    if letter == "S":
        return (
            (r == 0 and c > 0)
            or (r == 3 and 0 < c < COLS - 1)
            or (r == 6 and c < COLS - 1)
            or (c == 0 and 0 < r < 3)
            or (c == COLS - 1 and 3 < r < 6)
        )
    if letter == "N":
        return c == 0 or c == COLS - 1 or r == c
    if letter == "T":
        return r == 0 or c == COLS // 2
    return False


word = "BASANT"

for r in range(ROWS):
    line = []
    for letter in word:
        row_chars = "".join("*" if cell(letter, r, c) else " " for c in range(COLS))
        line.append(row_chars)
    print("  ".join(line))
