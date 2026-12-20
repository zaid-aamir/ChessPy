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

def Check_User_Input(userInput):
    if len(userInput) == 2:
        #Rearrange user input
        col = userInput[0]
        row = userInput[1]
        if col in columnNumber and row in rowNumber:
            return True
        else:
            print("Your values are not valid")
            return False
    else:
        print("Invalid input, Try again.")
        return False

        
#Starting variables
turn = "w"
gameEnd = False

print("--------------------------START------------------------------------")

#Print starting board
Print_Board()

#Loop to run until game ends.
while gameEnd == False:

    validMove = False

    #Verifying user move is valid
    while validMove == False:

        inputValidity = False

        while inputValidity == False:
            #Ask user for piece to move and divide into row and column
            userMoveInitial = input("Which piece do you want to move?(e4 format): ")
            inputValidity = Check_User_Input(userMoveInitial)

            if inputValidity == True:
                #Arrange user input
                userCol = userMoveInitial[0]
                userRow = userMoveInitial[1]
                #Convert user instructions into the chess board
                pieceColInitial = Convert_Column(userCol)
                pieceRowInitial = Convert_Row(userRow)


        inputValidity = False

        while inputValidity == False:
            #Ask user the location to move the piece and validate input
            userMoveFinal = input("Where do you want to move the piece(e4 format): ")
            inputValidity = Check_User_Input(userMoveFinal)

            if inputValidity == True:
                #Arrange user input
                userCol = userMoveFinal[0]
                userRow = userMoveFinal[1]
                #Convert user instructions into chess board
                pieceColFinal = Convert_Column(userCol)
                pieceRowFinal = Convert_Row(userRow)

        #Convert into variables for tests
        initialPiece = board[pieceRowInitial][pieceColInitial]
        finalPiece = board[pieceRowFinal][pieceColFinal]

        #Check if there is a piece on that square
        if initialPiece == "e":
            print("Invalid move, no piece selected")
        #Checking if that piece can be moved for the turn
        elif initialPiece[0] != turn:
            print("Not your piece, no piece selected")
        #Checking that you won't capture your own piece
        elif finalPiece[0] == turn:
            print("Can't capture your own piece, no move done")
        else:
            #Move piece in board after verification
            board[pieceRowFinal][pieceColFinal] = board[pieceRowInitial][pieceColInitial]
            board[pieceRowInitial][pieceColInitial] = "e"
            validMove = True

            #Change turn
            if turn == "w": turn = "b"
            else: turn = "w"

    
    #Print board again
    Print_Board()
    print("")
    #Announce who's turn it is
    if turn == "w": print("It is white's turn")
    else: print("It is black's turn")
