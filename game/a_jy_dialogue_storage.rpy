#==================================================#
#  Just Yuri Mod - Dialogue Storage
#==================================================#
#  This file contains all the dialogues that Yuri
#  can play throughout the mod.
#==================================================#

default ch30_loop_type = "pool"
label repeat_idles:
    y "It seems we ran out of dialogues you haven't seen yet."
    $ch30_loop_type = "pool"
    return
    #$show_chr("A-IDAAA-ALAA")
    ##y "Hey... [player], I know this is out of the blue... but, you aren't tired of our conversations, right?"
    #y "I just... don't want you to get bored with me, after all, you can only discuss something so many times."
    #repeat = renpy.display_menu([("You're fine, Yuri, don't worry about it.", True), ("Don't take this the wrong way Yuri, but it does get kinda repetitive.", False)])
    #if not repeat:
    #    show_chr("A-AFBAA-AAAA")
    #    y "...Understood, but... I'll still try to think of some new topics to talk about."
    #else:
    #    show_chr("A-CAAAA-ALAL")
    #    y "That's a relief... thank you, [player]."
    #return#

init -3 python:

#####
#BACKUPS
####
#The dialogues that act as backups, should no other dialogue pass.
#Their importance should always be -1
# these play if nonrepeat isn't working all that well...

    add_dialogue(Dialogue(
        label = 'repeat_idles',
        category = DialogueAPI.category_idle,
        conditions = ["ch30_loop_type == \"pool_nonrepeat\""],
        importance = -1,
        name = None,
        sub_category = None))


