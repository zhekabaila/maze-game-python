"""
Rendering and visualization for 3D Maze game
"""

from tkinter import CENTER
from config import CAM_WIDTH, CAM_HEIGHT
from utils import hexColor


def drawGameOver(canvas, width, height):
    """Draw game over/win screen"""
    cx = width / 2
    cy = height / 2
    canvas.create_text(cx, cy, text="You Win!",
                       font="Helvetica 36 bold")


def drawHelp(canvas, width, height):
    """Draw help/instruction screen"""
    cx = width / 2
    leftcx = width / 3
    rightcx = (2 * width) / 3
    cy = height / 2
    canvas.create_text(cx, cy * (2. / 9.), text="3D Maze!",
                       font="Helvetica 28", fill="white")
    canvas.create_text(cx, cy / 2,
                       text="""Find the far corner (the white cell)
The maze will get greener""",
                       font="Helvetica 24", fill="white",
                       justify=CENTER)
    canvas.create_text(leftcx, cy, text="""
    To move
    To sidestep
    To toggle help
    To restart""", font="Helvetica 18", fill="white")
    canvas.create_text(rightcx, cy, text="""
    WASD or arrow keys
    ,/. or PgUp/PgDown
    h
    r""", font="Helvetica 18", fill="white")


def drawBackground(canvas, width, height):
    """Draw white background"""
    background = hexColor(255, 255, 255)
    canvas.create_rectangle(0, 0, width, height,
                            fill=background, width=0)


def drawGround(canvas, width, height):
    """Draw brown ground"""
    brown = hexColor(123, 112, 0)
    cy = height / 2
    canvas.create_rectangle(0, cy, width, height,
                            fill=brown, width=0)


def drawSky(canvas, width, height):
    """Draw blue sky"""
    blue = hexColor(112, 172, 255)
    cy = height / 2
    canvas.create_rectangle(0, 0, width, cy,
                            fill=blue, width=0)


def redraw3D(canvas, width, height, screenSegs):
    """
    Render 3D first-person perspective view
    
    Args:
        canvas: Tkinter canvas to draw on
        width: Canvas width in pixels
        height: Canvas height in pixels
        screenSegs: List of ScreenSeg objects visible from camera view
    """
    cx = width / 2
    cy = height / 2
    scaleX = (width / CAM_WIDTH)
    scaleY = (height / CAM_HEIGHT)
    
    # Draw background (sky and ground)
    drawGround(canvas, width, height)
    drawSky(canvas, width, height)
    
    # Draw wall segments
    for s in screenSegs:
        left = cx - s.x1 * scaleX
        right = cx - s.x2 * scaleX
        leftTop = cy + s.h1 * scaleY
        leftBot = cy - s.h1 * scaleY
        rightTop = cy + s.h2 * scaleY
        rightBot = cy - s.h2 * scaleY
        canvas.create_polygon(left, leftTop, right, rightTop,
                              right, rightBot, left, leftBot,
                              fill=s.color,
                              outline="black")


def redrawAll(canvas, width, height, screenSegs, isHelp, isGameOver):
    """
    Main render function - clears and redraws entire screen
    
    Args:
        canvas: Tkinter canvas
        width: Canvas width
        height: Canvas height
        screenSegs: List of visible screen segments
        isHelp: Whether help screen should be shown
        isGameOver: Whether game over screen should be shown
    """
    from tkinter import ALL
    canvas.delete(ALL)
    redraw3D(canvas, width, height, screenSegs)
    if isHelp:
        drawHelp(canvas, width, height)
    elif isGameOver:
        drawGameOver(canvas, width, height)
