
####################################################
#                MAIN MAP
####################################################

label main_map:

    $ playIfNotPlaying(m_calm_1)
    $ check_where_girl_is()
    $ update_time()


    if(first_time_map==True):
        scene bg map_morning with dissolve    
        pt "Ok, so I can go anywhere in town."
        pt "I have some time until class starts, so I can afford to explore a bit."
        pt "Maybe I should go to the Park or the Shopping District?"
        pt "Or maybe I should take a look at the Beach?"
        $ first_time_map = False
        $ renpy.notify("You can go to the locations by clicking on their icons on the map.")
    elif(unlock_alley==False and currentDay>7 and timeOfDay=="morning"):
        jump unlock_alley
    elif(unlock_alley==True and unlock_diviner==False and timeOfDay=="midnight"):
        jump unlock_diviner

    
    if(persistent.content_filter_warning==False):
        call content_warning from _call_content_warning
    
    hide screen TopUI
    show screen TopUI
    window hide    
    show screen MapUI


    if(timeOfDay=="morning"):
        scene bg map_morning with dissolve
    elif(timeOfDay=="noon"):
        scene bg map_noon with dissolve
    elif(timeOfDay=="evening"):
        scene bg map_evening with dissolve
    elif(timeOfDay=="night"):
        scene bg map_night with dissolve
    elif(timeOfDay=="midnight"):
        scene bg map_midnight with dissolve

    
    


    pause
    jump main_map

label my_room:
    $ girls_menu = True
    $ playIfNotPlaying(m_calm_1)
    $ check_where_girl_is()
    $ weekdaytext = weekday_dict[weekday]

    if(timeOfDay=="morning"):
        scene bg room_day with dissolve
    elif(timeOfDay=="noon"):
        scene bg room_day with dissolve
    elif(timeOfDay=="evening"):
        scene bg room_evening with dissolve
    elif(timeOfDay=="night"):
        scene bg room_night with dissolve
    elif(timeOfDay=="midnight"):
        scene bg room_midnight with dissolve

    if(q_charisma_2_to_3==True and timeOfDay=="morning" and unlock_gym==False):
        jump my_room_charisma_2_to_3
    if(q_charisma_3_to_4==True and timeOfDay=="morning" and unlock_club==False):
        jump my_room_charisma_3_to_4

    if(timeOfDay == "morning"):
        if(md.affection==3 and md_apologize_nude==False):
            pt "Hm. There's a bunch of messages on my phone."
            pt "Those are all from last night."
            md "Sorry- [oj.name] woke up and called me from upstairs..."
            md "You're right... this is risky... but hot!"
            md "Do you want to continue?"
            md "[p.name]?"
            md "Could it be you've already went to sleep?"
            md "That's a bummer..."
            md "Hm, let's do something else in person next time, okay?"
            md "Sweet dreams [heartEmoji]"
            "..."
            pt "Fuck, I should have stayed awake!"
            pt "Whatever..."
            pt "What else do I need to do today?"
            $ md_apologize_nude = True

        if(act_2_wait_for_saturday and weekday=="sat"):
            jump act_2_saturday

        if(currentDay>=30 and unlock_mall==False):
            $ unlock_mall = True
            play sound s_phone_vibration
            pt "Oh, a message?"
            "GRAND RE-OPENING, VISIT THE SHOPPING MALL!"
            "OPEN EVERY DAY FROM 11AM to 11PM!"
            pt "Huh, it's just some marketing spam."
            pt "But to be fair though... the mall could be a nice place to take the girls."
            pt "Maybe I should think about it."
            $ renpy.notify("You can now visit the Shopping Mall!")
        if(currentDay==69):
            pt "Wait... what's the current day?"
            pt "Oh."
            pt "..."
            pt "Nice."
        pt "It's [weekdaytext]."
        if(weekday=="sat"):
            pt "We only have one period of class today. The girls probably have a different routine today, right?"
        elif(weekday=="sun"):
            pt "There's no class today, so I'm free for the whole day! The girls and [t.name] probably have a different routine today, right?"
        else:
            if(can_go_on_a_date==False and (pr.affection>=4 or ot.affection>=4 or sp.affection>=4 or sh.affection>=4 or oj.affection>=4)):
                pt "I still have a date coming up."
                pt "But I have no idea where to go."
                pt "Maybe [t.name] can help?"
            else:
                pt "I have school at noon."
                if(getting_to_know_the_girls==True):
                    pt "I have to focus on getting to know all the girls first."
                    pt "I don't think I can skip school today."
                    pt "Well, at least I have the morning free."
                else:
                    pt "It's not mandatory, but attending class wouldn't hurt, right?"
        
    hide screen TopUI
    show screen TopUI
    window hide
    show screen MyRoomUI    
    
    menu my_room_menu:

        "Test message" if(False):
            hide screen MyRoomUI            
            $start_messaging(pr)

            $msg(pr,"First message")
            $msg(pr,"Second message")
            pt "Huh, I'm thinking"
            pt "Still thinking"
            $msg(pr,"Another Message",typing_time=2)
            $msg(p,"player messagee")
            $msg(p,"player messagee")
            $msg(p,"player messagee")
            $msg(pr,"really bigg and important message that I'm hoping the thing breaks down automatically")
            $msg(pr,"",image="cut pr_nude_1",is_preview=True)

            play music m_sexy
            scene black
            show cut pr_nude_1
            $hide_msg()
            pt "Oh WOW!"
            pt "Thingking thinking"            
            $show_msg()
            hide cut pr_nude_1

            $msg(p,"thanks violet")
            $msg(pr,"And now video")
            $msg(pr,"",is_video=True)


            play music m_sexy
            image cut pr_nude_3 = Movie(play="cut pr_nude_3.webm")
            show cut pr_nude_3             
            $hide_msg()

            pt "Oh WOW!"
            pt "More thinking"
            pt "More thinkingiiin!!!"

            hide cut pr_nude_3

            $show_msg()

            $msg(p,"that was great")
            $end_messaging()

            jump my_room

        "Go on a date [dateEmoji]" if ((weekday=='sat' or weekday=='sun') and timeOfDay=='morning' and can_go_on_a_date==True):
            hide screen MyRoomUI
            pt "Let's see..."
            pt "Who should I take on a date?"
            menu:
                "[pr.name] [dateEmoji]" if pr.affection>=4:
                    jump pr_date
                "[ot.name] [dateEmoji]" if ot.affection>=4:
                    jump ot_date
                "[sp.name] [dateEmoji]" if sp.affection>=4:
                    jump sp_date
                "[sh.name] [dateEmoji]" if sh.affection>=4:
                    jump sh_date
                "[oj.name] [dateEmoji]" if oj.affection>=4:
                    jump oj_date
                "[t.name] [dateEmoji]" if t.affection>=9 and  weekday=='sun':
                    jump t_date
                "Never mind":
                    jump my_room

        
        "Visit someone's home [homeEmoji][clockEmoji]" if(unlock_pr_home or unlock_ot_home or unlock_sp_home or unlock_sh_home or unlock_oj_home) and timeOfDay=='morning':
            hide screen MyRoomUI
            pt "If I call in early, I can meet with the girls before they leave their house."
            pt "Who should I call?"
            menu:
                "[pr.name]" if unlock_pr_home:
                    scene black with dissolve
                    "You text [pr.name] and decide to meet up at her place."
                    jump pr_room
                "[ot.name]" if unlock_ot_home:
                    scene black with dissolve
                    "You text [ot.name] and decide to meet up at her place."
                    jump ot_room
                "[sp.name]" if unlock_sp_home:
                    scene black with dissolve
                    "You text [sp.name] and decide to meet up at her place."
                    jump sp_room
                "[sh.name]" if unlock_sh_home:
                    scene black with dissolve
                    "You text [sh.name] and decide to meet up at her place."
                    jump sh_room
                "[oj.name]" if unlock_oj_home:
                    scene black with dissolve
                    "You text [oj.name] and decide to meet up at her place."
                    jump oj_room
                "Never mind":
                    
                    hide screen TopUI
                    show screen TopUI
                    window hide
                    show screen MyRoomUI 
                    jump my_room_menu

        
        "Go to sleep [clockEmoji]" if timeOfDay=="midnight":
            hide screen MyRoomUI
            jump go_to_sleep
        "Go to sleep early [clockEmoji]" if timeOfDay=="night":
            hide screen MyRoomUI
            jump go_to_sleep
            
        "Go outside":
            hide screen MyRoomUI
            jump main_map
            
        "(DEBUG)SCENE SELECT" if debugCommands:
            hide screen MyRoomUI
            jump scene_select
            

    $ renpy.pause(hard=True)
    jump my_room_menu

label skip_to_next_date:
    hide screen MyRoomUI
    "{color=#ffbb00}This will skip the whole week, until it's Saturday again."
    "{color=#ffbb00}You could use that time to advance the story of another girl, or look for other events on the map."
    "{color=#ffbb00}Are you sure you want to do this?"
    menu:
        "Yes":
            "Skipping until next Saturday..."
            $ skipUntilWeekday("fri")
            jump go_to_sleep

        "No":
            "Returning..."
            jump my_room


label skip_to_next_class:
    hide screen MyRoomUI
    if(prologue_fast_forward_warning == False):
        $ prologue_fast_forward_warning = True
        "{color=#ffbb00}Skipping to the next class will prevent you from exploring the town in the morning."
        "{color=#ffbb00}You won't be missing any scenes, but it's still a good idea to get familiar with the town."
        "{color=#ffbb00}You could use that time to advance the main girls story as well."
        "{color=#ffbb00}Do you want to skip to class anyway?"
        menu:
            "Yes":
                scene black with dissolve
                "Skipping to the next class..."
                $ pass_time(1)
                $ got_changed = True
                jump class
            "No":
                "Okay then!"
                jump my_room
    else:
        scene black with dissolve
        "Skipping to the next class..."
        $ pass_time(1)
        $ got_changed = True
        jump class

label options:
    menu:
        "Sleep until Saturday [clockEmoji][clockEmoji][clockEmoji]" if weekday!='sat' and getting_to_know_the_girls==False:
            $ skipUntilWeekday("fri")
            jump go_to_sleep

        "Sleep until Sunday [clockEmoji][clockEmoji][clockEmoji]" if weekday!='sun' and getting_to_know_the_girls==False:
            $ skipUntilWeekday("sat")
            jump go_to_sleep

        "Change my name":
            $ p.name = renpy.input ("What's your name?", "", length=20,)
            if p.name == "":
                $ p.name = "Dave" #default name if player leaves custom box blank
            $ persistent.pname =  p.name
            "Name changed to [p.name]"
            jump my_room
            
        "Go back":
            jump my_room
    jump my_room

label debug_hash_string:
    $ insertedString = renpy.input ("String to hash", "", length=32,)
    
    $ plain_input = insertedString
    $ strip_input = insertedString.strip()

    $ hashed_input = hashlib.md5(strip_input).hexdigest()
    $ import pygame.scrap
    $ pygame.scrap.put(pygame.SCRAP_TEXT, hashed_input.encode("utf-8"))
    "[strip_input] [hashed_input] Copied to Clipboard!"

    jump debug_hash_string

    

label insertCheatCode:

    "Cheat codes are found on this game's {color=#56b8ae}SubscribeStar{/color} page."
    menu:
        "Check the codes on {font=fonts/VanillaExtractRegular.ttf}{color=#56b8ae}SubscribeStar{/color}":
            $ renpy.run(OpenURL('https://subscribestar.adult/posts/2004894'))
            "Opening SubscribeStar..."
        "I already have the codes":
            pass
    jump insertCheatCodeInput

label insertCheatCodeInput:
    $ insertedCheatcode = renpy.input ("{font=fonts/VanillaExtractRegular.ttf}Insert the cheat code (case-sensitive)", "", length=32,)

    $ plain_input = insertedCheatcode
    $ strip_input = insertedCheatcode.strip()

    $ hashed_input = hashlib.md5(strip_input).hexdigest()
    
    
    if(hashed_input=="9f91bb46442580f9613d5aebce411a62"):
        $ fakeCharisma = True
        "You suddenly feel incredibly charismatic!"
        "CHARISMA set to MAX!"
        "(this will last until the end of the week)"
    elif(hashed_input=="d1653691d19ef34292000b9f5f226b63"):
        $ fakeLuck = True
        "You suddenly feel incredibly lucky!"
        "Random events will always trigger!"
        "(this will last until the end of the week)"
    elif(hashed_input=="ddfdb83e1cf13f59acf6b9207cd42a56"):
        "This cheat will unlock all current scenes in the GIRLS menu."
        "Do you wanna turn on Gallery Unlock?"
        menu:
            "Unlock Gallery":
                "Unlocked all gallery scenes!"
                "(some repeatable scenes are not available in the gallery)"
                $ cheat_gallery_unlock = True
            "Keep it locked":
                "Scenes will remain as-is!" 
                $ cheat_gallery_unlock = False
    elif(hashed_input=="f825c120a311458587ce5b6ea33adbc9"):
        "This cheat will unlock all current achievements in the INFO menu."
        "Do you wanna turn on Achievement Unlock?"
        menu:
            "Unlock Achievements":
                "Unlocked all achievements!"
                $ cheat_achievement_unlock = True
            "Keep it locked":
                "Achievements will remain as-is!" 
                $ cheat_achievement_unlock = False
    elif(hashed_input=="7687357f48e67b3f513c1bae6af9c559"):
        "!!!THIS ONE IS THE REASON FOR A LOT OF BUGS!!!"
        "Hey! You're about to max every character affection!"
        "If you save after that, this can't be undone!"
        "You won't be able to access some character scenes after that."
        "This is not recommended on your first playthrough."
        "It also may cause some bugs that the developer hasn't tested yet."
        "Are you REALLY sure you want to do this?"
        menu:
            "Yes":
                "All characters have had their affection set to MAX!"
                $ affectionMax()
            "No":
                "Affection will remain as-is!"
                "Enjoy the game!"
    elif(hashed_input=="9e7858617e89cc5d2925efb22a84c655"):
        $ xray = True
        "You feel a strange sensation in your body."
        "Something is up with your eyes."
        "You've got X-ray vision!"
        "You will be able to see though clothes of some girls!"
        "(does not apply to main girls, only available in some scenes)"
        "(this will last until the end of the week)"
    elif(hashed_input=="2f58478e17ed8287e10dc5ee2ad455d0"):
        "Hey! You're about to unlock all available map locations!"
        "If you save after that, this can't be undone!"
        "This might cause some bugs if you go to a location you're not supposed to."
        "I'll try to squash those bugs whenever I see them, but be warned!"
        "Do you want to proceed?"
        menu:
            "Yes":
                $ unlockAllLocations()
                "Unlocked all locations!"
            "No":
                "Locations will remain as-is!"
    elif(hashed_input=="23f7190e6adf50adcb3c36f207830c1d"):
        "Hey! You're about to undo the scenes where you show [t.name] the girl's pictures!"
        "If you save after that, this can't be undone!"
        "Do you want to proceed?"
        menu:
            "Yes":
                $ resetPicturesShown()
                "[t.name] now forgot about all the pictures!"
            "No":
                "[t.name]'s scenes will remain as-is!"
    elif(hashed_input=="3d836031e13c761d281bd688f134cdfd"):
        "Hey! You're about to return to Charisma 0!"
        "If you save after that, this can't be undone!"
        "Do you want to proceed?"
        menu:
            "Yes":
                $ p.cha = 0
                $ went_gym_times = 0
                $ unlock_diviner = False
                $ q_charisma_1_to_2 = False
                $ q_charisma_2_to_3 = False
                $ q_charisma_3_to_4 = False
                $ q_charisma_4_to_5 = False
                "Your charisma has been reset."
            "No":
                "Your charisma will remain as-is!"
    elif(hashed_input=="ef969b03186844b177b92f7124571ddd"):
        if(sm.affection>=1):
            "You already got to know [sm.name], this code won't do anything."
        else:
            "[sm.name] will now do something different if you find her in the fast food restaurant in the mornings."
            $ mommy_cheatcode = True
    elif(hashed_input=="81c110243c4113ba122af37c9ba64044"):
        if(md.affection>=1):
            "You already got to know [md.name], this code won't do anything."
        else:
            "[md.name] will now show up sooner in the night club."
            $ master_cheatcode = True
    elif(hashed_input=="e7f33b5a0ea21b151622db07708047a7"):
        "This cheat will allow you to see how much points each choice will give in a date."
        "Enable Date Hints?"
        menu:
            "Turn on":
                $ enable_date_hints = True
                "Enabled date hints!"
            "Turn off":
                $ enable_date_hints = False
                "Disabled date hints!"
    elif(hashed_input=="b9a879eb9b6e7922d1c5dbd6ae454333"):
        "This cheat will let you control all the girls desire."
        "Only applies to girls that have their desire unlocked."
        menu:
            "Set all to MAX":
                if(pr.affection>=9): 
                    $ pr.desire = 100
                if(ot.affection>=9):
                    $ ot.desire = 100
                if(sp.affection>=9):  
                    $ sp.desire = 100
                if(sh.affection>=9):  
                    $ sh.desire = 100
                if(oj.affection>=9):  
                    $ oj.desire = 100
                "All girls desire set to 100\%!"
            "Set all to 0":
                if(pr.affection>=9): 
                    $ pr.desire = 0
                    $ pr_days_pent_up = 0
                if(ot.affection>=9):
                    $ ot.desire = 0
                    $ ot_days_pent_up = 0
                if(sp.affection>=9):  
                    $ sp.desire = 0
                    $ sp_days_pent_up = 0
                if(sh.affection>=9):  
                    $ sh.desire = 0
                    $ sh_days_pent_up = 0
                if(oj.affection>=9):  
                    $ oj.desire = 0
                    $ oj_days_pent_up = 0
                
                "All girls desire set to 0!"
            "Never mind":
                "Desire unchanged."
    elif(hashed_input=="71f9147ca200ee49664a2b41328bef12"):
        $ unlock_all_promos()
        "All promo pictures unlocked! Check the PHONE menu!"
        "You'll need to insert this code again next version to unlock the next promos."
    elif(hashed_input=="80554f3a2f654fa21e5891983a0f2ba0"):
        if(act_2):
            show bg at blurTransform
            show dv dummy with dissolve
            dv "You're already in Act 2, dummy."
            hide dv with dissolve
        else:
            show cut dv_tent_1 with dissolve
            dv "This cheat code has been implemented this update."
            dv "It might cause some unintended bugs."
            dv "So use it at your own risk."
            dv "Oh, and if you happen to find any bugs, let the developer know on Discord."
            dv "Bye."
            hide cut with dissolve
            "This cheat code will advance you straight to the beginning of Act 2."
            "This is meant for players who have already played the story, and somehow lost their saves."
            "If this is your first time playing, you'll be skipping a lot of content and story."
            "Also, this will NOT unlock optional content of Act 1. Just the bare minimum."
            "Are you sure you want to skip straight to act 2?"
            menu:
                "Yes, I'm sure. I don't mind skipping content.":
                    scene black with dissolve            
                    "Skipping straight to Act 2..."
                    jump skip_to_act_2
                "No, I want to get there naturally.":
                    "Good. Enjoy the game!"
    
    elif(hashed_input=="83294939691ceb39515cb82a94759927"):
        "This cheat will make it so a girl is pent-up for 7 days."
        "Only applies to girls with max affection."
        menu cheat_set_pent_up:
            "Make [pr.name] pent-up {color=#ff00ff}(currently [pr_days_pent_up] days)" if pr.affection>=10:
                $ pr.desire = 100
                $ pr_days_pent_up += 7
                "[pr.name] is suddenly pent-up!"
                jump cheat_set_pent_up
            "Make [ot.name] pent-up {color=#ff00ff}(currently [ot_days_pent_up] days)" if ot.affection>=10:
                $ ot.desire = 100
                $ ot_days_pent_up += 7
                "[ot.name] is suddenly pent-up!"
                jump cheat_set_pent_up
            "Make [sp.name] pent-up {color=#ff00ff}(currently [sp_days_pent_up] days)" if sp.affection>=10:
                $ sp.desire = 100
                $ sp_days_pent_up += 7
                "[sp.name] is suddenly pent-up!"
                jump cheat_set_pent_up
            "Make [sh.name] pent-up {color=#ff00ff}(currently [sh_days_pent_up] days)" if sh.affection>=10:
                $ sh.desire = 100
                $ sh_days_pent_up += 7
                "[sh.name] is suddenly pent-up!"
                jump cheat_set_pent_up
            "Make [oj.name] pent-up {color=#ff00ff}(currently [oj_days_pent_up] days)" if oj.affection>=10:
                $ oj.desire = 100
                $ oj_days_pent_up += 7
                "[oj.name] is suddenly pent-up!"
                jump cheat_set_pent_up
            "Never mind":
                "Returning to previous menu..."

       
            
    else:
        "And nothing happened."
        "Some codes might have changed in between versions."
        "Would you like to go to the SubscribeStar page?"
        menu:
            "Visit {color=#56b8ae}SubscribeStar{/color}":
                $ renpy.run(OpenURL('https://subscribestar.adult/posts/2004894'))
                "Opening SubscribeStar..."

            "Remain here":
                pass
    "Would you like to try another code?"
    menu:
        "Insert another code":
            jump insertCheatCodeInput
        "I'm done":
            jump my_room


label apartment_building:    
    $ playIfNotPlaying(m_calm_1)
    $ check_where_girl_is()


    if(timeOfDay=="night" and weekday=="sat" and rachel_had_sex):
        jump r_rachel_public_talk


    if(timeOfDay=="morning"):
        scene bg apartment_building_day with dissolve
    elif(timeOfDay=="noon"):
        scene bg apartment_building_day with dissolve
    elif(timeOfDay=="evening"):
        scene bg apartment_building_evening with dissolve
    elif(timeOfDay=="night"):
        scene bg apartment_building_night with dissolve
    elif(timeOfDay=="midnight"):
        scene bg apartment_building_midnight with dissolve


    menu:
        "Go to your apartment":
            jump my_room
        "Go to the hallways":
            jump apartment_hallway
        "Go back":
            jump main_map

label apartment_hallway:    
    $ playIfNotPlaying(m_calm_1)
    $ check_where_girl_is()

    if(timeOfDay=="morning"):
        scene bg apartment_hallway_day with dissolve
    elif(timeOfDay=="noon"):
        scene bg apartment_hallway_day with dissolve
    elif(timeOfDay=="evening"):
        scene bg apartment_hallway_evening with dissolve
    elif(timeOfDay=="night"):
        scene bg apartment_hallway_night with dissolve
    elif(timeOfDay=="midnight"):
        scene bg apartment_hallway_night with dissolve


    menu apartment_hallway_menu:
        "Go to your apartment":
            jump my_room
        "Check [t.name]'s apartment" if act_2:
            if(is_girl_in_location("t","t_home")):
                pt "I wonder if [t.name] is home..."
                jump t_home_talk
            else:
                pt "I don't think [t.name] is home right now."
                jump apartment_hallway_menu
        "Check [rachel.name]'s apartment" if met_rachel:
            if(timeOfDay=="night" and renpy.random.random()>0.5):
                jump r_rachel_talk
            else:
                scene black with dissolve
                "You go and check [rachel.name]'s door."
                if(timeOfDay=="morning"):
                    scene bg apartment_hallway_day with dissolve
                elif(timeOfDay=="noon"):
                    scene bg apartment_hallway_day with dissolve
                elif(timeOfDay=="evening"):
                    scene bg apartment_hallway_evening with dissolve
                elif(timeOfDay=="night"):
                    scene bg apartment_hallway_night with dissolve
                elif(timeOfDay=="midnight"):
                    scene bg apartment_hallway_night with dissolve

                if(timeOfDay=="night"):
                    "There's no one in the hallway."
                    pt "At least she's not locked out tonight."
                else:
                    pt "She shouldn't be arriving at this time."
                    pt "Maybe I should try looking for her during the night."

                scene black with dissolve
                jump apartment_hallway

        "Go back":
            jump apartment_building

label park:    
    $ playIfNotPlaying(m_calm_1)
    $ check_where_girl_is()

    if(timeOfDay=="morning"):
        scene bg park_day with dissolve
    elif(timeOfDay=="noon"):
        scene bg park_day with dissolve
    elif(timeOfDay=="evening"):
        scene bg park_evening with dissolve
    elif(timeOfDay=="night"):
        scene bg park_night with dissolve
    elif(timeOfDay=="midnight"):
        scene bg park_midnight with dissolve

    if(timeOfDay=="midnight" and weekday=="sun"):
        if(persistent.content_voyeurism==True):
            jump r_exhib_girl
        else:
            $ renpy.notify("A scene has been filtered due to content settings")

    menu:
        "Go for a walk [clockEmoji]" if timeOfDay!="night" and timeOfDay!="midnight":
            if(getting_to_know_the_girls and (timeOfDay=="noon" or timeOfDay == "evening")):
                pt "Actually, I should focus on getting to know the girls better."
                pt "I should head to school"
                jump park
            jump walk_in_the_park
        "Go back":
            jump main_map

label beach:
    
    $ playIfNotPlaying(m_calm_1)
    $ check_where_girl_is()

    
    if(persistent.content_voyeurism == True):
        if(is_girl_in_location("t","beach") and has_seen_scene('t_beach_voyeur')==False and jd.affection!=6):
            jump t_beach_voyeur
            
                

    if(timeOfDay=="morning"):
        scene bg beach_day with dissolve
    elif(timeOfDay=="noon"):
        scene bg beach_day with dissolve
    elif(timeOfDay=="evening"):
        scene bg beach_evening with dissolve
    elif(timeOfDay=="night"):
        scene bg beach_night with dissolve
    elif(timeOfDay=="midnight"):
        scene bg beach_midnight with dissolve

    if(timeOfDay=="night" or timeOfDay=="midnight"):
        p "The beach is pretty deserted at this time."
    menu:
        "Check if [t.name] is around [clockEmoji]" if persistent.content_voyeurism == True and has_seen_scene('t_beach_voyeur')==True and is_girl_in_location('t','beach'):
            jump t_beach_voyeur
            
        "Wander around [clockEmoji]":
            if(getting_to_know_the_girls and (timeOfDay=="noon" or timeOfDay == "evening")):
                pt "Actually, I should focus on getting to know the girls better."
                pt "I should head to school"
                jump beach
            jump walk_in_the_beach
        "Go back":
            jump main_map

label training_gym:
    $playIfNotPlaying(m_calm_1)
    $check_where_girl_is()
    
    

    if(timeOfDay=="morning"):
        scene bg training_gym_day with dissolve
    elif(timeOfDay=="noon"):
        scene bg training_gym_day with dissolve
    elif(timeOfDay=="evening"):
        scene bg training_gym_evening with dissolve
    elif(timeOfDay=="night"):
        scene bg training_gym_night with dissolve
    elif(timeOfDay=="midnight"):
        scene bg training_gym_night with dissolve

    if(q_charisma_2_to_3==True and went_gym==False):
        if(went_gym_times==0):
            $went_gym_times += 1
            jump gym_first_charisma_2_to_3
        if(went_gym_times==1):
            $went_gym_times += 1
            jump gym_second_charisma_2_to_3
        if(went_gym_times==2):
            $went_gym_times += 1
            jump gym_third_charisma_2_to_3

    if(timeOfDay=="night" or timeOfDay=="midnight"):
        pt "I don't think they're really open at this time."
    if(went_gym==True):
        pt "I've trained today already."
        pt "I don't think I can do it twice in one day."
    menu:
        "Train [clockEmoji]" if(went_gym==False):
            jump gym_train
        "Go back":
            jump main_map

label alley:
    
    stop music
    $ check_where_girl_is()
    #$playIfNotPlaying(m_calm_1)

    if(timeOfDay=="morning"):
        scene bg alley_day with dissolve
    elif(timeOfDay=="noon"):
        scene bg alley_day with dissolve
    elif(timeOfDay=="evening"):
        scene bg alley_evening with dissolve
    elif(timeOfDay=="night"):
        scene bg alley_night with dissolve
    elif(timeOfDay=="midnight"):
        scene bg alley_midnight with dissolve

    
    if(timeOfDay=="evening" and p.cha>=4 and shameless_exhib_counter==0):
        jump r_shameless_first

    if(timeOfDay=="night"):
        pt "The alleyway is pretty creepy at this time of day."
    if(unlock_diviner== True and timeOfDay!="midnight"):
        pt "The Diviner said she would be here at midnight."
    if(unlock_diviner== True and timeOfDay=="midnight"):
        pt "The Diviner should be around here."
    
    
    menu:
        "Go to the Diviner" if(unlock_diviner==True and timeOfDay=='midnight'):
            jump diviner_tent
        "Look for the blonde girl" if(shameless_exhib_counter == 1):
            jump r_shameless_look
        "Look for the Shameless Girl" if(shameless_exhib_counter > 1):
            jump r_shameless_look
        "Wait until it's midnight [clockEmoji]"  if(unlock_diviner==True and timeOfDay=='night'):
            scene black with dissolve
            "You wait until it's midnight."
            $ pass_time(1)
            jump alley
        

        "Go back":
            jump main_map

label nightclub:
    
    $playIfNotPlaying(m_club)
    $check_where_girl_is()

    scene bg club with dissolve
    "You enter the night club."
    pt "Hm, it seems like a nice place."
    pt "Now, where should I go?"
    menu:
        "Check the Bar [clockEmoji]":
            jump nightclub_bar
        "Go back":
            jump main_map

label nightclub_bar:
    
    $ playIfNotPlaying(m_club)
    $ check_where_girl_is()

    if(q_charisma_3_to_4==True):
        jump bar_charisma_3_to_4
    
    if is_girl_in_location("md","night_club"):
        jump md_bar_talk

    if(p.cha>=4):
        if(went_bar==False):
            jump bar_pickup
        else:
            pt "I already went there tonight."
            jump nightclub
        
    
    scene bg bar with dissolve

    menu:
        "Go back":
            jump nightclub

label shopping_mall:
    $ playIfNotPlaying(m_street)
    $ check_where_girl_is()
    scene bg mall with dissolve
    "You get to the shopping mall."
    if (pr.affection<5 and ot.affection<5 and sp.affection<5 and sh.affection<5 and oj.affection<5):
        pt "If I were closer to the girls I could take them to the movies..."
    pt "What should I do?"
    menu:
        "Invite someone to the movies" if (pr.affection>=5 or ot.affection>=5  or sp.affection>=5  or sh.affection>=5  or oj.affection>=5):
            if(went_movies==True):
                "I've already seen a movie today..."
                jump shopping_mall
            else:
                pt "Hmm... let's see if anyone is free to go to the movies."
                menu:
                    "Call [pr.name]" if (pr.affection>=5):
                        $ went_movies = True
                        "Let's call [pr.name]."
                        jump pr_see_movie
                    "Call [ot.name]" if (ot.affection>=5):
                        $ went_movies = True
                        "Let's call [ot.name]."
                        jump ot_see_movie
                    "Call [sp.name]" if (sp.affection>=5):
                        $ went_movies = True
                        "Let's call [sp.name]."
                        jump sp_see_movie
                    "Call [sh.name]" if (sh.affection>=5):
                        $ went_movies = True
                        "Let's call [sh.name]."
                        jump sh_see_movie
                    "Call [oj.name]" if (oj.affection>=5):
                        $ went_movies = True
                        "Let's call [oj.name]."
                        jump oj_see_movie
                    "Never mind":
                        pt "Hmm, maybe not."
                        jump shopping_mall
        "Go to the Food Court":
            scene black with dissolve
            "You walk to the mall's food court."
            jump food_court
        "Go back":
            jump main_map

label food_court:
    if is_girl_in_location('jd','food_court'):
        scene bg food_court_jd with dissolve
        pt "Wait, is that [jd.name]?"
        if(jd.affection<2):
            pt "Maybe I should leave her alone..."
    
    elif (timeOfDay=="evening"):
        play music m_calm_2
        show cut food_court_mikan_01 with dissolve
        if(mikan_meet_times>0):
            pt "Oh, [mikan.name] is here."
        else:
            pt "Huh, there's a cute girl here."

        if(p.cha<4):
            pt "She doesn't notice me..."
            pt "It's best not to go and talk to her."
        else:
            jump r_mikan_talk
    else:
        scene bg food_court with dissolve
        pt "It's the mall's food court."
        pt "There's nobody here."
    menu:
        "Talk to [jd.name]" if (is_girl_in_location('jd','food_court') and jd.affection>=2):
            jump jd_food_court_talk
        "Go back":
            jump shopping_mall

label sex_shop:
    $ check_where_girl_is()
    $ playIfNotPlaying(m_calm_2)
    
    if(q_charisma_4_to_5==True):
        jump sex_shop_charisma_4_to_5
    scene black with dissolve
    "You enter the sex shop."

    scene cut sex_shop_1 with dissolve
    pt "There's the clerk."
    scene cut sex_shop_2 with dissolve
    "She notices you."
    scene cut sex_shop_3 with dissolve
    sexshopclerk "Hey, if it isn't mr. big cock!"
    sexshopclerk "What's it gonna be for today?"

    menu:

        "Buy Lube [itemEmoji]" if has_lube==False:
            p "So... do you have any lube?"
            sexshopclerk "Of course we do, that's the most basic thing."
            sexshopclerk "You're gonna use that for toys, or for anal?"
            pt "F-fuck, she's too straightforward!"
            p "Well, I know someone who might wanna try anal."
            sexshopclerk "I see. Then you're doing the right thing, butt stuff needs plenty of lube."
            sexshopclerk "There, why don't you take a few bottles."
            $ has_lube = True
            show cut at blurTransform
            show item lube with dissolve
            play sound s_btn_start
            "You've bought some bottles of Lube!"
            hide item with dissolve
            scene cut sex_shop_3 with dissolve
            sexshopclerk "There you go, make some good use of that."
            p "I will."
            scene black with dissolve
            "You go back to town."
            pt "It's already so late..."
            pt "Better to go straight to sleep."
            $ went_sex_shop = True
            jump go_to_sleep

        "Buy Dildo [itemEmoji]" if has_dildo==False:
            p "So... do you have any dildos?"
            sexshopclerk "Oh, so you're finally opening up your mind?"
            sexshopclerk "I suggest you try something smaller first tho-"
            p "I-It's not for me, it's for someone else!" with vpunch
            sexshopclerk "Hmm... If you say so."
            sexshopclerk "Here's our most basic one."
            show cut at blurTransform
            show item dildo with dissolve
            sexshopclerk "Will this do?"
            p "Yeah, that's pretty much it."
            
            play sound s_btn_start
            "You've bought a Dildo!"
            hide item with dissolve
            scene cut sex_shop_3 with dissolve
            $ has_dildo = True

            sexshopclerk "There you go, make some good use of that."
            p "I will."
            scene black with dissolve
            "You go back to town."
            pt "It's already so late..."
            pt "Better to go straight to sleep."
            $ went_sex_shop = True
            jump go_to_sleep

        "Buy Bullet Vibrator [itemEmoji]" if has_rotor==False:
            p "So... do you have any of those remote controlled vibrators?"
            p "The small, roundish ones."
            sexshopclerk "Yeah, we got them."
            sexshopclerk "You can pair them with your phone and control the speed with it."
            "She pulls out the bullet vibrator."
            show cut at blurTransform
            show item rotor with dissolve
            sexshopclerk "The pink ones are the most popular."
            p "I'll take it."
            
            play sound s_btn_start
            "You've bought a Bullet Vibrator!"
            hide item with dissolve
            scene cut sex_shop_3 with dissolve
            $ has_rotor = True

            sexshopclerk "There you go, make some good use of that."
            p "I will."
            scene black with dissolve
            "You go back to town."
            pt "It's already so late..."
            pt "Better to go straight to sleep."
            $ went_sex_shop = True
            jump go_to_sleep

        "Try onahole [clockEmoji]":
            play music m_sexy
            p "Do you still have that onahole?"
            sexshopclerk "Straight to the point today, huh?"
            sexshopclerk "Of course I do [heartEmoji]"
            call r_sex_shop_ona_hj from _call_r_sex_shop_ona_hj
            "You go back to town."
            pt "It's already so late..."
            pt "Better to go straight to sleep."
            $ went_sex_shop = True
            jump go_to_sleep

        "Go back":
            pt "Sorry- It's actually nothing."
            sexshopclerk "'Kay, come back if you need anything."
            scene black with dissolve
            "You go back to town."
            jump main_map

####################################################
#                SCHOOL
####################################################

label front_gate:
    $playIfNotPlaying(m_calm_1)
    $check_where_girl_is()

    if is_girl_in_location("oj","front_gate"):
        $ seePanties = WeightedChoice([
                                ("yes", 0.3),
                                ("no", 0.7)
                                ])
        
        if(fakeLuck == True): 
            $seePanties="yes"
        
        if(seePanties=="yes"):
            show cut oj_panties_1 with dissolve
            "As you go outside, you see [oj.name] sitting on a bench talking on the phone."
            pt "The way she's sitting down..."
            pt "I might be able to see her panties!"
            show cut oj_panties_2 with dissolve
            pt "Oh, she's using pink panties!"
            pt "I really wasn't expecting that!"
            if(has_pic("pic oj_school") == False):
                pt "If I'm fast I can take a picture with my phone..."
                pt "Should I take a picture?"
                menu:
                    "Yes":
                        $unlock_pic("pic oj_school")
                        play sound s_pic
                        show black
                        show pic oj_school with pic_flash
                        pause
                        pt "Yes!"
                        pt "I've got a photo of [oj.name]'s panties!"
                        pt "Looks like she didn't notice it."
                        pt "Now I need to act natural."
                    "No":
                        pt "Better not risk it."
            scene bg school_inside_evening_oj with dissolve
            "She gets up, talking into her phone while walking in circles."
            "She doesn't notice you."
        elif(seePanties=="no"):            
            scene bg school_inside_evening_oj with dissolve
            pt "Oh, [oj.name] is here."

        pt "She seems busy, talking with someone on her phone."
    else:
        if(timeOfDay=="morning"):
            scene bg school_day with dissolve
        elif(timeOfDay=="noon"):
            scene bg school_day with dissolve
        elif(timeOfDay=="evening"):
            scene bg school_evening with dissolve
        elif(timeOfDay=="night"):
            scene bg school_night with dissolve
        elif(timeOfDay=="midnight"):
            scene bg school_midnight with dissolve


    if (weekday=="sun"):
        p "School doesn't open on Sundays."
    elif (got_changed==True and timeOfDay=="noon" and in_class==False):
        p "I've already changed, might as well attend class."



    menu:
        "Talk to [oj.name] [clockEmoji]" if is_girl_in_location("oj","front_gate"):
            jump oj_break_talk
        "Go Inside" if timeOfDay!="midnight" and weekday!="sun":
            jump hallway
        "Go Outside" if (got_changed==False and in_class==False):
            jump main_map

label hallway:
    $ playIfNotPlaying(m_calm_1)
    $ check_where_girl_is()

    if(timeOfDay=="morning"):
        scene bg hallway_day with dissolve
    elif(timeOfDay=="noon"):
        scene bg hallway_day with dissolve
    elif(timeOfDay=="evening"):
        scene bg hallway_evening with dissolve
    elif(timeOfDay=="night"):
        scene bg hallway_night with dissolve
    elif(timeOfDay=="midnight"):
        scene bg hallway_night with dissolve

    

    #if(got_first_nude==True and shown_first_nude==False):
        #pt "I need to remember to show [t.name] the message I received."
    if(timeOfDay=="morning" and got_changed==False):
        pt "I'm a bit early, class doesn't start until noon."
        if(jd.affection==5):
            call jd_locker_talk from _call_jd_locker_talk
    elif(timeOfDay=="noon" and got_changed==False):
        pt "I should hurry, class is about to start!"
        pt "I'll need to get changed first."
        if(jd.affection==5):
            call jd_locker_talk from _call_jd_locker_talk_1
    elif(timeOfDay=="evening" and got_changed==False):
            if(weekday!="sat"):
                pt "I'm late! Hopefully I can make it to the second period."
                pt "I need to get changed fast!"
            if(weekday=="sat"):
                pt "It's Saturday, so class ended early."

                #NORMAL PROGRESSION HOME UNLOCK
                if(pr_got_cockblocked==True and unlock_pr_home==False):
                    call pr_invite_home from _call_pr_invite_home
                if(ot_got_cockblocked==True and unlock_ot_home==False):
                    call ot_invite_home from _call_ot_invite_home
                if(sp_got_cockblocked==True and unlock_sp_home==False):
                    call sp_invite_home from _call_sp_invite_home
                if(sh_got_cockblocked==True and unlock_sh_home==False):
                    call sh_invite_home from _call_sh_invite_home
                if(oj_got_cockblocked==True and unlock_oj_home==False):
                    call oj_invite_home from _call_oj_invite_home

                #ALT HOME UNLOCK
                if(jd.affection>=6 and unlock_pr_home==False):
                    call pr_invite_home_alt from _call_pr_invite_home_alt
                if(jd.affection>=6 and unlock_ot_home==False):
                    call ot_invite_home_alt from _call_ot_invite_home_alt
                if(jd.affection>=6 and unlock_sp_home==False):
                    call sp_invite_home_alt from _call_sp_invite_home_alt
                if(jd.affection>=6 and unlock_sh_home==False):
                    call sh_invite_home_alt from _call_sh_invite_home_alt
                if(jd.affection>=6 and unlock_oj_home==False):
                    call oj_invite_home_alt from _call_oj_invite_home_alt
                


    elif(timeOfDay=="night"):
            if(weekday!="sat"):
                pt "Class just ended."
                $ update_all_closeness()
                if(getting_to_know_the_girls==True and pr.affection>=0 and ot.affection>=0 and sp.affection>=0 and sh.affection>=0 and oj.affection>=0 and t.affection==0):
                    pt "Seems I'm a bit close with all the girls already!"
                    pt "I should talk with [t.name]."
                    $ getting_to_know_the_girls = False
                elif(close_to_girl_lenght_previous<close_to_girl_lenght):
                    pt "I still haven't told [t.name] about that picture."
                    pt "She should be in her office right now."
            
                #NORMAL PROGRESSION HOME UNLOCK
                if(pr_got_cockblocked==True and unlock_pr_home==False):
                    call pr_invite_home from _call_pr_invite_home_1
                if(ot_got_cockblocked==True and unlock_ot_home==False):
                    call ot_invite_home from _call_ot_invite_home_1
                if(sp_got_cockblocked==True and unlock_sp_home==False):
                    call sp_invite_home from _call_sp_invite_home_1
                if(sh_got_cockblocked==True and unlock_sh_home==False):
                    call sh_invite_home from _call_sh_invite_home_1
                if(oj_got_cockblocked==True and unlock_oj_home==False):
                    call oj_invite_home from _call_oj_invite_home_1
            
                #ALT HOME UNLOCK
                if(jd.affection>=6 and unlock_pr_home==False):
                    call pr_invite_home_alt from _call_pr_invite_home_alt_1
                if(jd.affection>=6 and unlock_ot_home==False):
                    call ot_invite_home_alt from _call_ot_invite_home_alt_1
                if(jd.affection>=6 and unlock_sp_home==False):
                    call sp_invite_home_alt from _call_sp_invite_home_alt_1
                if(jd.affection>=6 and unlock_sh_home==False):
                    call sh_invite_home_alt from _call_sh_invite_home_alt_1
                if(jd.affection>=6 and unlock_oj_home==False):
                    call oj_invite_home_alt from _call_oj_invite_home_alt_1


            
            if(weekday=="sat"):
                pt "School should be closed at any moment."
    elif(got_changed==True and in_class==False):
        pt "Ok, ready for class!"
        jump class
    elif(got_changed==True and in_class==True):
        pt "Class should resume in a few minutes."
        if(getting_to_know_the_girls == True):
            if(pr.affection==-1):
                pt "I think I saw [pr.name] going to the library."
            if(sp.affection==-1):
                pt "I think I saw [sp.name] and [sh.name] going to the cafeteria."
            if(ot.affection==-1):
                pt "I think I saw [ot.name] going to the rooftop."
            if(oj.affection==-1):
                pt "I think I saw [oj.name] going to the front gate."

    
    if(timeOfDay!="midnight"):
        hide screen TopUI
        show screen TopUI
        window hide    
        show screen SchoolUI
    
    menu hallwayMenu:
        "Go to class [clockEmoji]" if(timeOfDay=="noon" and got_changed==True):
            hide screen SchoolUI
            pt "I'll head to class."
            jump class
        "Go to class late [clockEmoji]" if(timeOfDay=="evening" and got_changed==True and in_class==False and weekday!="sat"):
            hide screen SchoolUI
            pt "I'll go to class late."            
            jump class
        "Resume class [clockEmoji]" if(timeOfDay=="evening" and got_changed==True and in_class==True and weekday!="sat" and getting_to_know_the_girls==False):
            hide screen SchoolUI
            pt "I'll go back to class."
            jump class
        "Check the classroom [clockEmoji]" if(timeOfDay=="night" and weekday=="sat"):
            hide screen SchoolUI
            jump t_table        
        "Wait for [t.name] [clockEmoji]" if(timeOfDay=='night' and weekday!='sat' and t.affection >= 8):
            hide screen SchoolUI
            jump t_walk_home
    pause
    jump hallwayMenu

label class:
    $ playIfNotPlaying(m_calm_1)
    $ check_where_girl_is()
    
    scene black with dissolve

    if(weekday=="fri" and getting_to_know_the_girls==False and timeOfDay=="noon"):
        jump class_pe_start
    
    if(timeOfDay=="noon"):
        jump class_sit
    elif(timeOfDay=="evening"):
        if(act_2):
            if(jd.affection>=4):
                scene bg class_evening_act2_jd with dissolve
            else:
                scene bg class_evening_act2 with dissolve
        else:
            scene bg class_evening with dissolve
        $ in_class = False
        $ got_changed = False
        jump class_lesson

label lockers:
    $ playIfNotPlaying(m_calm_1)
    $ check_where_girl_is()

    scene bg locker_boy  with dissolve



    if(timeOfDay=="morning" and found_peeping_hole==False):
        if(persistent.content_voyeurism):
            jump discover_peeping_hole
        else:
            $ renpy.notify("A scene has been filtered due to content settings")

    if((timeOfDay=="noon" or timeOfDay=="morning") and unlock_desire):

        if(sp_days_pent_up>=7 and sh_days_pent_up>=7 and has_seen_scene("sp_sh_threesome")):
            jump sp_sh_lesbian
        
        if(pr_days_pent_up>=7 and ot_days_pent_up>=7 and has_seen_scene("pr_ot_lesbian")==False and has_seen_scene("pr_ot_threesome")):
            jump pr_ot_lesbian


        $ girls_with_high_desire = get_girls_with_desire(100,will_jd_cockblock())

        if(len(girls_with_high_desire)>=1):
            $ locker_sex_who = renpy.random.choice(girls_with_high_desire)
            if(locker_sex_who=="pr"):
                jump pr_locker_sex_prep
            if(locker_sex_who=="ot"):
                jump ot_locker_sex_prep
            if(locker_sex_who=="sp"):
                jump sp_locker_sex_prep
            if(locker_sex_who=="sh"):
                jump sh_locker_sex_prep
            if(locker_sex_who=="oj"):
                jump oj_locker_sex_prep

    if(got_changed==True):
        pt "I've already changed, there's not much to do here."

    if ((timeOfDay=="noon") or (timeOfDay=="evening" and weekday!="sat")) and got_changed==False and persistent.content_voyeurism == False:
        $ renpy.notify("An option has been filtered due to content settings.")
    menu locker_choice_menu:
        "Call someone over" if (timeOfDay=="morning" or timeOfDay=="noon" or (timeOfDay=="evening" and weekday!="sat")) and (pr.affection>=10 or ot.affection>=10 or sp.affection>=10 or sh.affection>=10 or oj.affection>=10 ) and unlock_desire :
            if(will_jd_cockblock()==True and jd_blocked_call==True):
                pt "[jd.name] is on to me."
                pt "Maybe I shouldn't call anyone right now."
                jump locker_choice_menu
            
            pt "Who should I call over?"
            menu:
                "[pr.name] [dStart]{size=19}[heartEmoji]{/size} [pr.desire][dEnd]" if pr.affection>= 10:
                    pt "Let's call [pr.name]."

                    if(will_jd_cockblock()==True and jd.affection<6):
                        $ who_cockblock = "pr"
                        jump jd_cockblock_locker_call

                    jump pr_choices_locker_call

                "[ot.name] [dStart]{size=19}[heartEmoji]{/size} [ot.desire][dEnd]" if ot.affection>= 10:
                    pt "Let's call [ot.name]."

                    if(will_jd_cockblock()==True and jd.affection<6):
                        $ who_cockblock = "ot"
                        jump jd_cockblock_locker_call

                    jump ot_choices_locker_call

                "[sp.name] [dStart]{size=19}[heartEmoji]{/size} [sp.desire][dEnd]" if sp.affection>= 10:
                    pt "Let's call [sp.name]."

                    if(will_jd_cockblock()==True and jd.affection<6):
                        $ who_cockblock = "sp"
                        jump jd_cockblock_locker_call

                    jump sp_choices_locker_call

                "[sh.name] [dStart]{size=19}[heartEmoji]{/size} [sh.desire][dEnd]" if sh.affection>= 10:
                    pt "Let's call [sh.name]." 

                    if(will_jd_cockblock()==True and jd.affection<6):
                        $ who_cockblock = "sh"
                        jump jd_cockblock_locker_call

                    jump sh_choices_locker_call

                "[oj.name] [dStart]{size=19}[heartEmoji]{/size} [oj.desire][dEnd]" if oj.affection>= 10:
                    pt "Let's call [oj.name]."

                    if(will_jd_cockblock()==True and jd.affection<6):
                        $ who_cockblock = "oj"
                        jump jd_cockblock_locker_call

                    jump oj_choices_locker_call

                "Never mind":
                    pt "I've changed my mind."
                    jump locker_choice_menu

        "Get changed early [clockEmoji]" if(timeOfDay=="morning" and got_changed==False):
            pt "Let's put on the uniform."
            $ got_changed = True
            show black with dissolve
            pause 0.5
            hide black with dissolve
            if(found_peeping_hole):
                "As you finish changing into your uniform, you hear noises from the other side of the wall."
                pt "Could it be that the girls are changing in the other locker room?"
                pt "There's the hole that [t.name] set up to spy on them..."
                pt "Should I take a peek?"
                if(persistent.content_voyeurism == False):
                    $renpy.notify("An option has been filtered due to content settings.")
                menu:
                    "Yes" if (persistent.content_voyeurism==True):
                        if(will_jd_cockblock()==True):
                            show black with dissolve
                            pause 1     
                            pt "Wait..."
                            pt "I can't see anything!"
                            pt "Did someone cover the other side of the hole!?"
                            pt "Damn it- that sucks!"
                            pt "Might as well just go and change..."  
                            $ pass_time(1)      
                            jump hallway
                        
                        if(len(get_girls_with_desire(95))>0 and a_locker_peek_all==True):
                            $ pass_time(1)
                            jump lockers_peek
                        
                        pt "Let's see..."
                        show black with dissolve
                        pause 1
                        show cut all_changing with dissolve
                        hide black
                        pause 1
                        pt "They're all there!"
                        pt "I can see why [t.name] was so eager to see this!"
                        pt "They look amazing in their underwear..."
                        pt "I guess it paid off to change early!"
                        if(has_pic("pic pr_ot_sp_sh_oj_changing") == False):
                            pt "If I'm fast I can take a picture with my phone..."
                            pt "Should I take a picture?"
                            menu:
                                "Yes":
                                    $ unlock_pic("pic pr_ot_sp_sh_oj_changing")
                                    play sound s_pic                        
                                    hide black
                                    show black
                                    show pic pr_ot_sp_sh_oj_changing with pic_flash
                                    pause
                                    pt "Yes!"
                                    pt "Looks like they didn't notice it."
                                    pt "Now I need to act natural."
                                "No":
                                    pt "Better not risk it."
                        scene black with dissolve
                        $ unlock_achievement("a_locker_peek_all")
                        scene bg locker_boy with dissolve
                        pt "That was great!"
                    "No":
                        pt "Yeah, better not to."
                
                scene black with dissolve
            pt "Well, time to go back."
            $ pass_time(1)
            jump hallway

        "Wait until it's noon [clockEmoji]" if (timeOfDay=="morning" and got_changed==False):
            pt "I'll just wait until it's time for class."
            pt "Now, to kill some time..."
            $ pass_time(1)
            scene black with dissolve
            jump lockers

        "Get changed [clockEmoji]" if ((timeOfDay=="noon") or (timeOfDay=="evening" and weekday!="sat")) and got_changed==False:
            pt "Let's put on the uniform."
            $ got_changed = True
            scene black with dissolve
            pt "Ok, now back to class!"
            jump hallway

        "Peek through the hole [clockEmoji]" if (timeOfDay=="noon" and found_peeping_hole==True) and got_changed==False and persistent.content_voyeurism:
            $ got_changed = True
            jump lockers_peek

        "Check stolen panties" if (has_panties_pr or has_panties_ot or has_panties_sp or has_panties_sh or has_panties_oj):
            jump check_stolen_panties

        "Go back":
            jump hallway

label rooftop:
    $playIfNotPlaying(m_calm_1)
    $check_where_girl_is()


    if(is_girl_in_location("ot","rooftop")):

        $ seePanties = WeightedChoice([
                                ("yes", 0.3),
                                ("no", 0.7)
                                ])

        if(fakeLuck == True): 
            $seePanties="yes"

        if(seePanties=="yes"):
            show cut ot_panties_1 with dissolve
            "As open the door, you see [ot.name] admiring the view."
            pt "The wind is blowing her skirt away!"
            pt "I can see her panties!"
            show cut ot_panties_2 with dissolve
            pt "[ot.name]'s ass is really tight!"
            pt "She's really got a great body!"
            if(has_pic("pic ot_school") == False):
                pt "If I'm fast I can take a picture with my phone..."
                pt "Should I take a picture?"
                menu:
                    "Yes":
                        $ unlock_pic("pic ot_school")
                        play sound s_pic
                        show black
                        show pic ot_school with pic_flash
                        pause
                        pt "Yes!"
                        pt "I've got a photo of [ot.name]'s panties!"
                        pt "Looks like she didn't notice it."
                        pt "Now I need to act natural."
                    "No":
                        pt "Better not risk it."
            scene bg rooftop_evening_ot with dissolve
            "She goes back to the bench, not noticing you."
        elif(seePanties=="no"):            
            scene bg rooftop_evening_ot with dissolve
            pt "Oh, [ot.name] is here."
        pt "She seems to be playing a game on her phone."
    elif(is_girl_in_location("jd","rooftop")):
        scene bg rooftop_day_jd with dissolve
        pt "Oh, [jd.name] is here."
        if(jd.affection<1):
            pt "I don't think I should talk to her right now..."
    else:
        if(timeOfDay=="morning"):
            scene bg rooftop_day with dissolve
        elif(timeOfDay=="noon"):
            scene bg rooftop_day with dissolve
        elif(timeOfDay=="evening"):
            scene bg rooftop_evening with dissolve
        elif(timeOfDay=="night"):
            scene bg rooftop_night with dissolve
        elif(timeOfDay=="midnight"):
            scene bg rooftop_night with dissolve


    menu:
        "Talk to [jd.name] [clockEmoji]" if is_girl_in_location('jd','rooftop') and jd.affection>=1:
            jump jd_rooftop_talk
        "Talk to [ot.name] [clockEmoji]" if timeOfDay=='evening' and weekday!='sat':
            jump ot_break_talk
        "Go back":
            jump hallway

label cafeteria:
    $playIfNotPlaying(m_calm_1)
    $check_where_girl_is()


    if is_girl_in_location("sp","cafeteria") and is_girl_in_location("sh","cafeteria"):
        $ seePanties = WeightedChoice([
                                ("yes-sp", 0.3),
                                ("yes-sh", 0.3),
                                ("no", 0.4)
                                ])

        if(fakeLuck == True): 
            $seePanties=WeightedChoice([
                                ("yes-sp", 0.5),
                                ("yes-sh", 0.5),
                                ])

        if(seePanties=="yes-sp"):
            show cut sp_panties_1 with dissolve
            "As you enter the cafeteria, you see [sp.name] running."
            pt "The way she's running, you can see her panties!"
            pt "Striped panties, huh?"
            show cut sp_panties_2 with dissolve
            pt "[sp.name]'s body is straight up amazing!"
            pt "That's expected of someone who's into sports, I guess."
            if(has_pic("pic sp_school") == False):
                pt "If I'm fast I can take a picture with my phone..."
                pt "Should I take a picture?"
                menu:
                    "Yes":
                        $unlock_pic("pic sp_school")
                        play sound s_pic
                        show black
                        show pic sp_school with pic_flash
                        pause
                        pt "Yes!"
                        pt "I've got a photo of [sp.name]'s panties!"
                        pt "Looks like she didn't notice it."
                        pt "Now I need to act natural."
                    "No":
                        pt "Better not risk it."
            scene bg cafeteria_sp_sh with dissolve
            "She sits down beside [sh.name]."
        elif(seePanties=="yes-sh"):
            show cut sh_panties_1 with dissolve
            "As you enter the cafeteria, you see [sh.name] buying something from the vending machine."
            pt "She's got a really petite body."
            pt "I might be able to see her panties this way!"
            show cut sh_panties_2 with dissolve
            pt "She wears a pantyhose, but you can see the white panties underneath!"
            pt "She's got a really cute butt."
            if(has_pic("pic sh_school") == False):
                pt "If I'm fast I can take a picture with my phone..."
                pt "Should I take a picture?"
                menu:
                    "Yes":
                        $unlock_pic("pic sh_school")
                        play sound s_pic
                        show black
                        show pic sh_school with pic_flash
                        pause
                        pt "Yes!"
                        pt "I've got a photo of [sh.name]'s panties!"
                        pt "Looks like she didn't notice it."
                        pt "Now I need to act natural."
                    "No":
                        pt "Better not risk it."
            scene bg cafeteria_sp_sh with dissolve
            "She gets up and sits down beside [sp.name]."
        elif(seePanties=="no"):            
            scene bg cafeteria_sp_sh with dissolve
            p "Oh, [sp.name] and [sh.name] are here."

    elif is_girl_in_location('jd','cafeteria'):
        scene bg cafeteria_jd with dissolve
        p "Oh, [jd.name] is here."
        if(jd.affection<0):
            pt "I don't think I should talk to her..."
        
        
    else:
        scene bg cafeteria with dissolve
        pt "The cafeteria itself is closed, but there's some tables and vending machines here."

    menu:
        "Talk to [jd.name]" if is_girl_in_location('jd','cafeteria') and jd.affection>=0:
            jump jd_cafeteria_talk
        "Talk to [sp.name] and [sh.name] [clockEmoji]" if(timeOfDay=="evening" and weekday!="sat"):
            jump sp_sh_break_talk
        "Go back":
            jump hallway

label office:
    if(act_2):
        jump office_act_2

    $ playIfNotPlaying(m_calm_1)
    $ check_where_girl_is()

    if(timeOfDay=="morning" and found_peeping_hole==True):
        scene bg office_day_t with dissolve
        show bg at blurTransform
        pt "[t.name] is here."
        show t uniform f smug with dissolve
        t "Look who decided to show up early."
        show t neutral with dissolve
        t "I'm a bit busy at the moment."
        if(can_go_on_a_date==False and (pr.affection>=4 or ot.affection>=4 or sp.affection>=4 or sh.affection>=4 or oj.affection>=4)):
            jump t_get_date_location
        t "Let's talk later."
            
    elif(timeOfDay=="night" and weekday!="sat"):

        if(renpy.random.random()<0.1 and t_office_masturbation_seen==False):
            jump t_office_masturbation_quick

        if(can_start_act_2()):
            jump save_before_act_2

        scene bg office_night_t with dissolve
        pt "[t.name] is here."
        scene bg office_night
        show bg at blurTransform
        show t uniform f facepalm with dissolve
        t "There's so much work to do..."
        $ update_all_closeness()
        show t neutral with dissolve
        
        if(getting_to_know_the_girls == False and t.affection==0):
            jump t_got_girls
        
        if(can_go_on_a_date==False and (pr.affection>=4 or ot.affection>=4 or sp.affection>=4 or sh.affection>=4 or oj.affection>=4)):
            jump t_get_date_location
        
        if(close_to_girl_lenght_previous<close_to_girl_lenght):
            jump t_claim_girlfriend

        
        t "Sorry, I'm a bit busy at the moment."            
        if(t.affection>=6):
            show t sexy with dissolve
            t "Or do you want to do something else?"
        else:
            t "Let's talk later."

    elif(timeOfDay=="evening" and weekday=="sat"):
        scene bg office_evening_t
        show bg at blurTransform
        pt "[t.name] is here."
        show t uniform f facepalm with dissolve
        t "There's so much work to do..."
        show t neutral with dissolve
        t "Sorry, I'm a bit busy at the moment."        
        if(can_go_on_a_date==False and (pr.affection>=4 or ot.affection>=4 or sp.affection>=4 or sh.affection>=4 or oj.affection>=4)):
            jump t_get_date_location
        t "Let's talk later."
            
    else:
        if(timeOfDay=="morning"):
            scene bg office_day with dissolve
        elif(timeOfDay=="noon"):
            scene bg office_day with dissolve
        elif(timeOfDay=="evening"):
            scene bg office_evening with dissolve
        elif(timeOfDay=="night"):
            scene bg office_night with dissolve
        elif(timeOfDay=="midnight"):
            scene bg office_night with dissolve
        pt "There's no one here."

    menu office_choices:
        "Have sex [clockEmoji]" if t.affection>=6 and timeOfDay=="night" and weekday!="sat":
            menu:
                "Ask for a Handjob":
                    show t uniform c smug with dissolve
                    t "So you want a hand job, huh?"
                    show t sexy with dissolve
                    t "This is going to be fun."
                    jump t_office_handjob
                "Ask for a Blowjob":
                    show t uniform c smug with dissolve
                    t "So you want a blow job, huh?"
                    show t sexy with dissolve
                    t "This is going to be fun."
                    jump t_office_blowjob
                "Ask for a Titjob":
                    show t uniform c smug with dissolve
                    t "So you want a tit job, huh?"
                    show t sexy with dissolve
                    t "This is going to be fun."
                    jump t_office_titjob
                "Have sex":
                    show t uniform c smug with dissolve
                    t "So you want to have sex, huh?"
                    show t sexy with dissolve
                    t "This is going to be fun."
                    jump t_office_sex
                "Nevermind":
                    jump office_choices
        "Go back":
            jump hallway


label office_act_2:
    $ playIfNotPlaying(m_calm_1)
    $ check_where_girl_is()

    
    



    if(timeOfDay=="morning"):
        show bg office_day_t_and_vn with dissolve
        pt "[t.name] and [vn.name] are here."
        pt "I don't wanna get in between them..."
        scene black with dissolve
        pt "You go back to the hallway."
        jump hallway
        
    elif(timeOfDay=="noon"):
        scene bg office_day at blurTransform
        show vn uniform f angry
        with dissolve
        pt "It's just [vn.name] here at this time..."
        "She glares at you."
        vn "Shouldn't you be in class right now?"
        p "Ah- S-Sorry-!"
        scene black with dissolve
        pt "I should get away from [vn.name] for now..."
        jump hallway
    elif(timeOfDay=="evening"):
        if(weekday!="sat" and weekday!="sun"):
            #WEEKDAY
            scene bg office_evening at blurTransform
            show vn uniform f angry
            with dissolve
            pt "It's just [vn.name] here at this time..."
            "She glares at you."
            vn "Shouldn't you be in class right now?"
            p "Ah- S-Sorry-!"
            scene black with dissolve
            pt "I should get away from [vn.name] for now..."
            jump hallway
        else:
            #WEEKEND
            show bg office_evening_t_and_vn with dissolve
            pt "[t.name] and [vn.name] are here."
            pt "I don't wanna get in between them..."
            scene black with dissolve
            pt "You go back to the hallway."
            jump hallway
    elif(timeOfDay=="night"):
        if(weekday!="sat" and weekday!="sun"):
            #WEEKDAY
            show bg office_night_t_and_vn with dissolve
            pt "[t.name] and [vn.name] are here."
            pt "I don't wanna get in between them..."
            scene black with dissolve
            pt "You go back to the hallway."
            jump hallway
        else:
            #WEEKEND
            scene bg office_night with dissolve
        
            

    menu:
        "Go back":
            jump hallway



label library:
    $ playIfNotPlaying(m_calm_1)
    $ check_where_girl_is()


    if is_girl_in_location("oj","library"):
        scene bg library_oj with dissolve
        pt "Oh, [oj.name] is here."
        pt "I think she was supposed to be studying, but she's scrolling on her phone."
        if (oj.affection<0): #0
            pt "I shouldn't bother her, she barely knows me."
    elif is_girl_in_location("pr","library"):
        if(weekday!="sat"):
            $ seePanties = WeightedChoice([("yes", 0.3),("no", 0.7)])
            if(fakeLuck==True):
                $seePanties = "yes"            
            if(seePanties=="yes"):
                show cut pr_panties_1 with dissolve
                "As you enter the room, you see [pr.name] looking for a book."
                pt "Wow! I can see her panties!"
                show cut pr_panties_2 with dissolve
                pt "[pr.name] has a really nice ass!"
                pt "I shouldn't stare too much though."
                if(has_pic("pic pr_school") == False):
                    pt "If I'm fast I can take a picture with my phone..."
                    pt "Should I take a picture?"
                    menu:
                        "Yes":
                            $unlock_pic("pic pr_school")
                            play sound s_pic
                            show black
                            show pic pr_school with pic_flash
                            pause
                            pt "Yes!"
                            pt "I've got a photo of [pr.name]'s panties!"
                            pt "Looks like she didn't notice it."
                            pt "Now I need to act natural."
                        "No":
                            pt "Better not risk it."
                scene bg library_pr with dissolve
                "She sits down, not noticing you."
            elif(seePanties=="no"):            
                scene bg library_pr with dissolve
                pt "Oh, [pr.name] is here."
            pt "She seems to be reviewing what was taught on the first period."
        else:
            scene bg library_pr with dissolve
            pt "Oh, [pr.name] is here."
            pt "Class is already over but she's studying still!"
            if(pr.affection<9):
                pt "This time she looks super concentrated, I won't bother her."     
    elif is_girl_in_location("sh","library"):
        scene bg library_sh with dissolve
        pt "Oh, [sh.name] is here."
        pt "She seems to be studying."
        if (sh.affection<0): #0
            pt "I shouldn't bother her, she barely knows me."
    else:
        scene bg library with dissolve


    menu:
        "Talk to [oj.name] [clockEmoji]" if(is_girl_in_location("oj","library") and oj.affection>=0):#0
            jump oj_library_talk

        "Talk to [sh.name] [clockEmoji]" if(is_girl_in_location("sh","library") and sh.affection>=0):#0
            jump sh_library

        "Talk to [pr.name] [clockEmoji]" if is_girl_in_location("pr","library") and weekday!="sat":
                jump pr_break_talk

        "Talk to [pr.name] [clockEmoji]" if is_girl_in_location("pr","library") and weekday=="sat" and pr.affection>=9:
            jump pr_library_sat

        "Go back":
            jump hallway

####################################################
#                SHOPPING DISTRICT
####################################################

label shopping_district:
    $playIfNotPlaying(m_calm_1)
    $check_where_girl_is()

    if(timeOfDay!="midnight"):
        hide screen TopUI
        show screen TopUI
        window hide    
        show screen ShoppingDistrictUI
    
    if(timeOfDay=="morning"):
        scene bg town_day with dissolve
    elif(timeOfDay=="noon"):
        scene bg town_day with dissolve
    elif(timeOfDay=="evening"):
        scene bg town_evening with dissolve
    elif(timeOfDay=="night"):
        scene bg town_night with dissolve
    elif(timeOfDay=="midnight"):
        scene bg town_midnight with dissolve

    if(timeOfDay=="midnight"):
        menu:
            "Go back":
                jump main_map

    
    pause
    jump shopping_district

label fastfood:
    $playIfNotPlaying(m_calm_1)
    $check_where_girl_is()

    if is_girl_in_location("sp","fast_food"):
        scene bg fastfood_day_sp with dissolve
        pt "Oh, [sp.name] is here."
        if (sp.affection<1):
            pt "I shouldn't bother her while she's working."
    elif is_girl_in_location("sh","fast_food"):
        scene cut sh_mom_fastfood_1 with dissolve
        pt "Oh, [sh.name] is here, with someone else."
        if (sh.affection<2):
            pt "I shouldn't bother them."
    elif is_girl_in_location("sm","fast_food"):
        show cut sm_fastfood_1 with dissolve
        if(met_sm==False):
            pt "Oh, [sh.name]'s mom is here."
        else:
            pt "Oh, [sm.name] is here."
    else:
        scene bg fastfood_day with dissolve


    menu:
        "Talk to [sp.name] [clockEmoji]" if is_girl_in_location("sp","fast_food") and sp.affection>=1:
            jump sp_fastfood_talk
        "Talk to [sh.name] [clockEmoji]" if is_girl_in_location("sh","fast_food") and sh.affection>=2:
            jump sh_fastfood_talk        
        "Talk to [sh.name]'s mom [clockEmoji]" if is_girl_in_location("sm","fast_food") and met_sm==False:
            jump sm_fastfood_talk
        "Talk to [sm.name] [clockEmoji]" if is_girl_in_location("sm","fast_food") and met_sm==True:
            jump sm_fastfood_talk
        "Go back":
            jump shopping_district

label maid_cafe:
    $playIfNotPlaying(m_calm_1)
    $check_where_girl_is()

    if is_girl_in_location("pr","maid_cafe"):
        scene bg cafe_pr with dissolve
        pt "Oh, [pr.name] is here."
        if (pr.affection<1):
            pt "I don't want to bother her during her work."
    else:
        scene bg cafe with dissolve

    menu:
        "Talk to [pr.name] [clockEmoji]" if is_girl_in_location("pr","maid_cafe") and pr.affection>=1:
            jump pr_cafe_talk
        "Go back":
            jump shopping_district

label bookstore:
    $playIfNotPlaying(m_calm_1)
    $check_where_girl_is()

    if is_girl_in_location("pr","bookstore"):
        scene bg bookstore_pr with dissolve
        pt "Oh, [pr.name] is here!"
        if(pr.affection<2):
            pt "I don't wanna bother her on the weekend..."
            pt "I'll pretend I didn't see her."
    elif is_girl_in_location("ot","bookstore"):
        scene bg bookstore_ot with dissolve
        pt "Oh, [ot.name] is here!"
        if(ot.affection<1):
            pt "I don't wanna bother her..."
            pt "I'll pretend I didn't see her."
    elif is_girl_in_location("sp","bookstore") and is_girl_in_location("sh","bookstore"):
        scene bg bookstore_sp_sh with dissolve
        pt "Oh, [sp.name] and [sh.name] are here!"
        if(sp.affection<99):
            pt "I don't wanna bother them on the weekend..."
            pt "I'll pretend I didn't see them."
    else:
        scene bg bookstore with dissolve

    menu:
        "Talk to [pr.name] [clockEmoji]" if is_girl_in_location("pr","bookstore") and pr.affection>=2:
            jump pr_bookstore_talk
        "Talk to [ot.name] [clockEmoji]" if is_girl_in_location("ot","bookstore") and ot.affection>=1:
            jump ot_bookstore_talk
        "Check the Adult Section":
            if(getting_to_know_the_girls and (timeOfDay=="noon" or timeOfDay == "evening")):
                pt "Actually, I should focus on getting to know the girls better."
                pt "I should head to school."
                jump shopping_district

            pt "They seem to have an adult section right around a corner."
            pt "Let's take a look."
            scene black with dissolve
            jump bookstore_adult_section
        "Go back":
            jump shopping_district

label bookstore_adult_section:
    $ playIfNotPlaying(m_calm_1)
    show bg adult_section with dissolve
    pt "Oh, wow."
    pt "They have a lot of stuff here."
    pt "A lot of hentai doujinshis and posters..."
    show bg adult_section_close with dissolve
    pt "... and even some sexy figurines."
    pt "I wonder if I should bring one of these home."
    pt "But what if one of the girls see it?"
    pt "I don't think it would make the best impression..."
    show bg adult_section with dissolve
    pt "Either way, I think I've seen enough."
    pt "I don't wanna get caught here either..."

    if( (weekday!="sat" and weekday!="sun" and (timeOfDay=="noon" or timeOfDay=="evening")) or (weekday=="sat" and timeOfDay=="noon")):
        if(p.cha<4):
            stop music
            show cut r_chika_surprise with vpunch
            chika_u "Oh-!"
            chika_u "Someone else is here!?"
            play music m_funky
            pt "Damn- Just like I thought."
            pt "That's so embarrassing!"
            scene black with dissolve
            "You quickly leave the store, pretending not to notice the girl."
            pt "That girls was cute though."
            pt "Maybe if I had more charisma..."
            $ pass_time(1)
            jump main_map
        else:
            jump r_chika_talk
            



    scene black with dissolve
    "You return to the main section of the Bookstore."
    jump bookstore

label clothing_store:
    $playIfNotPlaying(m_calm_1)
    $check_where_girl_is()

    if(q_charisma_1_to_2==True and timeOfDay=="night"):
        jump clothing_store_charisma_1_to_2

    if is_girl_in_location("oj","clothing_store"):
        scene bg clothing_store_oj with dissolve
        pt "Oh, [oj.name] is here."
        if (oj.affection<1):
            pt "I don't want to bother her."
    elif is_girl_in_location("sm","clothing_store"):
        scene bg clothing_store_sm with dissolve
        pt "Oh, [sm.name] is here."
    else:
        scene bg clothing_store with dissolve

    menu:
        "Talk with [oj.name] [clockEmoji]" if is_girl_in_location("oj","clothing_store") and oj.affection>=1:
            jump oj_clothing_store_talk
        "Talk with [sm.name] [clockEmoji]" if is_girl_in_location("sm","clothing_store") and sm.affection>=1:
            jump sm_clothing_talk
        "Check changing room [clockEmoji]" if (timeOfDay!="midnight"):
            if(getting_to_know_the_girls and (timeOfDay=="noon" or timeOfDay == "evening")):
                pt "Actually, I should focus on getting to know the girls better."
                pt "I should head to school"
                jump shopping_district

            $isSomeoneThere = WeightedChoice([
                                    ("yes", 0.40),
                                    ("no", 0.60)
                                    ])
            if(isSomeoneThere=="yes" or fakeLuck==True):
                pt "There seems to be someone in the changing room."
                pt "The store is quite empty, and no one's paying attention to me."
                pt "Should I try to peek inside?"
                menu:
                    "Yes":
                        jump clothing_store_peek
                    "No":
                        pt "Better not to risk it."
                        pt "Well... nothing else to do here."
            else:
                pt "There's nobody in the changing rooms at the moment."
                pt "I think I've came here for nothing."
                pt "Oh well, you win some and you lose some."

            $pass_time(1)
            jump shopping_district
        "Look for the clerk" if(p.cha>=2):
            if(timeOfDay=="night"):
                scene cut r_store_clerk_1 with dissolve
                storegirl "Oh, good evening mister!"
                scene cut r_store_clerk_4 with dissolve
                storegirl "Looking for something... special?"
                menu:
                    "Have sex [clockEmoji]":
                        storegirl "Fufu, sure..."  
                        scene black with dissolve
                        "You wait until the store is empty."                  
                        jump r_store_sex
                    "Nevermind":
                        scene cut r_store_clerk_3 with dissolve
                        storegirl "Hm... ok."
                        jump clothing_store
            else:
                pt "Hm, looks like she's not here at this time."
                pt "Maybe she's only here at night?"
                jump clothing_store
        "Go back":
            jump shopping_district

####################################################
#                SPORTS CENTER
####################################################

label sports_center:
    $playIfNotPlaying(m_calm_1)
    $check_where_girl_is()
    
    if(timeOfDay!="midnight"):
        hide screen TopUI
        show screen TopUI
        window hide    
        show screen SportsCenterUI

    if(timeOfDay=="morning"):
        scene bg sports_day with dissolve
    elif(timeOfDay=="noon"):
        scene bg sports_day with dissolve
    elif(timeOfDay=="evening"):
        scene bg sports_evening with dissolve
    elif(timeOfDay=="night"):
        scene bg sports_night with dissolve
    elif(timeOfDay=="midnight"):
        scene bg sports_midnight with dissolve

    if(timeOfDay=="midnight"):
        menu:
            "Go back":
                jump main_map
        
    pause
    jump sports_center

    ##menu:
    ##    "Go to Basketball Court" if timeOfDay!="midnight":
    ##        jump gym
    ##    "Go to Tennis Court" if timeOfDay!="midnight":
    ##        jump tennis
    ##    "Go to Running Field" if timeOfDay!="midnight":
    ##        jump track
    ##    "Go to Swimming Pool" if timeOfDay!="midnight":
    ##        jump swimming_pool
    ##    "Go to the Showers" if timeOfDay!="midnight":
    ##        jump showers
    ##    "Go back":
    ##        jump main_map

label gym:
    $playIfNotPlaying(m_calm_1)
    $check_where_girl_is()

    if(timeOfDay=="morning"):
        scene bg gym_day with dissolve
    elif(timeOfDay=="noon"):
        scene bg gym_day with dissolve
    elif(timeOfDay=="evening"):
        scene bg gym_evening with dissolve
    elif(timeOfDay=="night"):
        scene bg gym_night with dissolve
    elif(timeOfDay=="midnight"):
        scene bg gym_night with dissolve

    menu:
        "Look around [clockEmoji]" if timeOfDay!="midnight" and timeOfDay!="night":
            if(getting_to_know_the_girls and (timeOfDay=="noon" or timeOfDay == "evening")):
                pt "Actually, I should focus on getting to know the girls better."
                pt "I should head to school"
                jump gym
            pt "I'll take a look around."
            jump gym_basketball
        "Go back":
            jump sports_center

label track:
    $playIfNotPlaying(m_calm_1)
    $check_where_girl_is()

    if(timeOfDay=="morning"):
        scene bg track_day with dissolve
    elif(timeOfDay=="noon"):
        scene bg track_day with dissolve
    elif(timeOfDay=="evening"):
        scene bg track_evening with dissolve
    elif(timeOfDay=="night"):
        scene bg track_night with dissolve
    elif(timeOfDay=="midnight"):
        scene bg track_night with dissolve

    menu:
        "Walk around [clockEmoji]" if timeOfDay!="night" and timeOfDay!="midnight":
            if(getting_to_know_the_girls and (timeOfDay=="noon" or timeOfDay == "evening")):
                pt "Actually, I should focus on getting to know the girls better."
                pt "I should head to school"
                jump track
            jump track_walk
        "Go back":
            jump sports_center

label swimming_pool:
    $ playIfNotPlaying(m_calm_1)
    $ check_where_girl_is()

    if is_girl_in_location("sm","swimming_pool"):
        jump sm_pool

    scene bg swimming_pool with dissolve

    menu:
        "Walk around [clockEmoji]" if timeOfDay!="night" and timeOfDay!="midnight":
            if(getting_to_know_the_girls and (timeOfDay=="noon" or timeOfDay == "evening")):
                pt "Actually, I should focus on getting to know the girls better."
                pt "I should head to school"
                jump swimming_pool
            jump pool_walk
        "Go back":
            jump sports_center

label tennis:
    $ playIfNotPlaying(m_calm_1)
    $ check_where_girl_is()

    if(timeOfDay=="morning"):
        scene bg tennis_day with dissolve
    elif(timeOfDay=="noon"):
        scene bg tennis_day with dissolve
    elif(timeOfDay=="evening"):
        scene bg tennis_evening with dissolve
    elif(timeOfDay=="night"):
        scene bg tennis_night with dissolve
    elif(timeOfDay=="midnight"):
        scene bg tennis_night with dissolve

    menu:
        "Walk around [clockEmoji]" if timeOfDay!="night" and timeOfDay!="midnight":
            if(getting_to_know_the_girls and (timeOfDay=="noon" or timeOfDay == "evening")):
                pt "Actually, I should focus on getting to know the girls better."
                pt "I should head to school"
                jump tennis
            jump tennis_walk
        "Go back":
            jump sports_center

label showers:
    $ playIfNotPlaying(m_calm_1)
    $ check_where_girl_is()

    if(timeOfDay=="morning"):
        scene bg showers_day with dissolve
    elif(timeOfDay=="noon"):
        scene bg showers_day with dissolve
    elif(timeOfDay=="evening"):
        scene bg showers_evening with dissolve
    elif(timeOfDay=="night"):
        scene bg showers_night with dissolve
    elif(timeOfDay=="midnight"):
        scene bg showers_night with dissolve

    if(persistent.content_voyeurism == False):
        $renpy.notify("An option has been filtered due to content settings.")
    elif(is_girl_in_location("t","showers")):
        jump t_showers_voyeur
        
    
    menu:
        "Try to sneak in [clockEmoji]" if(persistent.content_voyeurism):
            if(getting_to_know_the_girls and (timeOfDay=="noon" or timeOfDay == "evening")):
                pt "Actually, I should focus on getting to know the girls better."
                pt "I should head to school"
                jump sports_center
            pt "Ok, i'll try to sneak in."
            pt "First need to check if no one is paying attention."

            
            $ gotin = "yes"
            if(timeOfDay=="morning" or timeOfDay == "noon"):
                pt "There's some people around, hope they don't notice me."
                $ gotin = WeightedChoice([
                                    ("yes", 0.40),
                                    ("no", 0.60)
                                    ])
            elif (timeOfDay=="night"):
                pt "There's almost no one here at night."
                pt "That might help me out."

            if(fakeLuck==True):
                $gotin = "yes"
            pause 2

            if(gotin=="yes"):
                pt "Ok, the coast is clear!"
                jump showers_peeking
            else:
                pt "Hm, no, it's too risky."
                pt "I need to get lucky next time."
                pt "It'll be easier if there's less people around too. Gotta think about that."
                $pass_time(1)
                jump sports_center

        "Go back":
            jump sports_center



####################################################
#                GIRLS HOMES
####################################################

label pr_home:
    $ playIfNotPlaying(m_calm_1)
    $ check_where_girl_is()

    if(timeOfDay=="morning"):
        scene bg pr_house_day with dissolve
    elif(timeOfDay=="noon"):
        scene bg pr_house_day with dissolve
    elif(timeOfDay=="evening"):
        scene bg pr_house_evening with dissolve
    elif(timeOfDay=="night"):
        scene bg pr_house_night with dissolve
    elif(timeOfDay=="midnight"):
        scene bg pr_house_night with dissolve

    if is_girl_in_location("pr","pr_home")==False:
        "I don't think [pr.name] is home at this time."

    menu:
        "Wait for [pr.name] [clockEmoji]" if is_girl_in_location('pr','pr_home')==False and timeOfDay=='night':
            scene black with dissolve
            "You wait for [pr.name] to get back home."
            $ pass_time(1)
            jump pr_home
        "Ring the Doorbell [clockEmoji]" if is_girl_in_location('pr','pr_home'):
            "*ring*"
            "..."
            pr "Oh, [p.name]!"
            pr "Come in!"
            jump pr_room
        "Go back":
            jump main_map
    
label ot_home:
    $ playIfNotPlaying(m_calm_1)
    $ check_where_girl_is()

    if(timeOfDay=="morning"):
        scene bg ot_house_day with dissolve
    elif(timeOfDay=="noon"):
        scene bg ot_house_day with dissolve
    elif(timeOfDay=="evening"):
        scene bg ot_house_evening with dissolve
    elif(timeOfDay=="night"):
        scene bg ot_house_night with dissolve
    elif(timeOfDay=="midnight"):
        scene bg ot_house_night with dissolve

    if is_girl_in_location("ot","ot_home")==False:
        "I don't think [ot.name] is home at this time."

    menu:
        "Wait for [ot.name] [clockEmoji]" if is_girl_in_location('ot','ot_home')==False and timeOfDay=='night':
            scene black with dissolve
            "You wait for [ot.name] to get back home."
            $ pass_time(1)
            jump ot_home
        "Knock on the Door [clockEmoji]" if is_girl_in_location('ot','ot_home'):
            "*knock* *knock*"
            "..."
            ot "Oh, [p.name]!"
            ot "Come in!"
            jump ot_room
        "Go back":
            jump main_map
    
label sp_home:
    $ playIfNotPlaying(m_calm_1)
    $ check_where_girl_is()

    if(timeOfDay=="morning"):
        scene bg sp_house_day with dissolve
    elif(timeOfDay=="noon"):
        scene bg sp_house_day with dissolve
    elif(timeOfDay=="evening"):
        scene bg sp_house_evening with dissolve
    elif(timeOfDay=="night"):
        scene bg sp_house_night with dissolve
    elif(timeOfDay=="midnight"):
        scene bg sp_house_night with dissolve

    if is_girl_in_location("sp","sp_home")==False:
        "I don't think [sp.name] is home at this time."

    menu:
        "Wait for [sp.name] [clockEmoji]" if is_girl_in_location('sp','sp_home')==False and timeOfDay=='night':
            scene black with dissolve
            "You wait for [sp.name] to get back home."
            $ pass_time(1)
            jump sp_home
        "Ring the Doorbell [clockEmoji]" if is_girl_in_location('sp','sp_home'):
            "*ring*"
            "..."
            sp "Oh, [p.name]!"
            sp "Come in!"
            jump sp_room
        "Go back":
            jump main_map
    
label sh_home:
    $ playIfNotPlaying(m_calm_1)
    $ check_where_girl_is()

    if(timeOfDay=="morning"):
        scene bg sh_house_day with dissolve
    elif(timeOfDay=="noon"):
        scene bg sh_house_day with dissolve
    elif(timeOfDay=="evening"):
        scene bg sh_house_evening with dissolve
    elif(timeOfDay=="night"):
        scene bg sh_house_night with dissolve
    elif(timeOfDay=="midnight"):
        scene bg sh_house_night with dissolve

    if is_girl_in_location("sh","sh_home")==False:
        "I don't think [sh.name] is home at this time."

    menu:
        "Wait for [sh.name] [clockEmoji]" if is_girl_in_location('sh','sh_home')==False and timeOfDay=='night':
            scene black with dissolve
            "You wait for [sh.name] to get back home."
            $ pass_time(1)
            jump sh_home
        "Text [sh.name] [clockEmoji]" if is_girl_in_location('sh','sh_home'):
            "You text [sh.name] saying you're at her door."
            sh "Oh, okay!"
            sh "Just one sec- I'll make sure Mom doesn't notice..."
            jump sh_room
        "Go back":
            jump main_map
    
label oj_home:
    $ playIfNotPlaying(m_calm_1)
    $ check_where_girl_is()

    if(timeOfDay=="morning"):
        scene bg oj_house_day with dissolve
    elif(timeOfDay=="noon"):
        scene bg oj_house_day with dissolve
    elif(timeOfDay=="evening"):
        scene bg oj_house_evening with dissolve
    elif(timeOfDay=="night"):
        scene bg oj_house_night with dissolve
    elif(timeOfDay=="midnight"):
        scene bg oj_house_night with dissolve

    if is_girl_in_location("oj","oj_home")==False:
        "I don't think [oj.name] is home at this time."

    menu:
        "Wait for [oj.name] [clockEmoji]" if is_girl_in_location('oj','oj_home')==False and timeOfDay=='night':
            scene black with dissolve
            "You wait for [oj.name] to get back home."
            $ pass_time(1)
            jump oj_home
        "Ring the Intercom [clockEmoji]" if is_girl_in_location('oj','oj_home'):
            if(weekday!="sun" and weekday!="sat"):
                "*ring*"
                "..."
                md "Hello Master [p.name]"
                pt "Oh, it's [md.name]'s voice!"
                md "I shall come out and receive you in just one second."
                "*click*"
            else:
                "*ring*"
                "..."
                oj "Hey [p.name]."
                pt "Oh, it's [oj.name] this time!"
                oj "I left the door open for you. Just remember to lock it when you get in."
                p "Oh, okay!"
                "*click*"
            jump oj_room
        "Go back":
            jump main_map
    

####################################################
#                OTHER LOCATIONS
####################################################

label diviner_tent:
    "You make your way to the Diviner's tent."
    scene black with dissolve
    
    $ playIfNotPlaying(m_tense_2)
    
    if(act_2 and (renpy.random.random()<0.10 or fakeLuck)):
        scene cut dv_tent_glitch_1 with Dissolve(1)
        play sound s_glitch
        scene cut dv_tent_glitch_2
        pause 0.05
        scene cut dv_tent_glitch_3
        pause 0.05
        scene cut dv_tent_1
        pause 1
        pt "Wait... did something happen?"
    else:    
        scene cut dv_tent_1 with dissolve

    $ check_where_girl_is()

    if(went_dv==False):
        if(p.cha==1):
            if(q_charisma_1_to_2==False):
                jump dv_charisma_1_to_2
            else:
                pt "I just remembered that she told me to go to the Clothing Store at night."
                pt "I can't forget that."
        if(p.cha==2):
            if(q_charisma_2_to_3==False):
                jump dv_charisma_2_to_3
            else:
                pt "I just remembered that she told me to go train multiple times until I see the results."
                pt "I wonder what kind of result she means by that."
        
        if(p.cha==3):
            if(q_charisma_3_to_4==False):
                jump dv_charisma_3_to_4
            else:
                pt "I should visit the nightclub at some point."
        
        if(p.cha==4 and act_2==True):
            if(q_charisma_4_to_5==False):
                jump dv_charisma_4_to_5
            else:
                pt "I should visit the sex shop at some point."
    
    dv "Greetings, one who seeks answers."
    dv "In what way can I help you in this beautiful night?"
    menu diviner_prep_reading:
        "Get a reading":
            jump dv_tent_reading
        "Influence desire" if(unlock_influence):
            jump dv_influence_desire
        "Go back":
            dv "I will still be here should you need anything."
            scene black with dissolve
            "You get out of the tent and head outside."
            jump main_map

