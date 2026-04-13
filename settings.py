from typing import Final

IS_DEBUG = True

#Apps
VERSION :Final[str] = "1.0.0"
AUTHOR  :Final[str] = "Mark Okun"
APP_NAME:Final[str] = "pacman"


ROWS:Final[int] = 31
COLS:Final[int] = 28
CELL_SIZE:Final[int]  = 24
IMAGE_SIZE:Final[int] = 24

WIDTH  :Final[int]= CELL_SIZE * COLS
HEIGHT :Final[int]= CELL_SIZE * ROWS 

TOP_EDGE      = 2
BOTTOM_EDGE   = CELL_SIZE + CELL_SIZE // 2
WINDOW_WIDTH  = WIDTH  + (CELL_SIZE * 1)
WINDOW_HEIGHT = HEIGHT + TOP_EDGE + BOTTOM_EDGE

#Colors
DARK_GRAY= ( 26, 31, 40)
LIGHT_GRAY=(192,192,192)
RED      = (255,  0,  0)
ORANGE   = (226,118, 17)
YELLOW   = (255,255,  0)
GREEN    = (  0,255,  0)
BLUE     = ( 13,64 ,255)
DARK_BLUE= (44 ,44 ,127)
CYAN     = (0  ,255,255)
WHITE    = (255,255,255)
BLACK    = (  0,  0,  0)
PURPLE   = (128, 0 ,128)  

BG_COLOR = BLACK

FONTS:Final[str]= 'monospace' #'Arial, Helvetica, sans-serif'


ASSET_FOLDER   = "assets"
IMAGES_FOLDER:Final[str]  = "images"
GHOSTS_FOLDER:Final[str]  = 'ghosts'
PLAYER_FOLDER:Final[str]  = 'pac'
LEVELS_FOLDER:Final[str]  = 'levels'
FOLDER_SOUNDS:Final[str]  = "sounds"
DATA_FOLDER  :Final[str] = "data"

ABOUT_IMAGE :Final[str] = "pacman.png"

LEFT    :Final[str]= 'left'
RIGHT   :Final[str]= 'right'
UP      :Final[str]= 'up'
DOWN    :Final[str]= 'down'
IDLE    :Final[str]= 'idle'
POWER_UP:Final[str]= 'power_up'
POWER_DN:Final[str]= 'power_down'
DEAD    :Final[str]= 'dead'

BLINKY  :Final[str]= 'red'
PINKY   :Final[str]= 'pink'
INKY    :Final[str]= 'skyblue'
CLYDE   :Final[str]= 'orange'

GHOST_NAMES = {
    BLINKY : 'Blinky',
    PINKY  : 'Pinky',
    INKY   : 'Inky',
    CLYDE  : 'Clyde',
}


LOST_LIFE_TIME = 3
NOT_READY_TIME = 5
MAX_POWER_UP_WEAK_TIME = 10
MAX_POWER_UP_TIME      = MAX_POWER_UP_WEAK_TIME + 4

VELOCITES = {
    LEFT :(0,-1),
    RIGHT:(0, 1),
    UP   :(-1,0),
    DOWN :(1 ,0)
}

REVERSE ={
    LEFT :RIGHT,
    RIGHT:LEFT,
    UP   :DOWN,
    DOWN :UP
}

ACTIVATE_BONUS = {0:70,1:170}

LEFT_TOP     :Final[int]= 0
RIGHT_TOP    :Final[int]= 1
LEFT_BOTTOM  :Final[int]= 2
RIGHT_BOTTOM :Final[int]= 3

DOT         :Final[str] = 'o'
BIG_DOT     :Final[str]= 'O'
HOR_LINE    :Final[str]= '-'
VERT_LINE   :Final[str]= '|'
VERT_LINE_DL:Final[str]= 'I'
VERT_LINE_DR:Final[str]= '!'
HOR_LINE_DU :Final[str]= '=='
HOR_LINE_DB :Final[str]= '_='
WALL        :Final[str]= 'W'   
GATE        :Final[str]= '^'
PACMAN      :Final[str]= '@'

GHOST_BLINKY  :Final[str]= 'BL'
GHOST_PINKY   :Final[str]= 'PI'
GHOST_INKY    :Final[str]= 'IN'
GHOST_CLYDE   :Final[str]= 'CL'

BONUS :Final[str]= '$'

SND_GAME_STARTED :Final[str]= "game_started"
SND_EAT_POWER_UP :Final[str]= "power_pellet"
SND_EAT_GHOST    :Final[str]= "eat_ghost"
SND_EAT_BONUS    :Final[str]= "eat_bonus"

SND_DEATH_1      :Final[str]= "death_1"
SND_DEATH_2      :Final[str]= "death_2"
SND_BACK_TO_HOME :Final[str]= "to_home"
SND_MUNCH_1      :Final[str]= "munch_1"
SND_MUNCH_2      :Final[str]= "munch_2"

SETTINGS_FILE   :Final[str]= f"{APP_NAME}.ini"
SECTION_GENERAL :Final[str]= "general"
SECTION_SUMMARY :Final[str]= "summary"
KEY_SOUND       :Final[str]= "sound"
KEY_USER_NAME   :Final[str]= 'user'

KEY_TOTAL_GAMES :Final[str]= "total_games"
KEY_HIGHT_LEVEL :Final[str]= "high_level"
KEY_HIGHT_SCORE :Final[str]= "high_score"
KEY_AVG_LEVEL   :Final[str]= "avg_level"
KEY_AVG_SCORE   :Final[str]= "avg_score"


EAT_GHOST_SCORES = [200,400,800,1600]

CHASE   :Final[int]= 0
SCATTER :Final[int]= 1
SCARE   :Final[int]= 2
EATEN   :Final[int]= 3
CHASE4  :Final[int]= 4

LEVELS = {}

LEVELS[0] = {
    'modes': (
        [SCATTER , 7 ],
        [CHASE   , 20 ],
        [SCATTER , 7 ],
        [CHASE   , 20 ],
        [SCATTER , 7 ],
        [CHASE   , 20 ],
        [SCATTER , 5 ],
        [CHASE   , 9999999 ]
    ),
    'red_dots_remaining': 20,
    'bonus': 'cherry'
}

