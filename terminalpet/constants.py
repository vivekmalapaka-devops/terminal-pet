"""Constants for Terminal Pet - Colors, ASCII art, names, messages."""


class Colors:
    """ANSI color codes."""
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"

    # Regular colors
    BLACK = "\033[30m"
    RED = "\033[31m"
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    BLUE = "\033[34m"
    MAGENTA = "\033[35m"
    CYAN = "\033[36m"
    WHITE = "\033[37m"

    # Bright colors
    BRIGHT_RED = "\033[91m"
    BRIGHT_GREEN = "\033[92m"
    BRIGHT_YELLOW = "\033[93m"
    BRIGHT_BLUE = "\033[94m"
    BRIGHT_MAGENTA = "\033[95m"
    BRIGHT_CYAN = "\033[96m"


# Mood colors mapping
MOOD_COLORS = {
    "happy": Colors.BRIGHT_GREEN,
    "normal": Colors.BRIGHT_CYAN,
    "sad": Colors.BRIGHT_BLUE,
    "hungry": Colors.BRIGHT_YELLOW,
    "sleeping": Colors.MAGENTA,
    "dead": Colors.RED,
}


# ASCII Art for different states
ASCII_ART = {
    "egg": [
        "    ___    ",
        "   /   \\   ",
        "  |     |  ",
        "  |     |  ",
        "   \\___/   ",
        "           ",
    ],
    "baby": {
        "happy": [
            "   /\\_/\\   ",
            "  ( ^.^ )  ",
            "   > ^ <   ",
            "  /|   |\\  ",
            "           ",
        ],
        "normal": [
            "   /\\_/\\   ",
            "  ( o.o )  ",
            "   > - <   ",
            "  /|   |\\  ",
            "           ",
        ],
        "sad": [
            "   /\\_/\\   ",
            "  ( ;_; )  ",
            "   > ~ <   ",
            "  /|   |\\  ",
            "           ",
        ],
        "hungry": [
            "   /\\_/\\   ",
            "  ( o.o )  ",
            "   > O <   ",
            "  /|   |\\  ",
            "   food?   ",
        ],
        "sleeping": [
            "   /\\_/\\   ",
            "  ( -.- )  ",
            "   > ~ <   ",
            "  /|   |\\  ",
            "    zzZ    ",
        ],
        "dead": [
            "   /\\_/\\   ",
            "  ( x.x )  ",
            "   > - <   ",
            "  /|   |\\  ",
            "   R.I.P   ",
        ],
    },
    "teen": {
        "happy": [
            "   /\\_/\\   ",
            "  ( ^o^ )  ",
            " ~/     \\~ ",
            "  /|   |\\  ",
            " (_|   |_) ",
        ],
        "normal": [
            "   /\\_/\\   ",
            "  ( o.o )  ",
            "  /     \\  ",
            "  /|   |\\  ",
            " (_|   |_) ",
        ],
        "sad": [
            "   /\\_/\\   ",
            "  ( T_T )  ",
            "  /     \\  ",
            "  /|   |\\  ",
            " (_|   |_) ",
        ],
        "hungry": [
            "   /\\_/\\   ",
            "  ( @.@ )  ",
            "  /  O  \\  ",
            "  /|   |\\  ",
            "  hungry!  ",
        ],
        "sleeping": [
            "   /\\_/\\   ",
            "  ( -.- )  ",
            "  /     \\  ",
            "  /|   |\\  ",
            "   zZzZz   ",
        ],
        "dead": [
            "   /\\_/\\   ",
            "  ( X.X )  ",
            "  /     \\  ",
            "  /|   |\\  ",
            "   R.I.P   ",
        ],
    },
    "adult": {
        "happy": [
            "  /\\_____/\\  ",
            " /  ^   ^  \\ ",
            "(    ^o^    )",
            " \\  ~~~~~  / ",
            "  |_|   |_|  ",
            "             ",
        ],
        "normal": [
            "  /\\_____/\\  ",
            " /  o   o  \\ ",
            "(    -.-    )",
            " \\  ~~~~~  / ",
            "  |_|   |_|  ",
            "             ",
        ],
        "sad": [
            "  /\\_____/\\  ",
            " /  ;   ;  \\ ",
            "(    ___    )",
            " \\  ~~~~~  / ",
            "  |_|   |_|  ",
            "             ",
        ],
        "hungry": [
            "  /\\_____/\\  ",
            " /  @   @  \\ ",
            "(    O O    )",
            " \\  ~~~~~  / ",
            "  STARVING!  ",
            "             ",
        ],
        "sleeping": [
            "  /\\_____/\\  ",
            " /  -   -  \\ ",
            "(    ___    )",
            " \\  ~~~~~  / ",
            "  |_| z |_|  ",
            "    ZzZzZ    ",
        ],
        "dead": [
            "  /\\_____/\\  ",
            " /  X   X  \\ ",
            "(    ___    )",
            " \\  ~~~~~  / ",
            "  |_|   |_|  ",
            "   R.I.P.    ",
        ],
    },
    "ghost": [
        "     ___     ",
        "   /     \\   ",
        "  |  O O  |  ",
        "  |   ~   |  ",
        "  |       |  ",
        "   \\/\\/\\/\\/   ",
        " (haunting)  ",
    ],
}


# Random pet names
NAMES = [
    "Pixel", "Byte", "Bit", "Nibble", "Glitch", "Kernel", "Stack",
    "Loop", "Cache", "Buffer", "Pointer", "Node", "Hash", "Token",
    "Ping", "Daemon", "Socket", "Packet", "Query", "Shell"
]


# Messages for different moods
MESSAGES = {
    "happy": [
        "*purrs contentedly*",
        "*does a happy dance*",
        "Life is good!",
        "*chases cursor*",
        "Best coder ever!",
    ],
    "normal": [
        "*looks at you*",
        "*blinks slowly*",
        "...",
        "*stretches*",
        "*yawns*",
    ],
    "sad": [
        "*whimpers*",
        "Please don't forget me...",
        "*looks lonely*",
        "Am I not good enough?",
        "*sighs*",
    ],
    "hungry": [
        "*stomach growls*",
        "FEED ME!",
        "So... hungry...",
        "*nibbles on keyboard*",
        "Code... need code...",
    ],
    "sleeping": [
        "zzZzzZzz...",
        "*twitches ear*",
        "*dreams of commits*",
        "*snores softly*",
    ],
    "dead": [
        "...",
        "*silence*",
        "You let me die.",
    ],
}


# Stage emojis
STAGE_EMOJIS = {
    "egg": "🥚",
    "baby": "🐣",
    "teen": "🐱",
    "adult": "🦁",
}

# Mood emojis for status display
MOOD_EMOJIS = {
    "happy": "😊",
    "normal": "😐",
    "sad": "😢",
    "hungry": "😋",
    "sleeping": "😴",
    "dead": "💀",
}
