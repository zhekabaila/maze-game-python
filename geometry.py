"""
Geometry classes for 3D Maze: Point, Segment, Ray, Matrix, Vector
"""

import math
from utils import isNumber, chopDomain, mathSign


class Point(object):
    """Represents a 2D point with x and y coordinates"""
    
    def __init__(self, x, y):
        if not isNumber(x) or not isNumber(y):
            assert False, "cannot make a point from non-numbers"
        self.x = x
        self.y = y

    def __eq__(self, other):
        epsilon = 0.0001
        return (abs(self.x - other.x) < epsilon and 
                abs(self.y - other.y) < epsilon)

    def __ne__(self, other):
        return not self.__eq__(other)

    def __str__(self):
        return "(%f,%f)" % (self.x, self.y)

    def __repr__(self):
        return "Point(%f,%f)" % (self.x, self.y)

    def __hash__(self):
        return hash((self.x, self.y))

    def dist(self, other):
        """Calculate distance to another point"""
        dx = self.x - other.x
        dy = self.y - other.y
        return math.sqrt(dx**2 + dy**2)


class Seg(object):
    """Represents a line segment between two points"""
    
    def __init__(self, p1, p2, color="#000000"):
        # sanity check
        if not (type(p1) == type(p2) == Point):
            assert False, "cannot make a seg from nonpoints"
        self.p1 = p1
        self.p2 = p2
        self.color = color
        self.isVert = (self.kind() == "vert")
        self.isHoriz = (self.kind() == "horiz")

    def __eq__(self, other):
        if ((self.p1 == other.p1) and (self.p2 == other.p2)):
            return True
        elif ((self.p1 == other.p2) and (self.p2 == other.p1)):
            return True
        else:
            return False

    def __str__(self):
        return "(%f,%f)-(%f,%f)" % (self.p1.x, self.p1.y,
                                     self.p2.x, self.p2.y)

    def __repr__(self):
        return "Seg(" + repr(self.p1) + "," + repr(self.p2) + ")"

    def __hash__(self):
        return hash((self.p1.x, self.p1.y, self.p2.x, self.p2.y))

    def kind(self):
        """Returns 'vert' for vertical, 'horiz' for horizontal, 'other' otherwise"""
        if self.p1.x == self.p2.x:
            return "vert"
        elif self.p1.y == self.p2.y:
            return "horiz"
        else:
            return "other"

    def withinDist(self, eye, dist):
        """Returns True if eye is within a certain distance of the segment"""
        minX = min(self.p1.x, self.p2.x)
        maxX = max(self.p1.x, self.p2.x)
        minY = min(self.p1.y, self.p2.y)
        maxY = max(self.p1.y, self.p2.y)
        return ((minX - dist < eye.x < maxX + dist) and
                (minY - dist < eye.y < maxY + dist))


class Ray(object):
    """Represents a ray from an eye point in a direction"""
    
    def __init__(self, eye, target):
        self.eye = eye
        self.dx = target.x - eye.x
        self.dy = target.y - eye.y
        self.target = target

    def __eq__(self, other):
        return ((self.eye == other.eye) and (self.dx == other.dx)
                and (self.dy == other.dy))

    def __str__(self):
        return str(self.eye) + " -> " + str(self.target)

    def __repr__(self):
        return "Ray(" + repr(self.eye) + "," + repr(self.target) + ")"

    def __sub__(self, other):
        if self.eye != other.eye:
            assert False, "cannot subtract"
        return Ray(other.target, self.target)

    def __mul__(self, scale):
        newTargetX = self.eye.x + scale * self.dx
        newTargetY = self.eye.y + scale * self.dy
        return Ray(self.eye, Point(newTargetX, newTargetY))

    def __rmul__(self, scale):
        return self.__mul__(scale)

    def dot(self, other):
        """Calculate dot product with another ray"""
        if type(other) != Ray:
            assert False, "cannot dot non-rays"
        if self.eye != other.eye:
            assert False, "rays have different starting points"
        return self.dx * other.dx + self.dy * other.dy

    def norm(self):
        """Calculate norm (magnitude) of ray"""
        return math.sqrt(self.dot(self))

    def angle(self, other):
        """Calculate angle between this ray and another"""
        if type(other) != Ray:
            assert False, "angle not defined for non-rays"
        if self.eye != other.eye:
            assert False, "rays have different starting points"
        value = chopDomain(self.dot(other) / float(self.norm() * other.norm()))
        angle = math.acos(value)
        return angle  # radians

    def rotate(self, angle):
        """Rotate ray by given angle in radians"""
        rotationMatrix = Matrix([[math.cos(angle), -math.sin(angle)],
                                 [math.sin(angle), math.cos(angle)]])
        oldNorm = self.norm()
        dir = Vector([self.dx, self.dy])
        newDir = rotationMatrix.mult(dir)
        newPoint = Point(newDir.elements[0], newDir.elements[1])
        newTarget = Point(newPoint.x + self.eye.x, newPoint.y + self.eye.y)
        newRay = Ray(self.eye, newTarget)
        return newRay

    def angleWithX(self):
        """Calculate angle with X axis"""
        xAxis = Ray(self.eye, Point(self.eye.x + 1, self.eye.y))
        return self.angle(xAxis)


class Matrix(object):
    """Represents a mathematical matrix"""
    
    def __init__(self, elements):
        self.elements = elements
        self.rows = len(elements)
        if type(elements[0]) == list:
            self.cols = len(elements[0])
        else:
            # handle vectors too
            self.cols = 1

    def mult(self, other):
        """Multiply matrix with vector"""
        if type(other) != Vector:
            assert False, "cannot be multiplied"
        # other must be a vector
        def dotprod(row):
            return Vector(row).dot(other)
        # using map was the idea of James Wu
        return Vector(list(map(dotprod, self.elements)))

    def transpose(self):
        """Return transposed matrix"""
        # this implementation was taken from recitation
        return Matrix(list(zip(*self.elements)))

    def __str__(self):
        output = ""
        for i in range(self.rows):
            for j in range(self.cols):
                output += str(self.elements[i][j])
            output += "\n"
        return output

    def __repr__(self):
        return "Matrix(" + str(self.elements) + ")"


class Vector(Matrix):
    """Represents a mathematical vector (column vector)"""
    
    def __init__(self, elements):
        self.elements = elements
        self.rows = len(elements)

    def dot(self, other):
        """Calculate dot product with another vector"""
        if type(other) != Vector:
            assert False, "cannot dot non-vectors"
        def prod(a):
            return a[0] * a[1]
        return sum(map(prod, zip(self.elements, other.elements)))

    def norm(self):
        """Calculate norm (magnitude) of vector"""
        return math.sqrt(self.dot(self))

    def __mul__(self, other):
        """Scalar multiplication"""
        if not isNumber(other):
            assert False, "cannot multiply"
        return Vector(list(map(lambda x: other * x, self.elements)))

    def __rmul__(self, other):
        return self.__mul__(other)

    def __add__(self, other):
        """Vector addition"""
        newElements = list(map(sum, zip(self.elements, other.elements)))
        return Vector(newElements)

    def __neg__(self):
        """Negation"""
        return Vector(list(map(lambda x: -x, self.elements)))

    def __str__(self):
        return str(self.elements)
