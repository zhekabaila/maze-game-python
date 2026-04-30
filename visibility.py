"""
Visibility and obstruction handling for 3D Maze
"""

from geometry import Point, Seg, Ray
from intersection import Intersection, intersectRayAndRookSeg, intersectWalls


def obstructViaIntersections(cross1, cross2, wall, seg):
    """Given two intersections, a wall, and a segment, return visible portions"""
    if type(cross1) != Intersection or type(cross2) != Intersection:
        assert False, "received non-intersections"
    if type(seg) != Seg:
        assert False, "received non-segment"

    if cross1.kind == "normal":
        if cross2.kind == "normal":
            return normNormIntersect(cross1, cross2, wall, seg)
        elif cross2.kind == "behind":
            return normBehindIntersect(cross1, cross2, wall, seg)
        elif cross2.kind == "backwards":
            return normBackIntersect(cross1, cross2, wall, seg)
        elif cross2.kind == "infinity":
            return normInfIntersect(cross1, cross2, wall, seg)
    elif cross1.kind == "behind":
        if cross2.kind == "normal":
            return normBehindIntersect(cross2, cross1, wall, seg)
        elif cross2.kind == "behind":
            return behindBehindIntersect(cross1, cross2, wall, seg)
        elif cross2.kind == "backwards":
            return behindBackIntersect(cross1, cross2, wall, seg)
        elif cross2.kind == "infinity":
            return behindInfIntersect(cross1, cross2, wall, seg)
    elif cross1.kind == "backwards":
        if cross2.kind == "normal":
            return normBackIntersect(cross2, cross1, wall, seg)
        elif cross2.kind == "behind":
            return behindBackIntersect(cross2, cross1, wall, seg)
        elif cross2.kind == "backwards":
            return backBackIntersect(cross1, cross2, wall, seg)
        elif cross2.kind == "infinity":
            return backInfIntersect(cross1, cross2, wall, seg)
    elif cross1.kind == "infinity":
        if cross2.kind == "normal":
            return normInfIntersect(cross2, cross1, wall, seg)
        elif cross2.kind == "behind":
            return behindInfIntersect(cross2, cross1, wall, seg)
        elif cross2.kind == "backwards":
            return backInfIntersect(cross2, cross1, wall, seg)
        elif cross2.kind == "infinity":
            return infInfIntersect(cross1, cross2, wall, seg)


def _extremeX(pointSet):
    """Get min and max points by X coordinate"""
    minPoint = min(pointSet, key=lambda p: p.x)
    maxPoint = max(pointSet, key=lambda p: p.x)
    return (minPoint, maxPoint)


def _extremeY(pointSet):
    """Get min and max points by Y coordinate"""
    minPoint = min(pointSet, key=lambda p: p.y)
    maxPoint = max(pointSet, key=lambda p: p.y)
    return (minPoint, maxPoint)


def normNormIntersect(cross1, cross2, wall, seg):
    """Handle normal-normal intersection"""
    if seg.isVert:
        return normNormVertIntersect(cross1, cross2, seg)
    elif seg.isHoriz:
        return normNormHorizIntersect(cross1, cross2, seg)


def normNormHorizIntersect(cross1, cross2, seg):
    """Handle normal-normal intersection for horizontal segment"""
    crossPoint1 = cross1.point
    crossPoint2 = cross2.point
    segSet = set([seg.p1, seg.p2])
    crossSet = set([crossPoint1, crossPoint2])
    (minSegPoint, maxSegPoint) = _extremeX(segSet)
    (minCrossPoint, maxCrossPoint) = _extremeX(crossSet)
    if minCrossPoint.x <= minSegPoint.x:
        if maxCrossPoint.x < minSegPoint.x:
            return set([seg])
        elif maxCrossPoint.x < maxSegPoint.x:
            return set([Seg(maxCrossPoint, maxSegPoint, seg.color)])
        else:
            return set()
    elif minCrossPoint.x < maxSegPoint.x:
        if maxCrossPoint.x < maxSegPoint.x:
            return set([Seg(minSegPoint, minCrossPoint, seg.color),
                        Seg(maxCrossPoint, maxSegPoint, seg.color)])
        else:
            return set([Seg(minSegPoint, minCrossPoint, seg.color)])
    else:
        return set([seg])


def normNormVertIntersect(cross1, cross2, seg):
    """Handle normal-normal intersection for vertical segment"""
    crossPoint1 = cross1.point
    crossPoint2 = cross2.point
    segSet = set([seg.p1, seg.p2])
    crossSet = set([crossPoint1, crossPoint2])
    (minSegPoint, maxSegPoint) = _extremeY(segSet)
    (minCrossPoint, maxCrossPoint) = _extremeY(crossSet)
    if minCrossPoint.y <= minSegPoint.y:
        if maxCrossPoint.y < minSegPoint.y:
            return set([seg])
        elif maxCrossPoint.y < maxSegPoint.y:
            return set([Seg(maxCrossPoint, maxSegPoint, seg.color)])
        else:
            return set()
    elif minCrossPoint.y < maxSegPoint.y:
        if maxCrossPoint.y < maxSegPoint.y:
            return set([Seg(minSegPoint, minCrossPoint, seg.color),
                        Seg(maxCrossPoint, maxSegPoint, seg.color)])
        else:
            return set([Seg(minSegPoint, minCrossPoint, seg.color)])
    else:
        return set([seg])


def normBehindIntersect(cross, behindCross, wall, seg):
    """Handle normal-behind intersection"""
    newCross = intersectWalls(wall, seg)
    newIntersection = Intersection(newCross, "normal")
    return normNormIntersect(cross, newIntersection, wall, seg)


def normBackIntersect(cross, backCross, wall, seg):
    """Handle normal-backwards intersection"""
    if seg.isVert:
        return normBackVertIntersect(cross, backCross, wall, seg)
    elif seg.isHoriz:
        return normBackHorizIntersect(cross, backCross, wall, seg)
    else:
        assert False, "seg should be vert or horiz"


def normBackVertIntersect(normCross, backCross, wall, seg):
    """Handle normal-backwards intersection for vertical segment"""
    cross = intersectWalls(wall, seg)
    segSet = set([seg.p1, seg.p2])
    (minSegPoint, maxSegPoint) = _extremeY(segSet)
    if backCross.point.y < cross.y:
        botPoint = _extremeY(set([minSegPoint, normCross.point]))[0]
        topPoint = _extremeY(set([maxSegPoint, normCross.point]))[0]
        if topPoint.y < botPoint.y:
            return set()
        else:
            return set([Seg(botPoint, topPoint, seg.color)])
    else:
        botPoint = _extremeY(set([minSegPoint, normCross.point]))[1]
        topPoint = _extremeY(set([maxSegPoint, normCross.point]))[1]
        if topPoint.y < botPoint.y:
            return set()
        else:
            return set([Seg(botPoint, topPoint, seg.color)])


def normBackHorizIntersect(normCross, backCross, wall, seg):
    """Handle normal-backwards intersection for horizontal segment"""
    cross = intersectWalls(wall, seg)
    segSet = set([seg.p1, seg.p2])
    (minSegPoint, maxSegPoint) = _extremeX(segSet)
    if backCross.point.x < cross.x:
        leftPoint = _extremeX(set([minSegPoint, normCross.point]))[0]
        rightPoint = _extremeX(set([maxSegPoint, normCross.point]))[0]
        if rightPoint.x <= leftPoint.x:
            return set()
        else:
            return set([Seg(leftPoint, rightPoint, seg.color)])
    else:
        leftPoint = _extremeX(set([minSegPoint, normCross.point]))[1]
        rightPoint = _extremeX(set([maxSegPoint, normCross.point]))[1]
        if rightPoint.x <= leftPoint.x:
            return set()
        else:
            return set([Seg(leftPoint, rightPoint, seg.color)])


def normInfIntersect(cross, infCross, wall, seg):
    """Handle normal-infinity intersection"""
    if seg.isVert:
        return normInfVertIntersect(cross, infCross, wall, seg)
    elif seg.isHoriz:
        return normInfHorizIntersect(cross, infCross, wall, seg)
    else:
        assert False, "seg should be vert or horiz"


def normInfVertIntersect(cross, infCross, wall, seg):
    """Handle normal-infinity intersection for vertical segment"""
    segSet = set([seg.p1, seg.p2])
    (minSegPoint, maxSegPoint) = _extremeY(segSet)
    if infCross.point.y > 0:
        topPoint = _extremeY(set([maxSegPoint, cross.point]))[0]
        botPoint = _extremeY(set([minSegPoint, cross.point]))[0]
        if topPoint.y < botPoint.y:
            return set()
        else:
            return set([Seg(botPoint, topPoint, seg.color)])
    elif infCross.point.y < 0:
        topPoint = _extremeY(set([maxSegPoint, cross.point]))[1]
        botPoint = _extremeY(set([minSegPoint, cross.point]))[1]
        if topPoint.y < botPoint.y:
            return set()
        else:
            return set([Seg(botPoint, topPoint, seg.color)])
    else:
        assert False, "infCross should be vertical"


def normInfHorizIntersect(cross, infCross, wall, seg):
    """Handle normal-infinity intersection for horizontal segment"""
    segSet = set([seg.p1, seg.p2])
    (minSegPoint, maxSegPoint) = _extremeX(segSet)
    if infCross.point.x > 0:
        rightPoint = _extremeX(set([maxSegPoint, cross.point]))[0]
        leftPoint = _extremeX(set([minSegPoint, cross.point]))[0]
        if rightPoint.x < leftPoint.x:
            return set()
        else:
            return set([Seg(leftPoint, rightPoint, seg.color)])
    elif infCross.point.x < 0:
        rightPoint = _extremeX(set([maxSegPoint, cross.point]))[1]
        leftPoint = _extremeX(set([minSegPoint, cross.point]))[1]
        if rightPoint.x < leftPoint.x:
            return set()
        else:
            return set([Seg(leftPoint, rightPoint, seg.color)])
    else:
        assert False, "infCross should be horizontal"


def behindBehindIntersect(behindCross1, behindCross2, wall, seg):
    return set([seg])


def behindBackIntersect(behindCross, backCross, wall, seg):
    if seg.isVert:
        return behindBackVertIntersect(behindCross, backCross, wall, seg)
    elif seg.isHoriz:
        return behindBackHorizIntersect(behindCross, backCross, wall, seg)
    else:
        assert False, "seg should be vert or horiz"


def behindBackVertIntersect(behindCross, backCross, wall, seg):
    newCross = intersectWalls(wall, seg)
    if wall.p1.y > behindCross.point.y:
        (botSegPoint, topSegPoint) = _extremeY(set([seg.p1, seg.p2]))
        topPoint = _extremeY(set([topSegPoint, newCross]))[0]
        if botSegPoint.y >= topPoint.y:
            return set()
        else:
            return set([Seg(botSegPoint, topPoint, seg.color)])
    else:
        (botSegPoint, topSegPoint) = _extremeY(set([seg.p1, seg.p2]))
        botPoint = _extremeY(set([botSegPoint, newCross]))[1]
        if topSegPoint.y <= botPoint.y:
            return set()
        else:
            return set([Seg(botPoint, topSegPoint, seg.color)])


def behindBackHorizIntersect(behindCross, backCross, wall, seg):
    newCross = intersectWalls(wall, seg)
    if wall.p1.x > behindCross.point.x:
        (botSegPoint, topSegPoint) = _extremeX(set([seg.p1, seg.p2]))
        topPoint = _extremeX(set([topSegPoint, newCross]))[0]
        if botSegPoint.x >= topPoint.x:
            return set()
        else:
            return set([Seg(botSegPoint, topPoint, seg.color)])
    else:
        (botSegPoint, topSegPoint) = _extremeX(set([seg.p1, seg.p2]))
        botPoint = _extremeX(set([botSegPoint, newCross]))[1]
        if topSegPoint.x <= botPoint.x:
            return set()
        else:
            return set([Seg(botPoint, topSegPoint, seg.color)])


def behindInfIntersect(behindCross, infCross, wall, seg):
    if seg.isVert:
        return behindInfVertIntersect(behindCross, infCross, wall, seg)
    elif seg.isHoriz:
        return behindInfHorizIntersect(behindCross, infCross, wall, seg)
    else:
        assert False, "seg should be vert or horiz"


def behindInfVertIntersect(behindCross, infCross, wall, seg):
    segPointSet = set([seg.p1, seg.p2])
    (minSegPoint, maxSegPoint) = _extremeY(segPointSet)
    cross = intersectWalls(wall, seg)
    if infCross.point.y > 0:
        topPoint = _extremeY(set([maxSegPoint, cross]))[0]
        botPoint = _extremeY(set([minSegPoint, cross]))[0]
        if topPoint.y < botPoint.y:
            return set()
        else:
            return set([Seg(botPoint, topPoint, seg.color)])
    elif infCross.point.y < 0:
        topPoint = _extremeY(set([maxSegPoint, cross]))[1]
        botPoint = _extremeY(set([minSegPoint, cross]))[1]
        if topPoint.y < botPoint.y:
            return set()
        else:
            return set([Seg(botPoint, topPoint, seg.color)])
    else:
        assert False, "infCross should be vertical"


def behindInfHorizIntersect(behindCross, infCross, wall, seg):
    segPointSet = set([seg.p1, seg.p2])
    (minSegPoint, maxSegPoint) = _extremeX(segPointSet)
    cross = intersectWalls(wall, seg)
    if infCross.point.x > 0:
        leftPoint = _extremeX(set([minSegPoint, cross]))[0]
        rightPoint = _extremeX(set([maxSegPoint, cross]))[0]
        if rightPoint.x < leftPoint.x:
            return set()
        else:
            return set([Seg(leftPoint, rightPoint, seg.color)])
    elif infCross.point.x < 0:
        leftPoint = _extremeX(set([minSegPoint, cross]))[1]
        rightPoint = _extremeX(set([maxSegPoint, cross]))[1]
        if rightPoint.x < leftPoint.x:
            return set()
        else:
            return set([Seg(leftPoint, rightPoint, seg.color)])
    else:
        assert False, "infCross should be horizontal"


def backBackIntersect(backCross1, backCross2, wall, seg):
    return set([seg])


def backInfIntersect(backCross, infCross, wall, seg):
    return set([seg])


def infInfIntersect(infCross1, infCross2, wall, seg):
    return set([seg])


def obstructSeg(eye, wall, seg):
    """Given an eye, a wall, and a segment, return visible portion"""
    ray1 = Ray(eye, wall.p1)
    ray2 = Ray(eye, wall.p2)
    cross1 = intersectRayAndRookSeg(ray1, seg)
    cross2 = intersectRayAndRookSeg(ray2, seg)
    if type(cross1) == Seg or type(cross2) == Seg:
        return set()
    return obstructViaIntersections(cross1, cross2, wall, seg)


def obstructSegViaSegSet(eye, segSet, seg):
    """Given an eye, segments, and a segment, return visible portion"""
    if type(seg) != Seg:
        assert False, "seg not of type Seg"
    if type(segSet) != set:
        assert False, "segSet not of type set"
    if type(eye) != Point:
        assert False, "eye not a Point"
    remainingPieces = set([seg])
    newPieces = set()
    for wall in segSet:
        for piece in remainingPieces:
            newPieces = newPieces | obstructSeg(eye, wall, piece)
        remainingPieces = newPieces
        newPieces = set()
    return remainingPieces


def obstructSegs(eye, segSet):
    """Given an eye and segments, return visible portions"""
    visible = set()
    for seg in segSet:
        otherSegs = segSet - set([seg])
        visible = visible.union(obstructSegViaSegSet(eye, otherSegs, seg))
    return visible
