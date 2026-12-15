# Splash & Startup

init python:
    # Splash Messages

    # The default splash message.
    splash_message_default = "This is a Doki Doki Literature Club fan game\nthat is not affiliated with Team Salvato."

    # A list of random splash messages that have a 1 in 4 chance
    # of showing when DDLC starts up in act 2.
    splash_messages = [
    "If you're reading this, the mod developer hasn't\nchanged the random splash messages. Oops! (1)",
    "If you're reading this, the mod developer hasn't\nchanged the random splash messages. Oops! (2)",
    "If you're reading this, the mod developer hasn't\nchanged the random splash messages. Oops! (3)",
    "If you're reading this, the mod developer hasn't\nchanged the random splash messages. Oops! (4)"
    ]

# This defines the splash message text object.
image splash_warning = ParameterizedText(style="splash_text", xalign=0.5, yalign=0.5)

# Main menu background
image menu_bg:
    topleft
    "gui/menu_bg.png"
    menu_bg_move

# Pause menu background
image game_menu_bg:
    topleft
    "gui/menu_bg.png"
    menu_bg_loop

# Transition image between splash screen and main menu
image menu_fade:
    "white"
    menu_fadeout

# Sayori menu art
image menu_art_s:
    subpixel True
    "gui/menu_art_s.png"
    xcenter 510
    ycenter 500
    zoom 0.68
    menu_art_move(0.68, 510, 0.68)

# Natsuki menu art
image menu_art_n:
    subpixel True
    "gui/menu_art_n.png"
    xcenter 750
    ycenter 385
    zoom 0.58
    menu_art_move(0.58, 750, 0.58)

# Yuri menu art
image menu_art_y:
    subpixel True
    "gui/menu_art_y.png"
    xcenter 600
    ycenter 335
    zoom 0.60
    menu_art_move(0.54, 600, 0.60)

# Monika menu art
image menu_art_m:
    subpixel True
    "gui/menu_art_m.png"
    xcenter 1000
    ycenter 640
    zoom 1.00
    menu_art_move(1.00, 1000, 1.00)

# Sayori ghost menu art (used for random event in act 2)
image menu_art_s_ghost:
    subpixel True
    "gui/menu_art_s_ghost.png"
    xcenter 510
    ycenter 500
    zoom 0.68
    menu_art_move(0.68, 510, 0.68)

# Natsuki ghost menu art (used for random event in act 2)
image menu_art_n_ghost:
    subpixel True
    "gui/menu_art_n_ghost.png"
    xcenter 750
    ycenter 385
    zoom 0.58
    menu_art_move(0.58, 750, 0.58)

# Yuri ghost menu art (used for random event in act 2)
image menu_art_y_ghost:
    subpixel True
    "gui/menu_art_y_ghost.png"
    xcenter 600
    ycenter 335
    zoom 0.60
    menu_art_move(0.54, 600, 0.60)

# Monika ghost menu art (used for random event in act 2)
image menu_art_m_ghost:
    subpixel True
    "gui/menu_art_m_ghost.png"
    xcenter 1000
    ycenter 640
    zoom 1.00
    menu_art_move(1.00, 1000, 1.00)

# Sayori glitched menu art (used after Sayori's death scene)
image menu_art_s_glitch:
    subpixel True
    "gui/menu_art_s_break.png"
    xcenter 470
    ycenter 600
    zoom 0.68
    menu_art_move(.8, 470, .8)

# Menu left navigation bar
image menu_nav:
    "gui/overlay/main_menu.png"
    menu_nav_move

# Main menu logo
image menu_logo:
    "assets/mod_logo.png"
    subpixel True
    xcenter 240
    ycenter 120
    zoom 0.60
    menu_logo_move

# Main menu logo particles
image menu_particles:
    2.481
    xpos 224
    ypos 104
    ParticleBurst("gui/menu_particle.png", explodeTime=0, numParticles=40, particleTime=2.0, particleXSpeed=3, particleYSpeed=3).sm
    particle_fadeout

# Fade out the logo particles
transform particle_fadeout:
    easeout 1.5 alpha 0

# Move the main menu background
transform menu_bg_move:
    animation
    subpixel True
    topleft
    parallel:
        xoffset 0 yoffset 0
        linear 3.0 xoffset -100 yoffset -100
        repeat
    parallel:
        ypos 0
        time 0.65
        ease_cubic 2.5 ypos -500

# Move the pause menu background
transform menu_bg_loop:
    subpixel True
    topleft
    parallel:
        xoffset 0 yoffset 0
        linear 3.0 xoffset -100 yoffset -100
        repeat

# Show and bounce the main menu logo
transform menu_logo_move:
    subpixel True
    yoffset -300
    time 1.925
    easein_bounce 1.5 yoffset 0

# Slide in the main menu navigation bar
transform menu_nav_move:
    subpixel True
    xoffset -500
    time 1.5
    easein_quint 1 xoffset 0

# Fade out the transition image between the splash screen and main menu
transform menu_fadeout:
    easeout 0.75 alpha 0
    time 2.481
    alpha 0.4
    linear 0.5 alpha 0

# Animates the main menu art of the girls
transform menu_art_move(z, x, z2):
    subpixel True
    yoffset 0 + (1200 * z)
    xoffset (740 - x) * z * 0.5
    zoom z2 * 0.75
    time 1.0
    parallel:
        ease 1.75 yoffset 0
    parallel:
        pause 0.75
        ease 1.5 zoom z2 xoffset 0

# Defines how the Team Salvato logo is shown
image intro:
    truecenter
    "white"
    0.5
    "bg/splash.png" with Dissolve(0.5, alpha=True)
    2.5
    "white" with Dissolve(0.5, alpha=True)
    0.5

# Defines how the splash text is shown
image warning:
    truecenter
    "white"
    "splash_warning" with Dissolve(0.5, alpha=True)
    2.5
    "white" with Dissolve(0.5, alpha=True)
    0.5

# Defines the backgrounds on the disclaimer screen
image tos = "bg/warning.png"
image tos2 = "bg/warning2.png"

# Whether or not the disclaimer screen has been passed
default persistent.first_run = False

label splashscreen:

    # Gets a list of currently-running processes on Windows,
    # as well as the player's Windows username.
    # 
    # Originally used in act 3 of DDLC, where Monika will say
    # the player's real name (instead of the name set at the
    # start of the game), and jumpscare the player if the game
    # detects that specific live-streaming software is running.
    # 
    # The list of processes can be called with the array variable,
    # 'process_list', and the player's real name can be called
    # with the string variable, 'currentuser'.
    #
    # This does not yet work on macOS or Linux so:
    # TODO: Add macOS and Linux support for process_list and currentuser
    python:
        process_list = []
        currentuser = ""
        if renpy.windows:
            try:
                process_list = subprocess.check_output("wmic process get Description", shell=True).lower().replace("\r", "").replace(" ", "").split("\n")
            except:
                pass
            try:
                for name in ('LOGNAME', 'USER', 'LNAME', 'USERNAME'):
                    user = os.environ.get(name)
                    if user:
                        currentuser = user
            except:
                pass

    # Check if 'firstrun' exists.
    python:
        firstrun = ""
        try:
            firstrun = renpy.file("firstrun").read(1)
        except:
            with open(config.basedir + "/game/firstrun", "wb") as f:
                pass

    # If 'firstrun' doesn't exist...
    if not firstrun:

        # If the 'firstrun' file does not exist, but save data shows that
        # the player has passed the disclaimer screen, the game will ask
        # if they want to reset their save data.
        if persistent.first_run:
            $ quick_menu = False
            scene black
            menu:
                "A previous save file has been found. Would you like to delete your save data and start over?"
                "Yes, delete my existing data.":
                    "Deleting save data...{nw}"
                    python:
                        delete_all_saves()
                        renpy.loadsave.location.unlink_persistent()
                        renpy.persistent.should_save_persistent = False
                        renpy.utter_restart()
                "No, continue where I left off.":
                    $ restore_relevant_characters()

        # Attempt to create the 'firstrun' file.
        # If the file can't be written, jumps to the read-only warning label.
        python:
            if not firstrun:
                try:
                    with open(config.basedir + "/game/firstrun", "w") as f:
                        f.write("1")
                except:
                    renpy.jump("readonly")

    # Disclaimer Screen
    if not persistent.first_run:
        python:
            restore_all_characters()
        $ quick_menu = False
        scene white
        pause 0.5
        scene tos
        with Dissolve(1.0)
        pause 1.0

        # The following messages are set to follow Team Salvato's IP guidelines,
        # which are available at https://teamsalvato.com/ip-guidelines.
        # 
        # If you are going to modify these lines, make sure
        # that they continue to follow this guideline:
        #
        # "Fangames must state upon first run that it is a fangame unaffiliated with the official Doki Doki Literature
        # Club. They must advise that the original game should be completed before playing, as well as provide a link
        # to the official website where it can be downloaded (https://ddlc.moe)."

        "This is a Doki Doki Literature Club fan game that is not affiliated with Team Salvato."
        "It is designed to be played only after the official game (either DDLC or DDLC Plus) has been completed."
        "Game files from DDLC are required to play this mod, which can be downloaded from {a=https://ddlc.moe}{u}https://ddlc.moe{/u}{/a} or on {a=https://store.steampowered.com/app/698780/Doki_Doki_Literature_Club}{u}Steam{/u}{/a}."
        menu:
            "By playing this mod, you agree that you have completed the official game and have downloaded the required game files from an official source."
            "I agree.":
                pass
        $ persistent.first_run = True
        scene tos2
        with Dissolve(1.5)
        pause 1.0
        scene white

    # Jump to the auto-load label if there is one present.
    if persistent.autoload:
        jump autoload

    # Disallow skipping.
    $ config.allow_skipping = False

    show white
    $ splash_message = splash_message_default
    $ renpy.music.play(config.main_menu_music)
    $ starttime = datetime.datetime.now()
    show intro with Dissolve(0.5, alpha=True)
    $ pause(3.0 - (datetime.datetime.now() - starttime).total_seconds())
    hide intro with Dissolve(max(0, 3.5 - (datetime.datetime.now() - starttime).total_seconds()), alpha=True)

    # A one in four chance to show a random special splash message (defined at the top of the script).
    # Commented out by default, since this normally only happens during act 2.
    # if renpy.random.randint(0, 3) == 0:
    #     $ splash_message = renpy.random.choice(splash_messages)

    show splash_warning "[splash_message]" with Dissolve(max(0, 4.0 - (datetime.datetime.now() - starttime).total_seconds()), alpha=True)
    $ pause(6.0 - (datetime.datetime.now() - starttime).total_seconds())
    hide splash_warning with Dissolve(max(0, 6.5 - (datetime.datetime.now() - starttime).total_seconds()), alpha=True)
    $ pause(6.5 - (datetime.datetime.now() - starttime).total_seconds())
    $ config.allow_skipping = True
    return

# This label runs after loading a save file.
# It handles the anticheat and also shows a tip message when loading a save for the first time.
label after_load:
    $ config.allow_skipping = allow_skipping
    $ _dismiss_pause = config.developer
    $ style.say_dialogue = style.normal

    if anticheat != persistent.anticheat:
        stop music
        scene black
        "The save file could not be loaded."
        "Are you trying to cheat?"
        $ m_name = "Monika"
        show monika 1 at t11
        if persistent.playername == "":
            m "You're so funny."
        else:
            m "You're so funny, [persistent.playername]."
        $ renpy.utter_restart()
    else:
        if persistent.first_load and not config.developer:
            $ persistent.first_load = True
            call screen dialog("Hint: You can use the \"Skip\" button to\nfast-forward through text you've already read.", ok_action=Return())
    return

# If you set this variable with the name of a label using
# $ persistent.autoload = "start"
# then the game will automatically jump to the set label when the game runs.
default persistent.autoload = None

# This label runs when persistent.autoload is set to another label.
label autoload:
    python:

        if "_old_game_menu_screen" in globals():
            _game_menu_screen = _old_game_menu_screen
            del _old_game_menu_screen
        if "_old_history" in globals():
            _history = _old_history
            del _old_history
        renpy.block_rollback()


        renpy.context()._menu = False
        renpy.context()._main_menu = False
        main_menu = False
        _in_replay = None

    if renpy.get_return_stack():
        $ renpy.pop_call()
    jump expression persistent.autoload

# This label runs before returning to the main menu.
label before_main_menu:
    $ config.main_menu_music = audio.t1
    return

# This label runs when a quit command is given (either by clicking 'Quit' on the main or pause menu, or when closing the game window).
label quit:
    return

# This label runs when the game is unable to write the 'firstrun' file.
label readonly:
    scene black
    "The game cannot be run because you are trying to run it from a read-only location."
    "Please copy the DDLC application to your desktop or other accessible location and try again."
    $ renpy.quit()
    return