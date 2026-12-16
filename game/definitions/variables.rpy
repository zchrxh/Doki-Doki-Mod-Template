# Variables

# This variable determines whether or not the game is being
# played from a version of DDLC downloaded from Steam.
define persistent.steam = ("steamapps" in config.basedir.lower())

# This variables determines whether or not
# the player is allowed to skip pauses.
# Usually, there is no need to change this.
define _dismiss_pause = config.developer

# Character Object Bases
define ctc = Character(ctc="ctc", ctc_position="fixed")                             # Click-to-continue definition which is used for every character
define base = Character(kind=ctc, what_prefix="\"", what_suffix="\"", dynamic=True) # Base character used for every character

# Character Objects
# To define a new character, use this as a template:
# define chr = Character("chr_name", base, image="my_character")
# default chr_name = "My Character"
define narrator = Character(kind=ctc)                   # The narrator
define mc = Character("player", base)                   # MC
define s = Character("s_name", base, image="sayori")    # Sayori
define n = Character("n_name", base, image="natsuki")   # Natsuki
define y = Character("y_name", base, image="yuri")      # Yuri
define m = Character("m_name", base, image="monika")    # Monika

# Default Character Names
# You can dynamically change each character's name with:
# $ s_name = "Sayori"
default s_name = "Sayori"
default n_name = "Natsuki"
default y_name = "Yuri"
default m_name = "Monika"

# Default Persistent & Local Variables
default persistent.playername = ""
default player = persistent.playername
default persistent.anticheat = 0
default anticheat = 0
default persistent.first_load = None
default persistent.first_poem = None
default allow_skipping = True