def issafe(mat, row, col, n):
    if 0 <= row < n and 0 <= col < n and mat[row][col] == 1:
        return True
    return False


def ratmaze(mat, row, col, n, sol):

    # Destination reached
    if row == n - 1 and col == n - 1 and mat[row][col] == 1:
        sol[row][col] = 1
        return True

    if issafe(mat, row, col, n):
        sol[row][col] = 1

        # Move Down
        if ratmaze(mat, row + 1, col, n, sol):
            return True

        # Move Right
        if ratmaze(mat, row, col + 1, n, sol):
            return True

        # Backtrack
        sol[row][col] = 0

    return False


# Input matrix size
n = int(input("Enter size of matrix: "))

# Input matrix
mat = []
for i in range(n):
    row = list(map(int, input(f"Enter elements of row {i + 1}: ").split()))
    mat.append(row)

# Solution matrix initialized with zeros
sol = [[0] * n for _ in range(n)]

# Find path
if ratmaze(mat, 0, 0, n, sol):
    print("Path found:")
    for row in sol:
        print(*row)
else:
    print("No route")