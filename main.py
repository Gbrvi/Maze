#To build this without copying my code, start with the helper functions. 
# Don't worry about the loop yet.
#Can you write a function called get_unvisited_neighbors(cell, width, height, visited_set)?
#It should take a cell (x,y), check the 4 directions, ensure they are inside width/height, 
#make sure they aren't in visited_set, and return a list of valid targets.

from random import choice
import turtle
import time

WIDTH = 20
HEIGHT = 20
CELL_SIZE = 30          # Size of each cell in pixels
SPEED = 9 

# Calculate the total screen size
SCREEN_WIDTH = WIDTH * CELL_SIZE
SCREEN_HEIGHT = HEIGHT * CELL_SIZE

# Turtle Settings
window = turtle.Screen()
window.setup(width=SCREEN_WIDTH + 50, height=SCREEN_HEIGHT + 50)
window.bgcolor('black')
window.title("Maze Generation - Almeida")

pen = turtle.Turtle()
pen.shape("square")
pen.color("white")
pen.pensize(CELL_SIZE * 0.6)
pen.speed(SPEED)
pen.penup()
pen.hideturtle()

def to_screen_coords(grid_x, grid_y):
    # (grid_x * CELL_SIZE) gets the pixel x from the left edge
    # (- SCREEN_WIDTH / 2) shifts the origin to the center
    # (+ CELL_SIZE / 2) points to the center of the cell, not the corner
    screen_x = (grid_x * CELL_SIZE) - (SCREEN_WIDTH / 2) + (CELL_SIZE / 2)
    
    # Center vertically and flip Y axis
    screen_y = (SCREEN_HEIGHT / 2) - (grid_y * CELL_SIZE) - (CELL_SIZE / 2)
    
    return screen_x, screen_y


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
   
    visited_set = set()
    path_connections = []

    start_cell = (0,0)
    stack.append(start_cell)
    visited_set.add(start_cell)

    # Convert (0,0) to screen coords
    sx, sy = to_screen_coords(start_cell[0], start_cell[1])
    pen.goto(sx, sy) 
    pen.showturtle() 

    while len(stack) > 0:
        current_cell = stack[-1] # First element
        current_x, current_y = current_cell # Get X, Y

        # Get neighbor currente X, Y
        neighbor = get_unvisited_neighboors(current_x, current_y, WIDTH, HEIGHT, visited_set)

        if neighbor:
            #Pick a random direction (North, South, East, West)
            next_cell = choice(neighbor)

            pen.pendown() # Turtle draw
            next_x, next_y = next_cell

            # Convert X,Y to screen_coords
            screen_nx, screen_ny = to_screen_coords(next_x, next_y)
            # Bidirection Graph
            path_connections.append((current_cell, next_cell))
            path_connections.append((next_cell, current_cell))

            pen.goto(screen_nx, screen_ny)

            visited_set.add(next_cell)
            stack.append(next_cell)
        else:
            pen.penup() # Stop Draw
            stack.pop()
            if len(stack) > 0:
                back_cell = stack[-1] # Get first cell
                back_x, back_y = back_cell[0], back_cell[1]
                #convert to screen coords
                screen_backx, screen_backy = to_screen_coords(back_x, back_y)
                pen.goto(screen_backx, screen_backy)

            

    return path_connections 
    
window.tracer(1)

maze()

window.exitonclick()