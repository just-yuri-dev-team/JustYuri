####
#FAREWELLS
####
#Characterized by them automatically playing at ends of game
init -3 python:
    add_dialogue(Dialogue(
        label = "farewell_1",
        category = DialogueAPI.category_goodbye,
        conditions = [],
        importance = 0,
        name = "Goodbye, [persistent.yuri_nickname]!",
        sub_category = None))

    add_dialogue(Dialogue(
        label = "farewell_2",
        category = DialogueAPI.category_goodbye,
        conditions = [],
        importance = 0,
        name = "Sorry, gotta go...",
        sub_category = None))

    add_dialogue(Dialogue(
        label = "farewell_3",
        category = DialogueAPI.category_goodbye,
        conditions = [],
        importance = 0,
        name = "I'll see you later, [persistent.yuri_nickname].",
        sub_category = None))

    add_dialogue(Dialogue(
        label = "farewell_4",
        category = DialogueAPI.category_goodbye,
        conditions = [],
        importance = 0,
        name = "Bye, [persistent.yuri_nickname], I'll miss you!",
        sub_category = None))

    add_dialogue(Dialogue(
        label = "farewell_5",
        category = DialogueAPI.category_goodbye,
        conditions = [],
        importance = 0,
        name = "Sorry I can't stay. I love you!",
        sub_category = None))

    add_dialogue(Dialogue(
        label = "farewell_6",
        category = DialogueAPI.category_goodbye,
        conditions = ['sanity == 2'],
        importance = 0,
        name = "Oh, hey, look at the time, this has been an awesome date!",
        sub_category = None))

    add_dialogue(Dialogue(
        label = "farewell_7",
        category = DialogueAPI.category_goodbye,
        conditions = ['karma_lvl() == 2 or karma_lvl() == 1'],
        importance = 0,
        name = "Oh, whoops, someone's calling me, gotta run!",
        sub_category = None))

    add_dialogue(Dialogue(
        label = "farewell_8",
        category = DialogueAPI.category_goodbye,
        conditions = ['sanity == 2'],
        importance = 0,
        name = "I have food... in the oven so...",
        sub_category = None))

    add_dialogue(Dialogue(
        label = "farewell_9",
        category = DialogueAPI.category_goodbye,
        conditions = ['sanity_lvl() <= 2'],
        importance = 0,
        name = "I, uh, gotta go...",
        sub_category = None))

#missing farewell_9

    add_dialogue(Dialogue(
        label = "farewell_10",
        category = DialogueAPI.category_goodbye,
        conditions = ['sanity_lvl() == 2'],
        importance = 0,
        name = "I'm just going to... close the game now, okay?",
        sub_category = None))

    add_dialogue(Dialogue(
        label = "farewell_11",
        category = DialogueAPI.category_goodbye,
        conditions = ['karma_lvl() >= 4'],
        importance = 0,
        name = "So long, farewell!",
        sub_category = None))

    add_dialogue(Dialogue(
        label = "farewell_12",
        category = DialogueAPI.category_goodbye,
        conditions = ['karma_lvl() >= 4'],
        importance = 0,
        name = "I have to go. I already miss you!",
        sub_category = None))

    add_dialogue(Dialogue(
        label = "farewell_13",
        category = DialogueAPI.category_goodbye,
        conditions = [],
        importance = 0,
        name = "I have to go now... I'll talk to you later, alright?",
        sub_category = None))

    add_dialogue(Dialogue(
        label = "farewell_14",
        category = DialogueAPI.category_goodbye,
        conditions = [],
        importance = 0,
        name = "See you later!",
        sub_category = None))


    add_dialogue(Dialogue(
        label = "farewell_15",
        category = DialogueAPI.category_goodbye,
        conditions = [],
        importance = 0,
        name = "I hate having to put you through this, but it looks like it's time to say goodbye once again.",
        sub_category = None))

    add_dialogue(Dialogue(
        label = "farewell_16",
        category = DialogueAPI.category_goodbye,
        conditions = [],
        importance = 0,
        name = "I have to go now, my love.",
        sub_category = None))

    add_dialogue(Dialogue(
        label = "farewell_17",
        category = DialogueAPI.category_goodbye,
        conditions = [],
        importance = 0,
        name = "Whatever happens, just remember that there is someone who loves you no matter what.",
        sub_category = None))