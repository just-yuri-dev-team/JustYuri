label c_ks_hub:
    menu:
        "Karma = [persistent.karma_points], Sanity: [persistent.sanity_points]"
        "Change Karma Points":
            call c_change_karma from _call_c_change_karma
        "Change Karma Level":
            call c_change_karma_lvl from _call_c_change_karma_lvl
        "Change Sanity Points":
            call c_change_sanity from _call_c_change_sanity
        "Change Sanity Level":
            call c_change_sanity_lvl from _call_c_change_sanity_lvl
        "Back":
            jump control_panel

label c_change_karma:
    python:
        amount = renpy.input("(Current: [persistent.karma_points]) Enter karma points in the range of -100 to 100:")
        try:
            amount = int(amount)
            amount = ks_limiter(amount)
            renpy.say(None, "Are you sure you want to set karma from [persistent.karma_points] to [amount]?", interact=False)
            if renpy.display_menu([("Yes", 1),("No", 0)]) == 1:
                persistent.karma_points = amount
        except ValueError:
            "Invalid input. Returning to menu..."
    jump c_ks_hub

label c_change_karma_lvl:
    python:
        level = point_to_lvl(persistent.karma_points)
        amount = renpy.input("(Current: [level]) Enter karma level in the range of 1 to 5:")
        try:
            amount = int(amount)
            renpy.say(None, "Are you sure you want to set the karma level from [level] to [amount]?", interact=False)
            if renpy.display_menu([("Yes", 1),("No", 0)]) == 1:
                persistent.karma_points = lvl_to_point(amount)
        except ValueError:
            "Invalid input. Returning to menu..."
    jump c_ks_hub

label c_change_sanity:
    python:
        amount = renpy.input("(Current: [persistent.sanity_points]) Enter sanity points in the range of -100 to 100:")
        try:
            amount = int(amount)
            amount = ks_limiter(amount)
            renpy.say(None, "Are you sure you want to set sanity from [persistent.sanity_points] to [amount]?", interact=False)
            if renpy.display_menu([("Yes", 1),("No", 0)]) == 1:
                persistent.sanity_points = amount
        except ValueError:
            "Invalid input. Returning to menu..."
    jump c_ks_hub

label c_change_sanity_lvl:
    python:
        level = point_to_lvl(persistent.sanity_points)
        amount = renpy.input("(Current: [level]) Enter sanity level in the range of 1 to 5:")
        try:
            amount = int(amount)
            renpy.say(None, "Are you sure you want to set the sanity level from [level] to [amount]?", interact=False)
            if renpy.display_menu([("Yes", 1),("No", 0)]) == 1:
                persistent.sanity_points = lvl_to_point(amount)
        except ValueError:
            "Invalid input. Returning to menu..."
    jump c_ks_hub