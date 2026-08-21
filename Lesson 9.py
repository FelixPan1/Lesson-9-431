# board = [" ", "1", "2", "3", "1", "-", "-", "-", "2", "-", "-", "-", "3", "-", "-", "-"]
# player1turn = True
# haveWinner = False
# while not haveWinner:
#     for i in range(0, 16, 4):
#         print(board[i] + '|' + board[i+1] + board[i+2] + board[i+3] + '|')
#     if player1turn:
#         print("Player 1's turn")
#     else:
#         print("Player 2's turn")
#     newPlace = False
#     while not newPlace:
#         row = column = 10
#         while row > 3 or row < 1:
#             row = int(input("Which row do you need?\n"))
#         while column > 3 or column < 1:
#             column = int(input("Which column do you need?\n"))
#         if board[4 + row + column] == '-':
#             newPlace = True
#     if player1turn:
#         board[4 + row +column] = "o"
#     else:
#         board[4 + row +column] = "x"
#     if board[5] == board[6] and board[5] == board[7] and board[5] != "-":
#         if player1turn:
#             print("Player 1 wins")
#         else:
#             print("Player 2 wins")
#         haveWinner = True
#     if board[9] == board[10] and board[9] == board[11] and board[9] != "-":
#         if player1turn:
#             print("Player 1 wins")
#         else:
#             print("Player 2 wins")
#         haveWinner = True
#     if board[13] == board[14] and board[13] == board[15] and board[13] != "-":
#         if player1turn:
#             print("Player 1 wins")
#         else:
#             print("Player 2 wins")
#         haveWinner = True
#     if board[5] == board[9] and board[5] == board[13] and board[5] != "-":
#         if player1turn:
#             print("Player 1 wins")
#         else:
#             print("Player 2 wins")
#         haveWinner = True
#     if board[6] == board[10] and board[6] == board[14] and board[6] != "-":
#         if player1turn:
#             print("Player 1 wins")
#         else:
#             print("Player 2 wins")
#         haveWinner = True
#     if board[7] == board[11] and board[7] == board[15] and board[7] != "-":
#         if player1turn:
#             print("Player 1 wins")
#         else:
#             print("Player 2 wins")
#         haveWinner = True
#     if board[7] == board[11] and board[7] == board[15] and board[7] != "-":
#         if player1turn:
#             print("Player 1 wins")
#         else:
#             print("Player 2 wins")
#         haveWinner = True
#     if board[5] == board[10] and board[5] == board[15] and board[5] != "-":
#         if player1turn:
#             print("Player 1 wins")
#         else:
#             print("Player 2 wins")
#         haveWinner = True
#     if board[7] == board[10] and board[7] == board[13] and board[7] != "-":
#         if player1turn:
#             print("Player 1 wins")
#         else:
#             print("Player 2 wins")
#         haveWinner = True
#     if not haveWinner and "-" not in board:
#         print("It's a tie")
#     if not haveWinner:
#         if player1turn:
#             player1turn= False
#         else: player1turn = True
# for i in range(0, 16, 4):
#     print(board[i] + '|' + board[i+1] + '|' + board[i+2] + '|' + board[i+3] + '|')