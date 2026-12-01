# Ruth Rodriguez
# November 27,2026 
# P4LAB1
# This program will use turtle to draw a square and a triangle.


# Import the library
import turtle 

# Creating a window for turte to draw in 
win = turtle.Screen()
pen = turtle.Turtle()


#Set the turtle options 
pen.pensize(8)
pen.color("blue")
pen.shape("arrow")


# Code to draw the shapes
for side in range(4):
    pen.forward(100)
    pen.right(90)

# while Loop that executes 3 times to draw a triangle. 
sides = 3

while sides > 0:
    pen.forward(100)
    pen.left(120)
    sides = sides - 1

# Wait for user to close the window
win.mainloop()