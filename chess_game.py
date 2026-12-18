# List for whole board
board = [["bR","bH","bB","bQ","bK","bB","bH","bR"],
         ["bP","bP","bP","bP","bP","bP","bP","bP"],
         ["e","e","e","e","e","e","e","e"],
         ["e","e","e","e","e","e","e","e"],
         ["e","e","e","e","e","e","e","e"],
         ["e","e","e","e","e","e","e","e"],
         ["wP","wP","wP","wP","wP","wP","wP","wP"],
         ["wR","wH","wB","wQ","wK","wB","wH","wR"]]

print("--------------------------START------------------------------------")

# Sets up starting board
for row in range(0, 8, 1):
    print(" ")
    for col in range(0, 8, 1):
        print(board[row][col].center(3), end=" ")



