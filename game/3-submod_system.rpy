#==================================================#
#  Just Yuri Mod - Submod System
#==================================================#
#  This file is responsible for loading submods in
#  the game/submods folder and providing the
#  documentation for mod developers
#  :D
#==================================================#

init -999 python:
    submods = {}
    submods.mods = {}
    submods.mod_count = 0
    submods.modinfo_template = {
        "name": "",
        "id": "",
        "version": "1.0.0",
        "engine_version": "1.*",
        "dependencies": [],
        "developer_mode": True
    }
    submods.version = (1, 0, 0)
    submods.directory = os.path.join(config.gamedir, "submods")

    #==================================================#
    #  Functions
    #==================================================#
    def parse_mod_id(name):
        match = regex.match("[a-z0-9\\_\\-]*", name.lower().replace(" ", "_"))
        return match.group(0) if match != None else "unknown"

    def parse_version(version):
        ver = regex.match("([0-9]*)", version)
        length = len(ver.groups())
        if length == 0:
            return (-1, -1, -1)
        elif length == 1:
            return (ver.group(1), -1 , -1)
        elif length == 2:
            return (ver.group(1), ver.group(2), -1)
        elif length == 3:
            return (ver.group(1), ver.group(2), ver.group(3))

    def get_version(submod_id):
        if submod_id in submods.mods:
            return submods.mods[submod_id]
        return None

    def version_equals(submod_id, version):
        submod_version = get_version(submod_id)
        if submod_version[0] != version[0] and not (submod_version[0] < 0 or version[0] < 0):
            return False
        elif submod_version[1] != version[1] and not (submod_version[1] < 0 or version[1] < 0):
            return False
        elif submod_version[2] != version[2] and not (submod_version[2] < 0 or version[2] < 0):
            return False
        return True

    def version_greater(submod_id, version):
        submod_version = get_version(submod_id)
        if submod_version[0] <= version[0] and not (submod_version[0] < 0 or version[0] < 0):
            return True
        elif submod_version[1] > version[1] and not (submod_version[1] < 0 or version[1] < 0):
            return True
        elif submod_version[2] > version[2] and not (submod_version[2] < 0 or version[2] < 0):
            return True
        return False

    def version_less(submod_id, version):
        submod_version = get_version(submod_id)
        if submod_version[0] < version[0] and not (submod_version[0] < 0 or version[0] < 0):
            return True
        elif submod_version[1] < version[1] and not (submod_version[1] < 0 or version[1] < 0):
            return True
        elif submod_version[2] < version[2] and not (submod_version[2] < 0 or version[2] < 0):
            return True
        return False

    class Submod:
        name = None
        id = None
        version = submods.modinfo_template["version"]
        engine_version = submods.modinfo_template["engine_version"]
        description = None
        dependencies = []
        icon = None
        path = None

        def __init__(self, mod_name, mod_id, path):
            self.name = mod_name
            self.id = mod_id
            self.path = path
            self.icon = Transform("images/default_submod.png", size=(200,200), fit="contain")

    print("Checking for submods...")
    request_dev_access = False
    dev_access = False

    #==================================================#
    #  Start Submod System
    #==================================================#
    if not os.path.isdir(submods.directory):
        print("  - Creating submods folder...")
        os.makedirs(submods.directory, exist_ok=True)

    for directory in os.scandir(submods.directory):
        #is_zip = zipfile.is_zipfile(directory.path)
        if not directory.is_dir():# or not is_zip:
            continue
        
        print("  - Scanning mod: " + directory.name)
        submods.mod_count += 1
        mod_error_path = directory.path
        mod_info_path = os.path.join(directory.path, "modinfo.json")
        mod_icon_path = os.path.join(directory.path, "icon.png")
        submod = Submod(directory.name, parse_mod_id(directory.name), mod_error_path)

        # Read submod modinfo.json
        if not os.path.isfile(mod_info_path):
            print("    - Mod " + submod.id + " does not contain a modinfo.json file.  Creating...")
            try:
                with open(mod_info_path, 'w') as file:
                    modinfo = submods.modinfo_template.copy()
                    modinfo["name"] = submod.name or ""
                    modinfo["id"] = submod.id or ""
                    json.dump(modinfo, file, indent=4)
                print("    - Finished!")
            except Exception as e:
                print("    - Failed to create modinfo.json")
                print_error(e, path=mod_error_path)

        # Parse submod modinfo.json
        try:
            with open(mod_info_path) as file:
                modinfo = json.load(file)
                submod.name = str(modinfo.get("name", submod.name))
                submod.id = str(modinfo.get("id", submod.id))
                submod.version = str(modinfo.get("version", submod.version))
                submod.engine_version = str(modinfo.get("engine_version", submod.engine_version))
                submod.description = modinfo.get("description", submod.description)
                submod.dependencies = modinfo.get("dependencies", submod.dependencies)
                request_dev_access = modinfo.get("developer_mode", request_dev_access) or request_dev_access

                if submod.description:
                    submod.description = str(submod.description)
                if isinstance(submod.dependencies, str):
                    submod.dependencies = [submod.dependencies]
                elif not isinstance(submod.dependencies, list):
                    submod.dependencies = []
        except Exception as e:
            print("    - Failed to load modinfo.json")
            print_error(e, path=mod_error_path)

        # Parse submod icon.png if any
        if os.path.isfile(mod_icon_path):
            print("    - Mod " + submod.id + " has an icon. Loading image...")
            try:
                submod.icon = Transform(convert_path_to_rpy(mod_icon_path), size=(200, 200), fit="contain")
            except Exception as e:
                print("    - Failed to load icon.png")
                print_error(e, path=mod_error_path)
        renpy.image(submod.id + ":icon", submod.icon)

        submods.mods[submod.id] = submod
        print("    - Mod ID: " + submod.id + ", Version: " + submod.version + os.linesep + "  - Dependencies: " + str(submod.dependencies))

    # Check submod dependencies
    print("Checking loaded submods for missing dependencies...")
    should_continue = True
    for key, submod in submods.mods.items():
        if len(submod.dependencies) > 0:
            for dependency in submod.dependencies:
                if not parse_mod_id(dependency) in submods.mods:
                    print("  - Submod " + submod.id + " is missing dependency " + parse_mod_id(dependency))
                    print_error(KeyError("Submod " + submod.id + " is missing dependency " + parse_mod_id(dependency)), path=(submod.path, config.basedir))
                    should_continue = False
    if not should_continue:
        print_fatal(KeyError("One or more submods are missing dependencies. Read error.log for more info"))
    if request_dev_access:
        print("One or more mods have requested developer mode. Enabling developer mode...")
        dev_access = True
    print("Mod loading complete! Loaded " + str(submods.mod_count) + " mod(s)")