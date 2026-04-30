"""
Maze generator and management for 3D Maze
"""

import random
import math
import copy
from geometry import Point, Seg
from utils import flipCoin, smallChance


class Maze(object):
    """Generates and manages a random maze"""
    
    def __init__(self, rows, cols):
        (self.rows, self.cols) = (rows, cols)
        self.initCells()
        self.initPoints()
        self.initSegs()
        self.makeMaze()

    def initCells(self):
        """Initialize cells grid"""
        (rows, cols) = (self.rows, self.cols)
        cRows = rows - 1
        cCols = cols - 1
        self.cells = [[i + cCols * j for i in range(cCols)] for j in range(cRows)]

    def initCellsAsOne(self):
        """Initialize all cells as alive (1)"""
        (rows, cols) = (self.rows, self.cols)
        cRows = rows - 1
        cCols = cols - 1
        self.cells = [[1] * cCols for i in range(cRows)]

    def initPoints(self):
        """Initialize points grid"""
        (rows, cols) = (self.rows, self.cols)
        self.points = [[None] * cols for i in range(rows)]
        for row in range(rows):
            for col in range(cols):
                self.points[row][col] = Point(row, col)

    def initSegs(self):
        """Initialize all possible segments"""
        (rows, cols) = (self.rows, self.cols)
        self.segs = list()
        for row in range(rows):
            for col in range(cols):
                curPoint = Point(row, col)
                from utils import makeColor
                color = makeColor(row, col, rows, cols)
                if row + 1 < rows:
                    nextPoint = Point(row + 1, col)
                    self.segs.append(Seg(curPoint, nextPoint, color))
                if col + 1 < cols:
                    nextPoint = Point(row, col + 1)
                    self.segs.append(Seg(curPoint, nextPoint, color))

    def removeSeg(self, seg, cellVal1, cellVal2):
        """Remove a segment and rename cells"""
        if seg in self.segs:
            self.segs.remove(seg)
        self.renameCells(cellVal1, cellVal2)

    def renameCells(self, cellVal1, cellVal2):
        """Rename cells from one value to another"""
        (cRows, cCols) = (self.rows - 1, self.cols - 1)
        (fromVal, toVal) = (max(cellVal1, cellVal2), min(cellVal1, cellVal2))
        for row in range(cRows):
            for col in range(cCols):
                if self.cells[row][col] == fromVal:
                    self.cells[row][col] = toVal

    def isFinishedMaze(self):
        """Check if maze generation is complete"""
        (cRows, cCols) = (self.rows - 1, self.cols - 1)
        for row in range(cRows):
            for col in range(cCols):
                if self.cells[row][col] != 0:
                    return False
        return True

    def makeMaze(self):
        """Generate random maze using recursive algorithm"""
        # borrowed from: kosbie.net/cmu/fall-12/15-112/handouts/notes-recursion/mazeSolver.py
        (rows, cols) = (self.rows, self.cols)
        (cRows, cCols) = (rows - 1, cols - 1)
        while not self.isFinishedMaze():
            cRow = random.randint(0, cRows - 1)
            cCol = random.randint(0, cCols - 1)
            curCell = self.cells[cRow][cCol]
            if flipCoin():  # try to go east
                if cCol == cCols - 1:
                    continue  # at edge
                targetCell = self.cells[cRow][cCol + 1]
                dividingSeg = Seg(Point(cRow, cCol + 1),
                                  Point(cRow + 1, cCol + 1))
                if curCell == targetCell:
                    if dividingSeg in self.segs:
                        if smallChance():
                            self.removeSeg(dividingSeg, curCell, targetCell)
                else:
                    self.removeSeg(dividingSeg, curCell, targetCell)
            else:  # try to go north
                if cRow == cRows - 1:
                    continue  # at edge
                targetCell = self.cells[cRow + 1][cCol]
                dividingSeg = Seg(Point(cRow + 1, cCol),
                                  Point(cRow + 1, cCol + 1))
                if curCell == targetCell:
                    continue
                else:
                    self.removeSeg(dividingSeg, curCell, targetCell)

    def deadCornerCell(self, row, col, dir):
        """Check if a corner cell is dead (unreachable)"""
        (rows, cols) = (self.rows, self.cols)
        (cRows, cCols) = (rows - 1, cols - 1)
        if dir == "UL":
            rightCell = self.cells[row][col + 1]
            downCell = self.cells[row - 1][col]
            return (((self.hasSeg(row, col, "right")) or (rightCell == 0)) and
                    ((self.hasSeg(row, col, "down")) or (downCell == 0)))
        elif dir == "UR":
            leftCell = self.cells[row][col - 1]
            downCell = self.cells[row - 1][col]
            return (((self.hasSeg(row, col, "left")) or (leftCell == 0)) and
                    ((self.hasSeg(row, col, "down")) or (downCell == 0)))
        elif dir == "DL":
            rightCell = self.cells[row][col + 1]
            upCell = self.cells[row + 1][col]
            return (((self.hasSeg(row, col, "right")) or (rightCell == 0)) and
                    ((self.hasSeg(row, col, "up")) or (upCell == 0)))
        elif dir == "DR":
            leftCell = self.cells[row][col - 1]
            upCell = self.cells[row + 1][col]
            return (((self.hasSeg(row, col, "left")) or (leftCell == 0)) and
                    ((self.hasSeg(row, col, "up")) or (upCell == 0)))
        else:
            assert False, "not a direction"
        return False

    def cullCorners(self, eye):
        """Cull dead corner cells"""
        eyeRow = int(math.floor(eye.y))
        eyeCol = int(math.floor(eye.x))
        (rows, cols) = (self.rows, self.cols)
        (cRows, cCols) = (rows - 1, cols - 1)
        culledFlag = False
        # bottom left
        if (eyeRow != 0) and (eyeCol != 0):
            for row in range(eyeRow - 1, -1, -1):
                for col in range(eyeCol - 1, -1, -1):
                    if self.deadCornerCell(row, col, "DL"):
                        if self.cells[row][col] != 0:
                            self.cells[row][col] = 0
                            culledFlag = True
        # bottom right
        if (eyeRow != 0) and (eyeCol != cCols):
            for row in range(eyeRow - 1, -1, -1):
                for col in range(eyeCol + 1, cCols):
                    if self.deadCornerCell(row, col, "DR"):
                        if self.cells[row][col] != 0:
                            self.cells[row][col] = 0
                            culledFlag = True
        # top left
        if (eyeRow != cRows) and (eyeCol != 0):
            for row in range(eyeRow + 1, cRows):
                for col in range(eyeCol - 1, -1, -1):
                    if self.deadCornerCell(row, col, "UL"):
                        if self.cells[row][col] != 0:
                            self.cells[row][col] = 0
                            culledFlag = True
        # top right
        if (eyeRow != cRows) and (eyeCol != cCols):
            for row in range(eyeRow + 1, cRows):
                for col in range(eyeCol + 1, cCols):
                    if self.deadCornerCell(row, col, "UR"):
                        if self.cells[row][col] != 0:
                            self.cells[row][col] = 0
                            culledFlag = True
        return culledFlag

    def removeDeadSandwichedSegs(self):
        """Remove segments sandwiched between dead cells"""
        (rows, cols) = (self.rows, self.cols)
        (cRows, cCols) = (rows - 1, cols - 1)
        # check right
        for row in range(cRows):
            for col in range(cCols - 1):
                if (self.cells[row][col] == self.cells[row][col + 1] == 0):
                    deadSeg = Seg(Point(col + 1, row), Point(col + 1, row + 1))
                    if deadSeg in self.checkSegs:
                        self.checkSegs.remove(deadSeg)
        # check far right
        for row in range(cRows):
            if self.cells[row][cCols - 1] == 0:
                deadSeg = Seg(Point(cCols + 1, row), Point(cCols + 1, row + 1))
                if deadSeg in self.checkSegs:
                    self.checkSegs.remove(deadSeg)
        # check up
        for row in range(cRows - 1):
            for col in range(cCols):
                if (self.cells[row][col] == self.cells[row + 1][col] == 0):
                    deadSeg = Seg(Point(col, row + 1), Point(col + 1, row + 1))
                    if deadSeg in self.checkSegs:
                        self.checkSegs.remove(deadSeg)
        # check far top
        for col in range(cCols):
            if self.cells[cRows - 1][col] == 0:
                deadSeg = Seg(Point(col, cRows + 1), Point(col + 1, cRows + 1))
                if deadSeg in self.checkSegs:
                    self.checkSegs.remove(deadSeg)

    def hasSeg(self, row, col, dir):
        """Check if segment exists in given direction"""
        y = row
        x = col
        if dir == "left":
            return Seg(Point(x, y), Point(x, y + 1)) in self.checkSegs
        elif dir == "right":
            return Seg(Point(x + 1, y), Point(x + 1, y + 1)) in self.checkSegs
        elif dir == "up":
            return Seg(Point(x, y + 1), Point(x + 1, y + 1)) in self.checkSegs
        elif dir == "down":
            return Seg(Point(x, y), Point(x + 1, y)) in self.checkSegs
        else:
            assert False, "not a direction"

    def deleteCellsInDir(self, delRow, delCol, dir):
        """Delete cells in given direction"""
        (rows, cols) = (self.rows, self.cols)
        (cRows, cCols) = (rows - 1, cols - 1)
        if ((delRow == cRows) or (delRow < 0) or
                (delCol == cCols) or (delCol < 0)):
            return None
        if dir == "left":
            for col in range(0, delCol + 1):
                self.cells[delRow][col] = 0
        elif dir == "right":
            for col in range(delCol, cCols):
                self.cells[delRow][col] = 0
        elif dir == "down":
            for row in range(0, delRow + 1):
                self.cells[row][delCol] = 0
        elif dir == "up":
            for row in range(delRow, cRows):
                self.cells[row][delCol] = 0
        else:
            assert False, "not a direction"

    def cullSegs(self, eye):
        """Cull segments that cannot be visible"""
        # only return segs which could possibly be visible
        eyeRow = int(math.floor(eye.y))
        eyeCol = int(math.floor(eye.x))
        (rows, cols) = (self.rows, self.cols)
        (cRows, cCols) = (rows - 1, cols - 1)
        self.initCellsAsOne()
        self.checkSegs = copy.copy(self.segs)
        for col in range(eyeCol, cCols):
            if self.hasSeg(eyeRow, col, "right"):
                self.deleteCellsInDir(eyeRow, col + 1, "right")
                break
        for col in range(eyeCol, -1, -1):
            if self.hasSeg(eyeRow, col, "left"):
                self.deleteCellsInDir(eyeRow, col - 1, "left")
                break
        for row in range(eyeRow, cRows):
            if self.hasSeg(row, eyeCol, "up"):
                self.deleteCellsInDir(row + 1, eyeCol, "up")
                break
        for row in range(eyeRow, -1, -1):
            if self.hasSeg(row, eyeCol, "down"):
                self.deleteCellsInDir(row - 1, eyeCol, "down")
                break
        while self.cullCorners(eye):
            pass
        self.removeDeadSandwichedSegs()
        return set(self.checkSegs)
