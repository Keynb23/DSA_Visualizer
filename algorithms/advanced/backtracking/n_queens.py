# n queens (backtracking)
# Time Complexity: O(N!)
def solve_nqueens(n):
    """
    Finds all distinct solutions to the N-Queens problem.
    """
    results = []
    
    # Stores the column index of the queen for each row: queen_cols[r] = c
    queen_cols = [-1] * n 
    
    def is_safe(row, col):
        """Checks if placing a queen at (row, col) is safe."""
        for prev_row in range(row):
            # Check for same column or same diagonal
            if queen_cols[prev_row] == col or \
               abs(queen_cols[prev_row] - col) == abs(prev_row - row):
                return False
        return True

    def backtrack(row):
        if row == n:
            # Found a valid configuration, store the solution
            results.append(list(queen_cols))
            return

        for col in range(n):
            if is_safe(row, col):
                queen_cols[row] = col
                # Move to the next row
                backtrack(row + 1)
                # BACKTRACK: Undo the choice (not strictly necessary here, 
                # but good practice; the next loop iteration overwrites it)
                queen_cols[row] = -1

    backtrack(0)
    return results

# Example usage:
# print(solve_nqueens(4)) # Returns 2 solutions