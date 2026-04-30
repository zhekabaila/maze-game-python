"""
Utility functions for 3D Maze
"""

import random
import math

CYCLE_AMOUNT = 5  # higher number -> fewer cycles


def flipCoin():
    """Returns a random boolean value"""
    # taken from:
    # kosbie.net/cmu/fall-12/15-112/handouts/notes-recursion/mazeSolver.py
    return random.choice([True, False])


def smallChance():
    """Returns True with small probability"""
    choices = [True]
    choices.extend([False] * CYCLE_AMOUNT)
    return random.choice(choices)


def withinEp(x, y):
    """Returns True if x and y are within some predefined epsilon: 0.0001"""
    epsilon = 0.0001
    return abs(x - y) < epsilon


def chopDomain(x):
    """Chops number to fit within [-1, 1] for use with arccos"""
    if x > 1:
        return 1
    elif x < -1:
        return -1
    else:
        return x


def sec(x):
    """Secant function: 1 / cos(x)"""
    return 1 / math.cos(x)


def csc(x):
    """Cosecant function: 1 / sin(x)"""
    return 1 / math.sin(x)


def isNumber(x):
    """Returns True if x is an int, long, or float; False otherwise"""
    return type(x) in (int, float)


def mathSign(x):
    """Returns sign of x: 1 for positive, -1 for negative, 0 for zero"""
    if x == 0:
        return 0
    else:
        return x / abs(x)


def hexColor(red, green, blue):
    """Converts RGB values to hex color string"""
    # from http://www.kosbie.net/cmu/spring-14/15-112/handouts/grayScale.py
    return ("#%02x%02x%02x" % (int(red), int(green), int(blue)))


def makeColor(row, col, rows, cols):
    """Creates a gradient color for maze cells based on position"""
    # color gradient idea from Delancey Wu
    if (((row == rows - 1) and (col == cols - 2)) or
            ((row == rows - 2) and (col == cols - 1))):
        color = hexColor(255, 255, 255)
    else:
        green = 255 * (row + col) / float(rows + cols)
        blue = 255 * (rows + cols - row - col) / float(rows + cols)
        red = 40
        color = hexColor(red, green, blue)
    return color


def rgbFromHex(color):
    """Converts hex color string to RGB tuple"""
    red = int(color[1:3], 16)
    green = int(color[3:5], 16)
    blue = int(color[5:], 16)
    return (red, green, blue)
