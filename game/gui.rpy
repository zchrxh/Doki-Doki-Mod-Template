# GUI

# This script is subject to being completely reworked for simplicity and/or performance.

init offset = -2

# This statement initializes the GUI and defines the resolution of the game.
# Unless you are planning to replace every image asset from the original game
# with higher-resolution replacements, you usually shouldn't change this.
init python:
    gui.init(1280, 720)

# Sounds
define gui.hover_sound = "gui/sfx/hover.ogg"                    # The sound when a button is hovered.
define gui.activate_sound = "gui/sfx/select.ogg"                # The sound when a button is clicked.
define gui.activate_sound_glitch = "gui/sfx/select_glitch.ogg"  # A glitched sound when a button is clicked, originally used in the hidden glitched version of the poem game (act 2).

# Colors
define gui.accent_color = '#ffffff'
define gui.idle_color = '#aaaaaa'
define gui.idle_small_color = '#333'
define gui.hover_color = '#cc6699'
define gui.selected_color = '#bb5588'
define gui.insensitive_color = '#aaaaaa7f'
define gui.muted_color = '#6666a3'
define gui.hover_muted_color = '#9999c1'
define gui.text_color = '#ffffff'
define gui.interface_text_color = '#ffffff'

# Fonts
define gui.default_font = "gui/font/Aller_Rg.ttf"       # The default font for all text in the game.
define gui.name_font = "gui/font/RifficFree-Bold.ttf"   # The font used for the names of characters in the namebox.
define gui.interface_font = "gui/font/Aller_Rg.ttf"     # The font used for interface and GUI text.

# Text Sizes
define gui.text_size = 24           # The default size for all text in the game.
define gui.name_text_size = 24      # The size of the character's name in the namebox.
define gui.interface_text_size = 24 # The size for interface and GUI text.
define gui.label_text_size = 28     # The size of header text on menus.
define gui.notify_text_size = 16    # The size of text used for on-screen notifications (called by renpy.notify).
define gui.title_text_size = 38     # The size of the game title on the main menu in the bottom-right.

# Menu Backgrounds
define gui.main_menu_background = "menu_bg"         # The background for the main menu.
define gui.game_menu_background = "game_menu_bg"    # The background for the pause menu.

# Textbox
define gui.textbox_height = 182     # The height of the textbox.
define gui.textbox_yalign = 0.99    # The Y-align of the textbox. (0 = top, 1 = bottom)

# Name Text
define gui.name_xpos = 350      # The X-position of the name text.
define gui.name_ypos = -3       # The Y-position of the name text.
define gui.name_xalign = 0.5    # The X-align of the name text.

# Namebox
define gui.namebox_width = 168                      # The width of the namebox.
define gui.namebox_height = 39                      # The height of the namebox.
define gui.namebox_borders = Borders(5, 5, 5, 2)    # Defines the borders of the namebox if it's tiled.
define gui.namebox_tile = False                     # Whether or not the namebox texture is tiled.

# Dialog Text
define gui.text_xpos = 268      # The X-position of dialog text.
define gui.text_ypos = 62       # The Y-position of dialog text.
define gui.text_width = 744     # The width of dialog text.
define gui.text_xalign = 0.0    # The X-algin of dialog text.

# Buttons
define gui.button_width = None
define gui.button_height = 36
define gui.button_borders = Borders(4, 4, 4, 4)
define gui.button_tile = False

# Button Text
define gui.button_text_font = gui.interface_font
define gui.button_text_size = gui.interface_text_size
define gui.button_text_idle_color = gui.idle_color
define gui.button_text_hover_color = gui.hover_color
define gui.button_text_selected_color = gui.selected_color
define gui.button_text_insensitive_color = gui.insensitive_color
define gui.button_text_xalign = 0.0

# Button Borders
define gui.radio_button_borders = Borders(28, 4, 4, 4)
define gui.check_button_borders = Borders(28, 4, 4, 4)
define gui.page_button_borders = Borders(10, 4, 10, 4)

# Confirm Buttons
define gui.confirm_button_text_xalign = 0.5

# Quick Buttons
define gui.quick_button_text_size = 14
define gui.quick_button_text_idle_color = "#522"
define gui.quick_button_text_hover_color = "#fcc"
define gui.quick_button_text_selected_color = gui.accent_color
define gui.quick_button_text_insensitive_color = "#a66"

# Choice Buttons
define gui.choice_button_width = 420
define gui.choice_button_height = None
define gui.choice_button_tile = False
define gui.choice_button_borders = Borders(100, 5, 100, 5)

# Choice Button Text
define gui.choice_button_text_font = gui.default_font
define gui.choice_button_text_size = gui.text_size
define gui.choice_button_text_xalign = 0.5
define gui.choice_button_text_idle_color = "#000"
define gui.choice_button_text_hover_color = "#fa9"

# Save File Buttons
define gui.slot_button_width = 276
define gui.slot_button_height = 206
define gui.slot_button_borders = Borders(10, 10, 10, 10)

# Save File Button Text
define gui.slot_button_text_size = 14
define gui.slot_button_text_xalign = 0.5
define gui.slot_button_text_idle_color = gui.idle_small_color
define gui.slot_button_text_hover_color = gui.hover_color

# Save File Thumbnail Size
define config.thumbnail_width = 256     # The width of the save file thumbnail.
define config.thumbnail_height = 144    # The height of the save file thumbnail.

# Save/Load Menu
define gui.file_slot_cols = 3   # How many columns of file slots there are per page.
define gui.file_slot_rows = 2   # How many rows of file slots there are per page.

# Screen Positions
define gui.navigation_xpos = 80 # The X-position of the navigation screen.
define gui.skip_ypos = 10       # The Y-position of the skipping indicator.
define gui.notify_ypos = 45     # The Y-position of Ren'Py notifications.

# Spacing
define gui.choice_spacing = 22
define gui.navigation_spacing = 6
define gui.pref_spacing = 10
define gui.pref_button_spacing = 0
define gui.page_spacing = 0
define gui.slot_spacing = 10

# Frames
define gui.frame_borders = Borders(4, 4, 4, 4)
define gui.confirm_frame_borders = Borders(40, 40, 40, 40)
define gui.skip_frame_borders = Borders(16, 5, 50, 5)
define gui.notify_frame_borders = Borders(16, 5, 40, 5)
define gui.frame_tile = False

# Bars
define gui.bar_size = 36
define gui.scrollbar_size = 12
define gui.slider_size = 30

define gui.bar_tile = False
define gui.scrollbar_tile = False
define gui.slider_tile = False

define gui.bar_borders = Borders(4, 4, 4, 4)
define gui.scrollbar_borders = Borders(4, 4, 4, 4)
define gui.slider_borders = Borders(4, 4, 4, 4)

define gui.vbar_borders = Borders(4, 4, 4, 4)
define gui.vscrollbar_borders = Borders(4, 4, 4, 4)
define gui.vslider_borders = Borders(4, 4, 4, 4)

define gui.unscrollable = "hide"

# History
define config.history_length = 50

define gui.history_height = None

define gui.history_name_xpos = 150
define gui.history_name_ypos = 0
define gui.history_name_width = 150
define gui.history_name_xalign = 1.0

define gui.history_text_xpos = 170
define gui.history_text_ypos = 5
define gui.history_text_width = 740
define gui.history_text_xalign = 0.0

# NVL-mode
define gui.nvl_borders = Borders(0, 10, 0, 20)
define gui.nvl_height = 115
define gui.nvl_spacing = 10

define gui.nvl_name_xpos = 430
define gui.nvl_name_ypos = 0
define gui.nvl_name_width = 150
define gui.nvl_name_xalign = 1.0

define gui.nvl_text_xpos = 450
define gui.nvl_text_ypos = 8
define gui.nvl_text_width = 590
define gui.nvl_text_xalign = 0.0

define gui.nvl_thought_xpos = 240
define gui.nvl_thought_ypos = 0
define gui.nvl_thought_width = 780
define gui.nvl_thought_xalign = 0.0

define gui.nvl_button_xpos = 450
define gui.nvl_button_xalign = 0.0