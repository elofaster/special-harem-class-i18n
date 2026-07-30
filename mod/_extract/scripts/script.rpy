####################################################
#               INIT STUFF
####################################################

define debugCommands = False
define config.has_autosave = True
define config.autosave_on_choice = False

default persistent.pname = ""
default persistent.enable_date_rollback = False
default persistent.full_quick_menu = False





transform blurTransform:
    matrixcolor TintMatrix("#ffffff")
    blur 0
    linear 0.5 blur 6 matrixcolor TintMatrix("#cccccc")


transform msgPreview:
    crop (0,180,360,360)
    zoom 0.5


transform videoMsgPreview:
    crop (280,0,720,720)
    matrixcolor TintMatrix("#858585")
    zoom 0.25
    blur 10

image typing_img:
    "phone/typing_01.png"
    pause 0.2
    "phone/typing_02.png"
    pause 0.2
    "phone/typing_03.png"
    pause 0.2
    repeat


init python:

    import math
    import re
    import hashlib
    import requests

    renpy.music.register_channel("music2", "music")

    addedDesireToCharacters = False

    weekdays = ("sun","mon","tue","wed","thu","fri","sat")
    timesOfDay = ("morning","noon","evening","night","midnight")
    currentDay = 1
    currentTime = 0
    timeOfDay = "morning"
    weekday = "sun"

    clockEmoji = "{font=fonts/NotoEmoji-Bold.ttf}⏱️{/font}"
    dateEmoji = "{font=fonts/NotoEmoji-Bold.ttf}📅{/font}"
    gearEmoji = "{font=fonts/NotoEmoji-Bold.ttf}⚙️{/font}"
    eyeEmoji = "{font=fonts/NotoEmoji-Bold.ttf}👁️{/font}"
    girlsEmoji = "{font=fonts/NotoEmoji-Bold.ttf}👥{/font}"
    infoEmoji = "{font=fonts/NotoEmoji-Bold.ttf}📋{/font}"
    saveEmoji = "{font=fonts/NotoEmoji-Bold.ttf}💾{/font}"
    loadEmoji = "{font=fonts/NotoEmoji-Bold.ttf}📥{/font}"
    quitEmoji = "{font=fonts/NotoEmoji-Bold.ttf}🔝{/font}"
    backEmoji = "{font=fonts/NotoEmoji-Bold.ttf}✖️{/font}"
    settingsEmoji = "{font=fonts/NotoEmoji-Bold.ttf}🛠️{/font}"
    bedEmoji = "{font=fonts/NotoEmoji-Bold.ttf}🛏️{/font}"
    heartEmoji = "{font=fonts/NotoEmoji-Bold.ttf}♥️{/font}"
    emptyHeartEmoji = "{font=fonts/NotoEmoji-Bold.ttf}🤍{/font}"
    charismaEmoji = "{font=fonts/NotoEmoji-Bold.ttf}🌑{/font}"
    phoneEmoji = "{font=fonts/NotoEmoji-Bold.ttf}📱{/font}"
    homeEmoji = "{font=fonts/NotoEmoji-Bold.ttf}🏠{/font}"
    clothesEmoji = "{font=fonts/NotoEmoji-Bold.ttf}👕{/font}"
    itemEmoji = "{font=fonts/NotoEmoji-Bold.ttf}📦{/font}"
    fastForwardEmoji = "{font=fonts/NotoEmoji-Bold.ttf}⏩{/font}"

    date_hint_minus_10 = ""
    date_hint_minus_5 = ""
    date_hint_minus_15 = ""
    date_hint_0 = ""
    date_hint_5 = ""
    date_hint_10 = ""
    date_hint_15 = ""
    date_hint_20 = ""

    dStart = "{color=#f0f}{b}"
    dStartDis = "{color=#a3a}{b}"
    dEnd = "{/b}{/color}"

    whisper = "{size=18} {i}"

    

    weekday_dict = {
        "sun" : "Sunday",
        "mon" : "Monday",
        "tue" : "Tuesday",
        "wed" : "Wednesday",
        "thu" : "Thursday",
        "fri" : "Friday",
        "sat" : "Saturday"
    }

    pr_hints = {
        0 : "Go to the Park during the morning on\nMondays, Tuesdays, Thursdays or Fridays.",
        1 : "Visit the Maid Cafe at night on Weekdays.",
        2 : "Visit the Bookstore during morning on\nWednesday, Saturday or Sunday.",
        3 : "Wait and you'll receive something",        
        4 : "Go on a date with her on the weekends.",
        5 : "Wait and you'll receive something",
        6 : "Go on a second date with her.",
        7 : "Wait and you'll receive something",
        8 : "Go on a third date with her.",
        9: "Attend class when her desire is full."
    }

    ot_hints = {     
        0 : "Go to your Computer during the night on weekdays.",
        1 : "Go to the Bookstore in the morning on\nMondays, Tuesdays, Thursdays or Fridays.",
        2 : "Go to the Swimming Pool during morning on\nWednesday, Saturday or Sunday.",
        3 : "Wait and you'll receive something",
        4 : "Go on a date with her on the weekends.",
        5 : "Wait and you'll receive something",
        6 : "Go on a second date with her.",
        7 : "Wait and you'll receive something",
        8 : "Go on a third date with her.",
        9: "Attend class when her desire is full."    
    }
    
    sp_hints = {
        0 : "Go to the Basketball Court during the morning on\nMondays, Tuesdays, Thursdays or Fridays.",
        1 : "She works in a restaurant in the Shopping District\nat night on weekdays.",
        2 : "Go to the Park on during morning on\nWednesday, Saturday or Sunday.",
        3 : "Wait and you'll receive something",
        4 : "Go on a date with her on the weekends.",
        5 : "Wait and you'll receive something",
        6 : "Go on a second date with her.",
        7 : "Wait and you'll receive something",
        8 : "Go on a third date with her.",
        9: "Attend class when her desire is full." 
    }
    
    sh_hints = {
        0 : "Go to the School Library during the night on weekdays.",
        1 : "Find her at the Running Field at morning on\nMondays, Tuesdays, Thursdays or Fridays.",
        2 : "Go to the Fast Food Restaurant during morning on\nWednesday, Saturday or Sunday..",
        3 : "Wait and you'll receive something",        
        4 : "Go on a date with her on the weekends.",
        5 : "Wait and you'll receive something",
        6 : "Go on a second date with her.",
        7 : "Wait and you'll receive something",
        8 : "Go on a third date with her.",
        9: "Attend class when her desire is full." 
    }
    
    oj_hints = {
        0 : "Go to the School Library during the morning on\nMondays, Tuesdays, Thursdays or Fridays.",
        1 : "Go to the Clothing Store at night on weekdays.",
        2 : "Go to the Beach on weekends evening.",
        3 : "Wait and you'll receive something",
        4 : "Go on a date with her on the weekends.",
        5 : "Wait and you'll receive something",
        6 : "Go on a second date with her.",
        7 : "Wait and you'll receive something",
        8 : "Go on a third date with her.",
        9: "Attend class when her desire is full."
    }

    
    t_hints = {
        0 : "Talk with all the girls during the evening break.",
        1 : "Talk to her after you receive a lewd picture.",
        2 : "Talk to her after you receive a lewd picture from another girl.",
        3 : "Talk to her after you receive a lewd picture from another girl.",
        4 : "Talk to her after you receive a lewd picture from another girl.",
        5 : "Talk to her after you receive a lewd picture from another girl.",
        6 : "Get at least one girl to affection 10 and talk with Claire.",
        7 : "Find Claire in her apartment on Sunday noon.",
        8 : "Wait for Claire after class on a weekday.",
        9 : "Go on a date with her on a Sunday.",
    }

    
    jd_hints = {
        0 : "Talk to her in the School Cafeteria after \nanother girl has sought you in the lockers.",
        1 : "Talk to her in the School Rooftop during the morning.",
        2 : "Talk to her in the Shopping Mall's Food Court\nduring Sunday noon.",
        3 : "Wait and you'll receive something.",
        4 : "Sit beside her during class.",
        5 : "Go to School during morning or noon.",
        6 : "Find her at the Beach during Sunday morning.",
        7 : "Wait and you'll receive something",
        8 : "This is as far as you can go for now! \nCheck the SubscribeStar for updates!",
        9 : "This is as far as you can go for now! \nCheck the SubscribeStar for updates!",
    }

    
    
    vn_hints = {
        0 : "This is as far as you can go for now! \nCheck the SubscribeStar for updates!",
        1 : "This is as far as you can go for now! \nCheck the SubscribeStar for updates!",
        2 : "This is as far as you can go for now! \nCheck the SubscribeStar for updates!",
        3 : "This is as far as you can go for now! \nCheck the SubscribeStar for updates!",
        4 : "This is as far as you can go for now! \nCheck the SubscribeStar for updates!",
        5 : "This is as far as you can go for now! \nCheck the SubscribeStar for updates!",
        6 : "This is as far as you can go for now! \nCheck the SubscribeStar for updates!",
        7 : "This is as far as you can go for now! \nCheck the SubscribeStar for updates!",
        8 : "This is as far as you can go for now! \nCheck the SubscribeStar for updates!",
        9 : "This is as far as you can go for now! \nCheck the SubscribeStar for updates!",
    }

    

    
    md_hints = {
        0 : "Find her in the Nightclub at night on weekends.",
        1 : "Find her in the Tennis Court on a weekend morning.",
        2 : "When you go to sleep, you might receive a message...",
        3 : "This is as far as you can go for now! \nCheck the SubscribeStar for updates!",
        4 : "This is as far as you can go for now! \nCheck the SubscribeStar for updates!"
    }
    
    sm_hints = {
        0 : "Find her in the Fast Food during the morning on weekdays,\nand say \"no\" when she asks if you're satisfied.",
        1 : "Find her in the Clothing Store on a weekend night.",
        2 : "When you go to sleep, you might receive a message...",
        3 : "This is as far as you can go for now! \nCheck the SubscribeStar for updates!",
        4 : "This is as far as you can go for now! \nCheck the SubscribeStar for updates!"
    }

    pr_gallery_pages = 3
    ot_gallery_pages = 3
    sp_gallery_pages = 3
    sh_gallery_pages = 2
    oj_gallery_pages = 3
    t_gallery_pages = 3
    jd_gallery_pages = 1
    vn_gallery_pages = 1
    sm_gallery_pages = 1
    md_gallery_pages = 1
    group_gallery_pages = 3
    other_gallery_pages = 5

    ##DESIRE STUFF
    pr_desire_behaviour = "Gains desire at a normal rate.\nShe is easily satisfied."
    ot_desire_behaviour = "Gains desire at a modest rate.\nShe is easily satisfied."
    sp_desire_behaviour = "Gains desire at a modest rate.\nShe is not easily satisfied."
    sh_desire_behaviour = "Gains desire at a fast rate.\nShe is hard to satisfy."
    oj_desire_behaviour = "Gains desire at a random rate.\nShe is not easily satisfied."

    pr_desire_gain_multiplier = 1
    pr_desire_loss_multiplier = 1
    pr_days_pent_up = 0

    ot_desire_gain_multiplier = 1.25
    ot_desire_loss_multiplier = 1
    ot_days_pent_up = 0

    sp_desire_gain_multiplier = 1.25
    sp_desire_loss_multiplier = 0.75
    sp_days_pent_up = 0

    sh_desire_gain_multiplier = 1.5
    sh_desire_loss_multiplier = 0.5
    sh_days_pent_up = 0

    oj_desire_gain_multiplier = 1.5 #this one is again multiplied by random(0,1)
    oj_desire_loss_multiplier = 0.75
    oj_days_pent_up = 0
    
    ## DIVINER READINGS


    pr_reading = [
        "... is a sweet-hearted person. She yearns for romance, but tries to hide it. She will be unimaginably happy should she find someone.",   
        "... has suffered a grave amount in the past. Though she seems to have healed her wounds, remembering that suffering still affects her.",  
        "... does not care for ice cream. She thinks it makes a mess, so she prefers not to consume it.",  
        "... was raised by her hard-working single mother. Her dedication and drive for excellence come from her.",  
        "... goes to the beach alone sometimes, for a very specific reason."
    ]
    ot_reading = [
        "... is very fond of games, to the point where she forgets about everything else. Yet this passion of hers brings her great joy.",   
        "... is insecure of how she's perceived by other people. She's afraid of judgement from other people, and is used to expect the worst.",  
        "... does Cosmo... Cosplo... Cosplay, is that the word? She practices Cosplay, but is not confident to wear it in public." 
    ]
    sp_reading = [
        "... is a very impulsive person. She will act on those impulses without thinking of the consequences. People close to her often worry about this.",
        "... is a very close friend of Lily. They've met when both were very young, and since then they are together. She, however, does not realize that Lily has a complex about her.",
        "... is very straightforward. If she takes interest in someone, she will take the lead. She does not like hiding her feelings.",
        "... has a strong preference for strawberry flavored ice cream.",
        "... does not have a great singing voice."
    ]
    sh_reading = [
        "... has a particular insecurity about her body. She feels like no one will be attracted to her because of this. She's envious of her friend's and mother's bodies.",
        "... presents herself as a very shy person, but once she's comfortable she will show her true colors.",
        "... has a troublesome relationship with her mother. She feels like her mother is very controlling of her life, and will occasionally act in defiance of her.",
        "... is more inclined to sexual behavior than she looks. She has strong desires.",
        "... likes fashion. She likes to dress in a stylish manner."
    ]
    oj_reading = [
        "... is very starved of social interaction. This means that, while she's usually cold at first, she will open up to others quite fast.",
        "... has very strict parents that live abroad. She is, however, under constant surveillance of them and their maids.",
        "... likes anything stereotypically cute. Anything pink or frilly will catch her attention."
    ]



    #Daily Flags
    got_changed = False
    in_class = False
    reading_pr = False
    reading_ot = False
    reading_sp = False
    reading_sh = False
    reading_oj = False
    steal_panties_pr = False
    steal_panties_ot = False
    steal_panties_sp = False
    steal_panties_sh = False
    steal_panties_oj = False
    stolen_panties_today = False
    went_gym = False
    went_bar = False
    went_movies = False
    t_office_masturbation_seen = False
    refuse_act_2 = False
    jd_blocked_call = False
    jd_beach_fight = False

    #Weekly Flags
    fakeCharisma = False
    fakeLuck = False
    went_date_pr = False
    went_date_ot = False
    went_date_sp = False
    went_date_sh = False
    went_date_oj = False
    xray = False
    went_dv = False
    went_sex_shop = False



    #Permanent Flags
    girls_menu = False
    getting_to_know_the_girls = True
    found_peeping_hole = False
    got_first_nude = False
    shown_first_nude = False
    first_time_map = True
    can_see_girls = False
    can_go_on_a_date = False
    unlock_alley = False
    unlock_diviner = False
    ot_anime_or_manga = "anime"
    has_panties_pr = False
    has_panties_ot = False
    has_panties_sp = False
    has_panties_sh = False
    has_panties_oj = False
    has_panties_jd = False
    unlock_gym = False
    went_gym_times = 0
    unlock_club = False
    mommy_cheatcode = False
    master_cheatcode = False
    met_sm = False
    seen_date_tutorial = False
    sh_date_penguin = "none"
    unlock_desire = False
    has_unlocked_desire = False
    met_md = False
    met_ar = False
    met_isa = False
    met_chika = False
    met_rachel = False
    seen_beach_girl_times = 0
    reset_cheatcodes_0_2_3_flag = False
    reset_cheatcodes_0_4_5_flag = False
    unlock_apartment_building = False
    rachel_invited = False
    rachel_had_sex = False
    talk_other_girls_pr = False
    talk_other_girls_ot = False
    talk_other_girls_sp = False
    talk_other_girls_sh = False
    talk_other_girls_oj = False
    unlock_mall = False
    met_serenity = False
    serenity_had_sex = False
    md_apologize_nude = False
    prologue_fast_forward_warning = False
    act_1 = True
    act_2 = False
    act_2_wait_for_saturday = False
    pr_got_cockblocked = False
    ot_got_cockblocked = False
    sp_got_cockblocked = False
    sh_got_cockblocked = False
    oj_got_cockblocked = False
    unlock_pr_home = False
    unlock_ot_home = False
    unlock_sp_home = False
    unlock_sh_home = False
    unlock_oj_home = False
    mikan_meet_times = 0
    pr_current_outfit = "casual"
    ot_current_outfit = "casual"
    sp_current_outfit = "casual"
    sh_current_outfit = "casual"
    oj_current_outfit = "casual"
    unlock_sex_shop = False
    unlock_influence = False
    content_filter_warning = False
    exhib_previous_scene = ""
    shameless_exhib_counter = 0


    #ITEMS
    has_lube = False
    has_rotor = False
    has_dildo = False


    #CHEATS
    enable_date_hints = False
    cheat_gallery_unlock = False
    cheat_achievement_unlock = False

    #DATE STEPS
    temp_girl = "pr"
    temp_date = "1"
    temp_step = 0



    #ACHIEVEMENTS
    a_locker_hole = False
    a_locker_peek_all = False
    a_night_swimming = False
    a_changing_spy = False
    a_shower_accident = False
    a_shower_surprise = False
    a_shower_spy = False
    a_pe_class = False
    a_panties_steal = False
    a_basket_sex = False
    a_beach_sex = False
    a_park_blow = False
    a_tennis_sex = False
    a_gym_sex = False
    a_pool_sex = False
    a_store_sex = False
    a_pr_nude_1 = False
    a_ot_nude_1 = False
    a_sp_nude_1 = False
    a_sh_nude_1 = False
    a_oj_nude_1 = False
    a_jd_nude_1 = False
    a_t_streaming = False
    a_t_table = False
    a_bar_sex = False
    a_sp_swimming = False
    a_sh_swimming = False
    a_sm_meet = False
    a_pr_library_bj = False
    a_exhib_girl = False
    a_exhib_girl_dildo = False
    a_sh_beach_bj = False
    a_sp_beach_bj = False
    a_ot_shower_tj = False
    a_md_meet = False
    a_ar_fence_sex = False
    a_sit_no_panties = False
    a_locker_masturbation = False
    a_ot_shower_sex = False
    a_pr_maid_sex = False
    a_sh_running_sex = False
    a_ot_rooftop_bj = False
    a_oj_tennis_fj = False
    a_oj_beach_titjob = False
    a_pr_park_assjob = False
    a_oj_changing_sex = False
    a_isa_running_sex = False      
    a_r_skinnydipping_sex = False
    a_ot_private_stream = False
    a_r_aryn_beach = False
    a_r_chika_sex = False
    a_r_md_bathroom = False
    a_sp_work_sex = False
    a_t_beach_voyeur = False
    a_t_showers_voyeur = False
    a_t_showers_sex = False
    a_t_beach_handjob = False

    
    a_aryn_pool_sex = False
    a_md_tennis_sex = False
    a_sp_basket_sex = False
    a_sh_library_sex = False
    a_r_rachel_sex = False
    a_r_mikan_sex = False
    
    a_r_serenity_sex = False
    a_sm_fastfood_tj = False
    a_sm_changing_sex = False
    a_movie_hj = False


    achievement_list = [
        ## FLAG / TITLE / DESCRIPTION / HINT
        Achievement("a_pr_nude_1","Violet's Message", "Got the first lewd picture from Violet.", "Increase Violet's affection until you receive something."),
        Achievement("a_pr_library_bj","Violet's Helping Hand", "Got a hand job from Violet in the library.", "Talk to Violet in the library after you're really close."),
        Achievement("a_pr_maid_sex","Violet as a Maid", "Have sex with Violet in the Maid Cafe.", "Find Violet in the Maid Cafe after you're really close and she has high desire."),
        Achievement("a_pr_park_assjob","An ass job!?", "Had Violet do an assjob in the park.", "Find Violet in the Park after you're really close and she has high desire."),

        Achievement("a_ot_nude_1","Molly's Message", "Got the first lewd picture from Molly.", "Increase Molly's affection until you receive something."),
        Achievement("a_ot_rooftop_bj","Molly's Rooftop Blow", "Got a blowjob from Molly in the rooftop.", "Find Molly in the rooftop after you're really close."),
        Achievement("a_ot_shower_tj","Molly's Shower Fun", "Got a titjob from Molly in the showers.", "Find Molly in the swimming pool after you're really close."),
        Achievement("a_ot_shower_sex","Molly's Shower Sex", "Have sex with Molly in the showers.", "Find Molly in the swimming pool after you're really close and she has high desire."),
        Achievement("a_ot_private_stream","Molly's Private Stream", "Ask Molly to do a private stream for you.", "With high enough desire, talk to Molly while she's streaming."),

        Achievement("a_sp_nude_1","Amy's Message", "Got the first lewd picture from Amy.", "Increase Amy's affection until you receive something."),
        Achievement("a_sp_beach_bj","Amy's Beach Surprise", "Got a blowjob from Amy at the beach.", "Swim with Amy in the beach on Sundays after you're really close."),
        Achievement("a_sp_work_sex","Amy's Work Break", "Had sex with Amy in the Fast Food Restaurant.", "Talk to Amy at the Fast Food Restaurant while she's at work with high enough desire."),
        Achievement("a_sp_basket_sex","Playing on Amy's Court", "Had sex with Amy in the Basketball Court.", "Talk to Amy at the Basketball Court after you're really close and with high enough desire."),
        
        Achievement("a_sh_nude_1","Lily's Message", "Got the first lewd picture from Lily.", "Increase Lily's affection until you receive something."),
        Achievement("a_sh_beach_bj","Lily's Beach Surprise", "Got a blowjob from Lily at the beach.", "Swim with Lily in the beach on Sundays after you're really close."),
        Achievement("a_sh_running_sex","Lily's Warm Up", "Have sex with Lily in the running field.", "Find Lily in the running field after you're really close and she has high desire."),
        Achievement("a_sh_library_sex","Lily's Library Lesson", "Have sex with Lily in the school's Library.", "Find Lily in the school's Library after you're really close and she has high desire."),

        Achievement("a_oj_nude_1","Elizabeth's Message", "Got the first lewd picture from Elizabeth.", "Increase Elizabeth's affection until you receive something."),
        Achievement("a_oj_tennis_fj","Bullied in the Court", "Got a footjob from Elizabeth.", "Find Elizabeth in the Tennis Court after you're really close."),
        Achievement("a_oj_beach_titjob","Between a Swimsuit", "Got a titjob from Elizabeth at the beach.", "Find Elizabeth at the Beach after you're really close and she has high desire."),
        Achievement("a_oj_changing_sex","Quietly Changing", "Had sex with Elizabeth in a changing room.", "Find Elizabeth in the Clothing Store after you're really close and she has high desire.."),


        Achievement("a_jd_nude_1","Jaiden's Message", "Got the first lewd picture from Jaiden.", "Increase Jaiden's affection (in act 2) until you receive something."),

        Achievement("a_t_table","Like a Student Again", "Spied on Claire masturbating in the classroom.", "Maybe it's worth to check the school in a day where classes end earlier."),
        Achievement("a_t_streaming","Perverted Stream", "Saw Claire's cam show.", "You might find something interesting on your computer at night on a weekend..."),
        Achievement("a_t_beach_voyeur","Perverted Paparazzi", "Saw Claire's taking pictures at the beach.", "Check the beach in the morning on Claire's day off..."),
        Achievement("a_t_beach_handjob","Paparazzi' Helping Hand", "Let Claire give you a handjob at the beach.", "Check the beach in the morning on Claire's day off, with high enough affection."),
        Achievement("a_t_showers_voyeur","Peeking Partner", "Spied on the woman's showers with Claire.", "Check the sports center's showers in the afternoon on Claire's day off..."),
        Achievement("a_t_showers_sex","Two Perverts Take a Shower", "Had sex with Claire in the showers.", "Check the sports center's showers in the afternoon on Claire's day off, with high enough affection."),

        Achievement("a_locker_hole","A Pervert's Blessing", "Found the peeping hole in the lockers.", "You might find something unexpected if you go change early in school."),
        Achievement("a_locker_peek_all","Early Bird Takes the Worm", "Spied on all the girls changing.", "If you're able to spy on the girls' locker room, try changing early in the morning."),
        Achievement("a_locker_masturbation","Can't Keep Hands out of Panties", "Seen a girl masturbate in the locker room.", "If a girl has very high desire and you peek at the school's lockers..."),
        Achievement("a_sit_no_panties","Going Commando", "Seen a girl with no panties during class.", "If a girl has very high desire and you sit behind her..."),
        Achievement("a_movie_hj","Movie Night", "Got a handjob from a girl during the movies.", "If a girl has very high desire and you go see a movie..."),
        Achievement("a_night_swimming","A Beautiful Night", "Seen a girl swim naked in the moonlight.", "There's a chance you'll find someone in the beach at night or midnight."),
        Achievement("a_r_skinnydipping_sex","A Lewd Night", "Had sex while skinny dipping in the beach.", "Keep finding the skinny dipping girl at the beach at night or midnight."),
        Achievement("a_changing_spy","A Change in Style", "Spied on a girl changing clothes.", "Find someone in the clothing store's changing room."),
        Achievement("a_shower_accident","Peeking Gone Wrong", "Got caught while spying in the showers.", "If you sneak into the showers during the evening you might get found out..."),
        Achievement("a_shower_surprise","Peeking Gone Sexual", "Got a surprise while spying in the showers.", "If you get caught sneaking in the showers with a high charisma, things may work out."),
        Achievement("a_shower_spy","A Risky Peek", "Got to spy on a girl taking a shower.", "Spy on a girl taking a shower."),
        Achievement("a_pe_class","Sweaty Class", "Took part in a Physical Education class.", "After the first week, friday classes are special."),
        Achievement("a_panties_steal","Panties Thief", "Stole some panties during P.E. class.", "You might have a certain opportunity during friday classes."),
        Achievement("a_basket_sex","Basketball Charmer", "Had sex with a girl in the Basketball Court.", "With high enough charisma, visit the Basketball Court."),
        Achievement("a_beach_sex","Beach Enjoyer", "Had sex with a girl in the Beach.", "With high enough charisma, visit the Beach."),
        Achievement("a_pool_sex","Pool Pervert", "Had sex with a girl in the Swimming Pool.", "With high enough charisma, visit the Swimming Pool."),
        Achievement("a_park_blow","Park Deep Throat", "Let a girl in the park give you a blowjob.", "With high enough charisma, visit the Park."),
        Achievement("a_tennis_sex","Tennis Match", "Had sex with a girl in the Tennis Court.", "With high enough charisma, visit the Tennis Court."),
        Achievement("a_exhib_girl","Surprise at Midnight", "You ran into an exhibitionist in the park.", "The park is awfully quiet during Sunday's midnights..."),
        Achievement("a_exhib_girl_dildo","Another Surprise at Midnight", "You ran into an exhibitionist in the park and her dildo.", "The park is awfully quiet during Sunday's midnights... (again)"),
        Achievement("a_ar_fence_sex","On the Fence", "Found Aryn stuck in the Park's fence.", "There's a chance you'll meet Aryn if you walk in the Park during the day when no one else is there..."),
        Achievement("a_r_aryn_beach","Octo Surprise", "Saved Aryn from an Octopus.", "After you've met Aryn, you might see her at the beach in the evening."),
        Achievement("a_aryn_pool_sex","The Good Kind of CPR", "Saved Aryn from drowning.", "After you've met Aryn, you might see her at the swimming pools in the morning or noon."),
        Achievement("a_isa_running_sex","Complete 180", "Had sex with Isabelle in the Running Field.", "Something might happen if you go to the Running Field in the evening with enough Charisma."),  
        Achievement("a_r_chika_sex","The Best Kind of Reference", "Had sex with Chika in the Bookstore.", "Check the Bookstore's Adult Section during school hours with high enough Charisma."),         
        Achievement("a_r_rachel_sex","Unlucky Neighbor", "Had sex with Rachel in your Apartment.", "There's a chance you'll find someone when you back to your apartment at night, after you have high enough Charisma."),       
        Achievement("a_r_serenity_sex","Lewd Hotel", "Had sex with Serenity.", "There's a chance you'll find someone when you go to the Nightclub's Bar, after you have high enough Charisma."),       
        Achievement("a_r_mikan_sex","Surprise in the Mall", "Had sex with Mikan.", "With high charisma, find Mikan in the Shopping Mall's food court during the evening. Keep meeting her there."),       
        Achievement("a_store_sex","Clothing Store Quickie", "Had sex with the clerk in the Clothing Store.", "Follow the Diviner quest line until you get new clothes."),
        Achievement("a_gym_sex","Gym Enthusiast", "Had sex with a girl in the Gym.", "Follow the Diviner quest line until you fully explore the Gym."),
        Achievement("a_bar_sex","One Night(club) Stand", "Had sex with a girl in the Nightclub.",  "Follow the Diviner quest line until you fully explore the Nightclub."),
        Achievement("a_sp_swimming","Swimming in the Deep", "You went swimming with Amy at the Beach.",  "Make a choice at the Beach after you're close to both Amy and Lily."),
        Achievement("a_sh_swimming","Swimming in the Shallow", "You went swimming with Lily at the Beach.",  "Make a choice at the Beach after you're close to both Amy and Lily."),        
        Achievement("a_sm_meet","Met a Milf", "You've properly met Samantha.",  "Check the Fast Food on a weekday morning after you're close enough with Lily."),  
        Achievement("a_sm_fastfood_tj","Curiosity got you...", "Samantha gave you a tit job during work hours.",  "Check the Fast Food on a weekday morning after you're close enough with Lily, and say you're not satisfied."),  
        Achievement("a_sm_changing_sex","Milf's Lingerie", "You've had sex with Samantha at the Clothing Store.",  "Check the Clothing Store on a weekend night after you're close enough with Samantha."),
        Achievement("a_md_meet","Met a Maid", "You've properly met Alice.",  "Check the Night Club on a weekend night after you're close enough with Elizabeth."),
        Achievement("a_r_md_bathroom","Bathroom Quickie", "You've had sex with Alice in the Nightclub.",  "Check the Night Club on a weekend night after you're close enough with Elizabeth."),
        Achievement("a_md_tennis_sex","Private Training Room", "You've had sex with Alice in the Tennis Court.",  "Check the Tennis Court on the weekends after you're close enough with Alice.")


    ]


    
    


    #QUEST FLAGS    
    q_charisma_1_to_2 = False
    q_charisma_2_to_3 = False
    q_charisma_3_to_4 = False
    q_charisma_4_to_5 = False

    #PHONE SCREEN VARIABLES
    phone_what_screen = "gallery"
    phone_gallery_filter = " "
    phone_what_wallpaper = ""


    #DATE SCREEN VARIABLES
    date_score = 0.0
    date_next = 10.0
    date_sex = 50.0
    date_who = ""

    #MAP SCREEN VARIABLES
    temp_xpos = 0.0
    temp_ypos = 0.0
    map_screen_hint_open = False

    #GIRL LOCATION VARIABLES

    #PROMO VARIABLES
    promo_pic_to_unlock = ""
    pic_path = ""

    #side characters first, main characters last
    where_girls = ["dv","md","sm","jd","oj","sh","sp","ot","pr","t","vn"]
    where_is_pr = [""]
    where_is_ot = [""]
    where_is_sp = [""]
    where_is_sh = [""]
    where_is_oj = [""]
    where_is_t = [""]
    where_is_dv = [""]
    where_is_sm = [""]
    where_is_md = [""]
    where_is_jd = [""]
    where_is_vn = [""]

    #dialogue colors
    p_color = "#dbc046"
    t_color = "#a270fd"
    pr_color = "#c65cf7"
    ot_color = "#807df0"
    sp_color = "#f7b45c"
    sh_color = "#c7fcff"
    oj_color = "#f5a4b4"

    sm_color = "#807df0"
    md_color ="#ececec"

    jd_color = "#cc4598"
    vn_color ="#a06847"
    

    def is_girl_in_location(girl,location):
        if "where_is_"+girl in globals():
            return location in globals()["where_is_"+girl]
        return False
        
    def can_start_act_2():
        if(refuse_act_2==True):
            return False
        if(act_1==False):
            return False
        if(t.affection<6):
            return False        
        if(act_2_wait_for_saturday==True):
            return False

        if(pr.affection==10):
            return True
        if(ot.affection==10):
            return True
        if(sp.affection==10):
            return True
        if(sh.affection==10):
            return True
        if(oj.affection==10):
            return True
        
        return False


    def will_jd_cockblock(where = ""):

        if(where=="sit_behind"):
            if(act_2==True and jd.affection<4):
                return True
            else:
                return False        
        else:
            if(act_2==True and jd.affection<=5):
                return True
            else:
                return False



    def check_where_girl_is():
        global where_is_pr
        global where_is_ot
        global where_is_sp
        global where_is_sh
        global where_is_oj
        global where_is_t
        global where_is_dv
        global where_is_sm
        global where_is_md
        global where_is_jd
        global where_is_vn

        #WEEKDAYS
        if(weekday!="sat" and weekday!="sun"):
            if(timeOfDay=="morning"):

                #MAIN
                where_is_pr = ["park"]
                where_is_ot = ["shopping_district","bookstore"]
                where_is_sp = ["sports_center","basketball_court"]
                where_is_sh = ["sports_center","running_field"]
                where_is_oj = ["school","library"]
                if(found_peeping_hole):
                    where_is_t = ["school","office"]
                else:
                    where_is_t = ["school","lockers"]


                #WED FIX
                if(weekday=="wed"):
                    where_is_pr = ["shopping_district","bookstore"]
                    where_is_ot = ["sports_center","swimming_pool"]
                    where_is_sp = ["park"]
                    where_is_sh = ["shopping_district","fast_food"]
                    where_is_oj = ["sports_center","tennis_court"]



                #ACT 2
                if(act_2):
                    where_is_jd = ["school","rooftop"]
                    where_is_vn = ["school","office"]

                #SIDE
                if sh.affection>=9 or (sh.affection>=3 and mommy_cheatcode):
                    if(weekday!="wed"):
                        where_is_sm = ["shopping_district","fast_food"]
                else:                    
                    where_is_sm = [""]
                where_is_dv = [""]
                where_is_md = [""]

            if(timeOfDay=="noon"):

                #MAIN
                where_is_pr = ["school"]
                where_is_ot = ["school"]
                where_is_sp = ["school"]
                where_is_sh = ["school"]
                where_is_oj = ["school"]
                where_is_t = ["school"]
                #ACT 2
                if(act_2):
                    where_is_jd = ["school"]
                    where_is_vn = ["school","office"]
                
                #SIDE

                where_is_sm = [""]
                where_is_dv = [""]
                where_is_md = [""]

            if(timeOfDay=="evening"):
                
                #MAIN
                where_is_pr = ["school","library"]
                where_is_ot = ["school", "rooftop"]
                where_is_sp = ["school", "cafeteria"]
                where_is_sh = ["school", "cafeteria"]
                where_is_oj = ["school", "front_gate"]
                where_is_t = ["school"]
                #ACT 2
                if(act_2):
                    where_is_jd = ["school"]
                    where_is_vn = ["school","office"]
                
                #SIDE
                if(met_sm and weekday=="mon"):
                    where_is_sm = ["sports_center","swimming_pool"]
                else:                    
                    where_is_sm = [""]
                where_is_dv = [""]
                where_is_md = [""]

            if(timeOfDay=="night"):
                
                #MAIN
                where_is_pr = ["shopping_district","maid_cafe"]
                where_is_ot = ["apartment", "computer"]
                where_is_sp = ["shopping_district", "fast_food"]
                where_is_sh = ["school", "library"]
                where_is_oj = ["shopping_district", "clothing_store"]
                where_is_t = ["school","office"]
                #ACT 2
                if(act_2):
                    where_is_jd = ["school","cafeteria"]
                    where_is_vn = ["school","office"]
                
                #SIDE
                where_is_sm = [""]
                where_is_dv = [""]
                where_is_md = [""]
            
            if(timeOfDay=="midnight"):
                
                #MAIN
                where_is_pr = ["pr_home"]
                where_is_ot = ["ot_home"]
                where_is_sp = ["sp_home"]
                where_is_sh = ["sh_home"]
                where_is_oj = ["oj_home"]
                where_is_t = [""]
                #ACT 2
                if(act_2):
                    where_is_jd = [""]
                    where_is_vn = [""]
                
                #SIDE
                where_is_sm = [""]
                where_is_dv = ["alleyway"]
                where_is_md = [""]

        #SATURDAY
        if(weekday=="sat"):
            if(timeOfDay=="morning"):

                #MAIN
                where_is_pr = ["shopping_district","bookstore"]
                where_is_ot = ["sports_center","swimming_pool"]
                where_is_sp = ["park"]
                where_is_sh = ["shopping_district","fast_food"]
                where_is_oj = ["sports_center","tennis_court"]
                if(found_peeping_hole):
                    where_is_t = ["school","office"]
                else:
                    where_is_t = ["school","lockers"]
                #ACT 2
                if(act_2):
                    where_is_jd = ["school","cafeteria"]
                    where_is_vn = ["school","office"]

                #SIDE
                where_is_sm = [""]
                where_is_dv = [""]
                if md.affection>=1:
                    where_is_md = ["sports_center","tennis_court"]
                else:                    
                    where_is_md = [""]

            if(timeOfDay=="noon"):

                #MAIN
                where_is_pr = ["school"]
                where_is_ot = ["school"]
                where_is_sp = ["school"]
                where_is_sh = ["school"]
                where_is_oj = ["school"]
                where_is_t = ["school"]
                #ACT 2
                if(act_2):
                    where_is_jd = ["school"]
                    where_is_vn = ["school","office"]
                
                #SIDE
                where_is_sm = [""]
                where_is_dv = [""]
                where_is_md = [""]

            if(timeOfDay=="evening"):
                
                #MAIN
                where_is_pr = ["school","library"]
                where_is_ot = ["ot_home"]
                where_is_sp = ["shopping_district", "bookstore"]
                where_is_sh = ["shopping_district", "bookstore"]
                where_is_oj = ["beach"]
                where_is_t = ["school","office"]
                #ACT 2
                if(act_2):
                    where_is_jd = [""]
                    where_is_vn = ["school","office"]
                
                #SIDE
                where_is_sm = [""]
                where_is_dv = [""]
                where_is_md = [""]

            if(timeOfDay=="night"):
                
                #MAIN
                where_is_pr = ["pr_home"]
                where_is_ot = ["ot_home"]
                where_is_sp = ["sp_home"]
                where_is_sh = ["sh_home"]
                where_is_oj = ["oj_home"]
                where_is_t = ["school"]
                #ACT 2
                if(act_2):
                    where_is_jd = [""]
                    where_is_vn = [""]
                
                #SIDE
                if sm.affection>=1:
                    where_is_sm = ["shopping_district", "clothing_store"]
                else:
                    where_is_sm = [""]
                where_is_dv = [""]
                if oj.affection>=9 or (oj.affection>=3 and master_cheatcode):
                    where_is_md = ["night_club"]
                else:                    
                    where_is_md = [""]
            
            if(timeOfDay=="midnight"):
                
                #MAIN
                where_is_pr = ["pr_home"]
                where_is_ot = ["ot_home"]
                where_is_sp = ["sp_home"]
                where_is_sh = ["sh_home"]
                where_is_oj = ["oj_home"]
                where_is_t = [""]
                #ACT 2
                if(act_2):
                    where_is_jd = [""]
                    where_is_vn = [""]
                
                #SIDE
                where_is_sm = [""]
                where_is_dv = ["alleyway"]
                where_is_md = [""]

        #SUNDAY
        if(weekday=="sun"):
            if(timeOfDay=="morning"):

                #MAIN
                where_is_pr = ["shopping_district","bookstore"]
                where_is_ot = ["sports_center","swimming_pool"]
                where_is_sp = ["park"]
                where_is_sh = ["shopping_district","fast_food"]
                where_is_oj = ["sports_center","tennis_court"]
                where_is_t = ["beach"]
                #ACT 2
                if(act_2):
                    where_is_jd = ["beach"]
                    where_is_vn = [""]

                #SIDE
                where_is_sm = [""]
                where_is_dv = [""]
                if md.affection>=1:
                    where_is_md = ["sports_center","tennis_court"]
                else:                    
                    where_is_md = [""]

            if(timeOfDay=="noon"):

                #MAIN
                where_is_pr = ["pr_home"]
                where_is_ot = ["ot_home"]
                where_is_sp = ["beach"]
                where_is_sh = ["beach"]
                where_is_oj = ["oj_home"]
                if(act_2):
                    where_is_t = ["t_home","apartment_building","apartment_hallway"]
                else:
                    where_is_t = [""]
                #ACT 2
                if(act_2):
                    if(jd_beach_fight):
                        where_is_jd = ["",""]
                    else:
                        where_is_jd = ["shopping_mall","food_court"]
                    where_is_vn = [""]
                
                #SIDE
                where_is_sm = [""]
                where_is_dv = [""]
                where_is_md = [""]

            if(timeOfDay=="evening"):
                
                #MAIN
                where_is_pr = ["pr_home"]
                where_is_ot = ["ot_home"]
                where_is_sp = ["shopping_district", "bookstore"]
                where_is_sh = ["shopping_district", "bookstore"]
                where_is_oj = ["beach"]
                where_is_t = ["sports_center","showers"]
                #ACT 2
                if(act_2):
                    where_is_jd = [""]
                    where_is_vn = [""]
                
                #SIDE
                where_is_sm = [""]
                where_is_dv = [""]
                where_is_md = [""]

            if(timeOfDay=="night"):
                
                #MAIN
                where_is_pr = ["pr_home"]
                where_is_ot = ["ot_home"]
                where_is_sp = ["sp_home"]
                where_is_sh = ["sh_home"]
                where_is_oj = ["oj_home"]
                where_is_t = ["apartment","computer"]
                #ACT 2
                if(act_2):
                    where_is_jd = [""]
                    where_is_vn = [""]
                
                #SIDE
                if sm.affection>=1:
                    where_is_sm = ["shopping_district", "clothing_store"]
                else:
                    where_is_sm = [""]
                where_is_dv = [""]
                if oj.affection>=9 or (oj.affection>=3 and master_cheatcode):
                    where_is_md = ["night_club"]
                else:                    
                    where_is_md = [""]
            
            if(timeOfDay=="midnight"):
                
                #MAIN
                where_is_pr = ["pr_home"]
                where_is_ot = ["ot_home"]
                where_is_sp = ["sp_home"]
                where_is_sh = ["sh_home"]
                where_is_oj = ["oj_home"]
                where_is_t = [""]
                #ACT 2
                if(act_2):
                    where_is_jd = [""]
                    where_is_vn = [""]
                
                #SIDE
                where_is_sm = [""]
                where_is_dv = ["alleyway"]
                where_is_md = [""]
    

    def add_desire_when_sleep():
        global pr_days_pent_up
        global ot_days_pent_up
        global sp_days_pent_up
        global sh_days_pent_up
        global oj_days_pent_up

        if(pr.affection>=9):
            if(pr.desire>=100):
                pr_days_pent_up += 1
            add_desire("pr",3,False)
        if(ot.affection>=9):
            if(ot.desire>=100):
                ot_days_pent_up += 1
            add_desire("ot",3,False)
        if(sp.affection>=9):
            if(sp.desire>=100):
                sp_days_pent_up += 1
            add_desire("sp",3,False)
        if(sh.affection>=9):
            if(sh.desire>=100):
                sh_days_pent_up += 1
            add_desire("sh",3,False)
        if(oj.affection>=9):
            if(oj.desire>=100):
                oj_days_pent_up += 1
            add_desire("oj",3,False)

    def has_seen_date_step():
        if(temp_girl=="pr" and pr.affection>=9):
            return True
        if(temp_girl=="ot" and ot.affection>=9):
            return True
        if(temp_girl=="sp" and sp.affection>=9):
            return True
        if(temp_girl=="sh" and sh.affection>=9):
            return True
        if(temp_girl=="oj" and oj.affection>=9):
            return True

        key = temp_girl+"_date_"+temp_date+"_step_"+temp_step
        return key in seen_date_steps

    def see_date_step():
        if(has_seen_date_step()==False):
            key = temp_girl+"_date_"+temp_date+"_step_"+temp_step            
            seen_date_steps.append(key)

    def init_date_step(girl, date):
        global temp_girl
        global temp_date
        global temp_step
        
        temp_girl = girl
        temp_date = date
        temp_step = "0"
    
    def set_date_step(n):
        global temp_step
        temp_step = str(n)



    def start_date(start_score, next_threshold, sex_threshold, who):
        global date_score
        global date_next
        global date_sex
        global date_who

        if(enable_date_hints):
            init_date_hints()
        else:
            reset_date_hints()

        date_score = start_score
        date_next = next_threshold
        date_sex = sex_threshold
        date_who = who
        config.rollback_enabled = persistent.enable_date_rollback
        renpy.show_screen("DateUI")

    

    def end_date():
        if(persistent.enable_date_rollback==False):
            renpy.block_rollback()
            config.rollback_enabled = True
        renpy.hide_screen("DateUI")

    def init_date_hints():
        global date_hint_minus_15
        global date_hint_minus_10
        global date_hint_minus_5
        global date_hint_0
        global date_hint_5
        global date_hint_10
        global date_hint_15
        global date_hint_20
        
        date_hint_minus_15 = "{color=#c44}{b}(-15){/b}{/color}"
        date_hint_minus_10 = "{color=#c44}{b}(-10){/b}{/color}"
        date_hint_minus_5 = "{color=#c44}{b}(-5){/b}{/color}"
        date_hint_0 = "{b}(+0){/b}"
        date_hint_5 = "{color=#cc2}{b}(+5){/b}{/color}"
        date_hint_10 = "{color=#cc2}{b}(+10){/b}{/color}"
        date_hint_15 = "{color=#cc2}{b}(+15){/b}{/color}"
        date_hint_20 = "{color=#cc2}{b}(+20){/b}{/color}"

    def reset_date_hints():
        global date_hint_minus_15
        global date_hint_minus_10
        global date_hint_minus_5
        global date_hint_0
        global date_hint_5
        global date_hint_10
        global date_hint_15
        global date_hint_20
        
        date_hint_minus_15 = ""
        date_hint_minus_5 = ""
        date_hint_0 = ""
        date_hint_5 = ""
        date_hint_10 = ""
        date_hint_15 = ""
        date_hint_20 = ""


    def add_date_score(n, play_sound=True):
        global date_score
        date_score+=n
        if(play_sound==True):
            if(n>0):
                renpy.play("sound/choice_positive.wav","sound")
            else:
                renpy.play("sound/choice_negative.wav","sound")

    def add_desire(who, n, play_notification=True):

        if(_in_replay is not None):
            return
        
        if(unlock_desire is False):
            return

        who_character =  globals()[who]

        
        if(who_character.affection<9):
            return

        if(n>0):
            if(who=="oj"):
                n *= 1 + renpy.random.random()/2
            else:
                n *= globals()[who+"_desire_gain_multiplier"]

        else:
            n *= globals()[who+"_desire_loss_multiplier"]

        n = math.ceil(n)

        who_character.desire+=n

        if(who_character.desire>100):
            who_character.desire = 100
        
        
        if(who_character.desire<0):
            who_character.desire = 0
        
        if(play_notification==True):
            renpy.show_screen("DesireUI",who=who)
            if(n>0):
                renpy.play("sound/choice_positive.wav","sound")
                narrator("{color=#faf}"+who_character.name+"'s desire has increased (+"+str(n)+")")
            else:
                globals()[who+"_days_pent_up"] = 0
                renpy.play("sound/choice_negative.wav","sound")
                narrator("{color=#faf}"+who_character.name+"'s desire has decreased ("+str(n)+")")
            renpy.hide_screen("DesireUI")
            renpy.with_statement(dissolve)




    def unlock_scene(s):
        global unlocked_scenes
        if(s not in unlocked_scenes):
            unlocked_scenes.append(s)
    
    def unlock_achievement(a, showMessage = True):
        if(globals()[a] == False):
            if(showMessage==True):
                renpy.notify("You've got an achievement!")
            globals()[a] = True

    def unlock_gallery_by_affection():
        if(pr.affection>=4):
            unlock_scene("pr_send_nude_1")
        if(pr.affection>=6):
            unlock_scene("pr_send_nude_2")
        if(pr.affection>=8):
            unlock_scene("pr_send_nude_3")
        if(pr.affection>=9):
            unlock_scene("pr_date_sex")
        if(pr.affection>=10):
            unlock_scene("pr_locker_sex")

        if(ot.affection>=4):
            unlock_scene("ot_send_nude_1")
        if(ot.affection>=6):
            unlock_scene("ot_send_nude_2")
        if(ot.affection>=8):
            unlock_scene("ot_send_nude_3")
        if(ot.affection>=9):
            unlock_scene("ot_date_sex")
        if(ot.affection>=10):
            unlock_scene("ot_locker_sex")

        if(sp.affection>=4):
            unlock_scene("sp_send_nude_1")
        if(sp.affection>=6):
            unlock_scene("sp_send_nude_2")
        if(sp.affection>=8):
            unlock_scene("sp_send_nude_3")
        if(sp.affection>=9):
            unlock_scene("sp_date_sex")
        if(sp.affection>=10):
            unlock_scene("sp_locker_sex")

        if(sh.affection>=4):
            unlock_scene("sh_send_nude_1")
        if(sh.affection>=6):
            unlock_scene("sh_send_nude_2")
        if(sh.affection>=8):
            unlock_scene("sh_send_nude_3")
        if(sh.affection>=9):
            unlock_scene("sh_date_sex")
        if(sh.affection>=10):
            unlock_scene("sh_locker_sex")

        if(oj.affection>=4):
            unlock_scene("oj_send_nude_1")
        if(oj.affection>=6):
            unlock_scene("oj_send_nude_2")
        if(oj.affection>=8):
            unlock_scene("oj_send_nude_3")
        if(oj.affection>=9):
            unlock_scene("oj_date_sex")
        if(oj.affection>=10):
            unlock_scene("oj_locker_sex")

        
        if(t.affection>=2):
            unlock_scene("t_office_handjob")
        if(t.affection>=3):
            unlock_scene("t_office_blowjob")
        if(t.affection>=4):
            unlock_scene("t_office_titjob")
        if(t.affection>=6):
            unlock_scene("t_office_sex")


    def fix_pics():
        if(pr.affection>=4):
            unlock_pic("cut pr_nude_1")
        if(pr.affection>=6):
            unlock_pic("cut pr_nude_2")

        if(ot.affection>=4):
            unlock_pic("cut ot_nude_1")
        if(ot.affection>=6):
            unlock_pic("cut ot_nude_2")

        if(sp.affection>=4):
            unlock_pic("cut sp_nude_1")
        if(sp.affection>=6):
            unlock_pic("cut sp_nude_2")

        if(sh.affection>=4):
            unlock_pic("cut sh_nude_1")
        if(sh.affection>=6):
            unlock_pic("cut sh_nude_2")

        if(oj.affection>=4):
            unlock_pic("cut oj_nude_1")
        if(oj.affection>=6):
            unlock_pic("cut oj_nude_2")


    def fix_gallery_scenes():
        if(a_ar_fence_sex):
            unlock_scene("r_aryn_park_sex")

        if(a_aryn_pool_sex):
            unlock_scene("r_aryn_pool_sex")
            
        if(a_r_aryn_beach):
            unlock_scene("r_aryn_beach")
            
        if(a_r_serenity_sex):
            unlock_scene("r_serenity_sex")
            
        if(a_r_rachel_sex):
            unlock_scene("r_rachel_sex")
            
        if(a_r_chika_sex):
            unlock_scene("r_chika_sex")
            
        if(a_isa_running_sex):
            unlock_scene("r_isabelle_field_sex")
            
        if(a_tennis_sex):
            unlock_scene("r_tennis_sex")
            
        if(a_store_sex):
            unlock_scene("r_store_sex")
            
        if(a_r_skinnydipping_sex):
            unlock_scene("r_skinnydipping_sex")
            
        if(a_shower_surprise):
            unlock_scene("r_shower_sex")
            
        if(a_pool_sex):
            unlock_scene("r_pool_tj")
            unlock_scene("r_pool_sex")
            
        if(a_park_blow):
            unlock_scene("r_park_blow")
            
        if(a_gym_sex):
            unlock_scene("r_gym_sex")
            
        if(a_exhib_girl):
            unlock_scene("r_exhib")
            
        if(a_beach_sex):
            unlock_scene("r_beach_tj")
            unlock_scene("r_beach_sex")
            
        if(a_basket_sex):
            unlock_scene("r_basket_sex")
            
        if(a_bar_sex):
            unlock_scene("r_bar_sex")


    def unlock_pic(pic):
        global pic_list
        if(pic not in pic_list):
            pic_list.append(pic)



    def has_pic(pic):
        return pic in pic_list

    def has_date_pending():
        if(pr.affection==4 or pr.affection==6 or pr.affection==8):
            return True
        if(ot.affection==4 or ot.affection==6 or ot.affection==8):
            return True
        if(sp.affection==4 or sp.affection==6 or sp.affection==8):
            return True
        if(sh.affection==4 or sh.affection==6 or sh.affection==8):
            return True
        if(oj.affection==4 or oj.affection==6 or oj.affection==8):
            return True

    def fix_achievements():
        if(found_peeping_hole==True):
            unlock_achievement("a_locker_hole",False)
        if(pr.affection>=4):
            unlock_achievement("a_pr_nude_1",False)
        if(ot.affection>=4):
            unlock_achievement("a_ot_nude_1",False)
        if(sh.affection>=4):
            unlock_achievement("a_sh_nude_1",False)
        if(met_sm == True):
            unlock_achievement("a_sm_meet",False)

    def get_weekdays():
        __weekday = (currentDay% 7)
        weekday = weekdays[__weekday]
        return weekdays[__weekday]

    def get_timeOfDay():
        __timeOfDay = (currentTime% 5)
        timeOfDay = timesOfDay[__timeOfDay]
        return timesOfDay[__timeOfDay]

    def update_time():
        global weekday
        global timeOfDay
        weekday = get_weekdays()
        timeOfDay = get_timeOfDay()

    def pass_time(n):
        global currentTime
        currentTime += n
        update_time()

    def increase_affection(who, n, customNotification=""):
        char = globals()[who]
        char.affection +=n
        globals()[who] = char
        if(customNotification==""):
            renpy.notify("You and "+char.name+" got closer!")
        else:
            renpy.notify(customNotification)

    def updateDailyVariables():
        fixBugDaily()
        global got_changed
        global in_class
        global reading_pr
        global reading_ot
        global reading_sp
        global reading_sh
        global reading_oj
        global steal_panties_pr
        global steal_panties_ot
        global steal_panties_sp
        global steal_panties_sh
        global steal_panties_oj
        global stolen_panties_today
        global went_gym
        global went_bar
        global went_movies
        global t_office_masturbation_seen
        global refuse_act_2
        global jd_blocked_call
        global jd_beach_fight
        got_changed = False
        in_class = False
        update_all_closeness()
        reading_pr = False
        reading_ot = False
        reading_sp = False
        reading_sh = False
        reading_oj = False
        steal_panties_pr = False
        steal_panties_ot = False
        steal_panties_sp = False
        steal_panties_sh = False
        steal_panties_oj = False
        stolen_panties_today = False
        went_gym = False
        went_bar = False
        went_movies = False
        t_office_masturbation_seen = False
        refuse_act_2 = False
        jd_blocked_call = False
        jd_beach_fight = False

    
    def updateWeeklyVariables():
        global went_date_pr
        global went_date_ot
        global went_date_sp
        global went_date_sh
        global went_date_oj
        global xray
        global went_dv
        global fakeCharisma
        global fakeLuck
        global went_sex_shop

        went_date_pr = False
        went_date_ot = False
        went_date_sp = False
        went_date_sh = False
        went_date_oj = False
        xray = False
        went_dv = False
        fakeCharisma = False
        fakeLuck = False
        went_sex_shop = False

        renpy.notify("It's the start of a new week!")
            
    def playIfNotPlaying(file, u='music'):
        if(renpy.music.get_playing(u)!=file):
            renpy.music.play(file)

    def skipUntilWeekday(wd):
        global currentTime
        global currentDay
        while weekday!=wd:
            currentTime = 0
            currentDay+=1
            update_time()
            updateDailyVariables()
            if(weekday=="mon"):
                updateWeeklyVariables()

    def fixBugDaily():
        global close_to_girl_lenght_previous
        if(t.affection==2 and ("t_office_blowjob" not in unlocked_scenes) and close_to_girl_lenght_previous==2):
            close_to_girl_lenght_previous = 1
        if(t.affection==6 and close_to_girl_lenght_previous==4):
            close_to_girl_lenght_previous = 5


    class CharacterStats(BaseStatsObject):

            # Set the store.{prefix}.character_id value
            # STORE_PREFIX = "character_stats"

            # Boolean toggle for validation - defaults both True
            # VALIDATE_VALUES = False
            # COERCE_VALUES = False

            STAT_DEFAULTS = {
                'gender' : 'f',
                'age' : 22,
                'location' : 'none',
                'affection' : 0,
            }
    def WeightedChoice(choices):
        """
        @param choices: A list of (choice, weight) tuples. Returns a random
        choice (using renpy.random as the random number generator)
        """
        totalweight = 0.0
        for choice, weight in choices:
            totalweight += weight
        randval = renpy.random.random() * totalweight
        for choice, weight in choices:
            if randval <= weight:
                return choice
            else:
                randval -= weight
    
    def affectionMax():
        global t
        global pr
        global ot
        global sp
        global sh
        global oj
        global getting_to_know_the_girls
        t.affection = 6
        pr.affection = 10
        ot.affection = 10
        sp.affection = 10
        sh.affection = 10
        oj.affection = 10
        getting_to_know_the_girls = False
        update_all_closeness()

    def unlockAllLocations():
        global unlock_alley
        global unlock_gym
        unlock_alley = True
        unlock_gym = True

    def resetPicturesShown():
        global close_to_girl_lenght_previous
        t.affection=1
        close_to_girl_lenght_previous = 0


    def start_replay():
        
        renpy.free_memory()

        global dissolve
        if _in_replay:
            p.name = persistent.pname
            if(persistent.lightweightMode == True):
                dissolve = None

    def has_seen_scene(scene):
        result = False
        if(_in_replay is not None):
            result = renpy.display_menu([ ("First Time", False), ("Not First Time", True) ])
        else:
            result = scene in unlocked_scenes
        return result
    
    def ask_time_of_day(arguments):
        global timeOfDay
        if(_in_replay is not None):
            timeOfDay = renpy.display_menu(arguments)
    
    def update_closeness(who):
        global close_to_girl
        char = globals()[who]
        if(char.affection>3 and who not in close_to_girl):
            close_to_girl.append(who)
        global close_to_girl_lenght
        close_to_girl_lenght = len(close_to_girl)

    def update_all_closeness():
        update_closeness("pr")
        update_closeness("ot")
        update_closeness("sp")
        update_closeness("sh")
        update_closeness("oj")

    def fetch_versions_from_api():
        try:
            return requests.get("https://www.kagetodev.com/api/check-shc-version", timeout=10).json()
        except:
            return  "ERROR"
    

    def tryToFixDesire():
        try:
            #Check if girls have the desire attribute
            randomTest = t.desire
        except:
            #If it fails, then we need to create them
            t.desire = 0
            pr.desire = 0
            ot.desire = 0
            sp.desire = 0
            sh.desire = 0
            oj.desire = 0
            sm.desire = 0
            md.desire = 0

    def get_girls_with_desire(desire, excludeCocklocked=False):

        girls = []
        if(pr.desire>=desire):
            if(excludeCocklocked and pr_got_cockblocked):
                #DONT ADD
                pass
            else:
                girls.append("pr")
        if(ot.desire>=desire):
            if(excludeCocklocked and ot_got_cockblocked):
                #DONT ADD
                pass
            else:
                girls.append("ot")
        if(sp.desire>=desire):
            if(excludeCocklocked and sp_got_cockblocked):
                #DONT ADD
                pass
            else:
                girls.append("sp")
        if(sh.desire>=desire):
            if(excludeCocklocked and sh_got_cockblocked):
                #DONT ADD
                pass
            else:
                girls.append("sh")
        if(oj.desire>=desire):
            if(excludeCocklocked and oj_got_cockblocked):
                #DONT ADD
                pass
            else:
                girls.append("oj")

        return girls

    def reset_cheatcodes_0_2_3():
        global reset_cheatcodes_0_2_3_flag

        global cheat_gallery_unlock
        global enable_date_hints
        global cheat_achievement_unlock
        global fakeCharisma
        global fakeLuck
        global xray
        
        
        
        reset_cheatcodes_0_2_3_flag = True

        changed = False

        if(cheat_gallery_unlock==True):
            cheat_gallery_unlock = False
            changed = True
        if(enable_date_hints==True):
            enable_date_hints = False
            changed = True
        if(cheat_achievement_unlock==True):
            cheat_achievement_unlock = False
            changed = True
        if(fakeCharisma==True):
            fakeCharisma = False
            changed = True
        if(fakeLuck==True):
            fakeLuck = False
            changed = True
        if(xray==True):
            xray = False
            changed = True

        if(changed==True):
            narrator("{color=#f55} Some cheat codes needed to be reset. Please re-insert them in your room.")

    def reset_cheatcodes_0_4_5():
            global reset_cheatcodes_0_4_5_flag

            global cheat_gallery_unlock
            global enable_date_hints
            global cheat_achievement_unlock
            global fakeCharisma
            global fakeLuck
            global xray
            
            
            
            reset_cheatcodes_0_4_5_flag = True

            changed = False

            if(cheat_gallery_unlock==True):
                cheat_gallery_unlock = False
                changed = True
            if(enable_date_hints==True):
                enable_date_hints = False
                changed = True
            if(cheat_achievement_unlock==True):
                cheat_achievement_unlock = False
                changed = True
            if(fakeCharisma==True):
                fakeCharisma = False
                changed = True
            if(fakeLuck==True):
                fakeLuck = False
                changed = True
            if(xray==True):
                xray = False
                changed = True

            if(changed==True):
                narrator("{color=#f55} Some cheat codes needed to be reset. Please re-insert them in your room.")


#SETTINGS VARIABLES
default persistent.content_filter_warning = False
default persistent.content_femdom = True
default persistent.content_lesbian = True
default persistent.content_group = True
default persistent.content_voyeurism = True
default persistent.enable_date_rollback = False
default persistent.full_quick_menu = True
default persistent.simpleTransition = False
default persistent.dialogueBoxOpacity = 0.75

#ALTERNATE TRANSITION
default videoDissolve = Dissolve(0.5)



# Player
define character.p = Character("[p.name]", who_color="#dbc046")
default p = CharacterStats("p", int=0, str=0, cha=0)
define pt = Character("(thinking)", color="#999999")

# Teacher
define character.t = Character("Claire", who_color="#a270fd")
default t = CharacterStats("t", affection=0, age=27, height = 169, desire = 0)

# President
define character.pr = Character("Violet",who_color="#c65cf7")
default pr = CharacterStats("pr", affection=-1, age=19, height = 166, desire = 0)

#Sporty
define character.sp = Character("Amy",who_color="#f7b45c")
default sp = CharacterStats("sp", affection=-1, age=19, height = 179, desire = 0)

#Shy
define character.sh = Character("Lily",who_color="#c7fcff")
default sh = CharacterStats("sh", affection=-1, age=18, height = 154, desire = 0)

#Ojou
define character.oj = Character("Elizabeth",who_color="#f5a4b4")
default oj = CharacterStats("oj", affection=-1, age=19, height = 165, desire = 0)

#Otaku
define character.ot = Character("Molly",who_color="#807df0")
default ot = CharacterStats("ot", affection=-1, age=19, height = 158, desire = 0)

#Samantha

define character.sm = Character("Samantha",who_color="#807df0")
default sm = CharacterStats("sm", affection=0, age="She won't tell", height = 167, desire = 0)
define sh_mom_u = Character("???", color="#c7acff")

#Alice
define character.md = Character("Alice", who_color="#ececec")
default md = CharacterStats("md", affection=0, age="22", height = 172, desire = 0)
define md_u = Character("???", color="#ececec")


#Jaiden
define character.jd = Character("Jaiden", who_color="#cc4598")
default jd = CharacterStats("jd", affection=0, age="18", height = 160, desire = 0)
define jd_u = Character("???", color="#cc4598")


#Vanessa
define character.vn = Character("Vanessa", who_color="#a06847")
default vn = CharacterStats("vn", affection=0, age="28", height = 172, desire = 0)
define vn_u = Character("???", color="#a06847")

#OTHER CHARACTERS

define beachgirl = Character("Beach Girl", color="#ffff00")
define poolgirl = Character("Pool Girl", color="#ff0055")
define showergirl = Character("Shower Girl", color="#ff0099")
define storegirl = Character("Store Clerk", color="#dd0055")
define basketgirl = Character("Basketball Girl", color="#1199ff")
define gymgirl = Character("Gym Girl", color="#229955")
define bargirl = Character("Bar Girl", color="#22ccff")
define parkgirl = Character("Park Girl", color="#886a51")
define tennisgirl = Character("Tennis Girl", color="#5a81bb")
define sexshopclerk = Character("Sex Shop Clerk", color="#279292")
define dev = Character("KagetoDev", color="#ff00ff")
define dv_u = Character("???", color="#00ffee")
define dv = Character("The Diviner", color="#00ffee")

define exhibgirl = Character("Exhibitionist Girl", color="#5885af")
define exhibgirl_u = Character("???", color="#5885af")
define skinnydipgirl = Character("Skinny Dipping Girl", color="#378376")
define otr = Character("Nyannalyn", color="#56d3b8")
define shameless = Character("Shameless Girl", color="#d45b8d")
define shameless_u = Character("???", color="#d45b8d")

default prpg_name = "Test"
define prpg = Character("[prpg_name]", color="#f8d63f")


define character.ar = Character("Aryn", who_color="#ac3b7d")
default ar = CharacterStats("ar", affection=0, age="20", height = 161, desire = 0)
define ar_u = Character("???", color="#ac3b7d")


define character.isa = Character("Isabelle", who_color="#48b7be")
default isa = CharacterStats("isa", affection=0, age="19", height = 170, desire = 0)
define isa_u = Character("???", color="#48b7be")


define character.chika = Character("Chika", who_color="#4c86dd")
default chika = CharacterStats("chika", affection=0, age="19", height = 157, desire = 0)
define chika_u = Character("???", color="#4c86dd")


define character.rachel = Character("Rachel", who_color="#b43434")
default rachel = CharacterStats("rachel", affection=0, age="20", height = 170, desire = 0)
define rachel_u = Character("???", color="#b43434")


define character.serenity = Character("Serenity", who_color="#a52323")
default serenity = CharacterStats("serenity", affection=0, age="20", height = 170, desire = 0)
define serenity_u = Character("???", color="#a52323")

define character.mikan = Character("Mikan", who_color="#3d7aeb")
default mikan = CharacterStats("mikan", affection=0, age="20", height = 170, desire = 0)
define mikan_u = Character("???", color="#3d7aeb")

transform leftish:
    xalign 0.25
    yalign 1.0
    
transform leftish2:
    xalign 0.15
    yalign 1.0

transform rightish:
    xalign 0.75
    yalign 1.0


transform rightish2:
    xalign 0.85
    yalign 1.0

transform night_tint:
    matrixcolor TintMatrix("#d6dfff")

transform evening_tint:
    matrixcolor TintMatrix("#ffece8")

transform day_tint:
    matrixcolor TintMatrix("#ffffff")


define cum1 = Fade(.5, 0.0, .75, color="#fff")
define cum2 = Fade(.25, 0.0, .75, color="#fff")
define cum3 = Fade(.125, 0.0, .75, color="#fff")
define pic_flash = Fade(.05, 0.0, .05, color="#fff")

default unlocked_scenes = []

default pic_list = []

default close_to_girl = []

default close_to_girl_lenght = 0
default close_to_girl_lenght_previous = 0



#MUSIC AND SOUND
define m_calm_1 = "music/calm.mp3"
define m_calm_2 = "music/calm_jazz.mp3"
define m_sexy = "music/sexy.mp3"
define m_tense_1 = "music/tense.mp3"
define m_tense_2 = "music/tense_jazz.mp3"
define m_funky = "music/funky.mp3"
define m_happy = "music/happy.mp3"
define m_emotional = "music/emotional.mp3"
define m_club = "music/club.mp3"
define m_street = "music/ambient_street.mp3"
define m_battle = "music/battle.mp3"
define m_ringtone = "music/ringtone.wav"
define m_shower = "music/shower.mp3"
define m_vibe_medium = "sound/vibration_medium.wav"
define m_vibe_low = "sound/vibration_low.wav"
define m_vibe_high = "sound/vibration_high.wav"

define s_sliding_door = "sound/sliding_door.wav"
define s_thud = "sound/thud.wav"
define s_switch = "sound/switch.wav"
define s_btn_hover = "sound/btn_hover.wav"
define s_btn_click = "sound/btn_click.wav"
define s_btn_start = "sound/btn_start.wav"
define s_pic = "sound/shutter.mp3"
define s_splash_sm = "sound/splash_small.wav"
define s_splash_bg = "sound/splash_big.wav"
define s_clothes = "sound/clothes.wav"
define s_knock = "sound/knockknock.mp3"
define s_teleport = "sound/teleport.mp3"
define s_swing = "sound/swing.mp3"
define s_evil_magic = "sound/evil_magic.mp3"
define s_holy_magic = "sound/holy_magic.mp3"
define s_lock = "sound/lock.mp3"
define s_close_shower = "sound/close_shower.mp3"
define s_phone_vibration = "sound/phone_vibration.mp3"
define s_glitch = "sound/glitch.wav"
define s_store_bell = "sound/store_bell.wav"


default seen_date_steps = []


####################################################
#               GAME SCENES
####################################################

label after_load:

    $ tryToFixDesire()
    if(addedDesireToCharacters==False):       
        $addedDesireToCharacters = True

    if(reset_cheatcodes_0_2_3_flag==False):
        $ reset_cheatcodes_0_2_3()
    
    if(reset_cheatcodes_0_4_5_flag==False):
        $ reset_cheatcodes_0_4_5()
        
    $ is_claire_affection_bugged = False
    if(t.affection>9 and is_claire_affection_bugged):
        $ t.affection = 9

    return





label start:

    $ p.name = renpy.input ("What's your name?", "", length=20,)
    if p.name == "":
        $ p.name = "Dave" #default name if player leaves custom box blank
    $ persistent.pname =  p.name
    "Hi [p.name]!"
    if(p.name=="Dude"):
        "Did you know that Dude is the name I use to playtest this game?"
        "You learn something every day!"
    "Is this your first time playing this game?"
    menu:
        "Yes":
            "Ok! Remember that you can change your name in your room, ok?"
            "Now, have fun!"
            jump first_intro
        "No":
            "Would you like to skip the intro and the first week where you meet the girls?"
            menu:
                "Yes":
                    "Ok, first week skipped!"
                    $ pr.affection = 0
                    $ ot.affection = 0
                    $ sp.affection = 0
                    $ sh.affection = 0
                    $ oj.affection = 0
                    $ getting_to_know_the_girls = False
                    $ t.affection = 1
                    $ currentDay = 8
                    $ update_time()
                    $ unlock_scene("teacher_mast_peeking")
                    $ unlock_scene("t_dream")
                    $ first_time_map = False
                    $ can_see_girls = True
                    show screen TopUI 
                    jump my_room
                "No":
                    "Ok! We'll start at the beginning then!"
                    jump first_intro



label skip_to_act_2:
    
    $ pr.affection = 10
    $ ot.affection = 10
    $ sp.affection = 10
    $ sh.affection = 10
    $ oj.affection = 10
    $ t.affection = 6
    $ unlock_gallery_by_affection()
    $ fix_pics()
    $ getting_to_know_the_girls = False
    $ currentDay = 48
    $ first_time_map = False
    $ can_see_girls = True    
    $ unlock_desire = True
    $ has_unlocked_desire = True
    $ unlock_alley = True
    $ unlock_diviner = True
    $ p.cha = 1
    $ can_go_on_a_date = True
    $ close_to_girl = ["pr","ot","sp","sh","oj"]
    $ close_to_girl_lenght_previous = 5
    $ close_to_girl_lenght = 5
    $ unlock_mall = True
    $ update_time()
    jump act_2_saturday

label splashscreen:
    scene black with dissolve
    show text "This game is intended for adult audiences.\n Proceed only if you're over 18 or whatever equivalent in your country of residence. \n\n All characters depicted are over the age of 18." with dissolve
    pause 3
    scene black with dissolve

    return

return
