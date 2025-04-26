# This is the code for running the tugOfWar for AuroraAI's Game Catalog (Written by Edison)

# Imports pygame and sys, which are required for making the game and manipulating the game window
import pygame
import sys

pygame.init() # Initializes/Makes the game instance

# The following code sets the game's window/GUI dimensions
width, height = 1024, 768
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Tug of War VS Aurora")

# Sets the color using RGB
grey = (169, 169, 169) # Grey is for background
red = (255, 0, 0) # Red represents the player
blue = (0, 0, 255) # Blue represents Aurora (The opponent/NPC)
black = (0, 0, 0) # Black represents the rope for the Tug of War
ballColor = (255, 255, 0) # The ballColor is yellow, which represents the ball we tug

# Using offset to set the player and Aurora's position to make it seem symmetrical
offset = 100
playerPos = width // 3 - offset
auroraPos = width * 2 // 3 + offset

# Creates variables to store the tugging speeds and the difficulty
playerPullSpeed = 15
npcPullSpeed = 1
difficulty = "Medium"

# For font size
font = pygame.font.Font(None, 36)
exitFont = pygame.font.Font(None, 24)

# Function to reset the ball's position to the center and declare there's no winner when the game is reset
def resetGame():
    global ballPos, winner
    ballPos = width // 2
    winner = None

# Fuction for setting difficulty levels
# Changing difficulty levels just simply increase/decrease the player's pulling speed to make it match the difficulty
def setDifficulty(level):
    global playerPullSpeed, difficulty
    if level == 1:
        playerPullSpeed = 20
        difficulty = "Easy"
    elif level == 2:
        playerPullSpeed = 15
        difficulty = "Medium"
    elif level == 3:
        playerPullSpeed = 10
        difficulty = "Hard"

ballPos = width // 2
winner = None
gameRunning = True

# Uses a while loop to detect the keys the user press in real time
while gameRunning:
    screen.fill(grey) # Sets background grey

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            gameRunning = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_BACKSPACE: # 'Backspace' quits the game
                gameRunning = False
            if event.key == pygame.K_SPACE and winner is None:
                ballPos -= playerPullSpeed
            if event.key == pygame.K_r: # 'R' resets the game
                resetGame()
            if event.key == pygame.K_1: # '1' changes difficulty to Easy
                setDifficulty(1)
            if event.key == pygame.K_2: # '2' changes difficulty to Medium
                setDifficulty(2)
            if event.key == pygame.K_3: # '3' changes difficulty to Hard
                setDifficulty(3)

    if winner is None: # Ensures Aurora keeps tugging the ball if there's no winner yet
        ballPos += npcPullSpeed

    # Establishes a winner if the player or Aurora pulls the ball super close to them
    if ballPos <= playerPos + 25:
        ballPos = playerPos + 25
        winner = "Player"
    elif ballPos >= auroraPos - 25:
        ballPos = auroraPos - 25
        winner = "Aurora"

    # Draws out the player, Aurora, ball, and rope in their positions
    pygame.draw.line(screen, black, (10, height // 2), (width - 10, height // 2), 5)
    pygame.draw.rect(screen, red, (playerPos - 25, height // 2 - 25, 50, 50))
    pygame.draw.rect(screen, blue, (auroraPos - 25, height // 2 - 25, 50, 50))
    pygame.draw.circle(screen, ballColor, (ballPos, height // 2), 20)

    # Text for winner is created using render and displayed using blit
    if winner == "Player":
        winnerText = font.render("Player Wins!", True, red)
        screen.blit(winnerText, (width // 2 - winnerText.get_width() // 2, height // 2 - 100))
    elif winner == "Aurora":
        winnerText = font.render("Aurora Wins!", True, blue)
        screen.blit(winnerText, (width // 2 - winnerText.get_width() // 2, height // 2 - 100))

    # Displays controls at the bottom left using render and blit
    controlsText = exitFont.render(
        "Controls: [1] Easy | [2] Medium | [3] Hard | [Space] Tug | [R] Replay | [Backspace] Exit",
        True,
        black,
    )
    screen.blit(controlsText, (10, height - 60))
    difficultyText = font.render(f"Difficulty: {difficulty}", True, black)
    screen.blit(difficultyText, (10, 10))

    # Updating the game's visual
    pygame.display.flip()
    pygame.time.Clock().tick(60)

# Quits the game and closes the window
pygame.quit()
sys.exit()