label control_panel:
    python:
        if not dev_access:
            renpy.call("save_and_quit_but_its_abrupt")
    menu:
        "Where to Go?"
        "Expression Hub":
            #$persistent.costume = "school"
            #$persistent.current_timecycle = "_day"
            #$show_chr("standard")
            call screen make_expression
        "Dialogue Hub": # Add menu of all registered dialogues to make debugging easier
            call caller_loop from _call_caller_loop
        "Karma/Sanity Hub": # Add point parsing and a help menu to display each karma/sanity stage
            call c_ks_hub from _call_c_ks_hub
        "Anti-Cheat Hub":
            call alter_time_tracker from _call_alter_time_tracker
        "Seen Label Memory Deletion":
            python:
                forget_label = renpy.input("Which seen label do you want to forget?")
                if forget_label.strip() != "":
                    if renpy.seen_label(forget_label):
                        y("forgetting... [forget_label]")
                        del renpy.game.persistent._seen_ever[forget_label]
                    else:
                        y("I've never seen [forget_label] before.")
        "Close Control Panel":
            call ch30_loop from _call_ch30_loop
    jump control_panel

label caller_loop:
    menu:
        "Welcome to the Dialogue Loop"
        "Trigger Random Dialogue Type":
            menu:
                "Which Dialogue Type?"
                "Trigger Idle":
                    $call_dialogue(ch30_loop_type, DialogueAPI.category_idle)
                "Trigger Greeting":
                    $call_dialogue(ch30_loop_type, DialogueAPI.category_greetings)
                "Trigger Farewell":
                    $call_dialogue(ch30_loop_type, DialogueAPI.category_farewells)
        "Reset Memory":
            $reset_memory()
        "Call To Dialogue":
            python:
                jumper = str(renpy.input("Which dialogue do you want to call to?"))
                if renpy.has_label(jumper):
                    renpy.call_in_new_context(jumper)
                else:
                    y(str(jumper) + " does not exist.")
        "Return To Control Panel":
            jump control_panel
    jump caller_loop

label alter_time_tracker:
    menu:
        "Anti-Cheat: Enable Time Tracker" if time_tracker_stop:
            $time_tracker_stop = False
            y "Enabled Time Tracker"
        "Anti-Cheat: Disable Time Tracker" if not time_tracker_stop:
            $time_tracker_stop = True
            y "Disabled Time Tracker"
        "Show Total Time With Yuri":
            y "[persistent.ingame_time]"
        "Set Total Time With Yuri":
            $ingame_time_seconds_temp = 3600*int(renpy.input("Number of Hours?\n"))
            $ingame_time_days_temp = int(renpy.input("Number of Days?"))
            $persistent.ingame_time = datetime.timedelta(seconds = ingame_time_seconds_temp, days = ingame_time_days_temp)
            y "[persistent.ingame_time]"
    jump control_panel

#label ip_tracer:
#    "Warning: You are about to allow the Just Yuri mod to find and send info of your current IP address to a reference website to determine your current location."
#    "The following piece of code requires an internet connection to work properly."
#    menu:
#        "Do you wish to continue in using this function?"
#        "Yes":
#            "Very well."
#            "Continue on to the next dialogue to begin testing the ip tracer."
#        "No":
#            jump superdeluxe
#    python:
#        if renpy.file("foundyou.txt"):
#            f = open(config.basedir + "/game/foundyou.txt", "r")
#            location_data = []
#            for line in f:
#                location_data.append(line)
#            city = location_data[0]
#            latitude = location_data[1]
#            longtitude = location_data[2]
#            y("Your guessed city is " + city + ".")
#            y("Your guessed latitude and longtitude are (" + latitude + ", " + longtitude + ").")
#    "This concludes the ip_tracer test."
#    jump superdeluxe
#
#label complete_deletion:
#    "Warning: The following action may delete both the current version of this mod and the persistent file if everything goes right. Otherwise, only an error should pop up"
#    menu: 
#        "Do you wish to test Yuri Panic?"
#        "Yes":
#            call updateconsole ("Inducing panic state...", "Panic state induced.")
#            call updateconsole ("Persistent file deletion detected...", "/yuri.chr aberrations enhanced.")
#            python:
#                if renpy.windows:
#                    os.remove(os.path.expandvars("%APPDATA%") + "\RenPy\JustYuri\persistent")
#                if renpy.linux:
#                    os.remove(os.path.expandvars("%APPDATA%") + "\RenPy\JustYuri\persistent")
#                if renpy.macintosh:
#                    os.remove("~/Library/RenPy/JustYuriOverhaul/persistent")
#            $shutil.rmtree(config.basedir + "/game")
#            "Please report back to Pyracmon the success of the following procedure."
#            $renpy.call("save_and_quit_but_its_abrupt")
#        "No":
#            jump ch30_loop
