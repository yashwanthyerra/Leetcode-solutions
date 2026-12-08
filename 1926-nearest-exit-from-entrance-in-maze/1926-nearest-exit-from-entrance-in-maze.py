from collections import deque 
class Solution:
    def nearestExit(self, maze: list[list[str]], entrance: list[int]) -> int:

        n = len(maze)
        no_of_rows = len(maze)
        no_of_cols = len(maze[0])
        if not maze:
            return -1 

        exits = []

        for r in range(no_of_rows):
            for c in range(no_of_cols):
                if (r == 0 or c == 0 or r == no_of_rows-1  or c == no_of_cols-1) and [r,c] != entrance: 
                    if maze[r][c] == ".":
                        exits.append((r,c))
        
        if len(exits) == 0:
            return -1

        q = deque()
        q.append((entrance[0],entrance[1],0))

        visited = set()


        while q:

            r,c,d = q.popleft()


            if (r,c) in exits:
                return d

            #left 

            if c-1 >= 0 and (r,c-1) not in visited and maze[r][c-1] == ".":
                q.append((r,c-1,d+1))
                visited.add((r,c-1))

            #right
            if c+1 < no_of_cols and (r,c+1) not in visited and maze[r][c+1] == ".":
                q.append((r,c+1,d+1)) 
                visited.add((r,c+1))

            #down
            if r+1 < no_of_rows and (r+1,c) not in visited and maze[r+1][c] == ".":
                q.append((r+1,c,d+1))
                visited.add((r+1,c))

            #up 
            if r-1 >= 0 and (r-1,c ) not in visited and maze[r-1][c] == ".":
                q.append((r-1,c,d+1))
                visited.add((r-1,c))

        return -1 






        
