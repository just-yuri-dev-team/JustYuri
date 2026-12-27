default persistent.enable_discord_rpc = True

init 0 python:
    from pypresence import Presence

    client_id = '1322302098385276988'
    RPC = Presence(client_id)
    connected = False
    presence_details = None
    presence_large_image = None
    presence_large_text = None
    presence_small_image = None
    presence_icon = None
    presence_start_time = int(time.time())

    def connect_to_discord():
        global connected
        try:
            RPC.connect()
            connected = True
            print_debug("Discord RPC Connected") #Debug message
        except Exception as e:
            print_debug(f"Failed to connect to Discord: {e}") #Debug message
            connected = False
    
    def update_presence(details = None, large_image = "icon_large", large_text = None, small_image = None, small_text = None):
        global connected, presence_details, presence_large_image, presence_large_text, presence_small_image, presence_small_text
        if connected:
            if persistent.enable_discord_rpc:
                if presence_details != details or presence_large_image != large_image or presence_large_text != large_text or presence_small_image != small_image or presence_small_text != small_text:
                    presence_details = details
                    presence_large_image = large_image
                    presence_large_text = large_text
                    presence_small_image = small_image
                    presence_small_text = small_text

                if details == None:
                    if persistent.lovecheck:
                        details = "Spending time with " + ("his" if persistent.male else "their" if persistent.gender_other else "her") + " " + (persistent.yuri_nickname if persistent.yuri_nickname else "Yuri")
                    else:
                        details = "Spending time with " + (persistent.yuri_nickname if persistent.yuri_nickname else "Yuri")
                try:
                    RPC.update(details=details, large_image=large_image, large_text=large_text, small_image=small_image, small_text=small_text, start=presence_start_time)
                    print_debug("Updating discord presence")
                except Exception as e:
                    print_debug(f"Failed to update presence: {e}")
                    connected = False # We probably lost connection, set to false
            else:
                try:
                    RPC.clear()
                    print_debug("Disabling discord presence")
                except Exception as e:
                    print_debug(f"Failed to update presence: {e}")
                    connected = False
        else:
            connect_to_discord()
            

    connect_to_discord()
    update_presence(details="Launching Just Yuri...")
        