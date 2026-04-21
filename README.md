# 🎮 3D Maze Game

Interactive 3D Maze game with first-person perspective. Navigate through a randomly generated maze in a real-time 3D environment.

## 📖 Tentang Project

3D Maze adalah game interaktif berbasis Python yang mensimulasikan pengalaman bergerak dalam maze tiga dimensi. Game ini menggunakan:

- **First-person perspective** untuk pengalaman bermain yang immersive
- **Randomly generated maze** setiap kali game dimulai
- **Real-time 3D rendering** menggunakan tkinter
- **Ray casting** untuk menciptakan ilusi 3D

---

## 🎯 Features

✅ Procedurally generated 3D mazes  
✅ Smooth first-person controls  
✅ Real-time graphics rendering  
✅ Keyboard navigation  
✅ Configurable maze size  
✅ Cross-platform (Windows, macOS)

---

## 🚀 Quick Start

### Prerequisites

- Python 3.6+
- tkinter

### Installation & Running

**macOS:**

```bash
# Install dependencies
brew install python@3.14 python-tk@3.14

# Run the game
cd /path/to/3D-maze
python3 maze.py
```

**Windows:**

```bash
# Install Python 3 from python.org (select tkinter during installation)

# Run the game
cd C:\path\to\3D-maze
python maze.py
```

**Detailed setup instructions:** See [SETUP.md](SETUP.md)

---

## 🎮 Controls

| Key         | Action        |
| ----------- | ------------- |
| **W**       | Move Forward  |
| **A**       | Strafe Left   |
| **S**       | Move Backward |
| **D**       | Strafe Right  |
| **↑ Arrow** | Look Up       |
| **↓ Arrow** | Look Down     |
| **← Arrow** | Look Left     |
| **→ Arrow** | Look Right    |
| **Q**       | Exit Game     |

---

## 🛠️ Technical Details

### How It Works

1. **Maze Generation**: Random maze generated using depth-first search algorithm
2. **3D Rendering**: Uses ray casting to create 3D perspective from 2D maze data
3. **Camera System**: First-person camera with proper rotation and translation
4. **Graphics**: Tkinter canvas for 2D rendering of 3D-projected maze walls

### Architecture

```
Maze System
├── Maze Generation (random cell-based algorithm)
├── Cell Management (grid structure)
└── Segment/Point Tracking

Camera & Rendering
├── Ray Casting Engine
├── First-Person Camera
└── 3D to 2D Projection

Game Loop
├── Input Handling (keyboard)
├── Physics Updates (movement)
├── Rendering Updates
└── Frame Timing
```

---

## 📦 Dependencies

All dependencies are **built-in Python libraries**:

```python
import tkinter  # GUI framework
import math     # Mathematical calculations
import random   # Maze generation
import copy     # Deep copying objects
import time     # Timing
```

**No pip packages required!** ✅

---

## 🔧 Customization

### Change Maze Size

Open `maze.py` and find the last line:

```python
game = MazeGame(10, 1366, 768)
```

Change the first parameter (10) to different size:

- **Smaller value** (e.g., 5) = simpler, faster maze
- **Larger value** (e.g., 20) = complex maze

### Change Window Resolution

Change the second and third parameters:

```python
# Format: MazeGame(maze_complexity, width, height)
game = MazeGame(10, 1920, 1080)  # 1080p
game = MazeGame(10, 1280, 720)   # 720p
```

---

## 📋 System Requirements

### Minimum

- Python 3.6
- 1 GB RAM
- Integrated graphics
- Keyboard input

### Recommended

- Python 3.8+
- 2 GB RAM
- Dedicated graphics
- 60+ FPS monitor

---

## ❓ FAQ

**Q: Game runs slowly?**  
A: Reduce maze size or window resolution in `maze.py`

**Q: Keyboard controls not working?**  
A: Click on game window first to ensure it has focus

**Q: Error "No module named 'tkinter'"?**  
A: See [SETUP.md](SETUP.md) troubleshooting section

**Q: Can I run this on Linux?**  
A: Yes! Follow macOS instructions but use your package manager (apt, yum, etc)

---

## 📄 License

This project includes a LICENSE file. See [LICENSE](LICENSE) for details.

---

## 🙏 Credits

Original concept and implementation for CMU 15-112 course.

Adapted and modified for modern Python 3 compatibility.

---

## 🐛 Known Issues

- On some macOS systems with Apple Silicon, initial maze generation may take longer
- Very large maze sizes (>20) may cause lag on older systems

---

## 📞 Support

For issues or questions:

1. Check [SETUP.md](SETUP.md) for common problems
2. Verify Python 3 and tkinter are properly installed
3. Try reducing maze size/resolution

---

**Ready to play? Run:** `python3 maze.py`

Happy exploring! 🎮✨
