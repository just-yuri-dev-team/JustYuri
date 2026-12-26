#####
#IDLES
####
#Characterized by being chosen via the player waiting in the ch30_loop
init -3 python:
    add_dialogue(Dialogue(
        label = 'idle_1',
        category = DialogueAPI.category_idle,
        conditions = [],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_2',
        category = DialogueAPI.category_idle,
        conditions = ["renpy.seen_label('idle_1')"],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_3',
        category = DialogueAPI.category_idle,
        conditions = ['persistent.game_session >= 5'],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_4',
        category = DialogueAPI.category_idle,
        conditions = [],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_5',
        category = DialogueAPI.category_idle,
        conditions = ["renpy.seen_label(idle_4)"],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_6',
        category = DialogueAPI.category_idle,
        conditions = ['persistent.game_session >= 10'],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_7',
        category = DialogueAPI.category_idle,
        conditions = ['persistent.lovecheck'],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_8',
        category = DialogueAPI.category_idle,
        conditions = ["renpy.seen_label('idle_6')", "not renpy.seen_label('idle_8')"],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_9',
        category = DialogueAPI.category_idle,
        conditions = ['persistent.lovecheck'],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_10',
        category = DialogueAPI.category_idle,
        conditions = ['persistent.game_session >= 20'],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_11',
        category = DialogueAPI.category_idle,
        conditions = [],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_12',
        category = DialogueAPI.category_idle,
        conditions = ["renpy.seen_label('idle_6')"],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_13',
        category = DialogueAPI.category_idle,
        conditions = ['persistent.lovecheck'],
        importance = 0,
        name = None,
        sub_category = None))


    add_dialogue(Dialogue(
        label = 'idle_14',
        category = DialogueAPI.category_idle,
        conditions = ["renpy.seen_label('idle_10')"],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_15',
        category = DialogueAPI.category_idle,
        conditions = ["renpy.seen_label('idle_2')"],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_16',
        category = DialogueAPI.category_idle,
        conditions = ["renpy.seen_label('idle_10')"],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_17',
        category = DialogueAPI.category_idle,
        conditions = ['persistent.lovecheck'],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_18',
        category = DialogueAPI.category_idle,
        conditions = ["renpy.seen_label('idle_8')"],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_19',
        category = DialogueAPI.category_idle,
        conditions = [],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_20',
        category = DialogueAPI.category_idle,
        conditions = ['karma_lvl() >= 4', 'philosophy == True'],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_21',
        category = DialogueAPI.category_idle,
        conditions = ["renpy.seen_label('idle_20')", 'philosophy == True'],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_22',
        category = DialogueAPI.category_idle,
        conditions = ["renpy.seen_label('idle_18')", "renpy.seen_label('a18')"],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_23',
        category = DialogueAPI.category_idle,
        conditions = ["renpy.seen_label('idle_15')", "not renpy.seen_label('idle_22')"],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_24',
        category = DialogueAPI.category_idle,
        conditions = ['persistent.game_session >= 30'],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_25',
        category = DialogueAPI.category_idle,
        conditions = ['persistent.game_session >= 5'],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_26',
        category = DialogueAPI.category_idle,
        conditions = [],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_27',
        category = DialogueAPI.category_idle,
        conditions = [],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_28',
        category = DialogueAPI.category_idle,
        conditions = ["renpy.seen_label('idle_2')", "renpy.seen_label('idle_3')"],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_29',
        category = DialogueAPI.category_idle,
        conditions = ["not renpy.seen_label('idle_29')"],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_30',
        category = DialogueAPI.category_idle,
        conditions = ["renpy.seen_label('idle_29')"],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_31',
        category = DialogueAPI.category_idle,
        conditions = [],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_32',
        category = DialogueAPI.category_idle,
        conditions = [],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_33',
        category = DialogueAPI.category_idle,
        conditions = ["renpy.seen_label('idle_25')", "renpy.seen_label('a24')"],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_34',
        category = DialogueAPI.category_idle,
        conditions = [],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_35',
        category = DialogueAPI.category_idle,
        conditions = ["renpy.seen_label(idle_4)", "renpy.seen_label(idle_5)"],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_36',
        category = DialogueAPI.category_idle,
        conditions = [],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_37',
        category = DialogueAPI.category_idle,
        conditions = ['persistent.lovecheck'],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_38',
        category = DialogueAPI.category_idle,
        conditions = ['karma_lvl() >= 4'],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_39',
        category = DialogueAPI.category_idle,
        conditions = ['persistent.game_session >= 5'],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_40',
        category = DialogueAPI.category_idle,
        conditions = ['persistent.game_session >= 20'],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_41',
        category = DialogueAPI.category_idle,
        conditions = ["renpy.seen_label('idle_12')"],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_42',
        category = DialogueAPI.category_idle,
        conditions = ['persistent.lovecheck'],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_43',
        category = DialogueAPI.category_idle,
        conditions = ['persistent.game_session >= 2', 'persistent.head1 != "cat_ears"'],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_44',
        category = DialogueAPI.category_idle,
        conditions = ["renpy.seen_label('idle_12')"],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_45',
        category = DialogueAPI.category_idle,
        conditions = ["renpy.seen_label('idle_10')"],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_46',
        category = DialogueAPI.category_idle,
        conditions = ["renpy.seen_label('idle_15')"],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_47',
        category = DialogueAPI.category_idle,
        conditions = ["renpy.seen_label('idle_45')", "not renpy.seen_label('idle_47')"],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_48',
        category = DialogueAPI.category_idle,
        conditions = ["renpy.seen_label('idle_45')"],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_49',
        category = DialogueAPI.category_idle,
        conditions = ["not renpy.seen_label('idle_49')"],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_50',
        category = DialogueAPI.category_idle,
        conditions = [],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_51',
        category = DialogueAPI.category_idle,
        conditions = [],
        importance = 0,
        name = None,
        sub_category = None))

    #add_dialogue(Dialogue(
    #    label = 'idle_52',
    #    category = DialogueAPI.category_idle,
    #    conditions = [],
    #    importance = 0,
    #    name = None,
    #    sub_category = None))

    #add_dialogue(Dialogue(
        #label = 'idle_53',
        #category = DialogueAPI.category_idle,
        #conditions = [],
        #importance = 0,
        #name = None,
        #sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_54',
        category = DialogueAPI.category_idle,
        conditions = [],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_55',
        category = DialogueAPI.category_idle,
        conditions = ["renpy.seen_label('idle_3')", "renpy.seen_label('idle_45')"],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_56',
        category = DialogueAPI.category_idle,
        conditions = ['persistent.lovecheck', "renpy.seen_label('idle_55')"],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_57',
        category = DialogueAPI.category_idle,
        conditions = ["renpy.seen_label('idle_56')"],
        importance = 0,
        name = None,
        sub_category = None))

    #add_dialogue(Dialogue(
    #    label = 'idle_58',
    #    category = DialogueAPI.category_idle,
    #    conditions = [],
    #    importance = 0,
    #    name = None,
    #    sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_59',
        category = DialogueAPI.category_idle,
        conditions = ['persistent.lovecheck'],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_60',
        category = DialogueAPI.category_idle,
        conditions = ["renpy.seen_label('idle_44')", "not check_memory('idle_60', 'first_boop')"],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_61',
        category = DialogueAPI.category_idle,
        conditions = ['persistent.game_session >= 40'],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_62',
        category = DialogueAPI.category_idle,
        conditions = ["renpy.seen_label('a1')"],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_63',
        category = DialogueAPI.category_idle,
        conditions = ["renpy.seen_label('a1')"],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_64',
        category = DialogueAPI.category_idle,
        conditions = ["renpy.seen_label('idle_14')", "renpy.seen_label('idle_22')"],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_65',
        category = DialogueAPI.category_idle,
        conditions = ['persistent.lovecheck'],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_66',
        category = DialogueAPI.category_idle,
        conditions = ['karma_lvl() <= 4', "renpy.seen_label('a1')"],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_67',
        category = DialogueAPI.category_idle,
        conditions = ['persistent.lovecheck'],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_68',
        category = DialogueAPI.category_idle,
        conditions = [],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_69',
        category = DialogueAPI.category_idle,
        conditions = [],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_70',
        category = DialogueAPI.category_idle,
        conditions = [],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_71',
        category = DialogueAPI.category_idle,
        conditions = [],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_72',
        category = DialogueAPI.category_idle,
        conditions = ['persistent.game_session >= 10'],
        importance = 0,
        name = None,
        sub_category = None))

    #add_dialogue(Dialogue(
    #    label = 'idle_73',
    #    category = DialogueAPI.category_idle,
    #    conditions = [],
    #    importance = 0,
    #    name = None,
    #    sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_74',
        category = DialogueAPI.category_idle,
        conditions = ['karma_lvl() == 5', "not renpy.seen_label('idle_74')"],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_75',
        category = DialogueAPI.category_idle,
        conditions = ["renpy.seen_label('idle_32')", "not renpy.seen_label('idle_75')"],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_76',
        category = DialogueAPI.category_idle,
        conditions = ['persistent.game_session >= 4', 'philosophy == True'],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_77',
        category = DialogueAPI.category_idle,
        conditions = ['persistent.game_session >= 10'],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_78',
        category = DialogueAPI.category_idle,
        conditions = ['persistent.game_session >= 3'],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_79',
        category = DialogueAPI.category_idle,
        conditions = ['persistent.lovecheck', "renpy.seen_label('idle_34')"],
        importance = 0,
        name = None,
        sub_category = None))


    add_dialogue(Dialogue(
        label = 'idle_80',
        category = DialogueAPI.category_idle,
        conditions = ["renpy.seen_label('a11')"],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_81',
        category = DialogueAPI.category_idle,
        conditions = [],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_82',
        category = DialogueAPI.category_idle,
        conditions = ["((persistent.ingame_time.seconds // 3600) >= 5)"],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_83',
        category = DialogueAPI.category_idle,
        conditions = ["renpy.seen_label('idle_72')"],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_84',
        category = DialogueAPI.category_idle,
        conditions = ["renpy.seen_label('idle_74'), 'philosophy == True'"],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_85',
        category = DialogueAPI.category_idle,
        conditions = ["renpy.seen_label('Halloween_2021') or renpy.seen_label('hobbies')"],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_86',
        category = DialogueAPI.category_idle,
        conditions = ["karma_lvl()>3", "not renpy.seen_label('idle_84')"],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_87',
        category = DialogueAPI.category_idle,
        conditions = ["karma_lvl()>3", "renpy.seen_label('idle_84')", "not renpy.seen_label('idle_85')"],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_88',
        category = DialogueAPI.category_idle,
        conditions = ["renpy.seen_label('tropical_date')", "not renpy.seen_label('idle_88')"],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_89',
        category = DialogueAPI.category_idle,
        conditions = ["renpy.seen_label('tropical_date')", "not renpy.seen_label('idle_89')"],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_90',
        category = DialogueAPI.category_idle,
        conditions = [],
        importance = 0,
        name = None,
        sub_category = None))

    #add_dialogue(Dialogue(
    #    label = 'idle_91',
    #    category = DialogueAPI.category_idle,
    #    conditions = [],
    #    importance = 0,
    #    name = None,
    #    sub_category = None))

    #add_dialogue(Dialogue(
    #    label = 'idle_92',
    #    category = DialogueAPI.category_idle,
    #    conditions = [],
    #    importance = 0,
    #    name = None,
    #    sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_93',
        category = DialogueAPI.category_idle,
        conditions = [],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_94',
        category = DialogueAPI.category_idle,
        conditions = [],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_95',
        category = DialogueAPI.category_idle,
        conditions = [],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_96',
        category = DialogueAPI.category_idle,
        conditions = [],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_97',
        category = DialogueAPI.category_idle,
        conditions = [],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_98',
        category = DialogueAPI.category_idle,
        conditions = [],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_99',
        category = DialogueAPI.category_idle,
        conditions = [],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_100',
        category = DialogueAPI.category_idle,
        conditions = [],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_101',
        category = DialogueAPI.category_idle,
        conditions = [],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_102',
        category = DialogueAPI.category_idle,
        conditions = [],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_103',
        category = DialogueAPI.category_idle,
        conditions = [],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_104',
        category = DialogueAPI.category_idle,
        conditions = [],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_105',
        category = DialogueAPI.category_idle,
        conditions = [],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_106',
        category = DialogueAPI.category_idle,
        conditions = [],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'idle_107',
        category = DialogueAPI.category_idle,
        conditions = [],
        importance = 0,
        name = None,
        sub_category = None))
        
        

    add_dialogue(Dialogue(
        label = 'gaming_2',
        category = DialogueAPI.category_idle,
        conditions = ["renpy.seen_label('gaming')"],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'poetry_2',
        category = DialogueAPI.category_idle,
        conditions = ["renpy.seen_label('poetry')"],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'fantsci_2',
        category = DialogueAPI.category_idle,
        conditions = ["renpy.seen_label('fantsci')"],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'noliteratureatall_2',
        category = DialogueAPI.category_idle,
        conditions = ["renpy.seen_label('noliteratureatall')"],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'tcg_2',
        category = DialogueAPI.category_idle,
        conditions = ["renpy.seen_label('tcg')"],
        importance = 0,
        name = None,
        sub_category = None))

    # TODO: Figure out where this links to
    #add_dialogue(Dialogue(
        #label = 'folklore_and_myths',
        #category = DialogueAPI.category_idle,
        #conditions = ['karma_lvl() >= 3', 'sanity_lvl() >= 3'],
        #importance = 0,
        #name = None,
        #sub_category = None))

    add_dialogue(Dialogue(
        label = 'origami',
        category = DialogueAPI.category_idle,
        conditions = ["renpy.seen_label('gifting_intro')"],
        importance = 0,
        name = None,
        sub_category = None))


    add_dialogue(Dialogue(
        label = 'gifting_intro',
        category = DialogueAPI.category_idle,
        conditions = ["not renpy.seen_label('gifting_intro')"],
        importance = 15,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'horrorbookHint',
        category = DialogueAPI.category_idle,
        conditions = ["renpy.seen_label('gifting_intro')", "not renpy.seen_label('horrorbookHint')"],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'raccoonHint',
        category = DialogueAPI.category_idle,
        conditions = ["renpy.seen_label('gifting_intro')", "not renpy.seen_label('raccoonHint')"],
        importance = 0,
        name = None,
        sub_category = None))

    add_dialogue(Dialogue(
        label = 'diffuserHint',
        category = DialogueAPI.category_idle,
        conditions = ["renpy.seen_label('gifting_intro')",  "not renpy.seen_label('diffuserHint')"],
        importance = 0,
        name = None,
        sub_category = None))

    #add_dialogue(Dialogue(
    #    label = 'chessintro',
    #    category = DialogueAPI.category_idle,
    #    conditions = [],
    #    importance = 0,
    #    name = None,
    #    sub_category = None))


    add_dialogue(Dialogue(
        label = 'table_organization',
        category = DialogueAPI.category_idle,
        conditions = ["renpy.seen_label('gifting_revamp')", "not renpy.seen_label('table_organization')"],
        importance = 15,
        name = None,
        sub_category = None))


    add_dialogue(Dialogue(
        label = 'diffuser_enable',
        category = DialogueAPI.category_idle,
        conditions = ["renpy.seen_label('diffuser')", "renpy.seen_label('table_organization')", "not renpy.seen_label('diffuser_enable')"],
        importance = 0,
        name = None,
        sub_category = None))


    add_dialogue(Dialogue(
        label = 'ouija',
        category = DialogueAPI.category_idle,
        conditions = ["""time_interval_check(
            {'month': 10,
                'day': 31},
            {'month': 11,
                'day': 6}
            )""",
            "renpy.seen_label('Halloween_2021')", 'not persistent.ouija_done'],
        importance = 0,
        name = None,
        sub_category = None))
