"""Species configurations for Terminal Pet."""

from dataclasses import dataclass, field
from typing import Dict, List

from .constants import ASCII_ART, MESSAGES


@dataclass
class SpeciesConfig:
    """Configuration for a pet species."""
    name: str
    display_name: str
    emoji: str

    # Decay rates per hour
    hunger_decay: float
    happiness_decay: float
    energy_decay: float

    # Interaction bonuses (multipliers)
    feed_bonus: float
    play_bonus: float
    rest_bonus: float
    commit_bonus: float
    test_bonus: float

    # ASCII art dict (stage -> mood -> lines)
    ascii_art: Dict[str, any] = field(default_factory=dict)

    # Species-specific messages (falls back to default if not specified)
    messages: Dict[str, List[str]] = field(default_factory=dict)

    # Stage emojis
    stage_emojis: Dict[str, str] = field(default_factory=dict)

    def get_art(self, stage: str, mood: str) -> List[str]:
        """Get ASCII art for a stage and mood."""
        if stage == "egg":
            return self.ascii_art.get("egg", ASCII_ART["egg"])
        if stage == "ghost":
            return self.ascii_art.get("ghost", ASCII_ART["ghost"])

        stage_art = self.ascii_art.get(stage)
        if stage_art:
            return stage_art.get(mood, stage_art.get("normal", ASCII_ART["baby"]["normal"]))

        # Fallback to default ASCII art
        return ASCII_ART.get(stage, ASCII_ART["baby"]).get(mood, ASCII_ART["baby"]["normal"])


# Cat ASCII Art (default, already in constants.py)
CAT_ART = ASCII_ART  # Use existing art

# Dog ASCII Art
DOG_ART = {
    "egg": [
        "    ___    ",
        "   /   \\   ",
        "  |  🐕 |  ",
        "  |     |  ",
        "   \\___/   ",
        "           ",
    ],
    "baby": {
        "happy": [
            "  /^ ^\\    ",
            " / o o \\   ",
            " V  W  V   ",
            "  \\ Y /    ",
            "   U U     ",
        ],
        "normal": [
            "  /^ ^\\    ",
            " / o o \\   ",
            " V  -  V   ",
            "  \\ - /    ",
            "   U U     ",
        ],
        "sad": [
            "  /^ ^\\    ",
            " / ; ; \\   ",
            " V  n  V   ",
            "  \\___/    ",
            "   U U     ",
        ],
        "hungry": [
            "  /^ ^\\    ",
            " / @ @ \\   ",
            " V  O  V   ",
            "  \\___/    ",
            "  food?    ",
        ],
        "sleeping": [
            "  /^ ^\\    ",
            " / - - \\   ",
            " V  ~  V   ",
            "  \\___/    ",
            "   zZz     ",
        ],
        "dead": [
            "  /^ ^\\    ",
            " / x x \\   ",
            " V  -  V   ",
            "  \\___/    ",
            "  R.I.P    ",
        ],
    },
    "teen": {
        "happy": [
            "   /^ ^\\   ",
            "  / o o \\  ",
            " (   W   ) ",
            "  \\  Y  /  ",
            "  /|   |\\  ",
            "   U   U   ",
        ],
        "normal": [
            "   /^ ^\\   ",
            "  / o o \\  ",
            " (   -   ) ",
            "  \\  -  /  ",
            "  /|   |\\  ",
            "   U   U   ",
        ],
        "sad": [
            "   /^ ^\\   ",
            "  / ; ; \\  ",
            " (   n   ) ",
            "  \\ ___ /  ",
            "  /|   |\\  ",
            "   U   U   ",
        ],
        "hungry": [
            "   /^ ^\\   ",
            "  / @ @ \\  ",
            " (   O   ) ",
            "  \\     /  ",
            "  HUNGRY!  ",
            "   U   U   ",
        ],
        "sleeping": [
            "   /^ ^\\   ",
            "  / - - \\  ",
            " (   ~   ) ",
            "  \\     /  ",
            "  /|   |\\  ",
            "  zZzZzZ   ",
        ],
        "dead": [
            "   /^ ^\\   ",
            "  / x x \\  ",
            " (   -   ) ",
            "  \\     /  ",
            "  /|   |\\  ",
            "  R.I.P.   ",
        ],
    },
    "adult": {
        "happy": [
            "  /^     ^\\  ",
            " /  o   o  \\ ",
            "(    W W    )",
            " \\   \\_/   / ",
            "  |_|   |_|  ",
            "    U   U    ",
        ],
        "normal": [
            "  /^     ^\\  ",
            " /  o   o  \\ ",
            "(    - -    )",
            " \\   \\_/   / ",
            "  |_|   |_|  ",
            "    U   U    ",
        ],
        "sad": [
            "  /^     ^\\  ",
            " /  ;   ;  \\ ",
            "(    ___    )",
            " \\   \\_/   / ",
            "  |_|   |_|  ",
            "    U   U    ",
        ],
        "hungry": [
            "  /^     ^\\  ",
            " /  @   @  \\ ",
            "(    O O    )",
            " \\   \\_/   / ",
            "  STARVING!  ",
            "    U   U    ",
        ],
        "sleeping": [
            "  /^     ^\\  ",
            " /  -   -  \\ ",
            "(    ~~~    )",
            " \\   \\_/   / ",
            "  |_| z |_|  ",
            "   zZzZzZ    ",
        ],
        "dead": [
            "  /^     ^\\  ",
            " /  x   x  \\ ",
            "(    ___    )",
            " \\   \\_/   / ",
            "  |_|   |_|  ",
            "   R.I.P.    ",
        ],
    },
    "ghost": [
        "   /^   ^\\   ",
        "  /  O O  \\  ",
        " |    ~    | ",
        " |  woof   | ",
        "  \\/\\/\\/\\/   ",
        " (haunting)  ",
    ],
}

# Dragon ASCII Art
DRAGON_ART = {
    "egg": [
        "    ___    ",
        "   /   \\   ",
        "  |  🔥 |  ",
        "  |     |  ",
        "   \\___/   ",
        "   ~~~~~   ",
    ],
    "baby": {
        "happy": [
            "   ^  ^    ",
            "  (o  o)   ",
            "   \\^^/    ",
            "  </  \\>   ",
            "   ~~~~    ",
        ],
        "normal": [
            "   ^  ^    ",
            "  (o  o)   ",
            "   \\--/    ",
            "  </  \\>   ",
            "   ~~~~    ",
        ],
        "sad": [
            "   ^  ^    ",
            "  (;  ;)   ",
            "   \\__/    ",
            "  </  \\>   ",
            "   ~~~~    ",
        ],
        "hungry": [
            "   ^  ^    ",
            "  (@  @)   ",
            "   \\OO/    ",
            "  </  \\>   ",
            "  RAWR!    ",
        ],
        "sleeping": [
            "   ^  ^    ",
            "  (-  -)   ",
            "   \\~~/ z  ",
            "  </  \\>   ",
            "   zZz     ",
        ],
        "dead": [
            "   ^  ^    ",
            "  (x  x)   ",
            "   \\--/    ",
            "  </  \\>   ",
            "  R.I.P    ",
        ],
    },
    "teen": {
        "happy": [
            "  \\^    ^/  ",
            "   (o  o)   ",
            "  <( ^^ )>  ",
            "   /|  |\\   ",
            "  < \\  / >  ",
            "    ~~~~    ",
        ],
        "normal": [
            "  \\^    ^/  ",
            "   (o  o)   ",
            "  <( -- )>  ",
            "   /|  |\\   ",
            "  < \\  / >  ",
            "    ~~~~    ",
        ],
        "sad": [
            "  \\^    ^/  ",
            "   (;  ;)   ",
            "  <( __ )>  ",
            "   /|  |\\   ",
            "  < \\  / >  ",
            "    ~~~~    ",
        ],
        "hungry": [
            "  \\^    ^/  ",
            "   (@  @)   ",
            "  <( OO )>  ",
            "   /|  |\\   ",
            "   HUNGRY   ",
            "    ~~~~    ",
        ],
        "sleeping": [
            "  \\^    ^/  ",
            "   (-  -)   ",
            "  <( ~~ )>  ",
            "   /|  |\\   ",
            "  < \\  / >  ",
            "   zZzZz    ",
        ],
        "dead": [
            "  \\^    ^/  ",
            "   (x  x)   ",
            "  <( -- )>  ",
            "   /|  |\\   ",
            "  < \\  / >  ",
            "   R.I.P.   ",
        ],
    },
    "adult": {
        "happy": [
            " \\\\^      ^// ",
            "  \\( O  O )/  ",
            " <<(  ^^  )>> ",
            "   /|    |\\   ",
            " <<=|    |=>> ",
            "   /\\    /\\   ",
            "   ~~~~~~~~   ",
        ],
        "normal": [
            " \\\\^      ^// ",
            "  \\( o  o )/  ",
            " <<(  --  )>> ",
            "   /|    |\\   ",
            " <<=|    |=>> ",
            "   /\\    /\\   ",
            "   ~~~~~~~~   ",
        ],
        "sad": [
            " \\\\^      ^// ",
            "  \\( ;  ; )/  ",
            " <<(  __  )>> ",
            "   /|    |\\   ",
            " <<=|    |=>> ",
            "   /\\    /\\   ",
            "   ~~~~~~~~   ",
        ],
        "hungry": [
            " \\\\^      ^// ",
            "  \\( @  @ )/  ",
            " <<(  OO  )>> ",
            "   /|    |\\   ",
            "  STARVING!!  ",
            "   /\\    /\\   ",
            "   ~~~~~~~~   ",
        ],
        "sleeping": [
            " \\\\^      ^// ",
            "  \\( -  - )/  ",
            " <<(  ~~  )>> ",
            "   /|    |\\   ",
            " <<=|  z |=>> ",
            "   /\\    /\\   ",
            "   zZzZzZz    ",
        ],
        "dead": [
            " \\\\^      ^// ",
            "  \\( X  X )/  ",
            " <<(  __  )>> ",
            "   /|    |\\   ",
            " <<=|    |=>> ",
            "   /\\    /\\   ",
            "    R.I.P.    ",
        ],
    },
    "ghost": [
        "  \\\\^    ^//  ",
        "   / O  O \\   ",
        "  |   ~~   |  ",
        "  |  roar  |  ",
        "   \\/\\/\\/\\/   ",
        "  (haunting)  ",
    ],
}

# Robot ASCII Art
ROBOT_ART = {
    "egg": [
        "    ___    ",
        "   /   \\   ",
        "  |  🤖 |  ",
        "  |     |  ",
        "   \\___/   ",
        "   [===]   ",
    ],
    "baby": {
        "happy": [
            "   [===]   ",
            "  | ^ ^ |  ",
            "  | \\_/ |  ",
            "  [=====]  ",
            "   || ||   ",
        ],
        "normal": [
            "   [===]   ",
            "  | o o |  ",
            "  | === |  ",
            "  [=====]  ",
            "   || ||   ",
        ],
        "sad": [
            "   [===]   ",
            "  | ; ; |  ",
            "  | === |  ",
            "  [=====]  ",
            "  error!   ",
        ],
        "hungry": [
            "   [===]   ",
            "  | @ @ |  ",
            "  | [O] |  ",
            "  [=====]  ",
            "  CHARGE!  ",
        ],
        "sleeping": [
            "   [===]   ",
            "  | - - |  ",
            "  | zzz |  ",
            "  [=====]  ",
            "   || ||   ",
        ],
        "dead": [
            "   [===]   ",
            "  | x x |  ",
            "  | --- |  ",
            "  [=====]  ",
            "  OFFLINE  ",
        ],
    },
    "teen": {
        "happy": [
            "  [=====]  ",
            " | ^   ^ | ",
            " |  \\_/  | ",
            " [=======] ",
            "  /|   |\\  ",
            "  [] | []  ",
        ],
        "normal": [
            "  [=====]  ",
            " | o   o | ",
            " |  ===  | ",
            " [=======] ",
            "  /|   |\\  ",
            "  [] | []  ",
        ],
        "sad": [
            "  [=====]  ",
            " | ;   ; | ",
            " |  ___  | ",
            " [=======] ",
            "  /|   |\\  ",
            "  ERROR!   ",
        ],
        "hungry": [
            "  [=====]  ",
            " | @   @ | ",
            " |  [O]  | ",
            " [=======] ",
            "  LOW PWR  ",
            "  [] | []  ",
        ],
        "sleeping": [
            "  [=====]  ",
            " | -   - | ",
            " |  zzz  | ",
            " [=======] ",
            "  /|   |\\  ",
            "  zZzZzZ   ",
        ],
        "dead": [
            "  [=====]  ",
            " | x   x | ",
            " |  ---  | ",
            " [=======] ",
            "  /|   |\\  ",
            "  OFFLINE  ",
        ],
    },
    "adult": {
        "happy": [
            "  [=======]  ",
            " /| ^   ^ |\\ ",
            "| |  \\_/  | |",
            " \\[=======]/ ",
            "   /|   |\\   ",
            "  [=] | [=]  ",
            "             ",
        ],
        "normal": [
            "  [=======]  ",
            " /| o   o |\\ ",
            "| |  ===  | |",
            " \\[=======]/ ",
            "   /|   |\\   ",
            "  [=] | [=]  ",
            "             ",
        ],
        "sad": [
            "  [=======]  ",
            " /| ;   ; |\\ ",
            "| |  ___  | |",
            " \\[=======]/ ",
            "   /|   |\\   ",
            "  [=] | [=]  ",
            "   ERROR!    ",
        ],
        "hungry": [
            "  [=======]  ",
            " /| @   @ |\\ ",
            "| |  [O]  | |",
            " \\[=======]/ ",
            "  CRITICAL!  ",
            "  [=] | [=]  ",
            "  NEED PWR   ",
        ],
        "sleeping": [
            "  [=======]  ",
            " /| -   - |\\ ",
            "| |  zzz  | |",
            " \\[=======]/ ",
            "   /|   |\\   ",
            "  [=] z [=]  ",
            "   zZzZzZ    ",
        ],
        "dead": [
            "  [=======]  ",
            " /| X   X |\\ ",
            "| |  ---  | |",
            " \\[=======]/ ",
            "   /|   |\\   ",
            "  [=] | [=]  ",
            "   OFFLINE   ",
        ],
    },
    "ghost": [
        "  [=======]  ",
        " | O   O |   ",
        " |   ~   |   ",
        " |  beep |   ",
        "  \\/\\/\\/\\/   ",
        " (haunting)  ",
    ],
}

# Species-specific messages
DOG_MESSAGES = {
    "happy": [
        "*wags tail excitedly*",
        "*barks happily*",
        "Woof woof!",
        "*spins in circles*",
        "Best human ever!",
    ],
    "normal": [
        "*tilts head*",
        "*pants softly*",
        "...",
        "*sniffs around*",
        "*sits patiently*",
    ],
    "sad": [
        "*whimpers*",
        "*droops ears*",
        "*lies down sadly*",
        "Did I do something wrong?",
        "*puppy eyes*",
    ],
    "hungry": [
        "*stares at food bowl*",
        "WOOF WOOF WOOF!",
        "So... hungry...",
        "*drools*",
        "Treats? Treats?!",
    ],
    "sleeping": [
        "*twitches paws*",
        "*dreams of squirrels*",
        "zzZzzZzz...",
        "*snores loudly*",
    ],
    "dead": [
        "...",
        "*silence*",
        "Good boy... goodbye...",
    ],
}

DRAGON_MESSAGES = {
    "happy": [
        "*breathes small flames*",
        "*does a victory roar*",
        "RAWR! (happy)",
        "*flies in circles*",
        "Treasure is safe!",
    ],
    "normal": [
        "*curls up on gold pile*",
        "*smoke puffs from nose*",
        "...",
        "*eyes glow softly*",
        "*stretches wings*",
    ],
    "sad": [
        "*hides under wing*",
        "*whimpers softly*",
        "My hoard feels empty...",
        "*small sad roar*",
        "*smoke fizzles out*",
    ],
    "hungry": [
        "*ROARS loudly*",
        "NEED FOOD NOW!",
        "*eyes burn bright*",
        "*chews on rocks*",
        "Where's the feast?!",
    ],
    "sleeping": [
        "*curls around treasure*",
        "*snores fire*",
        "zzZzzZzz...",
        "*dreams of knights*",
    ],
    "dead": [
        "...",
        "*eternal silence*",
        "The flame... extinguished...",
    ],
}

ROBOT_MESSAGES = {
    "happy": [
        "HAPPINESS LEVELS: OPTIMAL",
        "*beeps cheerfully*",
        "01001000 01001001!", # HI in binary
        "*LED blinks green*",
        "TASK COMPLETION: SATISFACTORY",
    ],
    "normal": [
        "SYSTEMS: NOMINAL",
        "*whirs quietly*",
        "...",
        "*processes data*",
        "AWAITING COMMANDS",
    ],
    "sad": [
        "ERROR: LONELINESS DETECTED",
        "*beeps sadly*",
        "MOOD: SUBOPTIMAL",
        "*LED blinks blue*",
        "COMPANIONSHIP REQUIRED",
    ],
    "hungry": [
        "WARNING: BATTERY CRITICAL",
        "POWER LEVELS: 15%",
        "*sparks weakly*",
        "REQUIRE IMMEDIATE CHARGE",
        "SYSTEMS FAILING...",
    ],
    "sleeping": [
        "ENTERING SLEEP MODE...",
        "*fans spin down*",
        "zZzZz [charging]",
        "*screen dims*",
    ],
    "dead": [
        "...",
        "*static*",
        "SYSTEM OFFLINE",
    ],
}

# Define species configurations
SPECIES: Dict[str, SpeciesConfig] = {
    "cat": SpeciesConfig(
        name="cat",
        display_name="Cat",
        emoji="🐱",
        hunger_decay=2.0,
        happiness_decay=1.5,
        energy_decay=1.0,
        feed_bonus=1.0,
        play_bonus=1.2,
        rest_bonus=1.3,
        commit_bonus=1.0,
        test_bonus=1.0,
        ascii_art=CAT_ART,
        messages=MESSAGES,
        stage_emojis={"egg": "🥚", "baby": "🐣", "teen": "🐱", "adult": "🦁"},
    ),
    "dog": SpeciesConfig(
        name="dog",
        display_name="Dog",
        emoji="🐕",
        hunger_decay=2.5,
        happiness_decay=2.0,
        energy_decay=0.8,
        feed_bonus=1.2,
        play_bonus=1.5,
        rest_bonus=0.8,
        commit_bonus=1.2,
        test_bonus=1.0,
        ascii_art=DOG_ART,
        messages=DOG_MESSAGES,
        stage_emojis={"egg": "🥚", "baby": "🐶", "teen": "🐕", "adult": "🦮"},
    ),
    "dragon": SpeciesConfig(
        name="dragon",
        display_name="Dragon",
        emoji="🐉",
        hunger_decay=3.0,
        happiness_decay=1.0,
        energy_decay=1.5,
        feed_bonus=0.8,
        play_bonus=1.0,
        rest_bonus=1.0,
        commit_bonus=1.5,
        test_bonus=1.5,
        ascii_art=DRAGON_ART,
        messages=DRAGON_MESSAGES,
        stage_emojis={"egg": "🥚", "baby": "🐲", "teen": "🐉", "adult": "🔥"},
    ),
    "robot": SpeciesConfig(
        name="robot",
        display_name="Robot",
        emoji="🤖",
        hunger_decay=1.0,
        happiness_decay=1.0,
        energy_decay=2.0,
        feed_bonus=1.0,
        play_bonus=0.8,
        rest_bonus=1.5,
        commit_bonus=1.3,
        test_bonus=1.5,
        ascii_art=ROBOT_ART,
        messages=ROBOT_MESSAGES,
        stage_emojis={"egg": "🥚", "baby": "🤖", "teen": "🦾", "adult": "🦿"},
    ),
}


def get_species(name: str) -> SpeciesConfig:
    """Get species config by name, defaulting to cat."""
    return SPECIES.get(name, SPECIES["cat"])


def list_species() -> List[SpeciesConfig]:
    """List all available species."""
    return list(SPECIES.values())
