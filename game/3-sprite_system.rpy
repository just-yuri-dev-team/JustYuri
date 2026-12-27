#==================================================#
#  Just Yuri Mod - Sprite System
#==================================================#
#  This file is responsible for managing sprites
#  for this mod. This includes auto-loading sprites
#  from submods and such
#  
#==================================================#

init -998 python:
    class SpriteAPI:
        sprites = {}

        # Outfit metadata template
        metadata_template = {
            "id": "unknown:unknown",  # The id of the outfit
            "name": "Unknown",  # The display name of the outfit
            "conditions": None,  # Python expression that determines if this can show up
            "dependencies": [],  # What sprite ids are required to wear this outfit
            "incompatible": [],  # What sprite ids are incompatible with this outfit
            "intro_label": None,  # The label that will play before Yuri wears this outfit
            "label": None,  # The label that plays when she is changing into the outfit
            "outro_label": None,  # The label that will play after Yuri wears this outfit
            "description": None,  # An ingame description of the outfit. Not implemented yet
            "colorable": False  # Whether this outfit has color mask layers. Not implemented yet
        }

        @staticmethod
        def register_sprite(sprite):
            if sprite is None:
                print_error("Sprite registered was null")
                return False

            if not isinstance(sprite, SpriteObject):
                print_error("Sprite registered was not a SpriteObject")
                return False

            if sprite.id is None:
                print_error("Sprite does not have an id defined")
                return False

            if sprite.types is None:
                print_error("Sprite does not have sprite types defined")
                return False

            print_debug(f"Registered new sprite: {sprite.id}")
            SpriteAPI.sprites[sprite.id] = sprite
            return True

    # --- Register Sprites --- #
    print_debug("Registering sprites...")
    SpriteAPI.register_sprite(YuriSit())

init -999 python:

    """Takes the name out of the path given and splits it up into three parts: Sprite Part, Outfit ID, and Timecycle Suffix"""
    def parse_sprite(name):
        return regex.match("([a-z0-9\\_\\-]+)_([a-z0-9\\_\\-]+)\\.png$", name.lower().replace(" ", "_"))
    
    """Turns the id of a sprite into a human readable name"""
    def parse_sprite_name(name):
        return name.replace("_", " ").title()

    """Searches for any folders within the sprites folder that have the correct prefix for sprite registration"""
    def sprite_search(submod, path):
        print_debug("    - Attempting to parse sprites...")
        sprite_entry = None

        for directory in os.scandir(path):
            if not os.path.isdir(directory):
                    continue

            sprite_entry = directory.name

            for sprite in SpriteAPI.sprites.values():
                for sprite_type in sprite.types:
                    if sprite_entry.startswith(f"{sprite_type}_"):
                        print_debug(f"    - Found {sprite_type}: {directory.name}")
                        sprite.register_parts(sprite_type, directory.name.removeprefix(f"{sprite_type}_"), directory, submod)
        print_debug("    - Error checking persistent file to make sure that the required costume exists...")

        #Note: This is a temporary fix that changes the outfit to school if a custom sprite was removed
        global intended_costume
        persistent.costume = intended_costume
        intended_costume = None
        if not persistent.costume in YuriSpriteObject.outfits and not persistent.costume in YuriSpriteObject.legacy_outfits:
            print_debug(f"    - {persistent.costume} does not exist. Replacing with school outfit...")
            persistent.costume = "school"


    class SpriteObject:
        id = None
        types = None

        # Used to register the parts required for a sprite to properly display
        def register_parts(self, sprite_type, sprite_id, path, submod):
            pass

        def show_code(self, expression):
            pass
    
    """A generic object that represents all of Yuri's sprites (Standing, Sitting, etc)"""
    class YuriSpriteObject(SpriteObject):
        types = ["assessory", "expression", "hair", "outfit"]
        assessories = {}; expressions = {}; hairstyles = {}; outfits = {}; legacy_outfits = {"school", "sweater", "valentines"}
        hair_parts = []; outfit_parts = []

        def get_default_metadata(self, sprite_type, sprite_id):
            metadata = SpriteAPI.metadata_template.copy()
            metadata["id"] = sprite_id
            metadata["name"] = parse_sprite_name(sprite_id)

            return metadata

        def get_metadata(self, sprite_type, sprite_id, path):
            metadata = self.get_default_metadata(sprite_type, sprite_id)
            metadata_path = os.path.join(path, "metadata.json")
            if os.path.isfile(metadata_path):
                try:
                    with open(metadata_path) as file:
                        metadata_input = json.load(file)
                        metadata["id"] = str(metadata_input.get("id", sprite_id))
                        metadata["name"] = str(metadata_input.get("name", parse_sprite_name(sprite_id)))
                        metadata["conditions"] = metadata_input.get("conditions", None)
                        metadata["dependencies"] = metadata_input.get("dependencies", [])
                        metadata["incompatible"] = metadata_input.get("incompatible", [])
                        metadata["intro_label"] = metadata_input.get("intro_label", None)
                        metadata["label"] = metadata_input.get("label", None)
                        metadata["outro_label"] = metadata_input.get("outro_label", None)
                        metadata["description"] = metadata_input.get("description", None)
                        metadata["colorable"] = metadata_input.get("colorable", False)
                    
                except Exception as e:
                    print_debug("    - Failed to load metadata.json")
                    print_error(e)

            if isinstance(metadata["conditions"], str):
                metadata["conditions"] = str(metadata["conditions"])
            elif not isinstance(metadata["conditions"], list):
                metadata["conditions"] = []
            if metadata["description"]:
                metadata["description"] = str(metadata["description"])
            if metadata["intro_label"]:
                metadata["intro_label"] = str(metadata["intro_label"])
            if metadata["label"]:
                metadata["label"] = str(metadata["label"])
            if metadata["outro_label"]:
                metadata["outro_label"] = str(metadata["outro_label"])
            if isinstance(metadata["dependencies"], str):
                metadata["dependencies"] = [metadata["dependencies"]]
            elif not isinstance(metadata["dependencies"], list):
                metadata["dependencies"] = []
            if isinstance(metadata["incompatible"], str):
                metadata["incompatible"] = [metadata["incompatible"]]
            elif not isinstance(metadata["incompatible"], list):
                metadata["incompatible"] = []
            return metadata;

        def register_parts(self, sprite_type, sprite_id, path, submod):
            if not sprite_type in self.types:
                return

            for directory in os.scandir(path):
                if os.path.isdir(directory):
                    self.register_parts(sprite_type, sprite_id, directory, submod)
                    continue

                if sprite_type == "outfit":
                    outfit = parse_sprite(directory.name)
                    if not outfit or not outfit.group(1) in self.outfit_parts:
                        continue

                    if not sprite_id in YuriSpriteObject.outfits:
                        metadata = self.get_metadata(sprite_type, sprite_id, path)
                        YuriSpriteObject.outfits[metadata["id"]] = metadata
                    sprite_part_id = f"{outfit.group(1)}_{sprite_id}_{outfit.group(2)}"

                elif sprite_type == "hair":
                    hairstyle = parse_sprite(directory.name)
                    if not hairstyle in self.hair_parts:
                        continue
                    sprite_part_id = f"{hairstyle.group(1)}_{sprite_id}_{hairstyle.group(2)}"

                else:
                    sprite_part_id = f"{path.name.lower().replace(' ', '_')}"

                
                sprite_path = os.path.relpath(directory.path, config.gamedir).replace("\\", "/")
                renpy.image(sprite_part_id, Image(sprite_path))
                valid = True
                print_debug(f"    - Resgistered part: {sprite_part_id}")

    class YuriSit(YuriSpriteObject):
        id = "yuri_sit"
        outfit_parts = ["yuri_sleepy", "yuri_kiss", "yuri_resting", "lewdhug", "prehug", "hug", "downarm_both_arms_0", "downarm_both_arms_1", "downarm_both_arms_2", "downarm_both_arms_3", "downarm_both_arms_4", "downarm_left_0", "downarm_left_1", "downarm_left_2", "downarm_left_3", "downarm_left_4", "downarm_left_5", "downarm_left_6", "downarm_left_7", "downarm_left_8", "downarm_left_9", "downarm_left_10", "downarm_left_11", "downarm_left_12", "downarm_left_13", "downarm_left_14", "downarm_right_0", "downarm_right_1", "downarm_right_2", "downarm_right_3", "downarm_right_4", "downarm_right_5", "downarm_right_6", "downarm_right_7", "downarm_right_8", "downarm_right_9", "downarm_right_10", "downarm_right_11", "downarm_right_12", "downarm_right_13", "downarm_right_14", "torso", "uparm_left_0", "uparm_right_0"]
    global intended_costume
    intended_costume = persistent.costume
    if persistent.costume is not None:
        if not persistent.costume in YuriSpriteObject.legacy_outfits:
            persistent.costume = "school"

init 1 python:
    # --- Auto Registry System --- #
    if submods.mod_count > 0:
        print_debug("Starting Sprite Registry...")
        for submod in submods.mods.values():
            print_debug(f"  - Scanning mod for sprites: {submod.id} at {str(submod.path)}")
            path = os.path.join(submod.path, "sprites")

            if not os.path.isdir(path):
                print_debug(f"    - Sprite folder does not exist; skipping...")
                continue
            
            sprite_search(submod, path)

#     class YuriSit(SpriteObject):
#         id = "yuri_sit"
#         hair = None
#         outfit = None

#         head = None
#         eyes = eyes_alpha = eyes_beta = None
#         mouth = None
#         eyebrows = None
#         head_cover_1 = head_cover_2 = None
#         torso = None
#         left_arm = None
#         left_arm_behind = False
#         right_arm = None
#         right_arm_behind = False
#         extras = {"book": None}

#         def show(self, head=None, eyes=None, eyes_alpha=None, eyes_beta=None, mouth=None, eyebrows=None, head_cover_1=None, head_cover_2=None, torso=None, left_arm=None, left_arm_behind=None, right_arm=None, right_arm_behind=None, extras=None):
#             self.head = self.head if head == None else head
#             self.eyes = self.eyes if eyes == None else eyes
#             self.eyes_alpha = self.eyes_alpha if eyes_alpha == None else eyes_alpha
#             self.eyes_beta = self.eyes_beta if eyes_beta == None else eyes_beta
#             self.mouth = self.mouth if mouth == None else mouth
#             self.eyebrows = self.eyebrows if eyebrows == None else eyebrows
#             self.head_cover_1 = self.head_cover_1 if head_cover_1 == None else head_cover_1
#             self.head_cover_2 = self.head_cover_2 if head_cover_2 == None else head_cover_2
#             self.torso = self.torso if torso == None else torso
#             self.left_arm = self.left_arm if left_arm == None else left_arm
#             self.left_arm_behind = self.left_arm_behind if left_arm_behind == None else left_arm_behind
#             self.right_arm = self.right_arm if right_arm == None else right_arm
#             self.right_arm_behind = self.right_arm_behind if right_arm_behind == None else right_arm_behind

#     class SpriteAPI:
#         current_sprite = None

#         @staticmethod
#         def show_code(expression):

#             yuri_sit = {
#                 "arms": {
#                     "both": {
#                         "down": downarm_both,
#                         "costume": {
#                             "down": downarm_both_costume
#                         },
#                         "has_up_arms": has_up_arms
#                     },
#                     "left": {
#                         "isBehind": leftdownarmbehind,
#                         "up": uparm_left,
#                         "down": downarm_left,
#                         "costume": {
#                             "up": uparm_left_costume,
#                             "down": downarm_left_costume
#                         }
#                     },
#                     "right": {
#                         "isBehind": rightdownarmbehind,
#                         "up": uparm_right,
#                         "down": downarm_right,
#                         "costume": {
#                             "up": uparm_right_costume,
#                             "down": downarm_right_costume
#                         }
#                     }
#                 },
#                 "torso": {
#                     "costume": torso_costume,
#                     "costume2": torso_costume2
#                 },
#                 "extras": {
#                     "book": book
#                 }
#             }
