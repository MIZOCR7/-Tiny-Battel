# Tiny Battel

Welcome to **Tiny Battel**, a local two-player action game. Team up, fight your way through the level, and try to defeat every monster while keeping both players alive.

## Description

Tiny Battel is made with Python and Pygame. It features animated characters, platform-style movement and collisions, several monster types, and a custom level.

The game was built without a large game engine. Its level data is stored in `level_1.json`, and the project includes a simple level editor.

## Things you might want to read

- Character art is from the [Tiny RPG Character Asset Pack](https://zerie.itch.io/tiny-rpg-character-asset-pack).
- The level editor can be used to place terrain, props, monsters, and the player spawn.

## Screenshots

<!-- Add your screenshots here. -->

## Getting Started

### Dependencies

For running from source:

- Python 3
- Pygame Community Edition (`pygame-ce`)

The standalone Windows executable does not require a separate Python or Pygame installation.

### Installing

- Windows standalone executable: **https://github.com/MIZOCR7/-Tiny-Battel/releases**

### Executing the program

You can play the game in one of two ways:

#### Option 1: Quick Play (No Setup Required)

1. Download the standalone Windows executable: **[https://github.com/MIZOCR7/-Tiny-Battel/releases]**
2. Double-click the `.exe` to start the game. No Python or extra dependencies are needed.

#### Option 2: Run from Source

1. Clone the repository: **[https://github.com/MIZOCR7/-Tiny-Battel]**
2. Install Pygame Community Edition:

   ```bash
   python -m pip install pygame-ce
   ```

3. Start the game:

   ```bash
   python main.py
   ```

### Controls

| Action | Player 1 | Player 2 |
| --- | --- | --- |
| Move | A / D | Left / Right arrows |
| Jump | Space | Up arrow |
| Attack | X | Enter |

Press **R** after a game ends to restart.

### Level Editor

Run `python leveleditor.py` to open the editor.

- **Tab**: Switch between terrain, prop, monster, and player modes
- **Mouse wheel**: Select terrain, props, or monsters
- **Left mouse button**: Place items
- **Right mouse button**: Delete items
- **Arrow keys / A-D**: Move the camera
- **Middle mouse button + drag**: Pan the camera
- **S**: Save the level
- **L**: Load the level
