# This is the clickRunner.py file responsible for the clickRunner game in the Game Catalog (written by Edison)

# Imports the necessary modules
import pygame
import random
import sys

# Initalizes PyGame
pygame.init()

# Creates the actual window/UI for the game
width, height = 800, 400
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Click Runner")

# Establishes the colors using RGB
white = (255, 255, 255)
black = (0, 0, 0)
green = (0, 255, 0)
blue = (0, 0, 255)
lightGray = (200, 200, 200)
red = (255, 0, 0)
yellow = (255, 255, 0)

# Font size for the text displayed
font = pygame.font.SysFont(None, 40)
controlsFont = pygame.font.SysFont(None, 30)

# The positions of the player and Aurora
playerX = 100
botX = 100
playerY = height // 2 - 100
botY = height // 2 + 80

# The target's size and its position (which is randomly spawned)
clickTargetSize = 50
clickTarget = pygame.Rect(random.randint(100, width - 100), random.randint(50, height - 100), clickTargetSize, clickTargetSize)

# Initial difficulty, speed for the player and the bot 
playerSpeed = 25
botSpeed = 0.7
difficulty = "Medium"

# For updating the game
clock = pygame.time.Clock()
fps = 60

# Conditions for if there is/isn't a winner
running = True
winner = None

# Function to restart the game, resets the positions
def resetGame():
    global playerX, botX, winner, clickTarget
    playerX = 100
    botX = 100
    winner = None
    clickTarget = pygame.Rect(random.randint(100, width - 100), random.randint(50, height - 100), clickTargetSize, clickTargetSize)

# Condition for if there isn't a winner yet
while running:
    screen.fill(white)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN and winner is None: # The bot keeps running while the user clicking the target makes themselves run
            if clickTarget.collidepoint(event.pos):
                playerX += playerSpeed
                clickTarget.x = random.randint(100, width - 100)
                clickTarget.y = random.randint(50, height - 100)

        if event.type == pygame.KEYDOWN: # The keys '1','2','3' change the difficulty
            if event.key == pygame.K_1:
                botSpeed = 0.5
                difficulty = "Easy"
            elif event.key == pygame.K_2:
                botSpeed = 0.7
                difficulty = "Medium"
            elif event.key == pygame.K_3:
                botSpeed = 0.9
                difficulty = "Hard"
            elif event.key == pygame.K_r: # Pressing 'r' resets the game
                resetGame()
            elif event.key == pygame.K_BACKSPACE: # Pressing 'backspace' quits the application
                running = False

    if winner is None: # Makes Aurora keep running if there's no winner
        botX += botSpeed

    # Just draws the track
    laneWidth = width // 2
    pygame.draw.rect(screen, lightGray, (0, 0, laneWidth, height))
    pygame.draw.rect(screen, lightGray, (laneWidth, 0, laneWidth, height))

    for i in range(0, width, 40):
        pygame.draw.line(screen, white, (i, height // 2), (i + 20, height // 2), 2)

    pygame.draw.line(screen, black, (width - 100, 0), (width - 100, height), 5) # Draws the finish line

    # Draws the player and Aurora
    pygame.draw.circle(screen, green, (playerX + 20, playerY + 10), 15)
    pygame.draw.rect(screen, green, (playerX + 10, playerY + 25, 20, 40))

    pygame.draw.circle(screen, blue, (botX + 20, botY + 10), 15)
    pygame.draw.rect(screen, blue, (botX + 10, botY + 25, 20, 40))

    playerLabel = font.render("Player", True, black) # Renders a label for the player and Aurora
    botLabel = font.render("Aurora", True, black)

    screen.blit(playerLabel, (playerX + (40 - playerLabel.get_width()) // 2, playerY - playerLabel.get_height() - 5))
    screen.blit(botLabel, (botX + (40 - botLabel.get_width()) // 2, botY - botLabel.get_height() - 5))

    # Draws the target the user has to click
    pygame.draw.circle(screen, red, (clickTarget.x + clickTargetSize // 2, clickTarget.y + clickTargetSize // 2), clickTargetSize // 2)
    pygame.draw.circle(screen, white, (clickTarget.x + clickTargetSize // 2, clickTarget.y + clickTargetSize // 2), clickTargetSize // 3)
    pygame.draw.circle(screen, black, (clickTarget.x + clickTargetSize // 2, clickTarget.y + clickTargetSize // 2), clickTargetSize // 6)
    pygame.draw.circle(screen, yellow, (clickTarget.x + clickTargetSize // 2, clickTarget.y + clickTargetSize // 2), clickTargetSize // 12)

    # Condition for the winner
    if playerX + 40 >= width - 100 and winner is None:
        winner = "Player"
    elif botX + 40 >= width - 100 and winner is None:
        winner = "Aurora"

    if winner:
        winText = font.render(f"{winner} Wins!", True, black)
        screen.blit(winText, (width // 2 - winText.get_width() // 2, height // 2 - winText.get_height() // 2))

    # Shows the controls and the diffculty
    difficultyText = font.render(f"Difficulty: {difficulty}", True, black)
    screen.blit(difficultyText, (10, 10))

    controlsText = controlsFont.render("Controls: 1=Easy 2=Medium 3=Hard R=Restart Backspace=Quit", True, black)
    screen.blit(controlsText, (10, height - 40))

    pygame.display.flip() # Updating the game / display
    clock.tick(fps) 

pygame.quit()
sys.exit()