#To build this without copying my code, start with the helper functions. 
# Don't worry about the loop yet.
#Can you write a function called get_unvisited_neighbors(cell, width, height, visited_set)?
#It should take a cell (x,y), check the 4 directions, ensure they are inside width/height, 
#make sure they aren't in visited_set, and return a list of valid targets.

from random import choice


def get_unvisited_neighboors(current_x, current_y, width, height, visited_set):

    directions = [
        (0,-1), #North
        (0,1), #South
        (1, 0), #east
        (-1, 0) #West
]
    neighbors = []

    for dx, dy in directions:
        new_x = current_x + dx
        new_y = current_y + dy

        if((0 <= new_x < width) and (0 <= new_y < height) and ((new_x, new_y)) not in visited_set):
            neighbors.append((new_x, new_y))

    return neighbors

def maze():
    stack = []
    width = 3
    height = 3
    visited_set = set()
    path_connections = []

    start_cell = (0,0)
    stack.append(start_cell)
    visited_set.add(start_cell)

    while len(stack) > 0:
        current_cell = stack[-1]
        current_x, current_y = current_cell

        neighbor = get_unvisited_neighboors(current_x, current_y, width, height, visited_set)

        if neighbor:
            next_cell = choice(neighbor)

            path_connections.append((current_cell, next_cell))
            path_connections.append((next_cell, current_cell))

            visited_set.add(next_cell)
            stack.append(next_cell)
        else:
            stack.pop()
    return path_connections
        




connections = maze()

Print_maze(3, 3, connections)