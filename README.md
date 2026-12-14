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

<img width="1503" height="937" alt="Screenshot 2026-12-14 130721" src="https://github.com/user-attachments/assets/1426bdc9-4acf-42ad-8a08-442fad8910e9" />
<img width="1497" height="936" alt="Screenshot 2026-12-13 220630" src="https://github.com/user-attachments/assets/3f442eed-9159-4433-b69e-807799c295d9" />
<img width="1197" height="749" alt="Screenshot 2026-12-09 101411" src="https://github.com/user-attachments/assets/0187d924-c460-4e1d-94bd-9e15f9335363" />
<img width="1210" height="774" alt="Screenshot 2026-12-08 103353" src="https://github.com/user-attachments/assets/c23ccd6e-6a01-4367-b3c7-ff29bde8a1c4" />
<img width="1138" height="286" alt="Screenshot 2026-12-07 104650" src="https://github.com/user-attachments/assets/fcfbaa06-c14f-430d-b98c-657d25a8a63f" />
<img width="1284" height="750" alt="Screenshot 2026-12-07 093335" src="https://github.com/user-attachments/assets/4cfc1582-8039-41bb-996f-bd4d849f327e" />
<img width="1274" height="750" alt="Screenshot 2026-12-04 212023" src="https://github.com/user-attachments/assets/4cb39629-f204-4280-8d00-c7375b6623d3" />
<img width="1491" height="941" alt="Screenshot 2026-12-13 221855" src="https://github.com/user-attachments/assets/87728a3b-bb4b-4e23-8260-1f8bc03242a1" />

