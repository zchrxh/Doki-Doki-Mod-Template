# Variables

# This variable determines whether or not the game is being
# played from a version of DDLC downloaded from Steam.
#
# DDLC uses this in Act 3, where Monika asks you to check
# on her character file, and tells you how to get there.
define persistent.steam = ("steamapps" in config.basedir.lower())

# This variables determines whether or not
# the player is allowed to skip pauses.
#
# By default, the player is only allowed to skip
# pauses if Ren'Py's developer mode is enabled.
#
# Usually, there is no need to change this.
define _dismiss_pause = config.developer

# Character Objects
define template_character = Character(what_prefix="\"", what_suffix="\"", dynamic=True, ctc="ctc", ctc_position="fixed")
define narrator = Character(ctc="ctc", ctc_position="fixed")
define mc = Character("player", template_character)
define s = Character("s_name", template_character, image="sayori")
define m = Character("m_name", template_character, image="monika")
define n = Character("n_name", template_character, image="natsuki")
define y = Character("y_name", template_character, image="yuri")

# Default Persistent & Local Variables
default persistent.playername = ""
default player = persistent.playername
default persistent.anticheat = 0
default anticheat = 0
default persistent.first_load = None
default persistent.first_poem = None
default allow_skipping = True

# Default Character Names
# You can dynamically change each character's name with:
# $ s_name = "Sayori"
default s_name = "Sayori"
default n_name = "Natsuki"
default y_name = "Yuri"
default m_name = "Monika"