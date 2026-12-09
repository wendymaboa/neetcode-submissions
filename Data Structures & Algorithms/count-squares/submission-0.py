class CountSquares:

    def __init__(self):
        
        self.myMap = defaultdict(int)
        self.pts = []

    def add(self, point: List[int]) -> None:

        self.myMap[tuple(point)] += 1
        self.pts.append(point)

    def count(self, point: List[int]) -> int:

        px , py = point
        res = 0

        for x,y in self.myMap.keys():
            if abs(px-x) != abs(py-y) or px==x or py==y:
                continue
            #  else we found the diagonal
            if (x,py) in self.myMap and (px,y) in self.myMap:
                res += self.myMap[(x,y)] * self.myMap[(x,py)] * self.myMap[(px,y)]
        
        return res
        
        
