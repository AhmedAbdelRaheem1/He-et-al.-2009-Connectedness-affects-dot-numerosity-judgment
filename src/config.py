from expyriment import misc

# experiment metadata & logged columns
EXPERIMENT_NAME = "Connectedness Experiment"
DATA_COLUMNS = [
    "block", "n", "connected", "reference_side",
    "answer", "correct", "chose_test", "reaction_time"
]

# display & window settings
WINDOW_MODE = True
OPENGL_MODE = 0
INIT_DELAY = 0
SCREEN_WIDTH = 1024
SCREEN_HEIGHT = 768

# keys
LEFT = misc.constants.K_LEFT
RIGHT = misc.constants.K_RIGHT
SPACE = misc.constants.K_SPACE

# colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GRAY = (200, 200, 200)
GREEN = (0, 255, 0)

# panel & fixation settings (in pixels)
PANEL_WIDTH = 160
PANEL_HEIGHT = 240
LEFT_PANEL_X = -220
RIGHT_PANEL_X = 220
FIXATION_SIZE = (20, 20)
FIXATION_LINE_WIDTH = 2

# dot & line geometry (in pixels)
DOT_RADIUS = 6
DOT_X_LIMIT = 70
DOT_Y_LIMIT = 110
MIN_DOT_DISTANCE = 42
MAX_DOT_TRIES = 500

TOTAL_LINES = 4
LINE_WIDTH = 2
MIN_LINE_LENGTH = 30
MAX_LINE_LENGTH = 60
FREE_LINE_X_LIMIT = 60
FREE_LINE_Y_LIMIT = 100

# experimental design
REFERENCE_DOTS = 12
PRACTICE_DOTS = 9
PRACTICE_TRIALS = 30

NUM_BLOCKS = 5
CONNECTED_LEVELS = [0, 1, 2]
DOT_NUMBERS = [9, 10, 11, 12, 13, 14, 15]
REPETITIONS_PER_HALF = 8

# timings (in milliseconds)
ITI_MIN = 500
ITI_MAX = 1000
STIMULUS_DURATION = 200
END_SCREEN_DURATION = 3000


# panel & fixation settings (in pixels)
PANEL_WIDTH = 160
PANEL_HEIGHT = 240
LEFT_PANEL_X = -220
RIGHT_PANEL_X = 220
FIXATION_SIZE = (20, 20)
FIXATION_LINE_WIDTH = 2

# dot & line geometry (in pixels)
DOT_RADIUS = 6
DOT_X_LIMIT = 70
DOT_Y_LIMIT = 110
MIN_DOT_DISTANCE = 42
MAX_DOT_TRIES = 500

TOTAL_LINES = 4
LINE_WIDTH = 2
MIN_LINE_LENGTH = 30
MAX_LINE_LENGTH = 60
FREE_LINE_X_LIMIT = 60
FREE_LINE_Y_LIMIT = 100

# experimental design
REFERENCE_DOTS = 12
PRACTICE_DOTS = 9
PRACTICE_TRIALS = 30

NUM_BLOCKS = 5
CONNECTED_LEVELS = [0, 1, 2]
DOT_NUMBERS = [9, 10, 11, 12, 13, 14, 15]
REPETITIONS_PER_HALF = 8

# timings (in milliseconds)
ITI_MIN = 500
ITI_MAX = 1000
STIMULUS_DURATION = 200
END_SCREEN_DURATION = 3000