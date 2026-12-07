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


# drawing a pattern of dots: bg, dots, then lines
def draw_pattern(canvas, center_x, n, connected):

    dots = create_dots(n)

    # drawing background
    background = stimuli.Rectangle(
        size=(160, 240),
        position=(center_x, 0),
        colour=GRAY,
        line_width=0
    )
    background.plot(canvas)

    # drawing dots
    for dot in dots:

        circle = stimuli.Circle(
            radius=6,
            position=(center_x + dot[0], dot[1]),
            colour=BLACK
        )
        circle.plot(canvas)


    # connecting dots and drawing free lines:
    # first, finding pairs of dots that can be connected
    pairs = []
    for i in range(len(dots)):
        for j in range(i + 1, len(dots)):
            distance = math.sqrt(
                (dots[i][0] - dots[j][0]) ** 2 +
                (dots[i][1] - dots[j][1]) ** 2
            )
            if 30 <= distance <= 60:
                pairs.append((i, j))
                
    # fix: randomizing each pair's positions before connection
    random.shuffle(pairs)

    # then, connecting these pairs
    used_dots = []
    for pair in pairs:
        if len(used_dots) >= connected * 2:
            break

        i = pair[0]
        j = pair[1]
        if i not in used_dots and j not in used_dots:
            line = stimuli.Line(
                start_point=(
                    center_x + dots[i][0],
                    dots[i][1]
                ),
                end_point=(
                    center_x + dots[j][0],
                    dots[j][1]
                ),
                line_width=2,
                colour=BLACK
            )

            line.plot(canvas)
            used_dots.append(i)
            used_dots.append(j)

    # finally, draw the free lines, the ones not connected to any dots
    free_lines = 4 - connected
    for i in range(free_lines):
        x1 = random.randint(-60, 60)
        y1 = random.randint(-100, 100)

        angle = random.uniform(0, 2 * math.pi)
        length = random.randint(30, 60)

        x2 = x1 + int(length * math.cos(angle))
        y2 = y1 + int(length * math.sin(angle))

        line = stimuli.Line(
            start_point=(center_x + x1, y1),
            end_point=(center_x + x2, y2),
            line_width=2,
            colour=BLACK
        )

        line.plot(canvas)