import math
import turtle 
sam = turtle.Turtle()

def arc(t, r, angle):
    step = (2 * math.pi * r) / 360
    for i in range (angle):
        t.fd (step)
        t.lt (1)
def flower (t, n, len, angle):
    for i in range (n): 
        for i in range (2):   
            arc (t, len, angle)
            t.lt (180 - angle)
        t.lt (360 / n)


flower (sam, 10, 100, 50)
