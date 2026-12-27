# Version - 1.10.6-h1
### Fixes
- Fixed submods crashing when duplicate labels are found between them
- Fixed a crash found in the "Ask A Question" that occurs when a name or sub-category is not present for a dialogue
- Fixed idles not playing because of the frequency option being reversed
- Fixed idle frequency bar being reversed
- Fixed celebrations (yippee!.mp3)
- Fixed crash relating to the end of a chess game

# --------------------------------------------------------------------------------------------------------------- #

# Version - 1.10.6
### Additions
- Added a proper crash for when DDLC fails file integrity checks

### Fixes
- Fixed greetings playing when Yuri is idle
- Fixed crash when a dialogue cannot be found for idles
- When forcing the game to close during a date that gives her a custom outfit, the game will no longer crash upon reload.
- Temporarily patched the redroses dialogue to show the LKHS dialogue when Yuri is in the neutral state
- Fixed submods crashing the game when any rpy files are included
- Fixed crash that occurs when no dialogue options are available
- Fixed crash that occurs when a dialogue options does not provide a name

# --------------------------------------------------------------------------------------------------------------- #

# Version - 1.10.5
### Additions
- Re-Added automatic submod generation when an empty folder is present
- Added an option to enable Discord Rich Presence

### Changes
- Changed the executable name from JustYuri.exe to DDLC.exe
- The diffuser now disables itself when being removed from the table
- Cleared unecessary console logging when dev mode is disabled
- Discord now only shows "His/Her Yuri" when love is present

### Removals
- Removed the _placeholder submod template in favor of auto-generating templates
- Removed the docs folder from the automatic submod generator

### Fixes
- Fixed crash when Bunny Origami is removed from Yuri's table
- Fixed sleeping sprite crashing when Yuri is wearing her "Valentine's Dress"
- Fixed Yuri's "Racoon Ears" and some other head acessories crashing the game when she is hugging the player
- Temporarily fixed rare crash when the "Folklore and Myths" idle plays
- Fixed idle dialogues not playing
- Fixed yuri.chr detection system to properly detect her chr file even if the file extension was changed
- Yuri will no longer be deleted if her yuri.chr file extension is changed
- Fixed Yuri's sitting sprite sometimes appearing when she is sleeping
- Fixed Yuri not showing up in any dates when wearing anything but her sweater or default outfit
- Fixed "Wake Up Yuri" button not showing up when she is sleeping
- Fixed potential issue with the blackrose gift randomly granting various origami gifts instead
- Fixed issue with some gifts not being available to be removed from Yuri's table
- Fixed issue with diffuser not being able to be removed when mist was enabled
- Fixed grammar errors in the roleplayer idle involving the use of "It's" and "For"
- Fixed devmode not activating correctly when one mod disables it while another enables it
- Fixed Just Yuri music not playing in the game
- Fixed chess crashing the game upon win or loss
- Fixed time based events (like birthdays) not appearing or causing bugs
- Reduced the amount of logs outputted to the console to improve performance

### Submod API - Version 1.0.0 Changes
- Added dialogue category constants to make choosing a category easier
- Removed hide_yuri_sit and hide_yuri_sleep in favor of an id named yuri_gui_id
  - 0: Nothing
  - 1: Yuri Sit Sprite
  - 2: Yuri Sleep Sprite
- Added an experimental sprite system that allows basic outfits to be registered
```
The sprite api is our solution to spritepacks, but more. Just Yuri will now search through each submod to find a folder called "sprites".
By default, any sprites placed in this folder will be automatically registered and even configured based on the metadata you provide.
In the sprites folder, create a new folder and give it a unique name. From there, prefix the name with the sprite type. Currently, only
one sprite type exists: outfit_
Other planned sprite types are: accessory_, expression_, and hair_

From within that folder, you may organize the images any way you see fit. What matters is the name of the file. Each sprite type
will have many available sprite parts you can name the images after to fit portions of the sprite suffixed by the time of day.

Here is a list of images that need to be provided:
- downarm_both_arms_0
- downarm_both_arms_1
- downarm_both_arms_2
- downarm_both_arms_3
- downarm_both_arms_4
- downarm_left_0
- downarm_left_1
- downarm_left_2
- downarm_left_3
- downarm_left_4
- downarm_left_5
- downarm_left_6
- downarm_left_7
- downarm_left_8
- downarm_left_9
- downarm_left_10
- downarm_left_11
- downarm_left_12
- downarm_left_13
- downarm_left_14
- downarm_right_0
- downarm_right_1
- downarm_right_2
- downarm_right_3
- downarm_right_4
- downarm_right_5
- downarm_right_6
- downarm_right_7
- downarm_right_8
- downarm_right_9
- downarm_right_10
- downarm_right_11
- downarm_right_12
- downarm_right_13
- downarm_right_14
- uparm_left_0
- uparm_right_0
- torso
- prehug
- hug
- lewdhug
- yuri_sleepy
- yuri_resting
- yuri_kiss

Here is an example. The folder structure for the outfit "black_sweater" looks like this:
 - sprites
   - outfit_black_sweater
     -> downarm_both_arms_0_day.png
     -> downarm_both_arms_0_night.png
     -> downarm_both_arms_0_sunrise.png
     -> downarm_both_arms_0_sunset.png
     -> downarm_both_arms_0_space.png
     -> torso_day.png
     -> torso_night.png
     -> torso_sunrise.png
     -> torso_sunset.png
     -> torso_space.png
     ...

In the game, the outfit id will be black_sweater.

If you wish to modify the id, name, or any other properties of this sprite, you may add a metadata.json file in the base directory of the sprite.

From there, you may provide the following properties:
  - id: The id of the outfit
  - name: The display name of the outfit
  - conditions: A string or list of strings containing python code that should return true if this outfit can be worn
  - dependencies (Not Implemented): A string or list of strings containing the ids of sprites that need to be present for this to be accessable 
  - incompatible (Not Implemented): A string or list of strings containing the ids of sprites that cannot be present for this to be accessable
  - intro_label (Not Implemented): The label that will play when the player selects this outfit
  - label (Not Implemented): The label that will play while Yuri changes into this outfit
  - outro_label (Not Implemented): The label that will play after Yuri wears this outfit
  - description (Not Implemented): A string that explains anything about this outfit. This will be used in a future update
  - colorable (Not Implemented): A boolean that determines if this outfit can be colored by the ingame color picker.
```
- Custom outfit ids are found in YuriSpriteObject.outfits