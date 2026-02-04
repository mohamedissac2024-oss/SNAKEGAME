"""
SNAKE GAME
A classic terminal-based Snake game written in Python using curses.
"""

import curses
import random
import time

def main(stdscr):
    # Configure the terminal
    curses.curs_set(0)  # Hide cursor
    stdscr.nodelay(1)   # Non-blocking input
    stdscr.timeout(100) # Refresh every 100ms
    
    # Colors
    curses.start_color()
    curses.init_pair(1, curses.COLOR_GREEN, curses.COLOR_BLACK)
    curses.init_pair(2, curses.COLOR_RED, curses.COLOR_BLACK)
    curses.init_pair(3, curses.COLOR_YELLOW, curses.COLOR_BLACK)
    curses.init_pair(4, curses.COLOR_CYAN, curses.COLOR_BLACK)
    
    # Game settings
    height, width = 20, 40
    game_height, game_width = height, width - 10
    
    # Create game window with border
    game_win = curses.newwin(height, game_width, 0, 0)
    game_win.keypad(1)
    
    # Score window
    score_win = curses.newwin(height, 10, 0, game_width)
    score_win.border('|', '|', '-', '-', '+', '+', '+', '+')
    
    # Snake setup
    snake = [
        (height // 2, game_width // 2),
        (height // 2, game_width // 2 - 1),
        (height // 2, game_width // 2 - 2)
    ]
    direction = curses.KEY_RIGHT
    
    # Food setup
    food = spawn_food(snake, height, game_width)
    
    # Game state
    score = 0
    game_over = False
    
    # Display initial instructions
    game_win.addstr(0, game_width // 2 - 12, "SNAKE GAME", curses.A_BOLD | curses.color_pair(1))
    game_win.addstr(2, 2, "Arrow keys to move", curses.color_pair(4))
    game_win.addstr(3, 2, "Press 'q' to quit", curses.color_pair(4))
    game_win.addstr(5, 2, "Press any key to start", curses.color_pair(3))
    game_win.refresh()
    
    # Wait for key press to start
    key = game_win.getch()
    if key == ord('q'):
        return
    
    # Main game loop
    while not game_over:
        # Clear and redraw game window
        game_win.clear()
        game_win.border('|', '|', '-', '-', '+', '+', '+', '+')
        
        # Draw snake
        for i, (y, x) in enumerate(snake):
            if i == 0:
                game_win.addch(y, x, 'O', curses.color_pair(1) | curses.A_BOLD)
            else:
                game_win.addch(y, x, 'o', curses.color_pair(1))
        
        # Draw food
        game_win.addch(food[0], food[1], '*', curses.color_pair(2) | curses.A_BOLD)
        
        # Update score display
        score_win.clear()
        score_win.border('|', '|', '-', '-', '+', '+', '+', '+')
        score_win.addstr(2, 2, "SCORE", curses.color_pair(4))
        score_win.addstr(4, 3, f"{score:3d}", curses.color_pair(3) | curses.A_BOLD)
        score_win.addstr(7, 2, "BEST:", curses.color_pair(4))
        score_win.refresh()
        
        game_win.refresh()
        
        # Get user input
        key = game_win.getch()
        
        # Handle input
        if key == ord('q'):
            game_over = True
        elif key in [curses.KEY_UP, curses.KEY_DOWN, curses.KEY_LEFT, curses.KEY_RIGHT]:
            if key == curses.KEY_UP and direction != curses.KEY_DOWN:
                direction = curses.KEY_UP
            elif key == curses.KEY_DOWN and direction != curses.KEY_UP:
                direction = curses.KEY_DOWN
            elif key == curses.KEY_LEFT and direction != curses.KEY_RIGHT:
                direction = curses.KEY_LEFT
            elif key == curses.KEY_RIGHT and direction != curses.KEY_LEFT:
                direction = curses.KEY_RIGHT
        
        # Calculate new head position
        head_y, head_x = snake[0]
        
        if direction == curses.KEY_UP:
            new_head = (head_y - 1, head_x)
        elif direction == curses.KEY_DOWN:
            new_head = (head_y + 1, head_x)
        elif direction == curses.KEY_LEFT:
            new_head = (head_y, head_x - 1)
        elif direction == curses.KEY_RIGHT:
            new_head = (head_y, head_x + 1)
        else:
            new_head = snake[0]
        
        # Check for collisions
        # Wall collision
        if (new_head[0] <= 0 or new_head[0] >= height - 1 or
            new_head[1] <= 0 or new_head[1] >= game_width - 1):
            game_over = True
            continue
        
        # Self collision
        if new_head in snake:
            game_over = True
            continue
        
        # Move snake
        snake.insert(0, new_head)
        
        # Check for food
        if new_head == food:
            score += 10
            food = spawn_food(snake, height, game_width)
        else:
            snake.pop()
    
    # Game over screen
    game_win.clear()
    game_win.border('|', '|', '-', '-', '+', '+', '+', '+')
    game_win.addstr(height // 2 - 2, game_width // 2 - 8, "GAME OVER", curses.color_pair(2) | curses.A_BOLD)
    game_win.addstr(height // 2, game_width // 2 - 10, f"Final Score: {score}", curses.color_pair(3))
    game_win.addstr(height // 2 + 2, game_width // 2 - 14, "Press 'r' to restart or 'q' to quit", curses.color_pair(4))
    game_win.refresh()
    
    # Wait for restart or quit
    while True:
        key = game_win.getch()
        if key == ord('r'):
            main(stdscr)  # Restart game
            return
        elif key == ord('q'):
            return

def spawn_food(snake, height, width):
    """Generate a random food position not occupied by the snake."""
    while True:
        y = random.randint(1, height - 2)
        x = random.randint(1, width - 2)
        if (y, x) not in snake:
            return (y, x)

if __name__ == "__main__":
    curses.wrapper(main)

