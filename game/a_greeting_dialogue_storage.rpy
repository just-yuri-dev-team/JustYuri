####
#GREETINGS
####
#Characterized by them automatically playing at startups of the game
init -3 python:
    add_dialogue(Dialogue(
        label = "TimeCheat1",
        category = DialogueAPI.category_greetings,
        conditions = ["time_tracker_start()", "not renpy.seen_label('TimeCheat3')", "not renpy.seen_label('TimeCheat2')", "not renpy.seen_label('TimeCheat1')"],
        name = "None",
        sub_category = None))

    add_dialogue(Dialogue(
        label = "TimeCheat2",
        category = DialogueAPI.category_greetings,
        conditions = ["time_tracker_start()", "not renpy.seen_label('TimeCheat3')", "not renpy.seen_label('TimeCheat2')", "renpy.seen_label('TimeCheat1')"],
        name = "None",
        sub_category = None))

    add_dialogue(Dialogue(
        label = "TimeCheat3",
        category = DialogueAPI.category_greetings,
        conditions = ["time_tracker_start()", "not renpy.seen_label('TimeCheat3')", "renpy.seen_label('TimeCheat2')", "renpy.seen_label('TimeCheat1')"],
        name = "None",
        sub_category = None))

    add_dialogue(Dialogue(
        label = "TimeCheat_error",
        category = DialogueAPI.category_greetings,
        conditions = ["time_tracker_start()", "renpy.seen_label('TimeCheat3')", "renpy.seen_label('TimeCheat2')", "renpy.seen_label('TimeCheat1')"],
        name = "None",
        sub_category = None))

    add_dialogue(Dialogue(
        label = "ch30_reload_0",
        category = DialogueAPI.category_greetings,
        conditions = ['time_tracker_start() == False', 'persistent.game_session == 1'],
        importance = 0,
        name = "None",
        sub_category = None))

    add_dialogue(Dialogue(
        label = "ch30_reload_1",
        category = DialogueAPI.category_greetings,
        conditions = ['time_tracker_start() == False', 'persistent.game_session == 2'],
        importance = 0,
        name = "None",
        sub_category = None))

    add_dialogue(Dialogue(
        label = "ch30_reload_2",
        category = DialogueAPI.category_greetings,
        conditions = ['time_tracker_start() == False', 'persistent.game_session == 3'],
        importance = 0,
        name = "None",
        sub_category = None))

    add_dialogue(Dialogue(
        label = "ch30_reload_3",
        category = DialogueAPI.category_greetings,
        conditions = ['time_tracker_start() == False', 'persistent.game_session == 4'],
        importance = 0,
        name = "None",
        sub_category = None))

    add_dialogue(Dialogue(
        label = "featuregreetings",
        category = DialogueAPI.category_greetings,
        conditions = ['time_tracker_start() == False', 'persistent.game_session == 5 or persistent.game_session == 6'],
        importance = 0,
        name = "None",
        sub_category = None))

    add_dialogue(Dialogue(
        label = "ch30_reload_4",
        category = DialogueAPI.category_greetings,
        conditions = ['time_tracker_start() == False', 'persistent.game_session >= 8'],
        importance = 0,
        name = "None",
        sub_category = None))

    add_dialogue(Dialogue(
        label = "highkarinsrestart",
        category = DialogueAPI.category_greetings,
        conditions = ['time_tracker_start() == False', "check_memory('complements', 'highkarinsrestart')"],
        importance = 0,
        name = "None",
        sub_category = None))

    add_dialogue(Dialogue(
        label = "patheticcry",
        category = DialogueAPI.category_greetings,
        conditions = ['time_tracker_start() == False', "check_memory('complements', 'patheticcry')"],
        importance = 2,
        name = "None",
        sub_category = None))

    add_dialogue(Dialogue(
        label = "hdy_statue_greeting",
        category = DialogueAPI.category_greetings,
        conditions = ['time_tracker_start() == False', "not renpy.seen_label('hdy_statue_greeting')", "renpy.seen_label('hdy_has_been_seen')"],
        importance = 0,
        name = "None",
        sub_category = None))

    add_dialogue(Dialogue(
        label = "intro_mods",
        category = DialogueAPI.category_greetings,
        conditions = ['time_tracker_start() == False', "renpy.seen_label('ch30_intro2')", "not renpy.seen_label('startup_mods')", 'persistent.game_session >= 7'],
        name = "None",
        sub_category = None))

    add_dialogue(Dialogue(
        label = "purpleroomintro",
        category = DialogueAPI.category_greetings,
        conditions = ["time_tracker_start() == False", "persistent.purpleroom", "renpy.seen_label('idle_30')", "karma_lvl()=5", "persistent.lovecheck", "persistent.game_session >= 20"],
        importance = 0,
        name = "None",
        sub_category = None))

