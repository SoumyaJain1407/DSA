
board_size = int(input("enter board size: "))
def solveNQueens(n):
        ans = []
        board = [["." for i in range(n)] for j in range(n)]

        def safe(row, col):

            
            for i in range(row):
                if board[i][col] == "Q":
                    return False

            
            i = row - 1
            j = col - 1

            while i >= 0 and j >= 0:
                if board[i][j] == "Q":
                    return False
                i -= 1
                j -= 1

            
            i = row - 1
            j = col + 1

            while i >= 0 and j < n:
                if board[i][j] == "Q":
                    return False
                i -= 1
                j += 1

            return True

        def solve(row):

            if row == n:
                temp = []
                for i in range(n):
                    temp.append("".join(board[i]))
                ans.append(temp)
                return

            for col in range(n):

                if safe(row, col):

                    board[row][col] = "Q"

                    solve(row + 1)

                    board[row][col] = "."

        solve(0)

        return ans
print(solveNQueens(board_size))