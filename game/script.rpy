# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define n = Character("Noli")
define j = Character("John Doe")


image noli normal = "images/Noli/character_ooh.png"
image john doe normal = "images/John Doe/character_oh.png"
# The game starts here.

image bg one = "images/battleback10.png"
image bg two = "images/the_tree_of_life_wallpaper.jpg"


label start:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene bg one:
        zoom 2.0

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.

    show noli normal with pixellate

    # These display lines of dialogue.
    play sound "doorhand.ogg"
    n "Hello, ahmm, person?"

    n "How are you? "
    play music "02.ogg"
    play sound "doorhand.ogg"
    hide noli normal with pixellate

    show john doe normal with dissolve
    # This ends the game.
    j "Hello. I'm John Doe..."
    hide john doe normal with dissolve
    stop music
#Dissolve/Pixellate/Fade
#play music (Forever)
#queue music
#stop music
#play sound (Momento)
    queue music "59.ogg"
    show noli normal at left with pixellate:
        xalign 0.2

    show john doe normal at right with dissolve:
        xalign 0.8
    queue music "71.ogg"
    play sound "doorhand.ogg"
    n "JOHN DOEE!"
    j "Yeah..."
    n "Whan't to talk?"
    j "Sure! About what?"
    queue music "closthem.ogg"
    n "Don't know... Do you know?"

    menu:
        "Yeah, I know something!!!":
            call yeah from _call_yeah
        "No, my mind is empty...":
            call no from _call_no

    hide noli normal
    play sound "doorhand.ogg"
    hide noli normal with pixellate
    j "..."
    j "This guy is strange..."
    hide john doe normal with dissolve
    return

label yeah:
    show john doe normal at right
    j "Yeah I know something!"
    show noli normal at left with pixellate
    n "I'm out anyways..."
    return

label no:
    show john doe normal at right
    j "No, my mind is empty..."
    show noli normal at left with pixellate
    n "Ok... I´m out"
    return
