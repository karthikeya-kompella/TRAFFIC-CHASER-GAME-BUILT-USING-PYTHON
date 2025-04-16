import subprocess
import sys

def install_pygame():
    subprocess.check_call([sys.executable, "-m", "pip", "install", "pygame"])

# Run the function
install_pygame()

import pygame
import random
import sys

# Initialize pygame
pygame.init()

# Initialize the mixer
pygame.mixer.init()

# Load crash sound
crash_sound = pygame.mixer.Sound('crash_sound.mp3')  # Replace with your actual sound file path

# Set up the game window
screen_width = 800
screen_height = 600
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Car Dodge Game")

# Load images (replace with your actual image paths)
player_car_image = pygame.image.load('car.png')  # Player car
player_car_image = pygame.transform.scale(player_car_image, (100, 150))  # Resize car image
background_image = pygame.image.load('background.jpg')  # Background image
background_image = pygame.transform.scale(background_image, (screen_width, screen_height))

# Load obstacle images
obstacle_images = [
    pygame.image.load('obstacle.png'),  # Replace with the path to obstacle images
]
obstacle_images = [pygame.transform.scale(img, (100, 150)) for img in obstacle_images]  # Resize all obstacle images

# Define colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)

# Set up fonts
font = pygame.font.Font(None, 36)
large_font = pygame.font.Font(None, 60)

# Game variables
score = 1
game_over = False

# Difficulty settings
obstacle_frequency = 1000
obstacle_speed = 80
player_car_speed = 100
 
# Function to display the main menu
def display_main_menu():
    screen.fill(BLACK)
    title_text = large_font.render("Car Dodge Game", True, WHITE)
    screen.blit(title_text, (screen_width // 2 - title_text.get_width() // 2, screen_height // 4))

    # Buttons for difficulty
    easy_button = pygame.Rect(screen_width // 3 - 100, screen_height // 2, 200, 50)
    medium_button = pygame.Rect(screen_width // 3 - 100, screen_height // 2 + 60, 200, 50)
    hard_button = pygame.Rect(screen_width // 3 - 100, screen_height // 2 + 120, 200, 50)

    pygame.draw.rect(screen, GREEN, easy_button)
    pygame.draw.rect(screen, GREEN, medium_button)
    pygame.draw.rect(screen, GREEN, hard_button)

    easy_text = font.render("Easy", True, WHITE)
    medium_text = font.render("Medium", True, WHITE)
    hard_text = font.render("Hard", True, WHITE)

    screen.blit(easy_text, (easy_button.x + easy_button.width // 2 - easy_text.get_width() // 2, easy_button.y + easy_button.height // 2 - easy_text.get_height() // 2))
    screen.blit(medium_text, (medium_button.x + medium_button.width // 2 - medium_text.get_width() // 2, medium_button.y + medium_button.height // 2 - medium_text.get_height() // 2))
    screen.blit(hard_text, (hard_button.x + hard_button.width // 2 - hard_text.get_width() // 2, hard_button.y + hard_button.height // 2 - hard_text.get_height() // 2))

    pygame.display.update()
    
    return easy_button, medium_button, hard_button

# Function to start the game based on the selected difficulty
def start_game(difficulty):
    global obstacle_frequency, obstacle_speed, player_car_speed, game_over, score
    if difficulty == "easy":
        obstacle_frequency = 70
        obstacle_speed = 3
        player_car_speed = 5
    elif difficulty == "medium":
        obstacle_frequency = 50
        obstacle_speed = 5
        player_car_speed = 5
    elif difficulty == "hard":
        obstacle_frequency = 30
        obstacle_speed = 7
        player_car_speed = 6

    # Reset game variables
    game_over = False
    score = 0

    # Main game loop
    clock = pygame.time.Clock()
    player_car_x = screen_width // 2 - 50
    player_car_y = screen_height - 160
    obstacles = []

    while not game_over:
        screen.blit(background_image, (0, 0))  # Fill the screen with the background image

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        # Get the keys pressed
        keys = pygame.key.get_pressed()

        # Update player car position based on arrow keys
        if keys[pygame.K_LEFT] and player_car_x > 0:
            player_car_x -= player_car_speed
        if keys[pygame.K_RIGHT] and player_car_x < screen_width - player_car_image.get_width():
            player_car_x += player_car_speed

        # Spawn obstacles randomly
        if random.randint(1, obstacle_frequency) == 1:
            obstacle_x = random.randint(0, screen_width - 100)
            obstacle_y = -150
            obstacle_image = random.choice(obstacle_images)  # Choose a random obstacle image
            obstacles.append([obstacle_x, obstacle_y, obstacle_image])

        # Move obstacles down the screen
        for obstacle in obstacles:
            obstacle[1] += obstacle_speed

            # Check for collisions with the player car
            player_rect = player_car_image.get_rect(topleft=(player_car_x, player_car_y))
            obstacle_rect = obstacle[2].get_rect(topleft=(obstacle[0], obstacle[1]))

            if player_rect.colliderect(obstacle_rect):
                crash_sound.play()  # Play crash sound
                game_over = True

        # Remove obstacles that go off the screen
        obstacles = [obstacle for obstacle in obstacles if obstacle[1] < screen_height]

        # Draw the player car on the screen
        screen.blit(player_car_image, (player_car_x, player_car_y))

        # Draw obstacles
        for obstacle in obstacles:
            screen.blit(obstacle[2], (obstacle[0], obstacle[1]))

        # Update the score
        score += 1

        # Draw the score on the screen
        score_text = font.render(f"Score: {score}", True, WHITE)
        screen.blit(score_text, (10, 10))

        # Update the display
        pygame.display.update()

        # Set the frame rate
        clock.tick(60)

    # Game over message
    game_over_text = font.render("Game Over! Press Q to Quit", True, WHITE)
    screen.blit(game_over_text, (screen_width // 2 - 150, screen_height // 2))

    # Update the display
    pygame.display.update()

    # Wait for user input to quit the game
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q:
                    pygame.quit()
                    sys.exit()

# Main loop
while True:
    easy_button, medium_button, hard_button = display_main_menu()

    selecting = True
    while selecting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_x, mouse_y = pygame.mouse.get_pos()

                if easy_button.collidepoint(mouse_x, mouse_y):
                    selecting = False
                    start_game("easy")
                elif medium_button.collidepoint(mouse_x, mouse_y):
                    selecting = False
                    start_game("medium")
                elif hard_button.collidepoint(mouse_x, mouse_y):
                    selecting = False
                    start_game("hard")

