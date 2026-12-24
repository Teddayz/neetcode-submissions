from collections import defaultdict
class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        inDegree = [0] * numCourses
        adjList = defaultdict(list)
        res = []

        for u, v in prerequisites:
            adjList[v].append(u)
            inDegree[u] += 1
        
        frontier = deque()
        for i in range(numCourses):
            if inDegree[i] == 0:
                frontier.append(i)
        
        while frontier:
            # Do the course, add the neighbour and if neighbour's inDegree is 0, add to frontier
            course = frontier.popleft()
            res.append(course)
            neighbours = adjList.get(course, [])
            for neighbour in neighbours:
                inDegree[neighbour] -= 1
                if inDegree[neighbour] == 0:
                    frontier.append(neighbour)
        return res if len(res) == numCourses else []