from expyriment import design, control, stimuli
import random
import math
from config import *


# initializing an experiment (windowed + no blocking OpenGL to prevent macOS freezes)
control.defaults.window_mode = WINDOW_MODE
control.defaults.window_size = (SCREEN_WIDTH, SCREEN_HEIGHT)
control.defaults.opengl = OPENGL_MODE
control.defaults.initialise_delay = INIT_DELAY

exp = design.Experiment(name=EXPERIMENT_NAME)
exp.add_data_variable_names(DATA_COLUMNS)
control.initialize(exp)
control.start()


# creating randomized dot positions
def create_dots(n):

    dots = []
    tries = 0
    while len(dots) < n:
        tries = tries + 1
        # restart if dots packed badly
        if tries > MAX_DOT_TRIES:
            dots = []
            tries = 0

        # randomizing dots positions
        x = random.randint(-DOT_X_LIMIT, DOT_X_LIMIT)
        y = random.randint(-DOT_Y_LIMIT, DOT_Y_LIMIT)
        valid = True
        for dot in dots:
            distance = math.sqrt(
                (x - dot[0]) ** 2 +
                (y - dot[1]) ** 2
            )
            if distance < MIN_DOT_DISTANCE:
                valid = False

        if valid:
            dots.append((x, y))

    return dots


# drawing a pattern of dots: bg, dots, then lines
def draw_pattern(canvas, center_x, n, connected):

    dots = create_dots(n)

    # drawing background
    background = stimuli.Rectangle(
        size=(PANEL_WIDTH, PANEL_HEIGHT),
        position=(center_x, 0),
        colour=GRAY,
        line_width=0
    )
    background.plot(canvas)

    # drawing dots
    for dot in dots:

        circle = stimuli.Circle(
            radius=DOT_RADIUS,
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
            if MIN_LINE_LENGTH <= distance <= MAX_LINE_LENGTH:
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
                line_width=LINE_WIDTH,
                colour=BLACK
            )

            line.plot(canvas)
            used_dots.append(i)
            used_dots.append(j)

    # finally, draw the free lines, the ones not connected to any dots
    free_lines = TOTAL_LINES - connected
    for i in range(free_lines):
        x1 = random.randint(-FREE_LINE_X_LIMIT, FREE_LINE_X_LIMIT)
        y1 = random.randint(-FREE_LINE_Y_LIMIT, FREE_LINE_Y_LIMIT)

        angle = random.uniform(0, 2 * math.pi)
        length = random.randint(MIN_LINE_LENGTH, MAX_LINE_LENGTH)

        x2 = x1 + int(length * math.cos(angle))
        y2 = y1 + int(length * math.sin(angle))

        line = stimuli.Line(
            start_point=(center_x + x1, y1),
            end_point=(center_x + x2, y2),
            line_width=LINE_WIDTH,
            colour=BLACK
        )

        line.plot(canvas)


# experimental trial: show fixation cross and dots patterns, then ask the participant and save results
def run_trial(n, connected, block, reference_side):
    canvas = stimuli.Canvas(
        size=(SCREEN_WIDTH, SCREEN_HEIGHT),
        colour=BLACK
    )

    # reference always has 12 unconnected dots
    if reference_side == "left":
        draw_pattern(canvas, LEFT_PANEL_X, REFERENCE_DOTS, 0)
        draw_pattern(canvas, RIGHT_PANEL_X, n, connected)
    else:
        draw_pattern(canvas, LEFT_PANEL_X, n, connected)
        draw_pattern(canvas, RIGHT_PANEL_X, REFERENCE_DOTS, 0)

    fixation = stimuli.FixCross(
        size=FIXATION_SIZE,
        line_width=FIXATION_LINE_WIDTH,
        colour=GREEN
    )
    fixation.present()
    fixation.plot(canvas)
    exp.clock.wait(random.randint(ITI_MIN, ITI_MAX))
    canvas.preload()
    canvas.present()
    exp.clock.wait(STIMULUS_DURATION)

    stimuli.BlankScreen(colour=BLACK).present()

    key, reaction_time = exp.keyboard.wait(
        keys=[LEFT, RIGHT]
    )
    if key == LEFT:
        answer = "left"
    else:
        answer = "right"

    if n > REFERENCE_DOTS:
        correct_side = (
            "left" if reference_side == "right" else "right"
        )
    elif n < REFERENCE_DOTS:
        correct_side = reference_side
    else:
        correct_side = "equal"

    correct = answer == correct_side
    chose_test = 1 if answer != reference_side else 0
    exp.data.add([
        block,
        n,
        connected,
        reference_side,
        answer,
        correct,
        chose_test,
        reaction_time
    ])


# instructions
stimuli.TextScreen(
    "Instructions",
    "Keep your eyes on the green cross in the center.\n"
    "Press LEFT or RIGHT arrow to choose the side with MORE dots.\n"
    "Press SPACE to start the practice phase.\n"
).present()
exp.keyboard.wait(keys=[SPACE])

# practice: 30 trials with 9 vs 12 dots, unconnected
for i in range(PRACTICE_TRIALS):
    side = random.choice(["left", "right"])
    run_trial(PRACTICE_DOTS, 0, "practice", side)

stimuli.TextScreen(
    "Practice finished",
    "Press SPACE to start the experiment."
).present()
exp.keyboard.wait(keys=[SPACE])


# experiment main loop (5 blocks x 336 trials = 1680 trials)
for block in range(1, NUM_BLOCKS + 1):
    first_half = []
    for connected in CONNECTED_LEVELS:
        for n in DOT_NUMBERS:
            for repetition in range(REPETITIONS_PER_HALF):
                side = random.choice(["left", "right"])
                first_half.append((n, connected, side))
    random.shuffle(first_half)

    second_half = []
    for n, connected, side in first_half:
        reversed_side = "right" if side == "left" else "left"
        second_half.append((n, connected, reversed_side))

    conditions = first_half + second_half

    for n, connected, side in conditions:
        run_trial(n, connected, block, side)

    if block < NUM_BLOCKS:
        stimuli.TextScreen(
            "Break",
            f"Block {block} of {NUM_BLOCKS} finished. Press SPACE to continue."
        ).present()
        exp.keyboard.wait(keys=[SPACE])


# done
stimuli.TextScreen(
    "Experiment finished",
    "Thank you for participating."
).present()
exp.clock.wait(END_SCREEN_DURATION)
control.end()
