#!/usr/bin/env python3
"""
3D Maze - A first-person maze navigation game

This is the main entry point for the 3D Maze game.
The game has been modularized into separate files for better maintainability:

- config.py: Game constants and configuration
- utils.py: Utility functions and helpers
- geometry.py: Geometry classes (Point, Seg, Ray, Matrix, Vector)
- intersection.py: Ray-segment intersection calculations
- screen_seg.py: Screen-space segment representation
- visibility.py: Visibility culling and FOV calculations
- camera.py: Camera management
- maze_generator.py: Maze generation algorithm
- rendering.py: Drawing and visualization
- maze_game.py: Game controller and main logic
- maze.py: Entry point (this file)
"""

from maze_game import MazeGame

if __name__ == "__main__":
    game = MazeGame(10, 1366, 768)
    game.run()
