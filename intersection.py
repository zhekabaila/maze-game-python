"""
Intersection handling for ray-segment intersections in 3D Maze
"""

from geometry import Point, Seg, Ray


class Intersection(object):
    """Represents an intersection of a ray and a wall"""
    # "normal" - ray.eye --- ray.target --- wall
    # "behind" - ray.eye --- wall --- ray.target
    # "backwards" - wall --- ray.eye --- ray.target
    # "infinity" - ray and wall are parallel
    
    def __init__(self, point, kind):
        self.point = point
        self.kind = kind  # str

    def __eq__(self, other):
        return ((self.kind == other.kind) and (self.point == other.point))

    def __str__(self):
        if self.kind == "infinity":
            if self.point.x == 0:
                sign_y = "+" if self.point.y > 0 else "-"
                return "(0," + sign_y + "inf)"
            elif self.point.y == 0:
                sign_x = "+" if self.point.x > 0 else "-"
                return "(" + sign_x + "inf,0)"
        else:
            return "(%f,%f)" % (self.point.x, self.point.y)

    def __repr__(self):
        return "Intersection(%s,%s)" % (str(repr(self.point)), self.kind)


def intersectRayAndRookSeg(ray, segment):
    """Given a ray and a rook segment, returns their intersection"""
    if segment.isHoriz:
        return intersectRayAndHorizSegment(ray, segment)
    elif segment.isVert:
        return intersectRayAndVertSegment(ray, segment)
    else:
        assert False, "not a rook segment"


def intersectRayAndVertSegment(ray, segment):
    """Given a ray and a vertical segment, return an intersection"""
    if not segment.isVert:
        assert False, "not a vertical segment"
    if ray.dx != 0:
        k = (segment.p1.x - ray.eye.x) / float(ray.dx)
        yIntercept = k * ray.dy + ray.eye.y
        intPoint = Point(segment.p1.x, yIntercept)
        if k < 0:
            return Intersection(intPoint, "backwards")
        elif k < 1:
            return Intersection(intPoint, "behind")
        else:
            return Intersection(intPoint, "normal")
    else:
        if segment.p1.x == ray.eye.x:
            return segment
        else:
            yIntercept = 1 if (ray.dy > 0) else -1
            return Intersection(Point(0, yIntercept), "infinity")


def intersectRayAndHorizSegment(ray, segment):
    """Given a ray and a horizontal segment, return an intersection"""
    if not segment.isHoriz:
        assert False, "not a horizontal segment"
    if ray.dy != 0:
        k = (segment.p1.y - ray.eye.y) / float(ray.dy)
        xIntercept = k * ray.dx + ray.eye.x
        intPoint = Point(xIntercept, segment.p1.y)
        if k < 0:
            return Intersection(intPoint, "backwards")
        elif k < 1:
            return Intersection(intPoint, "behind")
        else:
            return Intersection(intPoint, "normal")
    else:
        if segment.p1.y == ray.eye.y:
            return segment
        else:
            xIntercept = 1 if (ray.dx > 0) else -1
            return Intersection(Point(xIntercept, 0), "infinity")


def intersectWalls(seg1, seg2):
    """Given two orthogonal rook segs, returns their predicted intersection"""
    if seg1.kind() == seg2.kind():
        assert False, "segs not perpendicular"
    if seg1.kind() == "other" or seg2.kind() == "other":
        assert False, "not rook segments"
    elif seg1.isHoriz:
        return Point(seg2.p1.x, seg1.p1.y)
    elif seg1.isVert:
        return Point(seg1.p1.x, seg2.p1.y)
    else:
        assert False, "ERROR!"
