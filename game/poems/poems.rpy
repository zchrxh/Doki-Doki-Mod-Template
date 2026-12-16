# Poem Definitions

init python:
    class Poem:
        def __init__(self, author="", title="", text=""):
            self.author = author
            self.title = title
            self.text = text

    # This is an example poem you may use as a reference to code your own poem.
    poem_example = Poem(
    author = "monika",
    title = "Your Reality",
    text = """\
Every day, I imagine a future where I can be with you
In my hand is a pen that will write a poem of me and you
The ink flows down into a dark puddle
Just move your hand - write the way into his heart!
But in this world of infinite choices
What will it take just to find that special day?"""
    )

# Image Definitions
image paper = "images/bg/poem.jpg"                                                              # The default paper background.
image paper_glitch = Composite((1280, 720), (0, 0), "paper_glitch1", (0, 0), "paper_glitch2")   # The glitched paper background when Monika attempted to escape with an arbitrary poem.
image paper_glitch1 = "images/bg/poem-glitch1.png"
image paper_glitch2:
    "images/bg/poem-glitch2.png"
    block:
        yoffset 0
        0.05
        yoffset 20
        0.05
        repeat

# The fade-in animation for poems.
transform paper_in:
    truecenter
    alpha 0
    linear 1.0 alpha 1

# The fade-out animation for poems.
transform paper_out:
    alpha 1
    linear 1.0 alpha 0

# The poem screen, used inside the 'showpoem' label.
screen poem(currentpoem, paper="paper"):
    style_prefix "poem"
    vbox:
        add paper
    viewport id "vp":
        child_size (710, None)
        mousewheel True
        draggable True
        has vbox
        null height 40
        text "[currentpoem.title]\n\n[currentpoem.text]" style expression currentpoem.author + "_text"
        null height 100
    vbar value YScrollValue(viewport="vp") style "poem_vbar"

# Poem Screen Styles
# It's best not to touch these unless you know what you're doing.
style poem_vbox:
    xalign 0.5

style poem_viewport:
    xanchor 0
    xsize 720
    xpos 280

style poem_vbar is vscrollbar:
    xpos 1000
    yalign 0.5
    ysize 700

# Poem Text Styles

# Yuri's default poem text style.
style yuri_text:
    font "gui/font/y1.ttf"
    size 32
    color "#000"
    outlines []

# An unused text style for one of Yuri's act 2 poems. 
style yuri_text_2:
    font "gui/font/y2.ttf"
    size 40
    color "#000"
    outlines []

# Yuri's illegible poem text style for one of her act 2 poems.
style yuri_text_3:
    font "gui/font/y3.ttf"
    size 18
    color "#000"
    outlines []
    kerning -8
    justify True

# Natsuki's poem text style.
style natsuki_text:
    font "gui/font/n1.ttf"
    size 28
    color "#000"
    outlines []
    line_leading 1

# Sayori's poem text style.
style sayori_text:
    font "gui/font/s1.ttf"
    size 34
    color "#000"
    outlines []

# Monika's poem text style.
style monika_text:
    font "gui/font/m1.ttf"
    size 34
    color "#000"
    outlines []

default currentpos = 0

# This label shows a poem.
# 
# To call, use:
# call showpoem (poem_example)
# 
# The first argument is the poem variable name. There are also other arguments:
# music: Whether or not music should change to an author-specific variant of Okay, Everyone!.
# track: If not None, will play this track instead of the regular author-specific variant of Okay, Everyone!.
# revert_music: Whether or not the music should revert to what it was before.
# img: If not None, will show this sprite at [where].
# where: The transform that the sprite set in img will use when displaying. Usually, it's best to keep this at i11 unless for horror purposes.
# paper: If not None, will use this paper background for the poem. (Originally used for Yuri's poems with bodily fluids on them.)
label showpoem(poem=None, music=True, track=None, revert_music=True, img=None, where=i11, paper=None):
    if poem == None:
        return
    play sound page_turn
    if music:
        $ currentpos = get_pos()
        if track:
            $ audio.t5b = "<from " + str(currentpos) + " loop 4.444>" + track
        else:
            $ audio.t5b = "<from " + str(currentpos) + " loop 4.444>bgm/5_" + poem.author + ".ogg"
        stop music fadeout 2.0
        $ renpy.music.play(audio.t5b, channel="music_poem", fadein=2.0, tight=True)
    window hide
    $ renpy.game.preferences.afm_enable = False
    if paper:
        show screen poem(poem, paper=paper)
    else:
        show screen poem(poem)
    if not persistent.first_poem:
        $ persistent.first_poem = True
        $ renpy.save_persistent()
        show expression "gui/poem_dismiss.png" as poem_dismiss:
            xpos 1050 ypos 590
    with Dissolve(1)
    $ pause()
    if img:
        $ renpy.hide(poem.author)
        $ renpy.show(img, at_list=[where])
    hide screen poem
    hide poem_dismiss
    with Dissolve(.5)
    window auto
    if music and revert_music:
        $ currentpos = get_pos(channel="music_poem")
        $ audio.t5c = "<from " + str(currentpos) + " loop 4.444>bgm/5.ogg"
        stop music_poem fadeout 2.0
        $ renpy.music.play(audio.t5c, fadein=2.0)
    return