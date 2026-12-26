####
# EVENTS
####
# Characterized by having very specific time-locked restrictions.
init -3 python:
    


    add_dialogue(Dialogue(
        label = "birthdaycake_2020_late",
        category = DialogueAPI.category_talk,
        conditions = ["""time_interval_check(
            {'month': 12,
                'day': 10},
            {'month': 12,
                'day': 31}
            )""",
            "not renpy.seen_label('birthdaycake_2020_late')"],
        importance = 0,
        name = "Happy Birthday, [persistent.yuri_nickname]! Sorry for celebrating so late...",
        sub_category = "Requests"))

    add_dialogue(Dialogue(
        label = "birthday_gift_2021",
        category = DialogueAPI.category_talk,
        conditions = ["""time_interval_check(
            {'month': 12,
                'day': 10},
            {'month': 12,
                'day':20}
            )"""],
        importance = 0,
        name = "I have a gift for you [persistent.yuri_nickname]!",
        sub_category = "Misc."))

    add_dialogue(Dialogue(
        label = "vday_choco_date_request",
        category = DialogueAPI.category_talk,
        conditions = ["""time_interval_check(
            {'month': 2,
                'day': 13},
            {'month': 2,
                'day': 20}
            )""",
            "renpy.seen_label('valentines')",
            "karma_lvl()>3"],
        importance = 0,
        name = "Anything special planned today, [persistent.yuri_nickname]?",
        sub_category = "Love"))
    add_dialogue(Dialogue(
        label = "valentines",
        category = DialogueAPI.category_talk,
        conditions = ["""time_interval_check(
            {'month': 2,
                'day': 13},
            {'month': 2,
                'day': 20}
            )""",
            "not renpy.seen_label('valentines')"],
        importance = 0,
        name = "Anything special planned today, [persistent.yuri_nickname]?",
        sub_category = "Love"))


    ########
    #THE FOLLOWING ARE JUST TROUBLESHOOTING time_module.py
    ########

#pass as of 23/12/26, beta 1.10.5
    def check1():
        hello = time_interval_check(
            {'month': persistent.bday_month,
                'day': persistent.bday_day},
            time_shift(
                {'month': persistent.bday_month,
                    'day': persistent.bday_day},
                {'day':1})
            )
        print_debug(hello)

    def check():
        hello = time_interval_check(
            time_shift(
                {'month': persistent.bday_month,
                    'day': persistent.bday_day},
                {'week':-4}) ,
            time_shift(
                {'month': persistent.bday_month,
                    'day': persistent.bday_day},
                {'day':2})
            )
        print_debug(hello)

#pass as of 23/12/26, beta 1.10.5
    def check2():
        hello = time_interval_check(
            {'month': 12,
                'day': 20},
            #{'month': 1,  ###NEVER DO A LATER DATE THAT EXISTS BEFORE THE CURRENT ONE. Better form is starting date + time_shift
            #    'day': 20}
            time_shift(
                {'month': 12,
                    'day': 20},
                {'week': 2})
            )
        print_debug(hello)

    ##Greeting events

    add_dialogue(Dialogue(
        label = "new_year_2021",
        category = DialogueAPI.category_greetings,
        conditions = ["""time_interval_check(
            {'month': 12,
                'day': 22},
            time_shift(
                {'month': 12,
                    'day': 23},
                {'day':5})
            )""",
            "not renpy.seen_label('new_year_2021')"],
        importance = 3,
        name = "None",
        sub_category = "Event"))

    add_dialogue(Dialogue(
        label = "birthday_chocolate",
        category = DialogueAPI.category_greetings,
        conditions = ["""time_interval_check(
            time_shift(
                {'month': persistent.bday_month,
                    'day': persistent.bday_day},
                {'week':-2}) ,
            time_shift(
                {'month': persistent.bday_month,
                    'day': persistent.bday_day},
                {'day':-4})
            )""",
            "not renpy.seen_label('birthday_chocolate')"
            ],
        importance = 15,
        name = "None",
        sub_category = "Event"))
    add_dialogue(Dialogue(
        label = "birthday_greeting_text",
        category = DialogueAPI.category_greetings,
        conditions = ["""time_interval_check(
            {'month': persistent.bday_month,
                'day': persistent.bday_day},
            time_shift(
                {'month': persistent.bday_month,
                    'day': persistent.bday_day},
                {'day':1})
            )"""],
        importance = 15,
        name = "None",
        sub_category = "Event"))

    add_dialogue(Dialogue(
        label = "a26_prelude",
        category = DialogueAPI.category_greetings,
        conditions = ["not renpy.seen_label('a26')", "persistent.lovecheck", "karma_lvl() > 3 and sanity_lvl() > 3",], #add requirement for 3 weeks of time
        importance = 8,
        name = "None",
        sub_category = "Event"))

    add_dialogue(Dialogue(
        label = "vday_2024_revisit",
        category = DialogueAPI.category_greetings,
        conditions = ["""time_interval_check(
            {'month': 2,
                'day': 13},
            time_shift(
                {'month': 2,
                    'day': 13},
                {'day':6})
            )""",
            "renpy.seen_label('a9')"],
        importance = 0,
        name = "None",
        sub_category = "Event"))
        
    add_dialogue(Dialogue(
        label = "krampusnacht",
        category = DialogueAPI.category_greetings,
        conditions = ["""time_interval_check(
            {'month': 12,
                'day': 5},
            {'month': 12,
                'day': 31}
            )""",
            "not renpy.seen_label('krampusnacht')"],
        importance = 3,
        name = "None",
        sub_category = "Event"))
