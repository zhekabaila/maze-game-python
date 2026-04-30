"""
Configuration and constants for 3D Maze
"""

import math

# Camera dimensions
CAM_HEIGHT = 0.125      # Camera vertical dimension
CAM_WIDTH = 0.015       # Camera horizontal dimension
CAM_LENGTH = 0.1        # Camera view distance

# Maze dimensions
WALL_H = 0.5            # Wall height in maze units
CELL_SIZE = 40          # Pixels per maze cell

# Camera movement
CAM_SPEED = 0.1         # Units per timer firing
ROT_SPEED = math.pi / 10  # Radians per timer firing

# Rendering
FOV = math.pi / 2       # Field of view angle (90 degrees)
CYCLE_AMOUNT = 5        # Maze generation parameter

# Game configuration
TIMER_DELAY = 50        # Timer delay in milliseconds

# Debug flags
DEBUG = False           # Enable debug output

# Screen color scheme
COLOR_SKY = "#87CEEB"   # Light blue for sky
COLOR_GROUND = "#8B4513"  # Brown for ground
COLOR_WALL = "#FF6B6B"  # Red for walls
COLOR_TEXT = "black"    # Black text
COLOR_HELP_BG = "white"  # White background for help
