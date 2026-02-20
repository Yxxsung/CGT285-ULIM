#Sophia Alexander
import time
#The goal is to create a square spiral effect using an iterative loop. The first side are ten long and the last
#is 95 long, with it going up 7 pixels each time. There are 9 loops total.

#import statements
import turtle
from turtle import Turtle
from time import *

turt = Turtle()

def init():
    turt.penup()
    turt.goto(0,0)
    turt.pendown()

counter = 0
#variable for length
L = 10;

while counter < 35:
    turt.forward(L)
    print(L)
    L = L + 2.5
    counter = counter + 1
    turt.right(90)
    sleep(.5)

sleep(10)