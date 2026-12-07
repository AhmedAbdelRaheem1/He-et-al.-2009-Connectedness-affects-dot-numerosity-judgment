from expyriment import design, control, stimuli, misc
import random
import math
from config import *


# initializing an experiment
exp = design.Experiment(name="Connectedness Experiment")
control.initialize(exp)
control.start()


# creating randomized dot positions
def create_dots(n):

    dots = []
    while len(dots) < n:
        # randomizing dots positions
        x = random.randint(-70, 70)
        y = random.randint(-110, 110)
        valid = True
        for dot in dots:
            distance = math.sqrt(
                (x - dot[0]) ** 2 +
                (y - dot[1]) ** 2
            )
            if distance < 42:
                valid = False

        if valid:
            dots.append((x, y))

    return dots