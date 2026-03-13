import pygame
import sys
import time

import tictactoe as ttt

pygame.init()
size = width, height = 600, 400

# Colors - Cyberpunk Theme
dark_bg = (10, 10, 10)
white = (255, 255, 255)
bright_gold = (255, 215, 0)
vibrant_green = (0, 255, 0)
solid_red = (255, 0, 0)
solid_blue = (0, 0, 255)
dark_gray = (50, 50, 50)

screen = pygame.display.set_mode(size)
pygame.display.set_caption("Tic-Tac-Toe AI")

mediumFont = pygame.font.Font("OpenSans-Regular.ttf", 28)
largeFont = pygame.font.Font("OpenSans-Regular.ttf", 40)
moveFont = pygame.font.Font("OpenSans-Regular.ttf", 60)
titleFont = pygame.font.Font("OpenSans-Regular.ttf", 56)

user = None
board = ttt.initial_state()
ai_turn = False

while True:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()

    screen.fill(dark_bg)

    mouse = pygame.mouse.get_pos()

    # Let user choose a player.
    if user is None:

        # Draw title
        title = titleFont.render("Tic-Tac-Toe AI", True, bright_gold)
        if title is not None:
            titleRect = title.get_rect()
            titleRect.center = ((width / 2), 40)
            screen.blit(title, titleRect)

        # Draw buttons
        playXButton = pygame.Rect((width / 8), (height / 2), width / 4, 50)
        playXColor = white if playXButton.collidepoint(mouse) else dark_gray
        pygame.draw.rect(screen, playXColor, playXButton)
        pygame.draw.rect(screen, bright_gold, playXButton, 3)
        playX = mediumFont.render("Play as X", True, vibrant_green)
        if playX is not None:
            playXRect = playX.get_rect()
            playXRect.center = playXButton.center
            screen.blit(playX, playXRect)

        playOButton = pygame.Rect(5 * (width / 8), (height / 2), width / 4, 50)
        playOColor = white if playOButton.collidepoint(mouse) else dark_gray
        pygame.draw.rect(screen, playOColor, playOButton)
        pygame.draw.rect(screen, bright_gold, playOButton, 3)
        playO = mediumFont.render("Play as O", True, vibrant_green)
        if playO is not None:
            playORect = playO.get_rect()
            playORect.center = playOButton.center
            screen.blit(playO, playORect)

        # Check if button is clicked
        click, _, _ = pygame.mouse.get_pressed()
        if click == 1:
            mouse = pygame.mouse.get_pos()
            if playXButton.collidepoint(mouse):
                time.sleep(0.2)
                user = ttt.X
            elif playOButton.collidepoint(mouse):
                time.sleep(0.2)
                user = ttt.O

    else:

        # Draw game board
        tile_size = 80
        tile_origin = (width / 2 - (1.5 * tile_size),
                       height / 2 - (1.5 * tile_size))
        tiles = []
        for i in range(3):
            row = []
            for j in range(3):
                rect = pygame.Rect(
                    tile_origin[0] + j * tile_size,
                    tile_origin[1] + i * tile_size,
                    tile_size, tile_size
                )
                pygame.draw.rect(screen, white, rect, 3)

                if board[i][j] != ttt.EMPTY:
                    move_color = solid_red if board[i][j] == ttt.X else solid_blue
                    move = moveFont.render(board[i][j], True, move_color)
                    moveRect = move.get_rect()
                    moveRect.center = rect.center
                    screen.blit(move, moveRect)
                row.append(rect)
            tiles.append(row)

        game_over = ttt.terminal(board)
        player = ttt.player(board)

        # Show title
        if game_over:
            winner = ttt.winner(board)
            if winner is None:
                title = f"Game Over: Tie."
            else:
                title = f"Game Over: {winner} wins."
        elif user == player:
            title = f"Play as {user}"
        else:
            title = f"Computer thinking..."
        title = largeFont.render(title, True, bright_gold)
        titleRect = title.get_rect()
        titleRect.center = ((width / 2), 30)
        screen.blit(title, titleRect)

        # Check for AI move
        if user != player and not game_over:
            if ai_turn:
                time.sleep(0.5)
                move = ttt.minimax(board)
                board = ttt.result(board, move)
                ai_turn = False
            else:
                ai_turn = True

        # Check for a user move
        click, _, _ = pygame.mouse.get_pressed()
        if click == 1 and user == player and not game_over:
            mouse = pygame.mouse.get_pos()
            for i in range(3):
                for j in range(3):
                    if (board[i][j] == ttt.EMPTY and tiles[i][j].collidepoint(mouse)):
                        board = ttt.result(board, (i, j))

        if game_over:
            againButton = pygame.Rect(width / 3, height - 65, width / 3, 50)
            againColor = white if againButton.collidepoint(mouse) else dark_gray
            pygame.draw.rect(screen, againColor, againButton)
            pygame.draw.rect(screen, bright_gold, againButton, 3)
            again = mediumFont.render("Play Again", True, vibrant_green)
            againRect = again.get_rect()
            againRect.center = againButton.center
            screen.blit(again, againRect)
            click, _, _ = pygame.mouse.get_pressed()
            if click == 1:
                mouse = pygame.mouse.get_pos()
                if againButton.collidepoint(mouse):
                    time.sleep(0.2)
                    user = None
                    board = ttt.initial_state()
                    ai_turn = False

    pygame.display.flip()