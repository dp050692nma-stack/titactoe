import turtle

pen = turtle.Turtle()
pen.pencolor("red")
pen.speed(0)

screen = turtle.Screen()
screen.title("game")
screen.bgcolor("light blue")



def square():
    for i in range(4):
        pen.forward(100)
        pen.right(90)
        
def line():
    for i in range(3):
        square()
        pen.forward(100)
        
def three_rows():
    y = 150

    for i in range(3):
        pen.penup()
        pen.goto(-150, y)
        pen.pendown()
        for i in range(3):
            for i in range(4):
                pen.forward(100)
                pen.right(90)
            pen.forward(100) 
        y -= 100
three_rows()

def cross(x,y):
    pen.penup()
    pen.goto(x,y)
    pen.pendown()
    pen.goto(x+100,y-100)
    pen.penup()
    pen.goto(x+100,y)
    pen.pendown()
    pen.goto(x,y-100)
# 50)
# cross(-150,150)   





def circle1(x,y):
    pen.color("Blue")
    pen.penup()
    pen.goto(x+50,y-100)
    pen.pendown()
    pen.circle(50)
    

list_turn = ["cross"]
list_cells = [
    0,0,0,
    0,0,0,
    0,0,0]
    
def click(x,y):
    # print(list_cells)
    if list_cells[0] == "cross" and list_cells[1] == "cross" and list_cells[2] == "cross":
        print("win")
    if x < -50 and x > -150:
        index = 0
        cell_x = -150
    if x > -50 and x < 50:
        index = 1
        cell_x = -50
    if x > 50 and x < 150:
        index = 2
        cell_x = 50
    if y > 50 and y < 150:
        cell_y = 150
    if y < 50 and y > -50:
        index += 3
        cell_y = 50 
    if y < -50 and y > -150:
        index += 6
        cell_y = -50
    


    if list_cells[index] == 0:
        if list_turn[0] == "cross":
            cross(cell_x, cell_y)
            list_turn[0] = "circle"
            list_cells[index] = "cross"
        elif list_turn[0] == "circle":
            list_cells[index] = "circle"
            circle1(cell_x,cell_y)
            list_turn[0] = "cross"


    






#     if x > -150 and x < -50:
#         if y < 150 and y > 50:
#             circle1(-150,150)
#     if x > -50 and x < 150:
#         if y < 50 and y > -50:
#             circle1(-50,50)
#     if x < 50 and x > -50:
#         if y < 50 and y > -100:
#             circle1(50,-100)



            
            
# def click(x,y):
#         if x-50 < x < x+50 and y-50 < y < y+50:
#             click(x,y)
screen.onclick(click)




turtle.mainloop()