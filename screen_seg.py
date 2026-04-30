"""
Screen segment handling for rendering in 3D Maze
"""

from geometry import Point, Ray
from utils import mathSign
from config import WALL_H


def shrinkScreenSeg(x, h, otherX, otherH):
    """Shrink screen segment to fit within visible canvas area"""
    if abs(x) > abs(h):
        newX = 1.0 * mathSign(x)
        a = newX / x
        newH = a * h + (1 - a) * otherH
    else:
        newH = 1.0 * mathSign(h)
        a = newH / h
        newX = a * x + (1 - a) * otherX
    return (newX, newH)


class ScreenSeg(object):
    """Represents a segment projected onto the screen"""
    # keeps track of distance from center of screen and height
    
    def __init__(self, cam, seg):
        self.color = seg.color
        # MUST be given a seg that is visible in the direction of the cam
        # Seg pruning must be done beforehand!
        # following is some linear algebra
        v1 = Ray(cam.viewRay.eye, seg.p1)
        v2 = Ray(cam.viewRay.eye, seg.p2)

        screenV1 = v1 * (cam.viewRay.norm()**2 / cam.viewRay.dot(v1))
        screenV2 = v2 * (cam.viewRay.norm()**2 / cam.viewRay.dot(v2))

        self.x1 = screenV1.dot(cam.rightRay)
        self.x2 = screenV2.dot(cam.rightRay)

        self.h1 = WALL_H * screenV1.norm() / v1.norm()
        self.h2 = WALL_H * screenV2.norm() / v2.norm()

        self.shrink()

    def __str__(self):
        return str((self.x1, self.h1, self.x2, self.h2))

    def shrink(self):
        """Shrink to fit within visible canvas area"""
        (x1, x2, h1, h2) = (self.x1, self.x2, self.h1, self.h2)
        if (abs(x1) > 1) or (abs(h1) > 1):
            (self.x1, self.h1) = shrinkScreenSeg(x1, h1, x2, h2)
        if (x2 > 1) or (h2 > 1):
            (self.x2, self.h2) = shrinkScreenSeg(x2, h2, x1, h1)
