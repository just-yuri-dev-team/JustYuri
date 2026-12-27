####
#ACTIVES
####
#Characterized by being able to be chosen in the Active Menu
init -3 python:
    add_dialogue(Dialogue(
        label = "a1",
        category = DialogueAPI.category_talk,
        conditions = [],
        importance = 0,
        name = "How are you feeling today?",
        sub_category = "Small Talk"))

    add_dialogue(Dialogue(
        label = "a2",
        category = DialogueAPI.category_talk,
        conditions = [],
        importance = 0,
        name = "You look nice today, [persistent.yuri_nickname].",
        sub_category = "Small Talk"))

    add_dialogue(Dialogue(
        label = "a3",
        category = DialogueAPI.category_talk,
        conditions = ['persistent.lovecheck'],
        importance = 0,
        name = "How do you feel about our relationship so far?",
        sub_category = "Small Talk"))

    add_dialogue(Dialogue(
        label = "a4",
        category = DialogueAPI.category_talk,
        conditions = [],
        importance = 0,
        name = "What are you thinking about?",
        sub_category = "Small Talk"))

    add_dialogue(Dialogue(
        label = "a5",
        category = DialogueAPI.category_talk,
        conditions = [],
        importance = 0,
        name = "Hey [persistent.yuri_nickname], how is your eyesight?",
        sub_category = "Requests"))

    add_dialogue(Dialogue(
        label = "a6",
        category = DialogueAPI.category_talk,
        conditions = ['persistent.lovecheck'],
        importance = 0,
        name = "I love you, [persistent.yuri_nickname].",
        sub_category = "Love"))

    add_dialogue(Dialogue(
        label = "a7",
        category = DialogueAPI.category_talk,
        conditions = [],
        importance = 0,
        name = "Do you miss me when I'm gone, [persistent.yuri_nickname]?",
        sub_category = "Love"))

    add_dialogue(Dialogue(
        label = "a8",
        category = DialogueAPI.category_talk,
        conditions = [],
        importance = 0,
        name = "What are your love preferences?",
        sub_category = "Love"))

    add_dialogue(Dialogue(
        label = "a9",
        category = DialogueAPI.category_talk,
        conditions = [],
        importance = 0,
        name = "A-About placing that chocolate I put in your mouth back then...",
        sub_category = "DDLC"))

    add_dialogue(Dialogue(
        label = "a10",
        category = DialogueAPI.category_talk,
        conditions = [],
        importance = 0,
        name = "We never did get into reading Portrait of Markov together, have we?",
        sub_category = "DDLC"))

    add_dialogue(Dialogue(
        label = "a11",
        category = DialogueAPI.category_talk,
        conditions = [],
        importance = 0,
        name = "I like knives too. Which one's your favorite?",
        sub_category = "[persistent.yuri_nickname]'s Interests"))

    add_dialogue(Dialogue(
        label = "a12",
        category = DialogueAPI.category_talk,
        conditions = ["renpy.seen_label('idle_1')", "not renpy.seen_label('a12')"],
        importance = 0,
        name = "What you did to the rest of the girls was WRONG.",
        sub_category = "DDLC"))

    add_dialogue(Dialogue(
        label = "a13",
        category = DialogueAPI.category_talk,
        conditions = [],
        importance = 0,
        name = "Hey, [persistent.yuri_nickname], how about a kiss?",
        sub_category = "Love"))

    add_dialogue(Dialogue(
        label = "a14",
        category = DialogueAPI.category_talk,
        conditions = [],
        importance = 0,
        name = "What's your favorite kind of weather in my world?",
        sub_category = "[persistent.yuri_nickname]'s Interests"))

    add_dialogue(Dialogue(
        label = "a15",
        category = DialogueAPI.category_talk,
        conditions = ["not renpy.seen_label('a15')"],
        importance = 0,
        name = "Have you ever eaten anything, [persistent.yuri_nickname]?",
        sub_category = "[persistent.yuri_nickname]'s Interests"))

    add_dialogue(Dialogue(
        label = "a16",
        category = DialogueAPI.category_talk,
        conditions = [],
        importance = 0,
        name = "Do you have access to television from where you are?",
        sub_category = "[persistent.yuri_nickname]'s World"))

    add_dialogue(Dialogue(
        label = "a17",
        category = DialogueAPI.category_talk,
        conditions = [],
        importance = 0,
        name = "W-What are your fetishes?",
        sub_category = "Awkward Topics"))

    add_dialogue(Dialogue(
        label = "a18",
        category = DialogueAPI.category_talk,
        conditions = ["not renpy.seen_label('a18')"],
        importance = 0,
        name = "What would it take for you to be real?",
        sub_category = "[persistent.yuri_nickname]'s World"))

    add_dialogue(Dialogue(
        label = "a19",
        category = DialogueAPI.category_talk,
        conditions = ["not renpy.seen_label('a19')"],
        importance = 0,
        name = "Do you play sports?",
        sub_category = "[persistent.yuri_nickname]'s Interests"))

    add_dialogue(Dialogue(
        label = "a20",
        category = DialogueAPI.category_talk,
        conditions = ['persistent.game_session >= 6'],
        importance = 0,
        name = "What are your feelings on... living in the Space Classroom?",
        sub_category = "[persistent.yuri_nickname]'s World"))

    add_dialogue(Dialogue(
        label = "a21",
        category = DialogueAPI.category_talk,
        conditions = ["renpy.seen_label('idle_11')"],
        importance = 0,
        name = "Want to read some poetry with me, [persistent.yuri_nickname]?",
        sub_category = "Requests"))

    add_dialogue(Dialogue(
        label = "a22",
        category = DialogueAPI.category_talk,
        conditions = [],
        importance = 0,
        name = "What have you been doing with my pen, [persistent.yuri_nickname]?",
        sub_category = "Awkward Topics"))

    add_dialogue(Dialogue(
        label = "a23",
        category = DialogueAPI.category_talk,
        conditions = ["renpy.seen_label('idle_44')"],
        importance = 0,
        name = "Do you think we would make a good family, [persistent.yuri_nickname]?",
        sub_category = "Love"))

    add_dialogue(Dialogue(
        label = "a24",
        category = DialogueAPI.category_talk,
        conditions = ["renpy.seen_label('a1')"],
        importance = 0,
        name = "Mind if I talk about how I'm feeling?",
        sub_category = "Small Talk"))

    add_dialogue(Dialogue(
        label = "a25",
        category = DialogueAPI.category_talk,
        conditions = ["renpy.seen_label('idle_45')"],
        importance = 0,
        name = "So... about those lewd images...",
        sub_category = "Awkward Topics"))

    add_dialogue(Dialogue(
        label = "a26",
        category = DialogueAPI.category_talk,
        conditions = ['persistent.lovecheck'],
        importance = 0,
        name = "Let's drink some tea, [persistent.yuri_nickname]",
        sub_category = "Requests"))

    add_dialogue(Dialogue(
        label = "a27",
        category = DialogueAPI.category_talk,
        conditions = ["renpy.seen_label('idle_76')"],
        importance = 0,
        name = "Is it okay if I give you a nickname?",
        sub_category = "Requests"))

    add_dialogue(Dialogue(
        label = "a28",
        category = DialogueAPI.category_talk,
        conditions = ['tc_class.cur_time()[1] == 12'],
        importance = 0,
        name = "Do you know any good Christmas songs, [persistent.yuri_nickname]?",
        sub_category = "[persistent.yuri_nickname]'s Interests"))

    add_dialogue(Dialogue(
        label = "a29",
        category = DialogueAPI.category_talk,
        conditions = ['persistent.lovecheck'],
        importance = 0,
        name = "How would you feel about a bit of cuddling, [persistent.yuri_nickname]?",
        sub_category = "Requests"))

    add_dialogue(Dialogue(
        label = "a30",
        category = DialogueAPI.category_talk,
        conditions = [],
        importance = 0,
        name = "So, how do you feel about nature?",
        sub_category = "[persistent.yuri_nickname]'s Interests"))

    add_dialogue(Dialogue(
        label = "a31",
        category = DialogueAPI.category_talk,
        conditions = [],
        importance = 0,
        name = "Are there any books you currently enjoy?",
        sub_category = "Books"))

    add_dialogue(Dialogue(
        label = "a32",
        category = DialogueAPI.category_talk,
        conditions = [],
        importance = 0,
        name = "I don't really understand what your .chr file is about.",
        sub_category = "Misc."))

    add_dialogue(Dialogue(
        label = "a33",
        category = DialogueAPI.category_talk,
        conditions = ['karma_lvl()==5', 'not persistent.lovecheck'],
        importance = 0,
        name = "Hey... [persistent.yuri_nickname], do you have something important to tell me?",
        sub_category = "Love"))

    add_dialogue(Dialogue(
        label = "a34",
        category = DialogueAPI.category_talk,
        conditions = [],
        importance = 0,
        name = "Hey [persistent.yuri_nickname], can you call me by something different?",
        sub_category = "Requests"))

    add_dialogue(Dialogue(
        label = "a35",
        category = DialogueAPI.category_talk,
        conditions = [],
        importance = 0,
        name = "Hey [persistent.yuri_nickname], can I change my personal information? I may have made a typo somewhere.",
        sub_category = "Requests"))

    add_dialogue(Dialogue(
        label = "a36",
        category = DialogueAPI.category_talk,
        conditions = ['((persistent.ingame_time.seconds // 3600) >= 20) or (persistent.ingame_time.days > 0)'],
        importance = 0,
        name = "[persistent.yuri_nickname], I think I need time to think about our relationship... Let's take a break...",
        sub_category = "Requests"))

    add_dialogue(Dialogue(
        label = "a37",
        category = DialogueAPI.category_talk,
        conditions = ['persistent.ingame_time.days > 14'],
        importance = 0,
        name = "Hey [persistent.yuri_nickname].... can we talk about your.... cutting?",
        sub_category = "Awkward Topics"))

    add_dialogue(Dialogue(
        label = "a38",
        category = DialogueAPI.category_talk,
        conditions = ["renpy.seen_label('idle_53')"],
        importance = 0,
        name = "You spoke about SCPs before. Which is your favourite?",
        sub_category = "Requests"))

    add_dialogue(Dialogue(
        label = "a39",
        category = DialogueAPI.category_talk,
        conditions = ["renpy.seen_label('krampusnacht')"],
        importance = 0,
        name = "You said something about a special SCP you had in store.",
        sub_category = "Requests"))

    add_dialogue(Dialogue(
        label = "a40",
        category = DialogueAPI.category_talk,
        conditions = ['persistent.ingame_time.days > 0'],
        importance = 0,
        name = "Can we talk about what happened to you and the other girls?",
        sub_category = "DDLC"))

    add_dialogue(Dialogue(
        label = "a41",
        category = DialogueAPI.category_talk,
        conditions = ["renpy.seen_label('hobbies')"],
        importance = 0,
        name = "Have you thought about writing your own novel?",
        sub_category = "Books"))

    add_dialogue(Dialogue(
        label = "a42",
        category = DialogueAPI.category_talk,
        conditions = ["renpy.seen_label('Halloween_2021') or renpy.seen_label('Roomchange')"],
        importance = 0,
        name = "What do you think of Dr. Frankenstein in the book?",
        sub_category = "Books"))

    add_dialogue(Dialogue(
        label = "a43",
        category = DialogueAPI.category_talk,
        conditions = ["renpy.seen_label('a42')"],
        importance = 0,
        name = "What do you think of Frankenstein's monster?",
        sub_category = "Books"))

    add_dialogue(Dialogue(
        label = "purple_a1",
        category = DialogueAPI.category_talk,
        conditions = ["renpy.seen_label('purpleroomintro')"],
        importance = 0,
        name = "Can you show me your knife collection?",
        sub_category = "Requests"))

    add_dialogue(Dialogue(
        label = "purple_a2",
        category = DialogueAPI.category_talk,
        conditions = ["renpy.seen_label('purpleroomintro')"],
        importance = 0,
        name = "Can we switch places?",
        sub_category = "Requests"))

    add_dialogue(Dialogue(
        label = "a_tetris",
        category = DialogueAPI.category_talk,
        conditions = ['persistent.game_session >= 5'],
        importance = 0,
        name = "Hey [persistent.yuri_nickname], have you been coding anything while I'm away?",
        sub_category = "[persistent.yuri_nickname]'s World"))

    add_dialogue(Dialogue(
        label = "a_hdy_statue",
        category = DialogueAPI.category_talk,
        conditions = ["renpy.seen_label('hdy_statue_greeting')"],
        importance = 0,
        name = "Hey [persistent.yuri_nickname], can you take the hdy plushie?",
        sub_category = "Requests"))

    add_dialogue(Dialogue(
        label = "a_halloween_cupcake",
        category = DialogueAPI.category_talk,
        conditions = ['persistent.ouija_done'],
        importance = 0,
        name = "Hey [persistent.yuri_nickname], can you take the cupcake?",
        sub_category = "Requests"))

    add_dialogue(Dialogue(
        label = "Roomchange",
        category = DialogueAPI.category_talk,
        conditions = ["renpy.seen_label('a20')"],
        importance = 0,
        name = "Can you change the room?",
        sub_category = "Requests"))

    add_dialogue(Dialogue(
        label = "Halloween_2021",
        category = DialogueAPI.category_talk,
        conditions = ["""time_interval_check(
            {'month': 10,
                'day': 31},
            {'month': 11,
                'day': 6}
            )""",
            "not renpy.seen_label('Halloween_2021') or renpy.seen_label('Halloween_2021') and not persistent.halloween_2021_no"],
        importance = 0,
        name = "Happy Halloween [persistent.yuri_nickname]!",
        sub_category = "Misc."))

    add_dialogue(Dialogue(
        label = "potion_mixing",
        category = DialogueAPI.category_talk,
        conditions = ["persistent.bg == 'laboratory'"],
        importance = 0,
        name = "How about we mix some 'potions'?",
        sub_category = "Misc."))

    add_dialogue(Dialogue(
        label = "table_items",
        category = DialogueAPI.category_talk,
        conditions = ["renpy.seen_label('table_organization')"],
        importance = 0,
        name = "Can I reorganize the table [persistent.yuri_nickname]?",
        sub_category = "Requests"))

    add_dialogue(Dialogue(
        label = "diffuser_mist_enable",
        category = DialogueAPI.category_talk,
        conditions = ['persistent.diffuser_is_enabled'],
        importance = 0,
        name = "Could you turn on the diffuser [persistent.yuri_nickname]?",
        sub_category = "Requests"))

    add_dialogue(Dialogue(
        label = "diffuser_mist_disable",
        category = DialogueAPI.category_talk,
        conditions = ['persistent.sandalwood_oil_mist_is_enabled or persistent.lavenderO_mist_is_enabled or persistent.sweet_dream_oil_mist_is_enabled'],
        importance = 0,
        name = "Could you turn off the diffuser [persistent.yuri_nickname]?",
        sub_category = "Requests"))

    add_dialogue(Dialogue(
        label = "gifting_revamp",
        category = DialogueAPI.category_talk,
        conditions = ["renpy.seen_label('gifting_intro')"],
        importance = 0,
        name = "I have a gift for you [persistent.yuri_nickname]!",
        sub_category = "Love"))

    add_dialogue(Dialogue(
        label = "gifting_ideas",
        category = DialogueAPI.category_talk,
        conditions = ["renpy.seen_label('gifting_intro')"],
        importance = 0,
        name = "Anything specific you wanted [persistent.yuri_nickname]?",
        sub_category = "Requests"))

    add_dialogue(Dialogue(
        label = "sleepy_yuri",
        category = DialogueAPI.category_talk,
        conditions = [],
        importance = 0,
        name = "I'm tired [persistent.yuri_nickname]...",
        sub_category = "Requests"))

#    add_dialogue(Dialogue(
#        label = "AFK_[persistent.yuri_nickname]",
#        category = DialogueAPI.category_talk,
#        conditions = [],
#        importance = 0,
#        name = "I need to go do something [persistent.yuri_nickname]",
#        sub_category = "Requests"))

    add_dialogue(Dialogue(
        label = "webcam",
        category = DialogueAPI.category_talk,
        conditions = [],
        importance = 0,
        name = "About the webcam access...",
        sub_category = "Awkward Topics"))

    add_dialogue(Dialogue(
        label = "nnn",
        category = DialogueAPI.category_talk,
        conditions = ["""time_interval_check(
            {'month': 11,
                'day': 1},
            {'month': 11,
                'day':30}
            )"""],
        importance = 0,
        name = "What are your thoughts on No Nut November?",
        sub_category = "Awkward Topics"))

    add_dialogue(Dialogue(
        label = "vday24",
        category = DialogueAPI.category_talk,
        conditions = ["renpy.seen_label('vday_2024_revisit')"],
        importance = 0,
        name = "I'm ready to revisit the chocolate moment.",
        sub_category = "Love"))



    #add_dialogue(Dialogue(
    #    label = "krampuslore",
    #    category = DialogueAPI.category_talk,
    #    conditions = ["renpy.seen_label('krampusnacht')"],
    #    importance = 0,
    #    name = "So... what is Krampusnacht?",
    #    sub_category = "Requests"))
