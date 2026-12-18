#List for User value conversion
columnNumber = ["a","b","c","d","e","f","g","h"]
rowNumber = ["8","7","6","5","4","3","2","1"]

#List for whole board
board = [["bR","bH","bB","bQ","bK","bB","bH","bR"],
         ["bP","bP","bP","bP","bP","bP","bP","bP"],
         ["e","e","e","e","e","e","e","e"],
         ["e","e","e","e","e","e","e","e"],
         ["e","e","e","e","e","e","e","e"],
         ["e","e","e","e","e","e","e","e"],
         ["wP","wP","wP","wP","wP","wP","wP","wP"],
         ["wR","wH","wB","wQ","wK","wB","wH","wR"]]

#Define updated board print
def Print_Board():
    for row in range(0, 8, 1):
        print(" ")
        for col in range(0, 8, 1):
            print(board[row][col].center(3), end=" ")

#Define converting columns to numbers
def Convert_Column(userCol):
    for col in range(0,8,1):
        if columnNumber[col]==userCol:
            return col

#Define converting rows to numbers
def Convert_Row(userRow):
    for row in range(0,8,1):
        if rowNumber[row]==userRow:
            return row

#Starting variables
turn = "w"
gameEnd = False

print("--------------------------START------------------------------------")

#Print starting board
Print_Board()

#Loop to run until game ends.
while gameEnd == False:

    validSquare = False

    #Verifying user input is valid
    while validSquare == False:

        #Ask user for piece to move
        userMoveInitial = input("Which piece do you want to move?(e4 format): ")
        userCol = userMoveInitial[0]
        userRow = userMoveInitial[1]
        #Convert user instructions
        pieceColInitial = Convert_Column(userCol)
        pieceRowInitial = Convert_Row(userRow)

        #Checking instruction validity
        if board[pieceRowInitial][pieceColInitial] == "e":
            print("Invalid operation. Try again")
        else:
            validSquare = True

    validMove = False

    while validMove == False:
        #Ask user to location to move piece to
        userMoveFinal = input("Where do you want to move the piece(e4 format): ")
        userCol = userMoveFinal[0]
        userRow = userMoveFinal[1]
        #Convert user instructions
        pieceColFinal = Convert_Column(userCol)
        pieceRowFinal = Convert_Row(userRow)

        #Update board with move and move validity
        if board[pieceRowFinal][pieceColFinal]=="e":
            board[pieceRowFinal][pieceColFinal] = board[pieceRowInitial][pieceColInitial]
            board[pieceRowInitial][pieceColInitial] = "e"
            validMove = True
        else:
            print("Not a legal move")
    
    #Print board again
    Print_Board()
    print("")
