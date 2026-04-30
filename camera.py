"""
Camera class for 3D Maze view management
"""

import math
from geometry import Point, Ray


class Camera(object):
    """Manages camera view for 3D rendering"""
    
    CAM_HEIGHT = 0.125
    
    def __init__(self, viewRay):
        if type(viewRay) != Ray:
            assert False, "Camera requires Ray"
        self.viewRay = viewRay
        self.rightRay = viewRay.rotate(-math.pi / 2)
        self.height = self.CAM_HEIGHT

    def rotate(self, angle):
        """Rotate camera by given angle in radians"""
        # angle in radians
        self.viewRay = self.viewRay.rotate(angle)
        self.rightRay = self.rightRay.rotate(angle)

    def translate(self, vector):
        """Translate camera by given vector"""
        newX = self.viewRay.eye.x + vector.elements[0]
        newY = self.viewRay.eye.y + vector.elements[1]
        newEye = Point(newX, newY)
        newTargetX = self.viewRay.target.x + vector.elements[0]
        newTargetY = self.viewRay.target.y + vector.elements[1]
        newTarget = Point(newTargetX, newTargetY)
        newRightX = self.rightRay.target.x + vector.elements[0]
        newRightY = self.rightRay.target.y + vector.elements[1]
        newRightTarget = Point(newRightX, newRightY)
        self.viewRay = Ray(newEye, newTarget)
        self.rightRay = Ray(newEye, newRightTarget)
