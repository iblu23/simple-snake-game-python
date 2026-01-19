# Snake Game

A classic Snake game implemented in Python using Pygame.

## Features

- Classic snake gameplay with smooth controls
- Snake starts with 8 segments
- WASD movement controls
- Progressive difficulty (speed increases with each food eaten)
- Score tracking
- Game over and restart functionality
- 40x40 grid with smaller squares for precise gameplay

## Requirements

- Python 3.7+
- Pygame

## Installation

1. Clone the repository:
```bash
git clone https://github.com/iblu23/simple-snake-game-python
cd snake-game
```

2. Create a virtual environment:
```bash
python3 -m venv snake_env
source snake_env/bin/activate  # On Windows: snake_env\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## How to Play

1. Run the game:
```bash
python snake_game.py
```

2. Controls:
- **W**: Move up
- **A**: Move left  
- **S**: Move down
- **D**: Move right
- **SPACE**: Restart game after game over

## Game Rules

- Control the snake to eat red food squares
- Each food eaten makes the snake 1 segment longer and increases speed by 0.5
- Avoid hitting the walls or the snake's own body
- Game ends when collision occurs
- Press SPACE to restart and try again

## Scoring

- Each food eaten: 10 points
- Speed increases progressively with each food eaten
- Maximum speed capped at 20

## Technical Details

- Window size: 800x600 pixels
- Grid size: 40x40 cells
- Starting snake length: 8 segments
- Initial game speed: 5 FPS
- Maximum game speed: 20 FPS

## File Structure

```
snake-game/
├── snake_game.py      # Main game file
├── requirements.txt   # Python dependencies
├── README.md         # This file
├── LICENSE           # MIT License
└── .gitignore        # Git ignore file
```

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Contributing

Feel free to submit issues and pull requests to improve the game.

## Author

Created as a simple Python game implementation using Pygame.
