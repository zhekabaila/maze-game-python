"""
Game controller and main game logic for 3D Maze
"""

import math
from tkinter import Tk, Canvas, ALL

from geometry import Point, Seg, Ray, Vector
from camera import Camera
from maze_generator import Maze
from screen_seg import ScreenSeg
from intersection import intersectRayAndRookSeg
from visibility import obstructSegs
from config import FOV, CAM_LENGTH
from rendering import redrawAll
from utils import hexColor


class Animation(object):
    """Base animation class using Tkinter canvas"""
    
    def __init__(self, width=500, height=300):
        self.root = Tk()
        self.width = width
        self.height = height
        self.canvas = Canvas(self.root, width=self.width, height=self.height)
        self.canvas.pack()
        self.init()
        self.root.bind("<KeyPress>", self.keyPressed)
        self.root.bind("<KeyRelease>", self.keyReleased)
        self.root.bind("<Button-1>", self.mousePressed)

    def run(self):
        """Start the animation loop"""
        self.timerFired()
        self.root.mainloop()

    def init(self):
        """Initialize game state"""
        pass

    def redrawAll(self):
        """Redraw the entire screen"""
        pass

    def keyPressed(self, event):
        """Handle key press event"""
        pass

    def keyReleased(self, event):
        """Handle key release event"""
        pass

    def mousePressed(self, event):
        """Handle mouse click event"""
        pass

    def timerFired(self):
        """Timer tick - update and render"""
        self.redrawAll()
        delay = 100  # ms
        self.canvas.after(delay, self.timerFired)


class MazeGame(Animation):
    """3D Maze game controller"""
    
    def __init__(self, mazeSize, width=700, height=500):
        """
        Initialize game
        
        Args:
            mazeSize: Width and height of maze in cells
            width: Canvas width in pixels
            height: Canvas height in pixels
        """
        self.mazeRows = mazeSize
        self.mazeCols = mazeSize
        self.mode = "3D"
        super(MazeGame, self).__init__(width, height)
        self.root.resizable(width=0, height=0)  # non-resizable

    # ==================== Model ====================

    def init(self):
        """Initialize game state"""
        self.isGameOver = False
        self.isHelp = True
        self.initMaze()
        self.initCamera()

    def initCamera(self):
        """Initialize camera and movement parameters"""
        self.speed = 0.08
        self.rotateSpeed = math.pi / 32
        self.cameraLength = CAM_LENGTH
        
        # Start at (0.5, 0.5) facing the x direction
        # Check if facing wall
        startPoint = Point(0.5, 0.5)
        if (Seg(Point(0, 1), Point(1, 1)) in self.maze.segs):
            viewPoint = Point(0.5 + self.cameraLength, 0.5)
        else:
            viewPoint = Point(0.5, 0.5 + self.cameraLength)
        
        self.camera = Camera(Ray(startPoint, viewPoint))
        self.cameraVel = 0
        self.sideCameraVel = 0
        self.cameraRotVel = 0

    def initMaze(self):
        """Generate random maze"""
        print("Generating random maze...")
        self.maze = Maze(self.mazeRows, self.mazeCols)
        print("Finished generating maze!")

    # ==================== Controller ====================

    def timerFired(self):
        """Update game state and render"""
        self.screenSegs = set()
        self.visibleSegs = set()
        self.circularVisibleSegs = set()
        
        (self.visibleSegs,
         self.circularVisibleSegs) = self.firstPersonVisibleSegs(self.camera)
        
        self.projectVisibleSegsToScreen(self.camera,
                                        self.screenSegs,
                                        self.visibleSegs)
        self.updateCamera()
        self.isWin()
        self.redrawAll()
        
        delay = 40  # ms
        self.canvas.after(delay, self.timerFired)

    def firstPersonVisibleSegs(self, cam):
        """
        Determine which segments are visible from camera view
        
        Returns:
            Tuple of (visibleSegs, circularVisibleSegs)
        """
        visSegs = set()
        circSegs = set()
        eye = cam.viewRay.eye
        possibleSegs = self.maze.cullSegs(eye)
        circSegs = obstructSegs(eye, possibleSegs)  # visible in 360 degrees
        visSegs = set()
        
        for seg in circSegs:
            ray1 = Ray(eye, seg.p1)
            ray2 = Ray(eye, seg.p2)
            angle1 = abs(ray1.angle(cam.viewRay))
            angle2 = abs(ray2.angle(cam.viewRay))
            screenEye = cam.viewRay.target
            screenDir = (cam.rightRay.dx, cam.rightRay.dy)
            rightPoint = Point(screenEye.x + screenDir[0],
                             screenEye.y + screenDir[1])
            screenRay = Ray(screenEye, rightPoint)
            viewRay = cam.viewRay
            
            if ((angle1 < FOV) and (angle2 < FOV)):
                # Completely in view
                visSegs.add(seg)
            elif ((angle1 >= FOV) and (angle2 < FOV)):
                # Right endpoint out of view
                newIntersect = intersectRayAndRookSeg(screenRay, seg)
                newPoint = newIntersect.point
                # Check for special case
                if (0 < ray2.dot(viewRay) / viewRay.norm() < viewRay.norm()):
                    continue
                else:
                    visSegs.add(Seg(newPoint, seg.p2, seg.color))
            elif ((angle1 < FOV) and (angle2 >= FOV)):
                # Left endpoint out of view
                newIntersect = intersectRayAndRookSeg(screenRay, seg)
                newPoint = newIntersect.point
                # Check for special case
                if (0 < ray1.dot(viewRay) / viewRay.norm() < viewRay.norm()):
                    continue
                else:
                    visSegs.add(Seg(seg.p1, newPoint, seg.color))
            else:
                # Segment completely behind
                continue
        
        return (visSegs, circSegs)

    def projectVisibleSegsToScreen(self, cam, screenSegs, visSegs):
        """Project visible segments to screen coordinates"""
        for seg in visSegs:
            screenSegs.add(ScreenSeg(cam, seg))

    def updateCamera(self):
        """Update camera position based on input"""
        self.firstPersonUpdateCamera()

    def firstPersonUpdateCamera(self):
        """Update camera for first-person view"""
        viewDir = Vector([self.camera.viewRay.dx, self.camera.viewRay.dy])
        rightDir = Vector([self.camera.rightRay.dx, self.camera.rightRay.dy])
        velocity = (self.cameraVel / viewDir.norm()) * viewDir
        sideVel = (self.sideCameraVel / rightDir.norm()) * rightDir
        newVel = (velocity + sideVel)
        
        if (newVel.norm() != 0):
            oldNorm = max(velocity.norm(), sideVel.norm())
            newVel = newVel * (oldNorm / newVel.norm())
        
        self.camera.rotate(self.cameraRotVel)
        self.camera.translate(newVel)
        
        if not self.cameraIsLegal():
            # Move back if illegal
            self.camera.translate(-newVel)

    def cameraIsLegal(self):
        """Check if camera is far enough from walls"""
        for seg in self.circularVisibleSegs:
            if (seg.withinDist(self.camera.viewRay.eye, 1.2 * self.cameraLength)):
                return False
        return True

    def isWin(self):
        """Check if player reached the goal"""
        lastX = self.maze.cols - 1
        lastY = self.maze.rows - 1
        if ((abs(self.camera.viewRay.eye.x - lastX) < 1) and
            (abs(self.camera.viewRay.eye.y - lastY) < 1)):
            self.isGameOver = True

    def mousePressed(self, event):
        """Handle mouse click"""
        pass

    def keyPressed(self, event):
        """Handle key press"""
        self.firstPersonKeyPressed(event)
        if (event.keysym == "h"):
            # Toggle help screen
            self.isHelp = not self.isHelp
        else:
            self.isHelp = False
        if (event.keysym == "r"):
            # Restart
            self.init()
            self.isHelp = False

    def firstPersonKeyPressed(self, event):
        """Handle first-person movement keys"""
        viewDir = Vector([self.camera.viewRay.dx, self.camera.viewRay.dy])
        
        if ((event.keysym == "w") or (event.keysym == "Up")):
            self.cameraVel = self.speed
        elif ((event.keysym == "s") or (event.keysym == "Down")):
            self.cameraVel = -self.speed
        elif ((event.keysym == "d") or (event.keysym == "Right")):
            # Clockwise rotation
            self.cameraRotVel = self.rotateSpeed
        elif ((event.keysym == "a") or (event.keysym == "Left")):
            # Counter-clockwise rotation
            self.cameraRotVel = -self.rotateSpeed
        elif ((event.keysym == "comma") or (event.keysym == "Prior")):
            # Prior is Page Up - sidestep left
            self.sideCameraVel = self.speed
        elif ((event.keysym == "period") or (event.keysym == "Next")):
            # Next is Page Down - sidestep right
            self.sideCameraVel = -self.speed

    def keyReleased(self, event):
        """Handle key release"""
        return self.firstPersonKeyReleased(event)

    def firstPersonKeyReleased(self, event):
        """Handle release of first-person movement keys"""
        translations = ["w", "s", "Up", "Down"]
        sideSteps = ["comma", "period", "Prior", "Next"]
        rotations = ["a", "d", "Left", "Right"]
        
        if (event.keysym in translations):
            self.cameraVel = 0
        elif (event.keysym in sideSteps):
            self.sideCameraVel = 0
        elif (event.keysym in rotations):
            self.cameraRotVel = 0

    # ==================== View ====================

    def redrawAll(self):
        """Redraw entire screen"""
        self.canvas.delete(ALL)
        redrawAll(self.canvas, self.width, self.height,
                  self.screenSegs, self.isHelp, self.isGameOver)
