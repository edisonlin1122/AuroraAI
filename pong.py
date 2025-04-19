import pygame # Need PyGame
import sys

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Pong Game")

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

paddleWidth, paddleHeight = 15, 100
ballRadius = 10

paddle = pygame.Rect(50, 250, paddleWidth, paddleHeight)
ball = pygame.Rect(400, 300, ballRadius, ballRadius)

ballSpeedX = 3
ballSpeedY = 3

paddleSpeed = 5

score = 0

font = pygame.font.SysFont("Arial", 30)
smallFont = pygame.font.SysFont("Arial", 20)
clock = pygame.time.Clock()

def drawGame():
    screen.fill(BLACK)
    pygame.draw.rect(screen, WHITE, paddle)
    pygame.draw.ellipse(screen, WHITE, ball)
    pygame.draw.rect(screen, WHITE, pygame.Rect(0, 0, screen.get_width(), 10))
    pygame.draw.rect(screen, WHITE, pygame.Rect(0, screen.get_height() - 10, screen.get_width(), 10))
    pygame.draw.rect(screen, WHITE, pygame.Rect(0, 0, 10, screen.get_height()))
    pygame.draw.rect(screen, WHITE, pygame.Rect(screen.get_width() - 10, 0, 10, screen.get_height()))
    scoreText = font.render(f"Score: {score}", True, WHITE)
    screen.blit(scoreText, (screen.get_width() // 2 - scoreText.get_width() // 2, 20))

    controlsText = smallFont.render("W to move up | S to move down | Backspace to exit Pong Game", True, WHITE)
    screen.blit(controlsText, (screen.get_width() - controlsText.get_width() - 20, screen.get_height() - 30))

def moveBall():
    global ballSpeedX, ballSpeedY, score
    ball.x += ballSpeedX
    ball.y += ballSpeedY

    if ball.top <= 10 or ball.bottom >= screen.get_height() - 10:
        ballSpeedY *= -1

    if ball.colliderect(paddle):
        ballSpeedX *= -1
        ballSpeedX += 0.1
        ballSpeedY += 0.1
        score += 1

    if ball.left <= 0:
        score += 1
        ballSpeedX *= -1
        ball.x = 400
        ball.y = 300
        ballSpeedX = 3
        ballSpeedY = 3

    if ball.right >= screen.get_width():
        ballSpeedX *= -1
        ball.x = screen.get_width() - ball.width - 1

def movePaddle():
    keys = pygame.key.get_pressed()
    if keys[pygame.K_w] and paddle.top > 0:
        paddle.y -= paddleSpeed
    if keys[pygame.K_s] and paddle.bottom < screen.get_height():
        paddle.y += paddleSpeed

def main():
    global ballSpeedX, ballSpeedY

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_BACKSPACE:
                    pygame.quit()
                    sys.exit()

        moveBall()
        movePaddle()

        drawGame()

        pygame.display.flip()

        clock.tick(60)

if __name__ == "__main__":
    main()
