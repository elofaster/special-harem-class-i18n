
label sp_swimming:
    
    $ has_seen = has_seen_scene("sp_beach_blow")

    show cut sp_swimming_1 with dissolve
    sp "See, it's not even that deep here!"
    "You struggle a little bit to keep yourself afloat."
    p "I don't know... I feel like [sh.name] wouldn't be able to swim here."
    show cut sp_swimming_2 with dissolve
    sp "Why not?"
    p "Well, for starters she's way shorter than us."
    play music m_funky
    sp "Oh yeah, I forgot about that."
    p "How do you even-"
    show cut sp_swimming_3 with dissolve
    sp "No matter. I bet you I can reach that rock over there!"
    p "Wha-"
    p "Hey, that rock is probably way further away than it looks from here!"
    sp "You're starting to sound like [sh.name]!"
    show cut sp_swimming_4 with dissolve
    "She quickly starts swimming in the direction of the rock."
    show cut sp_swimming_5 with dissolve
    pt "Wow, she's quite fast!"
    pt "All those sports she does really pay off, huh?"
    show cut sp_swimming_6 with dissolve
    pt "Oh, looks like she actually made it."
    pt "She should take a rest and then-"
    show cut sp_swimming_7 with dissolve
    pt "She's coming back already!?"
    pt "The fuck are her lungs made of!?"
    stop music 
    show cut sp_swimming_8 with vpunch
    sp "YEEEAHH! I MADE IT!"
    pt "Wait... her bikini!"
    pt "Her boobs are fully exposed!"
    show cut sp_swimming_9 with dissolve
    sp "Hey, why are you so quiet? I made it out ok."
    p "Um... [sp.name]..."
    sp "What?"
    p "Your bikini..."
    sp "What's with my bikini...?"
    sp "..."
    if(has_seen == False):
        play music m_funky
        show cut sp_swimming_10 with vpunch
        sp "HYYAAAAAAA!!!!"
        sp "You saw them, you saw them!"
        p "Well, I-"
    else:
        sp "Oh, that."
        p "..."
        p "You say like it isn't a big deal."
        sp "Eh. You've seen them before."
        pt "She's not wrong..."

    if(sp.affection>=9):
        pt "Fuck, now I have a boner."
        pt "Maybe she won't notice?"
        show cut sp_swimming_12 with dissolve
        sp "Um... [p.name]?"
        pt "She noticed immediately."
        show cut sp_swimming_13 with dissolve
        sp "You... want some help with that?"
        pt "Wow, straight to the point!"
        menu:
            "Yeah":
                p "Y-yeah..."
                p "I just couldn't control myself..."
                sp "It's ok, man."
                sp "We can do it if we hide behind the rocks..."              
                jump sp_beach_blow

            "It's too risky":
                p "I don't know, it's too risky."
                sp "Hm... I guess you're right."
                sp "It's a shame tho."
                scene black with dissolve
                "Shortly after that, [sh.name] returned."
    else:
        show cut sp_swimming_11 with vpunch
        sp "No!"
        sp "You haven't seen anything, ok!?"
        sp "Nothing!!!"
        p "Well, ok-"
        sp "This never happened alright!? Nothing ever happened!"
        p "Ok, nothing happened."
        p "I saw nothing."
        sp "You better..."
    
    scene black with dissolve
    "After that, you quietly returned to the beach."
    pt "I think I've used up all my self-control to prevent that boner from happening..."
    scene bg beach_day
    show bg at blurTransform
    show sp bikini f blush at leftish
    show sh bikini f neutral at rightish
    with dissolve
    "You spend the rest of the day with [sp.name] and [sh.name] on the beach."
    scene black with dissolve
    "Eventually you go back to town."

    
    $pass_time(1)
    jump main_map

label sp_beach_blow:

    $start_replay()
    play music m_sexy
    scene black with dissolve

    "You and [sp.name] find a hidden place behind some rocks."
        
    image cut sp_beach_blow_1 = Movie(play="cut sp_beach_blow_1.webm")
    image cut sp_beach_blow_2 = Movie(play="cut sp_beach_blow_2.webm")
    image cut sp_beach_blow_3 = Movie(play="cut sp_beach_blow_3.webm")
    image cut sp_beach_blow_4 = Movie(play="cut sp_beach_blow_4.webm")
    image cut sp_beach_blow_5 = Movie(play="cut sp_beach_blow_5.webm")


    show cut sp_beach_blow_1 with dissolve
    sp "Damn, you really got hard, huh?"
    p "I mean... you just kinda flashed your boobs at me."
    show cut sp_beach_blow_2 with dissolve
    sp "That was an accident!"
    sp "And besides, you've already seen them before."
    p "Still hot tho."
    sp "I- Can't argue with that..."
    sp "I'mma start sucking now."
    show cut sp_beach_blow_3 with dissolve
    "Before you realize, [sp.name] is already sucking at your cock."
    pt "Fuck! She knows what she's doing!"
    "She sucks and plays with the tip."
    sp "*slurp* Ish that ghood?"
    p "Y-yeah, it feels great!"
    sp "Ghood! *slurp*"
    show cut sp_beach_blow_4 with dissolve
    "She start going faster and deeper."
    pt "[sp.name]'s mouth feels so good!"
    sp "*slurp* *slurp* M-mhm..."
    pt "I-is she moaning?"
    show cut sp_beach_blow_5 with dissolve
    "[sp.name] goes even faster."
    p "F-fuck- [sp.name], t-that's too fast!"
    sp "*slurp* *slurp* *slurp*"
    "All you can hear is the lewd sounds of her blowjob."
    p "If you keep this up..."
    p "I'll cum at any second!"
    sp "*slurp* Ckuum!"
    sp "Gho ahead and ckum!"
    show cut sp_beach_blow_6 with cum1
    show cut sp_beach_blow_6 with cum2
    show cut sp_beach_blow_7 with cum3
    "As you're about to cum, [sp.name] leans back."
    "You end up coming all over her face and boobs."
    sp "Phew, that was good!"
    sp "Nice cumshot!"
    p "Y-you..."
    p "How are you so casual about this?"
    sp "Hehe."
    sp "At least we're in the water and I can wash my face."
    $add_desire("sp",15)
    scene black with dissolve
    "You clean yourselves up and return to the beach."
    "[sp.name] is such an erotic girl..."
    "You, [sh.name] and [sp.name] spend the rest of the afternoon together."


    $ renpy.end_replay()
    $ unlock_scene("sp_beach_blow")
    $ unlock_achievement("a_sp_beach_bj")
    $ pass_time(1)
    
    jump main_map

label sp_basketball:
    scene cut sp_playing_far with dissolve
    pt "Oh, someone's there!"
    pt "I think it's [sp.name]!"
    pt "Looks like she's training by herself."
    pt "What should I do?"
    menu:
        "Take a closer look":
            scene cut sp_playing_closer with dissolve
            pt "She seems to be really good at it."
            pt "She's tall after all, in basketball that makes a huge difference."
            scene cut sp_playing_ass with dissolve
            pt "Well, and she's pretty fit too."
            pt "And hot, as well."
            scene cut sp_playing_far with dissolve
            if(sp.affection>=0):                
                pt "Let's go talk to her."
                jump sp_basketball_talk
            else:
                pt "We don't actually know each other very well."
                pt "I probably shouldn't interrupt her."
                $pass_time(1)
                jump sports_center
        "Just talk to her" if sp.affection>=4:      
            pt "Let's go talk to her."
            jump sp_basketball_talk
        "Go back":
            pt "Better not to get any closer, I don't want her to notice me."
            jump sports_center

label sp_basketball_talk:
    show bg gym_day with dissolve
    show bg at blurTransform
    $sceneAffection = 0
    if(sp.affection==sceneAffection):
        stop music fadeout 4.0
        p "Hey, [sp.name]!"
        show sp basket f neutral with dissolve
        sp "Oh, it's [p.name]!"
        play music m_calm_2
        show sp c happy with dissolve
        sp "How's it going dude?"
        show sp neutral with dissolve
        sp "Finally decided to show up?"
        p "Well, I was passing by, and remembered something about you training here."
        show sp happy with dissolve
        sp "Cool!"
        show sp neutral with dissolve
        sp "So, you've got to know the Sports Center yet?"
        p "Just a little bit, I've looked around here and there."
        show sp angry with dissolve
        sp "Man, you should've told me sooner! I was planning on showing you the place."
        p "Hm... sorry?"
        p "I didn't want to mess up your training."
        pt "Well, that was what I was thinking, but it seems she was training by herself..."
        p "Speaking about training... it's just you today?"
        show sp serious with dissolve
        sp "Yeah, this early it's just me."
        show sp angry with dissolve
        sp "The other girls train in the afternoon, but now I've got the course thing and work after that..."
        show sp happy with dissolve
        sp "So I end up training by myself in the morning!"
        show sp neutral with dissolve
        sp "It's not ideal, but I can manage."
        show sp surprised with dissolve
        sp "Oh, but now you're here!"
        show sp neutral with dissolve
        sp "Do you know how to play?"
        menu:
            "I do, but I'm rusty.":
                p "I actually do, but I haven't played in a long time."
                show sp happy with dissolve
                sp "No matter! I can help you pick it back up!"
            "No":
                p "Well... no."
                p "I've never player basketball for real."
                show sp surprised with dissolve
                sp "Oh! This is a great opportunity!"
                show sp happy with dissolve
                sp "I can show you the ropes!"
                
        play music m_funky
        show sp f neutral with dissolve
        sp "Come on, let's train!"
        play sound s_thud
        show sp basket with vpunch
        "She throws you the ball and you catch it."
        pt "Well... seems like I'm doing this now."
        scene black with dissolve
        "You help [sp.name] with her training."
        "You couldn't keep the ball for more than a few seconds at a time."
        scene bg gym_day with dissolve
        p "Uhf... uhf..."
        p "That was... complete humiliation..."
        show bg at blurTransform
        show sp basket c neutral with dissolve
        sp "Come on, you weren't so bad!"
        show sp happy with dissolve
        sp "I expected you to do worse!"
        p "There's literally no way it could be worse than it was."
        show sp neutral with dissolve
        sp "Of course it can! You could've tripped on the ball and hurt yourself!"
        p "How would I even-"
        show sp happy with dissolve
        sp "But seriously, thanks for coming by!"
        show sp serious with dissolve
        sp "It gets a bit lonely sometimes, training by myself and all that."
        show sp happy with dissolve
        sp "But I'm glad you were here today!"
        show sp neutral with dissolve
        sp "Let's train again some other time!"
        p "Sure! It was fun for me too."
        show sp happy with dissolve
        sp "Great!"
        show sp angry with dissolve
        sp "Now we gotta hurry up, we have to get ready for class."
        scene black with dissolve
        "You and [sp.name] say goodbye and you go back to town."
        pt "[sp.name] is really fun to be around."
        "You and [sp.name] got closer!"
        $increase_affection("sp",1)
        $pass_time(1)
        jump main_map
    elif(sp.affection>sceneAffection):
        play music m_calm_2
        p "Hey, [sp.name]!"
        jump sp_choice_basketball
    else:
        "You weren't really supposed to get here"
    
    jump sports_center

label sp_fastfood_talk:
    $sceneAffection = 1
    stop music fadeout 4
    show cut sp_work_1 with dissolve
    sp "Welcome! May I take your order?"
    p "Hey [sp.name]!"
    show cut sp_work_3 with dissolve
    sp "Oh, it's [p.name]!"
    if(sp.affection==sceneAffection):
        play music m_calm_2
        show cut sp_work_1 with dissolve
        sp "What a coincidence!"
        sp "How you doing?"
        p "Doing alright, I guess."
        p "How about you?"
        show cut sp_work_2 with dissolve
        sp "Well... working hard, as you can see."
        sp "So, what you're gonna get?"
        menu:
            "What do you suggest?":
                p "I don't know, what do you suggest?"
                show cut sp_work_1 with dissolve
                sp "Then I recommend our Double Bacon Burger!"
                p "Alright then, I'll take that one."
                sp "Coming right up!"
                scene bg fastfood_day_sp with dissolve 
                "You take a look around and see that it's quite busy at this time."
                show cut sp_work_1 with dissolve
                p "The place gets really busy, huh?"                
                show cut sp_work_2 with dissolve
                sp "Yeah, it does, it's a bit of a pain."
                sp "Wish I had some more time to chat with ya."
                show cut sp_work_3 with dissolve
                sp "Well, maybe..."
                p "Anything wrong?"
                show cut sp_work_4 with dissolve
                sp "I mean... I'll finish my shift in an hour or so..."
                sp "If you don't mind waiting, you could help me close the store and we can hang out a little bit?"
                p "Sure! I don't have anything else going on."
                show cut sp_work_2 with dissolve
                sp "Alright then! It's a deal!"
                sp "Your order should be done in no time!"
            "You":
                p "Well... I was thinking of getting some time with you."
                stop music
                show cut sp_work_3 with dissolve
                sp "...!"
                play music m_funky
                show cut sp_work_4 with dissolve
                sp "Hahaha, you're a bold one, aren't you?"
                sp "Well... I'll finish my shift in an hour or so..."
                sp "Maybe you can help me close the store and we can hang out a little bit?"
                p "Deal."
                show cut sp_work_2 with dissolve
                sp "Alright then. Make sure to grab a bite!"
        scene black with dissolve
        "You kill some time until [sp.name] finishes her shift."
        play music m_calm_2
        scene bg fastfood_night with dissolve
        show bg at blurTransform
        show sp work f happy with dissolve
        sp "Ok, almost done!"
        show sp angry with dissolve
        sp "Today was tougher than I expected."
        show sp serious with dissolve
        sp "Sorry for making you wait so long."
        menu:
            "No problem":
                p "Hey, no problem!"
                p "I really had nothing else to do anyway."
        show sp neutral with dissolve
        sp "Ok! Now I just need to clean those tables then we can go."
        show sp surprised with dissolve
        sp "Oh, actually, can you check for me if I locked the back door?"
        p "Sure! Where is it?"
        show sp neutral with dissolve
        sp "Through the kitchen."
        p "Ok, I'll check."
        scene black with dissolve
        "You pass through the kitchen, and check the back door."
        pt "Yeah, it's locked alright."
        pt "Let's get back to-"
        show cut sp_help_2 with dissolve
        play music m_sexy
        pt "...!"
        pt "Does she really need to bend over that way to clean the tables?"
        show cut sp_help_3 with dissolve
        pt "She's tall enough that the skirt becomes short on her."
        pt "Striped panties, huh?"
        pt "Better not to keep staring."
        if(has_pic("pic sp_work") == False):
            pt "If I'm fast I can take a picture with my phone..."
            pt "Should I take a picture?"
            menu:
                "Yes":
                    $unlock_pic("pic sp_work")
                    play sound s_pic
                    hide black
                    show black
                    show pic sp_work with pic_flash
                    pause
                    pt "Yes!"
                    pt "Looks like she didn't notice it."
                    pt "Now I need to act natural."
                "No":
                    pt "Better not risk it."
        play music m_calm_2
        scene bg fastfood_night with dissolve
        p "It's locked."
        show bg at blurTransform
        show sp work f neutral with dissolve
        sp "Ok, thanks for checking!"
        show sp happy with dissolve
        sp "I'm just finished here too."
        sp "Let's go!"
        scene black with dissolve
        "You and [sp.name] leave the store."
        scene bg town_night with dissolve
        show bg at blurTransform
        show sp work c happy with dissolve
        sp "Maaan, today was tough!"
        show sp angry with dissolve
        sp "And I ended up doing overtime!"
        sp "Everything else is closed already!"
        show sp serious with dissolve
        sp "And it's almost time to go home too..."
        show sp sad with dissolve
        sp "... that way we won't be able to do anything..."
        p "Hey, don't worry, we can just walk around until it's time to go home."
        p "We can always hang out another day."
        show sp happy with dissolve
        sp "Yeah, you're right!"
        show sp surprised with dissolve
        sp "Hey, why don't you come to the Park one of these days?"
        show sp neutral with dissolve
        sp "I'm always there on the weekends!"
        p "Well, that's not a bad idea!"
        p "I'll try!"
        show sp happy with dissolve
        sp "Hehe!"
        scene black with dissolve
        "You walk around town and chat with [sp.name] until it's time for you both to go home."
        "You got closer to [sp.name]!"
        $increase_affection("sp",1)
        $pass_time(1)
        jump main_map
    elif(sp.affection>sceneAffection):
        play music m_calm_2
        show cut sp_work_1 with dissolve
        jump sp_choice_fastfood
    else:
        "You weren't really supposed to get here"
    
    jump main_map

label sp_park:
    scene cut sp_park with dissolve
    pt "Oh, someone's there!"
    pt "I think it's [sp.name]!"
    pt "Looks like she's enjoying a picnic."
    if(sp.affection>=2):      
        pt "Should I talk to her?"
        menu:
            "Yes":
                jump sp_park_talk
            "No":
                pt "I don't wanna bother her."
                $pass_time(1)
                jump main_map
    else:
        pt "I don't wanna bother her."
        $pass_time(1)
        jump main_map

label sp_park_talk:
    $sceneAffection = 2
    stop music fadeout 4.0
    p "Hey [sp.name]!"
    scene cut sp_park_empty with dissolve
    show sp casual f neutral with dissolve
    sp "Oh, it's [p.name]!"
    if(sp.affection==sceneAffection):
        play music m_calm_2
        show sp happy with dissolve
        sp "So you really came! I'm glad!"
        p "Why wouldn't I?"
        show sp neutral with dissolve
        sp "I dunno, sometimes people are weird."
        show sp happy with dissolve
        sp "Come, sit here!"
        "She makes space on the bench right next to her."
        p "Well, ok."
        show sp c neutral with dissolve
        sp "Sandwich?"
        "She offers you one of the slices of her sandwich."
        menu:
            "Accept":
                p "Hey, thanks!"
                show sp happy with dissolve
                sp "You're welcome!"
            "Politely refuse":
                p "Thanks, but I've already eaten earlier."
                show sp happy with dissolve
                sp "Well, more for me then!"
        "She munches on her slice of the sandwich."
        p "If I'd known you were having a picnic I'd have brought something."
        show sp surprised with dissolve
        sp "A picnic?"
        sp "..."
        show sp happy with dissolve
        sp "I guess it would look like that, hahaha."
        show sp neutral with dissolve
        sp "This is just my breakfast dude."
        show sp happy with dissolve
        sp "I don't really cook, so on the weekends I just grab something from the convenience store and come here to eat."
        show sp neutral with dissolve
        sp "My home is not too far from here, you know."
        p "I see, that makes sense."
        p "That makes your home close to both the Sports Center and the School, huh?"
        show sp happy with dissolve
        sp "Yep! I can just walk from one to another."
        show sp neutral with dissolve
        sp "You live on the other side of town, right?"
        p "Yeah, I-"
        p "Wait, how do you know that?"
        show sp surprised with dissolve
        sp "Oh, I just see you on the bus stop from time to time, so I assumed you lived further away."
        show sp neutral with dissolve
        sp "I also noticed you took the bus to the other side of town that day on the Restaurant."
        pt "So she's been paying attention to me, huh?"
        pt "I guess she might be interested in me."
        sp "So..."
        show sp surprised with dissolve
        stop music
        sp "Why don't we go on a date next time?"
        pt "Oh."
        play music m_funky
        p "W-well, sure w-why not!"
        show sp angry with dissolve
        sp "What's with all that stuttering!? You were supposed to be happy!"
        p "Well- I am!"
        p "You just took me by surprise, that's all!"
        p "I'd love to go on a date with you!"
        show sp happy with dissolve
        sp "That's more like it!"
        show sp sad with dissolve
        sp "I just don't know where we could go..."
        p "Hey, leave that to me!"
        p "I'll text you when I find a cool place for our date."
        show sp happy with dissolve
        sp "Ok then!"
        scene black with dissolve
        "You spend the rest of the morning with [sp.name]"        
        scene bg park_day with dissolve
        show bg at blurTransform
        show sp casual c surprised with dissolve
        sp "Oh, it's almost time already!"
        show sp neutral with dissolve
        sp "I should be going then."
        p "Yeah, I should get going too."
        show sp surprised with dissolve
        sp "Oh yeah, there's this one thing too!"
        p "What thi-"
        stop music
        show black
        "You suddenly feel something moist briefly touch your left cheek."
        sp "*smack*"
        play music m_funky
        show sp happy
        hide black with dissolve
        p "D-did you just kiss my cheek?"
        sp "Yeah!"
        show sp surprised with dissolve
        sp "What? Was it that bad?"
        p "No, not at all!"
        show sp happy with dissolve
        sp "Ok then! I'll get going now!"
        show sp f neutral with dissolve
        sp "Looking forward to our date!"
        hide sp with dissolve
        "She walks away towards one of the park's gates."
        pt "She's very straightforward!"
        pt "Well, I guess now it's time to find a place for our date."
        scene black with dissolve
        "You eventually leave the park."
        $increase_affection("sp",1)
        $pass_time(1)
        jump main_map
    elif(sp.affection>sceneAffection):
        jump sp_choice_park
    else:
        "You weren't really supposed to get here"
    
    jump main_map

label sp_send_nude_1:
    $start_replay()
    stop music
    scene black with dissolve
    "Before you fall asleep, your phone rings."
    pt "What could even be at this time?"
    pt "Seems like it's a message from [sp.name]..."
    pt "I wonder what it could be..."
    show cut sp_nude_1 with dissolve
    play music m_sexy
    pause
    pt "Oh, WOW!"    
    "Below the picture there's this message:"
    sp "Hey, since we're going on a date soon, I thought you might want to see this."
    pt "Her body is straight up amazing!"
    pt "She is definitely straightforward though."
    pt "That pervert teacher will like to know about this."
    pt "But that's something for tomorrow."
    scene black with dissolve
    "You go back to sleep, now thinking about [sp.name]."
    pause 1
    $ renpy.end_replay()
    $ unlock_scene("sp_send_nude_1")
    $ unlock_achievement("a_sp_nude_1")
    $ unlock_pic("cut sp_nude_1")
    $ increase_affection("sp",1)
    jump awake_from_sleep

label sp_send_nude_2:
    $start_replay()
    stop music
    scene black with dissolve
    "Before you fall asleep, your phone rings."
    pt "What could even be at this time?"
    pt "Seems like it's a message from [sp.name]..."
    pt "I wonder what it could be..."
    show cut sp_nude_2 with dissolve
    play music m_sexy
    pause
    pt "Oh, WOW!" 
    pt "Fuck, she's so hot!"   
    "Below the picture there's this message:"
    sp "That's me going for a shower just after training."
    sp "Hope you like it!"
    pt "Of fucking course I like it!"
    pt "Damn, [sp.name] is so hot..."
    pt "Her toned body is straight up perfect!"
    scene black with dissolve
    "You go back to sleep, now thinking about [sp.name]."
    pause 1
    $ renpy.end_replay()
    $ unlock_scene("sp_send_nude_2")
    $ unlock_pic("cut sp_nude_2")
    $ increase_affection("sp",1)
    
    jump awake_from_sleep

label sp_send_nude_3:

    $start_replay()

    stop music
    scene black with dissolve
    "Before you fall asleep, your phone rings."
    pt "What could even be at this time?"
    pt "Seems like it's a message from [sp.name]..."
    pt "It is a video this time..."
    pt "I wonder what it could be."
    play music m_sexy
    image cut sp_nude_3 = Movie(play="cut sp_nude_3.webm")
    show cut sp_nude_3 with dissolve
    pause
    pt "Fuck!"    
    "Below the picture there's this message:"
    sp "I was so horny one of these days..."
    sp "Really wish you'd been there."
    pt "Fuck, [sp.name]..."
    pt "I can't take it anymore!"
    pt "..."
    pt "Now to take care of this boner..."
    scene black with dissolve
    "You go back to sleep, now thinking about [sp.name]."
    pause 1
    $ renpy.end_replay()
    $ unlock_scene("sp_send_nude_3")
    $increase_affection("sp",1)
    jump awake_from_sleep

label sp_send_nude_4:

    $start_replay()

    stop music
    scene black with dissolve
    "Before you fall asleep, your phone rings."
    pt "What could even be at this time?"
    pt "Seems like it's a message from [sp.name]..."
    pt "It is a video this time..."
    pt "I wonder what it could be."
    play music m_sexy
    image cut sp_nude_4 = Movie(play="cut sp_nude_4.webm")
    show cut sp_nude_4 with dissolve
    sp "Mmmhmmmm..."
    sp "[p.name]..."
    sp "W-We haven't done- Mmhm!"
    sp "We haven't done it in a while..."
    sp "T-that's no fun!"
    sp "I want more, y'know..."
    $add_desire("sp",-20)
    pt "Fuck! It's a video of her masturbating!"
    pt "Damn... [sp.name]'s body is out of this world!"
    pt "She's really going at it..."
    pt "She must be really horny."
    pt "I need to find some time for us in the coming days."
    pt "..."
    pt "And now I have a boner to take care of..."
    scene black with dissolve
    "You go back to sleep, now thinking about [sp.name]."
    pause 1
    $ renpy.end_replay()
    $ unlock_scene("sp_send_nude_4")
    
    jump awake_from_sleep

label sp_date:
    "Hm, going on a date will probably take the whole day..."
    "Where to go?"
    menu:
        "To the Nature Park with [sp.name]" if(sp.affection>=4):
            jump sp_date_1
        "Walk around town with [sp.name]" if(sp.affection>=6):
            jump sp_date_2
        "Have lunch and hang out with [sp.name]" if(sp.affection>=8):
            jump sp_date_3        
        "Call [sp.name] over" if(sp.affection>=9):
            $pass_time(3)
            jump sp_date_sex
        "Nevermind":
            jump my_room

label sp_date_1:
    $ went_date_sp = True
    $ sceneAffection = 4
    $ pass_time(3)
    stop music fadeout 4.0
    scene black with dissolve

    ##INITALIZE THE DATE TO CHECK FOR STEPS
    $ init_date_step("sp","1")

    $ set_date_step(0)
    if(has_seen_date_step()==False):
        $ see_date_step()
        pt "There's that Nature Park just outside town..."
        pt "Let's see what [sp.name] thinks about that."
        p "Hey [sp.name]! Why don't we go to the Nature Park?"
        sp "Heyo!"
        sp "Hm? Nature Park?"
        p "Yeah, there's one just outside town."
        p "We'll just need to take a bus."
        sp "Oh, that sounds great!"
        p "Why don't we meet at the bus stop near the Shopping District?"
        sp "Okay, see you there!"
    else:
        pt "Maybe we should go to that Nature Park again."
        pt "Let's see what [sp.name] thinks about that."
        p "Hey [sp.name]! Why don't we go to the Nature Park?"
        sp "Heyo!"
        sp "The one we've been before?"
        p "Yeah, there's one just outside town."
        p "We'll just need to take a bus again."
        sp "Oh, that sounds great!"
        p "Why don't we meet at the bus stop near the Shopping District?"
        sp "Okay, see you there!"
    
    if(seen_date_tutorial==False):
        show bg date tutorial with dissolve
        pause
        $ seen_date_tutorial = True
    
    $ start_date(25,55,85,"sp")
    play music m_calm_1
    scene bg town_day with dissolve
    "You arrive at the bus stop."
    pt "Okay, so we'll just need to take this one bus..."
    sp "Hey! [p.name]!"
    show bg at blurTransform
    show sp date f neutral with dissolve
    sp "Hey there!"
    pt "Oh, it's [sp.name]!"
    pt "Wow, she looks good in those clothes!"
    p "Hi [sp.name]!"
    p "Looks like we arrived at the same time."
    show sp happy with dissolve
    sp "Yeah. Lucky us!"
    show sp c surprised with dissolve
    sp "So, what'cha doing?"
    p "I was just figuring out which bus we need to take."
    sp "Isn't it that one?"
    "She points out to a bus that's just arriving."
    p "Yeah, that one!"
    p "Let's get in!"

    scene black with dissolve
    "You both get on the bus."
    show bg bus with dissolve
    pt "Hm, there's quite a few people on the bus."
    pt "I guess that's just a popular destination."
    sp "Come on man, let's sit down!"
    "She gently nudges you from behind."
    p "Okay, okay!"
    scene black with dissolve
    "You sit down beside each other."
    show cut sp_bus_smile with dissolve
    sp "There, way better!"
    p "Sorry, I was just a bit surprised that the bus is already quite full."
    p "I guess the Nature Park is a popular place to go on the weekends."
    show cut sp_bus_neutral with dissolve
    $ set_date_step(1)
    if(has_seen_date_step()==False):
        $ see_date_step()
        sp "Oh yeah, how did you find out about this place?"
        show cut sp_bus_oh with dissolve
        sp "I mean, not even [sh.name] knew about this Nature Park!"
    else:
        sp "Oh, yeah."
        show cut sp_bus_oh with dissolve
        sp "How did you find this place again?"
        show cut sp_bus_smile with dissolve
        sp "I totally forgot hahahaha."


    
    pt "Well, this is another one of [t.name]'s suggestions."
    pt "But I don't think I should say that to her..."
    p "Well..."
    menu:
        "A friend told me [date_hint_minus_5]":
            p "A friend told me about it."
            p "I thought it would be a cool place for a first date."
            show cut sp_bus_neutral with dissolve
            sp "Oh, a friend, huh?"
            show cut sp_bus_oh with dissolve
            sp "Do I know them?"
            pt "Fuck, I can't just tell her it was [t.name]..."
            p "W-well, I-I don't think you do."
            show cut sp_bus_angry with dissolve
            $add_date_score(-5)            
            sp "Hmmmm... Suspicious..."
            pt "Damn, she saw through me!"

        "Randomly found out [date_hint_5]":
            p "I randomly found on the internet."
            p "I was looking for cool places for a first date, and ended up finding the Nature Park."
            $ add_date_score(5)
            show cut sp_bus_smile with dissolve
            sp "That's so cute!!"
            p "Wha- cute?"
            sp "Yeah, you looking for dating spots hahaha."
            pt "Great, now she's laughing."
            pt "But it kinda feels like it's a good thing?"
    

    show cut sp_bus_neutral with dissolve
    sp "Either way, it doesn't matter."
    $ set_date_step(2)
    if(has_seen_date_step()==False):
        $ see_date_step()
        sp "So, the place is just outside the town, right?"
    else:
        sp "It shouldn't take too long to get there."
    
    p "Yeah, it's supposed to be about half an hour by bus."
    show cut sp_bus_smile with dissolve
    sp "Great!"
    show cut sp_bus_neutral with dissolve
    sp "So what do you wanna talk about?"
    pt "Oh..."
    pt "That's a good question."
    pt "What should we talk about?"
    menu:
        "School [date_hint_5]":
            p "So, how's school?"
            show cut sp_bus_oh with dissolve
            sp "Oh, the course?"
            show cut sp_bus_angry with dissolve
            sp "Well, it's still a pain to have to study..."
            $add_date_score(5)  
            show cut sp_bus_neutral with dissolve
            sp "But it's really fun hanging out with [sh.name], you, and the other girls."
            p "I'm glad you think that."
            show cut sp_bus_smile with dissolve
            sp "Why wouldn't I? hahaha"
            pt "[sp.name] is very straightforward."
            pt "That's kinda charming."
        "Her work [date_hint_minus_5]":
            p "So, how's work?"
            $add_date_score(-5)
            show cut sp_bus_angry with dissolve
            sp "Nah man, it's the weekend!"
            sp "I don't wanna talk about work on the weekend!"
            show cut sp_bus_neutral with dissolve
            sp "Let's talk about something else!"
            pt "Well... I guess she's right..."

        "Her training [date_hint_15]":
            p "So, how's training going?"
            $add_date_score(15)
            show cut sp_bus_smile with dissolve
            sp "Oh man, it's great!"
            show cut sp_bus_neutral with dissolve
            sp "We just had this really important game against this one college from the neighboring town."
            show cut sp_bus_smile with dissolve
            sp "We crushed them!"
            sp "We were driving circles around them!"
            show cut sp_bus_neutral with dissolve
            sp "And they're from a college! They're supposed to be better than us!"
            p "So I guess all that training is paying off, huh?"
            show cut sp_bus_smile with dissolve
            sp "For sure man, I'm so proud of us!"
            pt "Well, good for her!"
            pt "She seems really happy about it."
    
    show cut sp_bus_oh with dissolve
    sp "So, how 'bout you?"
    sp "How you doing with school?"
    menu:
        "I like it [date_hint_5]":
            p "Oh, I'm liking it quite a bit."
            p "It's kinda like an extra year of high school, so it's fun."
            p "It's also nice to hang out with you guys."
            $add_date_score(5)
            show cut sp_bus_neutral with dissolve
            sp "Hehe, I'm glad you're having fun."
        "I like to see you [date_hint_10]":
            p "I like it because I get to see you everyday."
            pause 2.0
            $ add_date_score(10)      
            show cut sp_bus_smile with dissolve
            sp "Hehe, nice flirt."
            p "Whaaaat? It's true!"
            show cut sp_bus_neutral with dissolve
            sp "I know, I'm just messin' with ya."
            show cut sp_bus_smile with dissolve
            sp "I like seeing you everyday too!"   
        "Boring [date_hint_0]":
            p "I don't know, it's kinda boring..."
            p "We just graduated high school, and not we're back into this course thing..."
            show cut sp_bus_angry with dissolve
            sp "Come on man, there must be at least something you like there!"
            sp "I know classes are boring, but don't you like anything else?"
            p "I-I mean, there's you guys..."
            show cut sp_bus_neutral with dissolve
            sp "See? That's more like it!"

    stop music fadeout 4.0
    scene black with dissolve

    "You spend the rest of the trip talking about all sorts of different topics."
    "Eventually, you arrive at the nature park."
    play music m_calm_2
    show bg nature_park_day with dissolve
    p "Here it is."
    $ set_date_step(2)
    if(has_seen_date_step()==False):
        $ see_date_step()
        p "Huh, it's nicer than I expected."
        p "Kinda touristy, in fact."
    else:
        p "Huh, it's nicer than I remember."

    show sp date c surprised at rightish with dissolve
    sp "So, what do you think?"
    p "What?"
    show sp neutral with dissolve
    sp "Yeah, what do you think of the park?"
    p "Shouldn't I be the one asking?"
    p "I'm the one who suggested it, right?"
    show sp happy with dissolve
    sp "Yeah, but I wanna hear what you think first."
    pt "I guess there's no point in arguing with her."
    pt "So... what do I think of the place..."
    menu:
        "It's cool [date_hint_10]":
            p "It's a cool park!"
            p "I'm honestly impressed."
            p "It's bigger than I expected, and we barely explored yet."
            $ add_date_score(10)
            show sp happy with dissolve
            sp "It is, isn't it!?"
            sp "I can't wait to explore it all!"
            pt "[sp.name] seems very excited."
            pt "I'm glad she liked the place."
            pt "Gotta thank [t.name] for the suggestion one of these days."
        "It's beautiful [date_hint_5]":
            p "It's beautiful!"
            p "It's very pretty and well kept."
            p "At least of what we've seen so far."
            $add_date_score(5)
            show sp neutral with dissolve
            sp "It really is."
            sp "I can't wait to see everything!"
            pt "[sp.name] seems very excited."
            pt "I'm glad she liked the place."
            pt "Gotta thank [t.name] for the suggestion one of these days."
        "I don't know yet [date_hint_minus_5]":
            p "I don't know yet."
            p "We've barely seen the place."
            $add_date_score(-5)
            show sp angry with dissolve
            sp "Nah man, that won't do."
            p "What!?"
            show sp surprised with dissolve
            sp "You think too much!"
            show sp angry with dissolve
            sp "\"we've barely seen the place\""
            show sp neutral with dissolve
            sp "Come on, it's a cool park! Full of nature and stuff!"
            sp "Enjoy the view! The fresh air!"
            p "Well, those {i}are{/i} nice, but..."
            show sp happy with dissolve
            sp "Great, so you like the place!"
            pt "I don't think she'll hear me out."
            pt "Well, it {i}seems{/i} like a nice park."

    scene black with dissolve
    "[sp.name] was eager to explore."
    "You and [sp.name] follow a nearby trail."
    
    scene bg nature_park_2 with dissolve
    show bg at blurTransform
    show sp date c surprised at rightish with dissolve
    sp "Y'know, this whole thing surprised me."
    p "What do you mean?"
    show sp neutral at rightish with dissolve
    sp "I didn't know you liked stuff like this."
    sp "Like the trail, that is."
    p "Well, actually..."
    menu:
        "I like it [date_hint_5]":
            p "I really like it."
            p "Being outside, getting some fresh air..."
            p "I need stuff like this from time to time."
            p "Is that strange?"
            $add_date_score(5)
            show sp happy with dissolve
            sp "Not at all!"
            show sp neutral with dissolve
            sp "I totally agree with you!"
            show sp happy with dissolve
            sp "If I'd known about this place I would've been here a whole lot already."
            p "Well, I'm glad you think so!"
        "I don't mind [date_hint_0]":
            p "I kinda don't mind."
            p "I'm not really used to this kind of stuff, but it's not like I hate it either."
            p "I guess I'm just open to new experiences."
            show sp happy with dissolve
            sp "Haha, that really suits you."
            show sp neutral with dissolve
            sp "You'll like it, you'll see!"
        "I don't really like it [date_hint_minus_5]":
            p "To be fair, I don't really like it."
            p "Well, not normally, at least."
            p "Today is an exception."
            $add_date_score(-5)
            show sp sad with dissolve
            sp "Is that so?"
            "[sp.name] seems upset."
            p "I-I mean, it's because I'm with you!"
            p "I'm glad I'm able to be with you here!"
            show sp serious with dissolve
            sp "Yeah, but I don't wanna be a burden."
            show sp sad with dissolve
            sp "I don't wanna force you to do stuff you don't like."
            p "That's not-"
            pt "Fuck, I think I fucked this up."
            p "What I meant to say is that I wouldn't normally be here."
            p "But if it's with you, then it's another story."
            p "I really want to be with you."
            p "And besides, I can't stay in my comfort zone forever, right?"
            p "I don't know, maybe by the time we come back home I'll change my mind about this stuff."
            show sp serious with dissolve
            sp "Really?"
            p "Yeah, really."
            show sp happy with dissolve
            sp "Okay then!"

    
    show sp surprised with dissolve
    sp "Let's keep going!"
    sp "I wanna find out where this trail leads to!"

    scene black with dissolve
    "You and [sp.name] follow the trail until you end up near a waterfall."

    scene cut sp_waterfall_neutral with dissolve
    sp "Hey, look! It's a waterfall!"
    show cut sp_waterfall_looking with dissolve
    "[sp.name] starts admiring the waterfall."
    "She stays silent for a moment."
    p "Well, the waterfall..."
    menu:
        "Is romantic [date_hint_5]":
            p "... is surely romantic, isn't it?"
            $add_date_score(5)    
            scene cut sp_waterfall_neutral with dissolve
            sp "Well, it kinda is."
            sp "Just the two of us, chatting near a waterfall."
            scene cut sp_waterfall_happy with dissolve
            sp "I can see that haha."

        "Is relaxing [date_hint_15]":
            p "... is really relaxing, isn't it?"
            $add_date_score(15)           
            scene cut sp_waterfall_happy with dissolve
            sp "You bet it is!"
            scene cut sp_waterfall_neutral  with dissolve
            sp "Damn, I wish we had one of those in the city park."
            sp "I could stare all day..."
            scene cut sp_waterfall_happy with dissolve
            sp "It's like it's washing all the week's stress away!"

        "Is boring [date_hint_minus_10]":
            p "... is a bit boring, isn't it?"
            $add_date_score(-10)
            scene cut sp_waterfall_angry with dissolve
            sp "Dude, it's a fucking waterfall!"
            sp "How can you find it boring!?"
            p "I-I mean..."
            p "I didn't know you were so passionate about waterfalls."
            scene cut sp_waterfall_neutral  with dissolve
            sp "Come on man! It's super relaxing!"
            sp "The water, and the sound..."
            sp "And everything that's surrounding it!"
            scene cut sp_waterfall_angry with dissolve
            sp "I think you're the weird one if you can't see how cool this is!"
            pt "Well, I guess we can disagree in some things."

    
    show cut sp_waterfall_looking with dissolve
    sp "Damn, if I had my bikini on me I'd go for a swim right here..."
    pt "That would be nice to see."
    pt "But I don't think we're allowed to swim here."
    
    scene black with dissolve
    scene cut sp_nature_park_bench with dissolve

    "You spend the rest of the day with [sp.name] in the Nature Park."

    scene black with dissolve
    "Eventually you two take the bus back to town."

    show cut sp_bus_smile with dissolve
    sp "Man, today was so fun!"
    show cut sp_bus_angry with dissolve
    sp "I wish we could stay until later."
    p "Yeah, but unfortunately this is the last bus."
    show cut sp_bus_oh with dissolve
    sp "I wonder if they have a camping site?"
    show cut sp_bus_smile with dissolve
    sp "Might be fun to camp there!"
    p "Agree!"

    scene black with dissolve
    "You and [sp.name] keep chatting during the trip back."

    scene bg town_evening with dissolve
    show bg at blurTransform
    show sp date c surprised with dissolve
    sp "Oh, the sun is setting already!"
    show sp neutral with dissolve
    sp "I guess it ended up taking the entire day, huh?"
    p "Yeah, we spent a lot of time there."
    show sp date c surprised with dissolve
    sp "So, now that it's almost over."
    show sp neutral with dissolve
    sp "What did you think of our date?"
    sp "Was it good? Was it fun? What do you think?"
    
    menu:
        "Awesome [date_hint_15]":
            p "It was awesome!"
            p "I had a lot of fun today."
            p "And even better than that, I spent a whole lot more time with you."
            p "I'm very happy!"
            $add_date_score(15)
            show sp happy with dissolve
            sp "Same!"
            sp "I had a lot of fun too."
            sp "I'm happy as well!"
        "Great [date_hint_10]":
            p "It was great!"
            p "The park was fun and relaxing."
            p "I had a great time!"
            $add_date_score(10)
            show sp happy with dissolve
            sp "I'm glad you did!"
            sp "I also liked it very much!"
            show sp neutral with dissolve
            sp "Specially the part where we spent the whole day together."



    $ end_date()


    if(date_score>=date_next):
        if(sp.affection<=sceneAffection):
            $increase_affection("sp", 1)
            
        p "So..."
        p "Should we go on another date?"
        show sp happy with dissolve
        sp "Of course, man!"
        sp "I can't wait for our next date!"
        pt "That's great!"
        pt "I'm glad [sp.name] had a good time."
    else:
        show sp serious with dissolve
        sp "I mean..."
        sp "Maybe we could go back to the Nature Park?"
        show sp sad with dissolve
        sp "I don't wanna be a bother, but I think we aren't really done there yet."
        pt "I guess I'm missing something."
        pt "Maybe we should try again next weekend."

    if(date_score>=date_sex):
        p "Also..."
        p "Were you thinking of going somewhere else today?"  
        show sp neutral with dissolve
        sp "Nope!"
        p "Well then..."      
        menu:
            "Invite her to your place":  
                p "You wanna go back to my place?"
                show sp blush with dissolve
                sp "Oh...!"
                show sp happy with dissolve
                sp "Heck yea!"
                pt "She surely is in a good mood."
                p "Well, let's get going then..."
                jump sp_date_sex
            "Never mind":
                p "Actually, I just remembered that I have stuff to do today."
                show sp surprised with dissolve
                sp "Um, okay!"
    
    scene black with dissolve
    "You and [sp.name] go your separate ways."
    "You come back to your apartment."

    jump my_room

label sp_date_2:
    $ went_date_sp = True
    $ sceneAffection = 6
    $ pass_time(3)
    stop music fadeout 4.0
    scene black with dissolve

    ##INITALIZE THE DATE TO CHECK FOR STEPS
    $ init_date_step("sp","2")

    


    p "Hey [sp.name]!"
    p "Why don't we just hang out around town?"
    sp "That would be great!"
    sp "Meet you at the shopping district?"
    p "Yeah! See you there!"
    $ start_date(15,60,80,"sp")

    show bg town_day with dissolve
    "You arrive at the shopping district."
    play music m_calm_1
    pt "So, time to find [sp.name]."
    show sp date f neutral with dissolve
    pt "There she is!"
    p "Hey, [sp.name]!"
    show sp surprised with dissolve
    sp "Oh, hey [p.name]!"
    show sp c neutral with dissolve
    "[sp.name] comes closer to you."
    
    menu:
        "Greet her normally [date_hint_0]":
            p "So, how are you doing?"
            show sp happy with dissolve
            sp "I'm doing great!"
            show sp angry with dissolve
            sp "I was counting the days until the weekend."
            p "Had a rough week, I see?"
            show sp neutral with dissolve
            sp "Yep, but it's finally over now!"
        "Compliment her [date_hint_5]":
            p "Did I ever tell you that you look great in those clothes?"
            show sp surprised with dissolve
            sp "Oh!"
            $add_date_score(5)        
            show sp happy with dissolve    
            sp "I guess you just did haha."
            show sp neutral with dissolve
            sp "Thanks!"
        "Flirt with her [date_hint_15]":
            p "Wow. [sp.name]."
            show sp surprised with dissolve
            sp "What? Is something wrong?"
            p "I'm sorry, you just look amazing!"
            $add_date_score(15)
            show sp blush with dissolve
            "...!"
            show sp happy with dissolve
            sp "Hahahaha! Thanks, man."
            show sp neutral with dissolve
            p "You're looking damn fine too!"
            pt "Ha, she's flirting back."
            pt "She's so fun."
    
    sp "So, how's {i}your{/i} week?"
    pt "Well..."
    menu:
        "It was fine [date_hint_5]":
            p "It was fine."
            p "Nothing major going on."
            $add_date_score(5)
            show sp surprised with dissolve
            sp "I see!"
            show sp happy with dissolve
            sp "Let's make it better then!"
        "It was fun [date_hint_10]":
            p "Well, it was fun."
            p "The course can be a bit tough, but hanging out with you girls makes it worth it."
            p "Also ended up doing some other stuff that helped lighten up the mood."
            $add_date_score(10)
            show sp happy with dissolve
            sp "Oh, that's great!"
            sp "Now, let's make this week even better!"
        "It was boring [date_hint_minus_5]":
            p "It was a bit boring, actually."
            p "Very little to do."
            $add_date_score(-5)
            show sp angry with dissolve
            sp "Hey, shake off that pessimism!"
            sp "You can't keep going like this!"
            show sh happy with dissolve
            sp "Let's change that!"
            
    
    show sp neutral with dissolve
    sp "Let's move!"

    scene black with dissolve
    "You and [sp.name] walk around the shopping district, occasionally stopping to look at some shops."

    scene bg street with dissolve
    show bg at blurTransform
    show sp date c angry with dissolve
    sp "Well, that last one didn't have anything fun."
    show sp neutral with dissolve
    sp "Either way, why don't we go to the town square?"
    sp "We can find somewhere to hang out there."
    p "Sure!"
    
    scene black with dissolve

    "You get to the square, and find a place to sit down."

    show cut sp_street_sit_neutral with dissolve
    "You sit down beside [sp.name]."
    sp "There we go!"
    pt "Maybe now it's time to ask some questions."
    p "Mind if I ask you a question?"
    sp "Shoot it."
    menu:
        "Ask about her parents [date_hint_15]":
            p "I'm curious."
            p "You never really talk about your parents."
            $ add_date_score(15)  
            show cut sp_street_sit_oh with dissolve
            sp "Oh, Mom and Dad?"
            show cut sp_street_sit_neutral with dissolve
            sp "Well, there's not much to say, really."
            sp "They moved back to their hometown to take care of Granny some years ago."
            show cut sp_street_sit_happy with dissolve
            sp "So it's kinda just me here haha."
            show cut sp_street_sit_oh with dissolve
            sp "It's one of the reasons I work part time."
            show cut sp_street_sit_happy with dissolve
            sp "I don't wanna bother them, y'know?"
            p "Hm, I see."
            p "You seem to be in good terms with them."
            show cut sp_street_sit_oh with dissolve
            sp "Yeah, why wouldn't I?"
            p "Well..."
            p "You see, {i}[sh.name]{/i}'s..."
            show cut sp_street_sit_happy with dissolve
            sp "Say no more! hahaha."
            sp "Yeah, she's got some problems with her mom hahaha."
        "Ask about [sh.name] [date_hint_10]":
            p "So, about [sh.name]."
            show cut sp_street_sit_oh with dissolve
            sp "What about her?"
            p "You seem to be pretty good friends."
            p "And I always see you two together..."
            p "I'm kinda curious how you got there."
            $add_date_score(10)
            show cut sp_street_sit_happy with dissolve
            sp "Hahaha, well, it's actually pretty simple."
            show cut sp_street_sit_oh with dissolve
            sp "We were neighbors when we were kids, y'know?"
            sp "[sh.name] was suuuuuuper shy when she was a kid."
            sp "Like, she barely spoke."
            show cut sp_street_sit_neutral with dissolve
            sp "So I dragged her out of her house whenever I could!"
            show cut sp_street_sit_happy with dissolve
            sp "We really were a duo back then."
            show cut sp_street_sit_neutral with dissolve
            sp "And I guess it kinda stuck."
            show cut sp_street_sit_oh with dissolve
            sp "Tho, [sh.name] really grew out of shyness."
            p "You two seem really close, even now."
            show cut sp_street_sit_happy with dissolve
            sp "Yeah, I guess we are."
            sp "Fun, isn't it? Hahaha"
    
    show cut sp_street_sit_oh with dissolve
    sp "Hm... I wonder if there's something to snack on near here."
    p "I think I saw an ice cream stand back there."
    p "Wanna get some ice cream?"
    show cut sp_street_sit_happy with dissolve
    sp "Ooooh, that would be amazing!"
    sp "Let's go-"
    p "Wait, let me get it for you."
    show cut sp_street_sit_oh with dissolve
    sp "Oh, okay."
    p "What flavor do you want?"
    show cut sp_street_sit_happy with dissolve
    sp "Whatever you pick."
    p "Y-you're sure?"
    sp "Yep, I trust you!"
    p "Well, ok..."
    scene black with dissolve
    "You find the ice cream stand."
    scene bg ice_cream with dissolve
    pt "There it is."
    pt "So, for me I'll get whatever."
    pt "But what should I get for [sp.name]?"
    menu:
        "Vanilla [date_hint_5]":
            $sp_ice_get = "vanilla"
        "Chocolate [date_hint_5]":
            $sp_ice_get = "chocolate"
        "Strawberry [date_hint_10]":
            $sp_ice_get = "strawberry"
    
    pt "Well, can't go wrong with [sp_ice_get], right?"

    scene black with dissolve
    "You go back to [sp.name]."
    
    show cut sp_street_sit_oh with dissolve
    sp "Oh, that was fast!"
    p "Yep, it wasn't that far."
    p "Here."
    "You hand her the ice cream."
    if(sp_ice_get=="vanilla"):
        $add_date_score(5)
        show cut sp_icecream_vanilla with dissolve
        sp "Oh, it's vanilla!"
        sp "Thanks, [p.name]!"
    if(sp_ice_get=="chocolate"):
        $add_date_score(5)
        show cut sp_icecream_chocolate with dissolve    
        sp "Oh, it's chocolate!"
        sp "Thanks, [p.name]!"
    if(sp_ice_get=="strawberry"):
        $ add_date_score(10)
        show cut sp_icecream_strawberry with dissolve
        sp "Oh, it's strawberry!"
        sp "That's my favorite!"
        sp "How did you know?"
        p "Well, I had a feeling."
        sp "Man, you're the best [p.name]!"

    pt "I'm glad she liked it!"

    scene black with dissolve
    "You quickly finish your ice cream."
    
    scene bg street with dissolve
    stop music fadeout 4.0
    show bg at blurTransform
    show sp date c sad at rightish with dissolve
    "[sp.name] suddenly seems a bit down."
    p "Hey, what's wrong?"
    sp "... can I ask you a weird question?"
    p "Yeah, of course!"
    play music m_tense_2
    show sp serious with dissolve
    $ set_date_step(0)
    if(has_seen_date_step()==False):
        $ see_date_step()
    else:
        sp "I know we talked about it last time, but..."

    sp "Do you think I'm \"too much\"?"
    sp "Like, inconvenient? Or air headed?"
    pt "Wow, her tone shifted suddenly."
    pt "Well, I gotta be honest with her."
    menu:
        "Of course not! [date_hint_15]":
            p "Of course not! Where did you get that from!?"
            show sp sad with dissolve
            sp "People have told me this before, but I never seem to notice it..."
            p "Hey! You aren't inconvenient at all!"
            p "In fact, you're really cool, confident and hot!"
            play music m_calm_1
            $add_date_score(15)
            show sp surprised with dissolve
            sp "Y-you really think so?"
            sp "Yeah!"
            show sp happy with dissolve
            sp "Okay then!"
            show sp blush with dissolve
            sp "Hey..."
            sp "Thanks."
            p "No need to thank me, it's the truth!"
            show sp happy with dissolve
            sp "Okay!"          
        "A little bit [date_hint_minus_10]":
            p "Well, I can see how someone would think that..."
            $add_date_score(-15)
            show sp sad with dissolve
            sp "Oh..."
            sp "I'm sorry then..."
            p "Wait- I didn't mean it that way!"
            p "I mean, I can see why people would think that."
            p "Like, you're confident, and a bit impulsive."
            show sp serious with dissolve
            sp "..."
            p "N-not that there's a problem with that!"
            p "It's part of your charm, and I don't think you should change that."
            show sp sad with dissolve
            sp "You sure?"
            p "Yeah! There's nothing wrong with that!"
            $add_date_score(5)
            show sp serious with dissolve
            sp "Okay then."
            sp "Why don't we forget about it, huh?"
            p "I mean- if that's what you want..."
            play music m_calm_1
            show sp neutral with dissolve
            sp "Yeah, let's not get dragged down by that!"
            p "O-okay then..."
            
    scene black with dissolve
    "You spend the rest of the day with [sp.name]."

    show bg town_evening with dissolve
    show sp date c neutral with dissolve
    sp "So, it's almost time, right?"
    sp "It's a shame the day ended so fast."
    "[sp.name] is gets closer to you."
    pt "This seems like a good opportunity..."
    menu:
        "Kiss her [date_hint_20]":
            "You reach out for a kiss."
            $ add_date_score(20)     
            show sp kiss with dissolve
            "And [sp.name] reaches back."
            scene black with dissolve
            "Your lips touch."
            pt "She's warm... and soft."
            "The kiss doesn't last long."
            show bg town_evening
            show sp date c kiss 
            with dissolve
            show sp happy with dissolve
            sp "Hihi."
            p "Is something wrong?"
            sp "Nah, I'm just happy to be with you."

        "Don't kiss her [date_hint_5]":
            pt "I don't think I should kiss her..."
            "She gets even closer..."
            show sp kiss
            sp "*smack*"
            $add_date_score(5)     
            "... and kisses you on the cheek."
            show sp happy with dissolve
            sp "There, got a kiss!"
            p "Y-you...!"
            sp "Hihi."
            pt "I can't get mad at her..."

    $ end_date()

    if(date_score>=date_next):
        if(sp.affection<=sceneAffection):
            $increase_affection("sp", 1)
            
        p "So..."
        p "Should we go on another date?"
        show sp happy with dissolve
        sp "Of course, man!"
        sp "I can't wait for our next date!"
        pt "That's great!"
        pt "I'm glad [sp.name] had a good time."
    else:
        show sp serious with dissolve
        sp "I mean..."
        sp "Maybe we could go back to here next time?"
        show sp sad with dissolve
        sp "I don't wanna be a bother, but I think we aren't really done there yet."
        pt "I guess I'm missing something."
        pt "Maybe we should try again next weekend."

    if(date_score>=date_sex):
        p "Also..."
        p "Were you thinking of going somewhere else today?"  
        show sp neutral with dissolve
        sp "Nope!"
        p "Well then..."      
        menu:
            "Invite her to your place":  
                p "You wanna go back to my place?"
                show sp blush with dissolve
                sp "Oh...!"
                show sp happy with dissolve
                sp "Heck yea!"
                pt "She surely is in a good mood."
                p "Well, let's get going then..."
                jump sp_date_sex
            "Never mind":
                p "Actually, I just remembered that I have stuff to do today."
                show sp surprised with dissolve
                sp "Um, okay!"
    
    scene black with dissolve
    "You and [sp.name] go your separate ways."
    "You come back to your apartment."

    jump my_room

label sp_date_3:
    $ went_date_sp = True
    $ sceneAffection = 8
    $ pass_time(3)

    stop music fadeout 4.0
    scene black with dissolve

    ##INITALIZE THE DATE TO CHECK FOR STEPS
    $ init_date_step("sp","3")



    p "Hey [sp.name]."
    p "Wanna grab launch and hang out?"
    sp "That would be sweet!"
    $ set_date_step(0)
    if(has_seen_date_step()==False):
        $ see_date_step()
        sp "There's this new place I wanna try out, why don't we go there?"
        p "Sure!"
        sp "I'll send you the address."
    else:
        sp "There's that burger joint from last time."
        sp "Why don't we go there?"
        p "Okay!"

    $ start_date(10,80,80,"sp")

    play music m_calm_2
    scene bg other_fast_food with dissolve
    "You arrive at the place."
    $ set_date_step(1)
    if(has_seen_date_step()==False):
        $ see_date_step()
        pt "So... it's a burger joint?"
        pt "Weird, I thought [sp.name] would be sick of fast food because of her work."
    else:
        pt "It's just as it was last time."
    sp "Yo, [p.name]!"
    show bg at blurTransform
    show sp date f happy with dissolve
    sp "Over here!"
    pt "Oh, there she is."
    show sp c neutral with dissolve
    sp "Hey man, how you doing?"
    menu:
        "Answer normally [date_hint_10]":
            p "I'm doing alright."
            p "How about you?"
            $add_date_score(10)
            show sp happy with dissolve
            sp "Oh, I'm pumped!"
            sp "I woke up in such a good mood today!"
            pt "Well, if she's happy I'm happy too."
        "Answer in a flirty way [date_hint_15]":
            p "A lot better now that I'm with you."
            $ add_date_score(15)
            show sp happy with dissolve
            sp "Hehe."
            sp "I'm happy seeing you too."            
    
    pt "[sp.name] is such a ray of sunshine."
    show sp neutral with dissolve
    sp "So, the place looks good, doesn't it?"
    p "Well, I mean..."
    pt "I still find it weird she'd want to go to a fast food."
    pt "Should I ask about that?"
    menu:
        "Why a burger joint? [date_hint_10]":
            p "I mean, don't get me wrong..."
            show sp blush with dissolve
            sp "Hm?"
            p "Why are you so excited about this place?"
            p "Don't you work on a joint just like this one?"
            p "I thought you'd be sick of burgers by now."
            show sp happy with dissolve
            sp "Hahaha, I see where you'd get that."
            show sp neutral with dissolve
            sp "I mean, I guess most people would think like that."
            $ add_date_score(10)
            show sp happy with dissolve
            sp "But not me man, I just like the stuff."
            sp "It's the best part about my job haha."
            show sp neutral with dissolve
            sp "And I've heard this place {i}does{/i} have some pretty good burgers."
            show sp happy with dissolve
            sp "I just wanna try them out!"
            pt "Well, I guess this answers it."
            pt "To be fair, I don't know why I expected anything different."

        "The place does seem nice [date_hint_0]":
            p "Yep, place looks nice."
            show sp happy with dissolve
            sp "Yeah! And I've heard they got some really amazing burgers too."
            sp "Can't wait to try them out."
            pt "I guess she just likes burgers, huh?"
            pt "To be fair, I don't know why I expected anything different."

    show sp neutral with dissolve
    sp "Come on, let's get our food!"

    scene black with dissolve
    "You order your food."
    "They have some special, limited run burgers."
    "[sp.name] ends up ordering one of those."
    
    show cut sp_burger_neutral with dissolve
    sp "Man, it sure looks good!"
    scene black with dissolve
    show cut sp_burger_neutral with dissolve
    "[sp.name] starts munching at her burger."
    scene black with dissolve
    show cut sp_burger_neutral with dissolve
    "You take a bite out of yours too."    
    p "Hey, that's actually pretty good!"
    show cut sp_burger_smile with dissolve
    sp "It is, isn't it?"
    sp "It's really tasty!"
    show cut sp_burger_surprised with dissolve
    sp "And damn, the sauce is just perfect!"
    sp "They're really working their reputation."
    "You chuckle a little bit."
    pt "It's so funny seeing her get so excited about a burger."
    show cut sp_burger_confused with dissolve
    sp "Hey, what'cha laughing at?"
    p "You being cute."
    show cut sp_burger_surprised with dissolve
    sp "...!"
    show cut sp_burger_smile with dissolve
    sp "Not fair, man."
    "You both laugh."
    
    scene black with dissolve


    show cut sp_burger_neutral with dissolve
    sp "Man, it's nice to be the customer once in a while."
    p "Why do you say that?"
    show cut sp_burger_sad with dissolve
    sp "Hmpf... it's 'cause of my job."
    sp "I really like working for [sh.name]'s mom."
    sp "I mean, the pay is decent, and the place is nice and all..."    
    show cut sp_burger_angry with dissolve
    sp "But man, when there's a rush it becomes hell on earth."
    show cut sp_burger_sad with dissolve
    sp "And there's always that {i}one{/i} guy complaining that it's taking too long."
    show cut sp_burger_angry with dissolve
    sp "\"Of course it's taking some time man! There's, like, 20 people in line!\""
    show cut sp_burger_sad with dissolve
    sp "But I can't just go on saying that..."
    sp "Gotta keep a smile on my face, and try to be polite."
    show cut sp_burger_angry with dissolve
    sp "Hmpf, sometimes I just can't keep up."
    pt "Sounds like she's a bit frustrated with her job."
    pt "What should I say?"
    menu:
        "Hang in there! [date_hint_10]":
            p "Hang in there!"
            p "I know it's tough work, but I'm sure you can handle it."
            p "You're awesome after all!"
            $ add_date_score(10)
            show cut sp_burger_smile with dissolve
            sp "Hehe, thanks!"
            show cut sp_burger_neutral with dissolve
            sp "I mean... the work {i}is{/i} nice."
            sp "And most days it's actually cool."
            sp "It's just {i}those days{/i}, y'know?"
            p "I see what you mean."
            "[sp.name] smiles at you."
        "What a bummer [date_hint_minus_5]":
            p "What a bummer!"
            $add_date_score(-5)
            show cut sp_burger_sad with dissolve
            sp "It really is..."
            "..."
            "There's a weird silence between you two."
            sp "Well, I guess that brought down the mood."
            show cut sp_burger_neutral with dissolve
            sp "Let's cheer up, we're on a date after all!"
        "That's just how work is [date_hint_minus_10]":
            p "Well, that's just how work is."
            $add_date_score(-10)
            play sound s_thud
            show cut sp_burger_angry with vpunch
            sp "Maybe sometimes it shouldn't!"
            play sound s_thud
            show cut sp_burger_angry with vpunch
            sp "I mean, why is it wrong to expect some understanding from the clients?"
            play sound s_thud
            show cut sp_burger_angry with vpunch
            sp "I'm just an employee, I can't make time run faster!"
            sp "And besides, why are they all so rude!?"
            sp "It's always the rude ones!"
            pt "Oof, seems like I hit a nerve."
            pt "Maybe I should've stayed quiet on that one..."
            
    scene black with dissolve

    show cut sp_burger_neutral with dissolve

    pt "[sp.name] usually doesn't talk much about her work."
    pt "Maybe this is the time for me to ask a question."
    menu:
        "About the clients [date_hint_0]":
            p "So, how about the clients?"
            p "Are they all so bad like that?"
            show cut sp_burger_confused with dissolve
            sp "Well, most of them aren't."
            show cut sp_burger_neutral with dissolve
            sp "I mean, it's a fast food place, there's not much to say about the clients."
            sp "The rude ones stand out more, but there's some nice people too."

        "About her boss [date_hint_10]":
            p "So, [sh.name]'s mom is your boss, right?"
            sp "Yep!"
            $ add_date_score(5)
            show cut sp_burger_smile with dissolve
            sp "And she's pretty nice too!"
            show cut sp_burger_surprised with dissolve
            sp "I mean, she and [sh.name] have their problems..."            
            show cut sp_burger_neutral with dissolve
            sp "But as a boss, there's nothing I can complain 'bout her."
            sp "She's pretty understanding, and doesn't breathe down my neck."
            stop music fadeout 4.0
            show cut sp_burger_surprised with dissolve
            sp "Also..."
            sp "And that's just between you and me..."
            play music m_funky
            show cut sp_burger_surprised with vpunch
            sp "She's fucking hot!"
            p "Agreed!"
            p "Finally somebody said it!"
            p "I mean, she's still [sh.name]'s mom, but we can't deny the facts."
            show cut sp_burger_surprised with vpunch
            sp "Exactly!"
            sp "Damn, I wish I could look like her when I get to her age."
            show cut sp_burger_confused with dissolve
            sp "Tho, now that I think about, I don't really know how old she is."
            "She looks a little bit confused, like she's doing some complex mental math."
            p "You're quite hot too, y'know?"
            $ add_date_score(5)
            show cut sp_burger_smile with dissolve
            sp "Hehe, thanks!"
            play music m_calm_2
        "About the food [date_hint_5]":
            p "So, how about the food there?"
            p "Is it better than this place?"
            $add_date_score(5)
            show cut sp_burger_smile with dissolve
            sp "Hm, I don't know."
            sp "Maybe?"
            show cut sp_burger_neutral with dissolve
            sp "I really like our burgers, but I might be biased."
            sp "What do you think?"
            sp "You've eaten there, right?"
            p "Well, I actually can't say who's better haha."
            show cut sp_burger_smile with dissolve
            sp "See? Same thing for me haha."
            "You laugh together a bit more."
            

    scene black with dissolve    
    show cut sp_burger_smile with dissolve

    pt "I guess we've talked enough about her work."
    pt "Maybe it's time for another question."
    p "So, [sp.name]..."
    sp "Hm?"
    menu:
        "How's the team? [date_hint_10]":
            p "How's the team?"
            p "I can tell you haven't stopped training."
            $ add_date_score(10)
            show cut sp_burger_smile with dissolve
            sp "Oh, we're doing great!"
            sp "Some of the girls started coming in the morning too, so I don't have to train alone every day!"
            sp "And man, we've been getting better and better."
            show cut sp_burger_neutral with dissolve
            sp "There's a tournament coming up, I bet we can win this one!"
            p "Good luck for you all!"
            p "I'm sure you can do it!"
            show cut sp_burger_smile with dissolve
            sp "Hehe, thanks!"
            sp "Why don't you come and watch?"
            sp "I'll save you a good seat!"
            p "Deal!"
        "How's school? [date_hint_minus_10]":
            p "So, how's school?"
            $add_date_score(-10)
            show cut sp_burger_sad with dissolve
            sp "Hmm... school..."
            sp "I really wish I could forget about it on the weekends..."
            sp "It's been a bit tough, not gonna lie."
            sp "Balancing work, school and training... I'm starting to get a bit tired..."
            show cut sp_burger_neutral with dissolve
            sp "But hey, let's talk about something else!"
            sp "It's the weekend after all!"
            

    scene black with dissolve
    "You and [sp.name] finish eating, and leave."
    show bg town_day at blurTransform with dissolve
    show sp date c serious with dissolve
    sp "Hmm, where to go, where to go..."
    show sp surprised with dissolve
    sp "Oh, I know!"
    $ set_date_step(2)
    if(has_seen_date_step()==False):
        $ see_date_step()
        sp "There's a karaoke nearby!"
        sp "Let's go there!"
        pt "Karaoke, huh?"
    else:
        sp "There's that karaoke from last time!"
        sp "Let's go there!"
        
    pt "Well, that sounds intere-"
    play sound s_thud
    show sp neutral with vpunch
    "Before you realize, [sp.name] pulls you by your hand towards the karaoke."
    sp "It's right there, let's go!"
    pt "Well, I guess it's the karaoke then."

    scene black with dissolve
    "You arrive there, and get a room for you two."
    scene bg karaoke with dissolve
    show bg at blurTransform
    show sp date c neutral with dissolve
    sp "See, they have all those different songs and everything!"
    pt "She seems to be familiar with this place already."
    show sp surprised with dissolve
    sp "So, let's see, if we wanna-"
    stop music
    sp "...!"
    show sp blush with dissolve
    sp "I just realized..."
    $ set_date_step(3)
    if(has_seen_date_step()==False):
        $ see_date_step()
        sp "I didn't really ask you if you like karaoke..."
    else:
        sp "I-I just did it again, didn't I?"
        sp "Dragging you here without asking..."
        sp "I don't even know if you really like it here..."
    play music m_tense_2
    show sp sad with dissolve
    sp "Damn, I knew you were too quiet..."
    pt "Seems like she just realized that."
    pt "She's a bit impulsive, so that's expected."
    p "I mean..."
    menu:
        "I actually like karaoke [date_hint_10]":
            p "You're not wrong, I actually like karaoke."
            p "I find it very fun!"
            $add_date_score(10)
            play music m_funky
            show sp surprised with dissolve
            sp "Oh, thank god!"
            show sp happy with dissolve
            sp "Sorry I forgot to ask, it just popped in my mind."
            p "Haha, it's okay! No harm done!"
        "I don't sing that well [date_hint_5]":
            p "I don't mind... I just don't sing that well..."
            $add_date_score(5)
            play music m_funky
            show sp happy with dissolve
            sp "But that's the fun part!"
            show sp neutral with dissolve
            sp "I don't sing that well either!"
            show sp happy with dissolve
            sp "That's what's fun about it!"
            sp "We can be silly and loud!"
            pt "Well, I can see why she'd like that."
            pt "Either way, if she doesn't mind..."
            pt "She can't complaint about it later!"
        "I don't really like karaoke [date_hint_minus_5]":
            p "I'm actually not the biggest fan..."
            $add_date_score(-5)
            show sp serious with dissolve
            sp "Damn, I knew it!"
            show sp sad with dissolve
            sp "Sorry for being inconvenient..."
            sp "Dragging you to a place you don't like and all that..."
            p "Hey, it's okay!"
            p "I mean, we're here already, right?"
            p "It's not ideal, but I can be fun, right?"
            show sp serious with dissolve
            sp "If you say so..."
            p "Besides, you seem to like the place, and I trust you!"
            show sp neutral with dissolve
            sp "Okay then!"
            sp "Let's try to have some fun!"

    stop music fadeout 4.0        
    scene black with dissolve
    "[sp.name] wants to be the first one to sing."
    "She picks a random pop song..."
    play music m_funky
    show cut sp_karaoke with vpunch
    "... and starts singing really, {i}really{/i} badly."
    sp "♫ {i}Leeeeet's dAncE uuUuuntil the mOoOrnIng liiiight{/i} ♫"
    pt "M-my ears!"
    pt "H-how can someone be so off-tune!?"
    pt "She wasn't really kidding when she said she didn't sing well!"
    pt "I can't just stay quiet listening to this..."
    menu:
        "Laugh with her [date_hint_10]":
            p "Ppppffftt-!"
            "You start laughing with her." with vpunch
            p "N-Not gonna lie, this is pretty fun!"
            $ add_date_score(10)
            show bg karaoke
            show sp date c happy 
            with dissolve
            sp "See, I told'ya!"
            scene cut sp_karaoke with vpunch
            "She continues."
            sp "♫ {i}We'll mAakEeeee it lOOuuUd, we'll mAAaake iiit boOOooold{/i} ♫"
            pt "My ears aren't happy, but I can't say I'm not having fun!"

        "Laugh at her [date_hint_minus_10]":
            p "Ppppffftt-!"
            "You start laughing at her." with vpunch
            p "I-I didn't know it was possible to sing so badly!"
            "You keep laughing." with vpunch
            $ add_date_score(-10)
            show bg karaoke
            show sp date c angry 
            with dissolve
            sp "Come on, it's not that bad!"
            sp "Let's see you do better, smartass!"
            pt "Oh no, she got angry!"
            p "S-Soorry, it was just too funny!"
            sp "Hmpf."
            sp "Don't ruin it for me."
            scene cut sp_karaoke with vpunch
            "She continues."
            sp "♫ {i}We'll mAakEeeee it lOOuuUd, we'll mAAaake iiit boOOooold{/i} ♫"
            pt "She's singing worse than before!"
            pt "C-could it be on purpose now?"
            
    stop music fadeout 4.0
    scene black with dissolve
    "After some more bad songs, you leave the karaoke."
    play music m_calm_2
    scene bg town_evening with dissolve
    show bg at blurTransform
    show sp date c happy with dissolve
    sp "Man, today was fun!"
    p "Sure was!"
    show sp serious with dissolve
    sp "Shame it's almost over tho."
    show sp neutral with dissolve
    sp "Well, it's not like we don't have time either way."
    "..."
    "There's a bit of silence between you two."
    "You're both really close, and [sp.name] is looking at you."
    pt "Should I go for a kiss?"
    menu:
        "Innocent kiss [date_hint_10]":
            "You reach out for a kiss, and [sp.name] reaches back."
            show sp kiss with dissolve
            show black zorder 1 with dissolve
            "You share a short, sweet kiss."
            hide black with dissolve
            show sp happy with dissolve
            $add_date_score(10)
            sp "Hehe, you're so cute!"
            p "I-is that a bad thing?"
            sp "Not at all, I love that about you."
        "Lewd kiss [date_hint_15]":
            "You reach out for a kiss, and [sp.name] reaches back."
            show sp kiss with dissolve
            show black zorder 1 with dissolve
            "You kiss her passionately."
            "It quickly evolves into a french kiss."
            "Your tongues dance and twist around each other."
            sp "Mhhmm..."
            "You hear [sp.name]'s soft moans, followed by the lewd sounds of your wet kiss."
            "You embrace each other."
            pt "Her body is so warm..."
            "[sp.name] breaks the kiss."
            hide black with dissolve
            show sp happy with dissolve
            $ add_date_score(15)
            sp "Wow, that was hot!"
            p "It really was haha."
            sp "We're on the middle of the street though!"
            show sp neutral with dissolve
            sp "Let's watch out for that!"
        "Don't kiss [date_hint_minus_5]":
            pt "I mean... better not to."
            pt "We're on the middle of the street after all."
            $ add_date_score(-5)
            show sp blush with dissolve
            pt "Seems like [sp.name] was expecting something though..."

  
    $ end_date()

    stop music fadeout 4.00
    scene black with dissolve
    scene bg town_evening with dissolve
    show bg at blurTransform
    show sp date c neutral with dissolve
    p "It seems like it's time to go."

    if(date_score>=date_sex):        
        if(sp.affection<=sceneAffection):
            $increase_affection("sp", 1)
        p "Were you thinking of going somewhere else today?"  
        show sp happy with dissolve
        sp "Nope!"
        p "Well then..."      
        menu:
            "Invite her to your place":  
                p "You wanna go back to my place?"
                sp "Heck yea!"
                pt "She surely is in a good mood."
                p "Well, let's get going then..."
                jump sp_date_sex
            "Never mind":
                p "Actually, I just remembered that I have stuff to do today."
                show sp surprised with dissolve
                sp "Um, okay!"
    else:
        pt "We've had a good time, but it doesn't seem like [sp.name] is in the mood."
        show sp serious with dissolve
        sp "Hmm, maybe we could go back here next time?"
        sp "I feel like we're missing something..."
        pt "I guess the date wasn't exactly a success..."
        pt "Let's try again next week!"
    
    
    scene black with dissolve
    
    "You and [sp.name] go your separate ways."
    "You come back to your apartment."
    jump my_room

label sp_date_sex:
    $ start_replay()
    $ has_seen = has_seen_scene("sp_date_sex")
    
    stop music
    scene black with dissolve
    "You and [sp.name] get to your apartment."
    play music m_sexy
    scene bg room_night with dissolve
    p "Here we are." 
    play sound s_switch
    scene bg room_night_lights
    "You turn on the lights."
    sp "Okay."

    image cut sp_sex_05 = Movie(play="cut sp_sex_05.webm")
    image cut sp_sex_06 = Movie(play="cut sp_sex_06.webm")
    image cut sp_sex_12 = Movie(play="cut sp_sex_12.webm")
    
    play sound s_clothes
    show cut sp_sex_01 with dissolve
    "[sp.name] immediately starts undressing."
    if(has_seen==False):
        p "Whoa- whoa!" 
        show cut sp_sex_02 with dissolve
        sp "What?"
        sp "Aren't we gonna fuck?"
        p "Well, yeah, but-"
        p "Aren't you going a bit too fast?"
        sp "Too fast?"
        sp "Is that a problem?"
        p "I mean, not exact-"
    else:
        pt "There she goes again!"
        show cut sp_sex_02 with dissolve
        sp "Why are you looking at me like that?"
        sp "We've done this before, didn't we?"
        p "Yeah- It's just that you're so straightforward."
        sp "Is that a problem?"
        p "I mean, not exact-"


    play sound s_clothes
    show cut sp_sex_03 with dissolve
    sp "Don't you wanna see those?"
    pt "[sp.name]'s breasts!"
    show cut sp_sex_04 with dissolve
    pt "Her body is straight up amazing!"
    pt "Her boobs are small, but they're shaped just right!"
    p "Those look amazing!"
    show cut sp_sex_03 with dissolve
    sp "They do, don't they?"
    sp "Wanna touch'em?"
    p "Fuck yea!"
    show cut sp_sex_05 with dissolve
    "You get closer to [sp.name]."
    sp "Do whatever you want."
    sp "Let's see what those hands can do!"
    show cut sp_sex_06 with dissolve
    "You grab her breast, and start massaging it."
    "You keep moving in a circular motion, occasionally pinching her nipple in between your fingers."
    sp "Mmhmm..."
    sp "Aaahh..."
    pt "She's moaning already!"
    if(has_seen==False):
        sp "Mh- Man... You know what you're doing!"
    else:
        sp "Mh- Man... I forget how good you are with those..."
    sp "T-this feels really good!"
    p "Well, thanks?"
    sp "Let me-"
    "You let go of her breasts."
    show cut sp_sex_07 with dissolve
    sp "Let me give you a reward then."
    "She turns around and looks at you with a mischievous expression."
    if(has_seen==False):
        p "What are you gonna do?"
        sp "Just wait and see."
    else:
        pt "I see where this is going..."
    show cut sp_sex_08 with dissolve
    pt "Fuck, [sp.name]'s ass is divine!"
    pt "Is she undressing?"
    play sound s_clothes
    show cut sp_sex_09 with dissolve
    if(has_seen==False):
        pt "Fuck, she's wearing a g-string!"
        pt "I wasn't expecting that!"
    else:
        pt "She's wearing that g-string again!"
    show cut sp_sex_10 with dissolve
    sp "So, what do you think?"
    show cut sp_sex_11 with dissolve
    p "Your ass looks amazing on those!"
    sp "Hihi, thanks!"
    sp "I'm glad you like it."
    $ add_desire("sp",15)
    show cut sp_sex_10 with dissolve
    sp "Wanna take a closer look?"
    p "Yeah!"
    show cut sp_sex_12 with dissolve
    "You get closer, as [sp.name] turns her ass to you."
    pt "Her ass looks so good!"
    pt "I can barely control myself!"
    pt "Fuck, [sp.name] is amazing."

    if(_in_replay is None):
        if(sp.affection<=6):
            stop music
            show cut sp_sex_10 with dissolve
            sp "That's it then."
            p "Wait, what?"
            play sound s_clothes
            show cut sp_sex_08 with dissolve
            sp "Didn't you say that I was going too fast?"
            sp "I'm slowing down, like you asked."
            "She says that, already getting dressed."
            p "But I didn't mean-"
            play music m_funky
            show cut sp_sex_03 with dissolve
            sp "I know, but now I wanna tease you a bit more!"
            play sound s_clothes
            show cut sp_sex_01 with dissolve
            sp "Besides, it's not like we're in a rush right?"
            scene bg room_night_lights
            show bg at blurTransform
            show sp date f neutral
            with dissolve
            sp "We have all the time in the world!"
            p "But-"
            show sp c surprised with dissolve
            sp "Oh, don't forget to check your phone later tonight!"
            p "B-but...!"
            show sp happy with dissolve
            sp "I'll be leaving then! See ya later!"
            scene black with dissolve
            hide sp
            sp "*smack*"
            "She kisses you on the cheek and leaves your apartment."
            scene bg room_night_lights with vpunch
            p "BUT THAT'S NOT WHAT I MEANT!"
            p "Dang it, she's doing it on purpose!"
            p "[sp.name] is such a tease..."
            p "I should've shut my stupid mouth..."            
            scene black with dissolve
            "You kill some time, alone."
            $pass_time(1)
            jump my_room
        else:
            menu:
                "Continue":
                    p "Fuck, I wanna stick my cock in there."
                    sp "Oh, that gives me an idea."
                    sp "Come on, stand up."
                "Stop here":
                    scene black with dissolve
                    "You decide to stop here."
                    "You wait outside with [sp.name] until she finds a cab back home."
                    $pass_time(1)
                    jump my_room

   
    image cut sp_sex_13 = Movie(play="cut sp_sex_13.webm")
    image cut sp_sex_14 = Movie(play="cut sp_sex_14.webm")
    image cut sp_sex_15 = Movie(play="cut sp_sex_15.webm")
    image cut sp_sex_16 = Movie(play="cut sp_sex_16.webm")
    image cut sp_sex_17 = Movie(play="cut sp_sex_17.webm")
    image cut sp_sex_18 = Movie(play="cut sp_sex_18.webm")

    image cut sp_sex_20 = Movie(play="cut sp_sex_20.webm")

    scene black with dissolve
    "[sp.name] takes off your pants and stands in front of you."
    sp "So, slide it in... here!"    
    show cut sp_sex_13 with dissolve
    "She squeezes you cock in between her tights."
    pt "Fuck, I'm getting a thigh job!"
    pt "I can feel her ass and legs pressing against me..."    
    show cut sp_sex_14 with dissolve
    sp "This feels good, doesn't it?"
    p "Y-yeah!"
    pt "Fuck, my cock gently pressing against her pussy..."
    pt "Whenever she moves..."
    pt "It feels great!"
    show cut sp_sex_16 with dissolve
    sp "Hmm... Aaah..."
    sp "T-this feels... Mhm!"
    if(has_seen==False):
        sp "... better than I expected!"
    else:
        sp "... just like that other time!"
    show cut sp_sex_15 with dissolve
    "You start moving faster."
    sp "Oooh!"
    sp "T-this... feels great!"
    show cut sp_sex_17 with dissolve
    sp "Mmhm... A-aah!"
    "You start hearing wet sounds."
    pt "She's already soaking wet!"
    pt "Fuck, I can't control myself!"
    p "[sp.name]... I'm almost there!"
    show cut sp_sex_16 with dissolve
    sp "Mh- Me too!"
    sp "G-go faster! I wanna feel it faster!"
    show cut sp_sex_18 with dissolve
    "You increase the speed."
    pt "Fuck, the pressure from her thigh and pussy..."
    sp "Mmmh! A-aaah!"
    pt "She's so wet, I can barely tell that I'm not inside her!"
    pt "Fuck, if I keep this up...!"
    sp "MMMMMhhh... C-cum!!!"
    sp "Let's cum togetheeeer!"
    show cut sp_sex_19 with cum1
    show cut sp_sex_19 with cum2
    show cut sp_sex_19 with cum3
    sp "MMhm- AAAaaaaahhhh!!!"
    show cut sp_sex_20 with dissolve
    sp "F-fuck, I came..."
    sp "And you came a lot too..."
    sp "Ooof, that felt great!"
    $add_desire("sp",15)

    if(_in_replay is None):
        if(sp.affection<=8):
            scene black with dissolve
            sp "So, that's all for today too!"
            p "Wait, already!?"
            sp "Yeah, I wasn't expecting to cum this early!"
            sp "I'm not... prepared yet."
            p "Okay then..."
            "She gets dressed again."
            scene bg room_night_lights
            show bg at blurTransform
            show sp date c neutral with dissolve
            sp "Next time... it's gonna be all the way!"
            show sp happy with dissolve
            sp "Prepare yourself!"
            scene black with dissolve
            "You wait outside with [sp.name] until she finds a cab back home."
            scene bg room_night with dissolve
            pt "Well, that was good nonetheless."
            pt "Next time..."
            pt "I gotta prepare myself too!"
            $pass_time(1)
            scene black with dissolve
            jump my_room
        else:
            menu:
                "Continue":
                    sp "Can you keep going?"
                    p "Of course!"
                    sp "Okay then, just give me a second..."

                "Stop here":
                    scene black with dissolve
                    "You decide to stop here."
                    "You wait outside with [sp.name] until she finds a cab back home."
                    $pass_time(1)
                    jump my_room

    scene black with dissolve
    
    image cut sp_sex_21 = Movie(play="cut sp_sex_21.webm")
    image cut sp_sex_22 = Movie(play="cut sp_sex_22.webm")
    image cut sp_sex_23 = Movie(play="cut sp_sex_23.webm")
    image cut sp_sex_24 = Movie(play="cut sp_sex_24.webm")
    image cut sp_sex_25 = Movie(play="cut sp_sex_25.webm")
    image cut sp_sex_26 = Movie(play="cut sp_sex_26.webm")
    image cut sp_sex_27 = Movie(play="cut sp_sex_27.webm")
    image cut sp_sex_28 = Movie(play="cut sp_sex_28.webm")
    image cut sp_sex_29 = Movie(play="cut sp_sex_29.webm")
    image cut sp_sex_30 = Movie(play="cut sp_sex_30.webm")

    image cut sp_sex_32_in = Movie(play="cut sp_sex_32_in.webm")
    image cut sp_sex_32_out = Movie(play="cut sp_sex_32_out.webm")
    image cut sp_sex_33_out = Movie(play="cut sp_sex_33_out.webm")
    
    "She takes off her panties and leans against the wall."

    show cut sp_sex_21 with dissolve
    sp "Let's do it like this."
    pt "[sp.name]'s naked ass!"
    pt "Fuck, she looks so good!"
    if(has_seen==False):
        pt "I can't believe we're doing this!"
    show cut sp_sex_22 with dissolve
    sp "I'm already wet, so..."
    sp "You can put it in whenever you want!"
    pt "She says stuff like that so casually..."
    p "I'm putting it in then."
    sp "Okay-"
    show cut sp_sex_23 with dissolve
    pause 0.89
    show cut sp_sex_24 with dissolve
    sp "aaaAAAhh- !"
    p "Are you alright?"
    sp "Yeah- mhm- it's just..."
    if(has_seen==False):
        sp "... bigger than I expected!"
    else:
        sp "... bigger than I remembered!"
    pt "[sp.name]'s pussy feels so good..."
    pt "She's soaking wet!"
    pt "I can't take it anymore..."
    show cut sp_sex_25 with dissolve
    "Before you realize, you're already thrusting."
    sp "Mmmhm- aAaah!"
    sp "Oh- T-this feels great!"
    pt "[sp.name] is already moaning..."
    pt "Her pussy feels amazing!"
    show cut sp_sex_26 with dissolve
    sp "Aaah... Mmhmm... Y-yes!"
    sp "K-Keep going!"
    "You start hearing wet sounds."
    sp "Y-yes... Mhm! Like that!"
    pt "[sp.name]..."
    show cut sp_sex_27 with dissolve
    "You start thrusting faster and deeper."
    sp "O-ooohh!"
    sp "I-it's in so deep!"
    sp "Mhm- Aaah! I-it feels so good!"
    show cut sp_sex_28 with dissolve
    sp "Your cock... Mhm..."
    sp "It's amazing!"
    "Without you realizing, your movements seemed to have synchronized."
    "You feel a rush of pleasure every time you thrust."
    sp "Fuck, this feels so good..."
    sp "I-If you keep this up, I might..."
    pt "[sp.name]'s body is so erotic..."
    pt "I can't control myself anymore!"
    show cut sp_sex_30 with dissolve
    "You let yourself go, thrusting harder and harder."
    sp "OoohH! F-fuck!!"
    sp "T-this... Aaah!"
    sp "T-this is - Mhhhm!"
    show cut sp_sex_29 with dissolve
    sp "Fuck, this is heaven!"
    sp "K-keep going! Harder! Harder!"
    sp "Mhmm! Y-yes!"
    sp "Keep g-going! I'm-"
    sp "I'm gonna-!"
    pt "Fuck, I'll gonna cum too!"

    menu:
        "Cum inside":            
            show cut sp_sex_31_in with cum1
            show cut sp_sex_31_in with cum2
            show cut sp_sex_31_in with cum3
            sp "Mmmh- Aaaaaaahhh!"
            sp "I-It's filling me up!"
            "Her hips shake with her orgasm."
            show cut sp_sex_32_in with dissolve
            "You start pulling out."
            sp "Fuck, t-this was amazing!"
            sp "Ooh, I can feel it inside still..."
            sp "Fuck [p.name], you're a beast!"
        "Cum outside":
            show cut sp_sex_31_out with cum1
            show cut sp_sex_31_out with cum2
            show cut sp_sex_32_out with cum3
            sp "Mmmh- Aaaaaaahhh!"
            "You cum all over her ass."
            sp "Oh- F-fuck..."
            sp "You came so much!"
            show cut sp_sex_33_out with dissolve
            pt "[sp.name]'s ass... covered in my cum..."
            pt "It's so fucking erotic!"
            sp "F-fuck, this was amazing!"
            sp "Fuck [p.name], you're a beast!"


    $add_desire("sp",-50)
    
    scene black with dissolve
    "You two rest a little bit together."
    "After a while, [sp.name] gets dressed again and goes back home."
    "You wait outside with her until she finds a cab."
    scene bg room_night with dissolve 
    pt "That was straight up amazing!"
    pt "[sp.name] is really something else..."
    pt "Fuck, I can't wait to do this again."
    scene black with dissolve


    window hide
    $ renpy.end_replay()
    $ unlock_scene("sp_date_sex")
    $ pass_time(1)
    jump my_room

label sp_locker_sex_prep:
    $ sceneAffection = 10
    $ has_seen = has_seen_scene("sp_locker_sex")

    stop music fadeout 4.0
    pt "Okay, time to change..."
    pt "Wait..."
    play music m_funky
    show sp uniform f neutral with dissolve
    show bg at blurTransform   
    
    if(has_seen==False):
        pt "[sp.name]!?"
        pt "What is she doing here!?"
        show sp c neutral with dissolve
        sp "Hey there!"
        p "[sp.name]... what are you doing here?"
        show sp surprised with dissolve
        sp "Oh. Isn't it obvious?"
        show sp neutral with dissolve
    else:
        pt "[sp.name]?"
        show sp c neutral with dissolve
        sp "Hey there!"
        
    sp "See... It's been a long time since we've had sex, y'know?"
    
    if(will_jd_cockblock()==True):
        if(has_seen==True):
            $ who_cockblock = "sp"
            jump jd_cockblock_locker

    $ playIfNotPlaying(m_sexy)
    play sound s_clothes
    show cut sp_locker_sex_prep with dissolve
    sp "So let's do it!"

    if(sp.affection<sceneAffection):
        $ increase_affection("sp", 1)
    
    pt "Fuck!"
    pt "She just took off her skirt!"
    pt "And she's not wearing anything!"
    pt "[sp.name] is so bold..."
    pt "She must be really horny too..."
    pt "But we're still in school..."
    pt "What should I do?"


    menu:
        "Have sex":
            if timeOfDay=="morning":
                $ pass_time(1)
            p "How could I say no?"
            p "Come here..."
            jump sp_locker_sex

        "Ask for something else" if (has_seen_scene("sp_locker_sex")):
            p "I'm actually thinking of something else..."
            scene black with dissolve
            if(unlock_desire and sp.affection>=9):
                show screen DesireUI("sp")            
            show bg locker_boy at blurTransform
            show sp uniform c neutral
            with dissolve
            sp "What is it?"
            jump sp_locker_call_menu

        "It's too risky":
            p "Hmm... how to even say that..."
            p "I think it's too risky to do it in school."
            p "I'm sure you'll understand..."
            play music m_funky
            scene bg locker_boy at blurTransform
            show sp uniform c angry
            with vpunch
            sp "Eeeh...?"
            sp "Booooooring!"
            "She says that while pulling up her skirt."
            show sp neutral with dissolve
            sp "But I see what you mean."
            show sp happy with dissolve
            sp "Hit me up if you change your mind."
            scene bg locker_boy with dissolve
            "She casually gets out of the lockers."
            pt "Huh... Looks like she didn't really mind."
            pt "Is this because she's so confident?"
            scene black with dissolve
            scene bg locker_boy  with dissolve
            jump locker_choice_menu
            jump class

label sp_locker_sex:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)

    scene black with dissolve
    "You press [sp.name] against the lockers."
    "She's so wet that you get inside her with no resistance."
    
    image cut sp_locker_sex_01 = Movie(play="cut sp_locker_sex_01.webm")
    image cut sp_locker_sex_02 = Movie(play="cut sp_locker_sex_02.webm")
    image cut sp_locker_sex_03 = Movie(play="cut sp_locker_sex_03.webm")
    image cut sp_locker_sex_04 = Movie(play="cut sp_locker_sex_04.webm")

    show cut sp_locker_sex_01 with dissolve
    sp "Ooh yes, just like that!"
    sp "Mmmhm... That's so good!"
    "She says that while you thrust."
    sp "Mmhm- You fuck really good, y'know that?"
    sp "Mmmhm- AaaaAh..."
    pt "She's really wet!"
    pt "She must have been so horny..."
    show cut sp_locker_sex_02 with dissolve
    pt "And her ass..."
    pt "[sp.name]'s got an incredible body!"
    pt "And taking her from behind like that..."
    pt "If feels really good!"
    sp "Aaah- Y-Yes..."
    sp "Go f-faster!"
    pt "Oh...?"
    show cut sp_locker_sex_03 with dissolve
    "You pick up the pace."
    sp "Oooh yes! T-that feels amazing!"
    sp "I-I can feel it... all the way inside!"
    sp "Your cock is the best, [p.name]!"
    "You can hear the lewd sounds from thrusting into her."
    pt "She must be really enjoying this...!"
    sp "Mmmhm- Aaaahh!"
    show cut sp_locker_sex_04 with dissolve
    sp "Oooh yeah! T-that's it, that's it!"
    sp "Keep going like that!"
    sp "Fuck- T-this is so good!"
    pt "Fuck- I'm barely holding on!"
    pt "[sp.name]'s body is so hot!"
    p "[sp.name]... I'm about to cum...!"
    sp "Oh- M-Me too!"
    sp "L-Lets cum together!"
    menu:
        "Cum inside":
            show cut sp_locker_sex_05_in with cum1
            show cut sp_locker_sex_05_in with cum2
            show cut sp_locker_sex_05_in with cum3
            sp "Mmh- OoooOOOooohhh...!"
            sp "Ooh- Uhf..."
            sp "I-I came..."
            sp "T-that..."
            sp "All of that... inside me..."
            sp "T-that feels amazing!"
        "Cum outside":
            show cut sp_locker_sex_05_out with cum1
            show cut sp_locker_sex_05_out with cum2
            show cut sp_locker_sex_06_out with cum3            
            sp "Mmh- OoooOOOooohhh...!"
            sp "Ooh- Uhf..."
            sp "I-I came..."
            sp "T-that..."
            sp "Your cum... All over me..."
            sp "T-that feels amazing!"

    
    scene black with dissolve
    "After some time, you clean yourselves up."

    $ renpy.end_replay()
    $ add_desire("sp",-50)
    $ unlock_scene("sp_locker_sex")   

    scene bg locker_boy at blurTransform
    show sp uniform c happy
    with dissolve
    sp "Man, that was really good!"
    show sp neutral with dissolve
    sp "Let's do this more often, okay?"
    sp "Let's enjoy ourselves!"


    scene black with dissolve
    if(got_changed==False):
        "Eventually, you got changed and went to class."
        $got_changed =True
    
    jump class

label sp_sit_behind:
    show cut sit_sp with dissolve
    pt "Okay, here I am."    
    if(sp.affection<4):
        pt "[sp.name] is always so enthusiastic."
        pt "I can't tell if she's really paying attention, but I'm sure she's having fun at least."
        pt "She really is a fun person to hang out with."
        pt "Well, that and the fact that she's hot as fuck."

    $ isCommando = sp.desire>=90

    $ skirtUp = WeightedChoice([
                                ("yes", 0.3),
                                ("no", 0.7)
                                ])

    $ isCommando = sp.desire>=90

    if(isCommando==False):
        if(fakeLuck==True or sp.desire>=70):
                $skirtUp = "yes"

        if(skirtUp=="no"):
            show cut sit_sp_skirt with dissolve
            pt "She's got a fine ass, though."
            pt "I can't start having lewd thoughts right now."
            pt "Class is gonna be hard..."
        
        else:
            show cut sit_sp_panties with dissolve
            pt "HER PANTIES!"
            pt "Her skirt folded over when she sat down!"
            pt "Did she notice?"
            pt "This is a great opportunity."

            menu:
                "Drop an eraser":
                    pt "I gotta be subtle about this..."
                    "You drop your eraser, but nobody seems to notice it."
                    pt "Now to retrieve it..."
                    show cut sit_sp_close with dissolve
                    pt "She's... right there..."
                    pt "Such a great ass!"
                    pt "I gotta resist the urge!"
                    if(has_pic("pic sp_class_panties") == False):
                        pt "If I'm fast I can take a picture with my phone..."
                        pt "Should I take a picture?"
                        menu:
                            "Yes":
                                $unlock_pic("pic sp_class_panties")
                                play sound s_pic                        
                                hide black
                                show black
                                show pic sp_class_panties with pic_flash
                                pause
                                pt "Yes!"
                                pt "Looks like she didn't notice it."
                                pt "Now I need to act natural."
                            "No":
                                pt "Better not risk it."
                
                    scene cut sit_sp with dissolve
                    "You retrieve your eraser and sit down."
                    pt "Great, now I have a boner..."
                "Do nothing":
                    pt "I should leave it. She's gonna notice sooner or later."
    
    if(isCommando==True):
        stop music fadeout 4.0
        show cut sit_sp_commando_1 with dissolve
        pt "Wait..."
        play music m_sexy
        pt "She's not wearing panties!?" with vpunch
        pt "W-What is she thinking!?"        
        $ unlock_achievement("a_sit_no_panties")
        pt "..."
        pt "What should I do?"
        menu:
            "Drop an eraser":
                pt "I gotta be subtle about this..."
                "You drop your eraser, but nobody seems to notice it."
                pt "Now to retrieve it..."
                show cut sit_sp_commando_2 with dissolve
                pt "Fuck!"
                pt "She's not wearing anything at all!"
                pt "... is this on purpose?"
                pt "Or did she just forget them, somehow?"
                pt "..."
                pt "[sp.name]'s bare ass is just..."
                pt "Damn, I wanna mess with her so bad."
                pt "But it's to risky to do anything in class."                
                show cut sit_sp_commando_1 with dissolve
                "You get back to your seat."
                pt "Well..."
                pt "At least I have a nice view for the class."
                show cut sit_sp_commando_3 with dissolve
                pt "...!"
                pt "Wait..."
                pt "Did she notice me!?"
                pt "She's blushing..."            
                $ add_desire("sp",5)
                pt "So it was on purpose!?"    
                scene black with dissolve
                show cut sit_sp with dissolve
                "She gets back to her original position."
                pt "[sp.name]..."
                pt "She's so horny!"
                pt "I really need to do something for her later."


            "Do nothing":
                pt "I'd rather not risk it..."
                pt "I'll pretend I didn't see anything."


    $ playIfNotPlaying(m_calm_1)

    scene black with dissolve

    if(act_2):
        scene bg class_day_act2_jd with dissolve
    else:
        scene bg class_day with dissolve

    jump class_lesson

label sp_work_sex:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)

    scene black with dissolve

    "You wait a little bit until [sp.name] goes on her break."
    "She signals you to come from the back entrance of the building."
    sp "Over here!"
    "You follow her to the storage room."

    image cut sp_work_sex_1 = Movie(play="cut sp_work_sex_1.webm")
    image cut sp_work_sex_2 = Movie(play="cut sp_work_sex_2.webm")
    image cut sp_work_sex_3 = Movie(play="cut sp_work_sex_3.webm")
    image cut sp_work_sex_4 = Movie(play="cut sp_work_sex_4.webm")

    show cut sp_work_sex_prep with dissolve
    sp "Here we are."
    sp "I don't think anyone is gonna find us out here."
    sp "But we gotta be quick, okay?"
    p "Understood!"
    sp "Great!"
    scene black with dissolve
    "She starts undressing her clothes, but you push her into the table."
    show cut sp_work_sex_1 with dissolve
    "Your penis slides in with no resistance."
    sp "W-Wow, you're not messing around, aren't ya?"
    p "You said we had to be quick, didn't you?"
    sp "Mmh- Y-Yes, I did."
    sp "Fufu, this is gonna be fun~"
    show cut sp_work_sex_2 with dissolve    
    pt "[sp.name]'s pussy is already so wet!"
    pt "She must have been really horny too."
    sp "Mmmhm... Y-yes... J-Just like that..."
    pt "[sp.name]'s pussy feels great!"
    pt "And this position helps a lot too..."
    sp "Umm- Y-Yeah..."
    sp "W-We can go faster-"
    p "Okay!"
    show cut sp_work_sex_3 with dissolve
    sp "Oh- Y-Yeah~!"
    sp "That's it, that's it!"
    sp "Mmmmhhhmm-"
    sp "It feels so good!"
    pt "Her moans are so erotic!"
    pt "And the way her breasts bounce while I move..."
    show cut sp_work_sex_4 with dissolve    
    pt "Fuck, [sp.name] is so hot!"
    pt "Her toned body is absolutely beautiful!"
    pt "Damn-"
    pt "Fucking like this while she's on her break-"
    pt "That's so hot!"
    sp "[p.name]-"
    sp "I- I'm already-!"
    p "M-Me too!"
    sp "Let's do it together!"
    menu:
        "Cum Inside":            
            show cut sp_work_sex_5_in with cum1
            show cut sp_work_sex_5_in with cum2
            show cut sp_work_sex_5_in with cum3
            sp "MMhhmm- AaaAAAaaaahhh~!"
            sp "Mhhm... Aaaah..."
            sp "Your cum..."
            sp "All inside me..."
            sp "That-"
            sp "That feels so good!"
        "Cum Outside":            
            show cut sp_work_sex_5_out with cum1
            show cut sp_work_sex_5_out with cum2
            show cut sp_work_sex_6_out with cum3            
            sp "MMhhmm- AaaAAAaaaahhh~!"
            sp "Mhhm... Aaaah..."
            sp "Your cum..."
            sp "All over me..."
            sp "That-"
            sp "That feels so good!"
    
    $ add_desire("sp",-50)

    scene black with dissolve
    "You clean yourselves up and get dressed."
    show cut sp_work_sex_prep with dissolve
    sp "That was hot."
    sp "It's a shame we had to do it so quick tho."
    sp "Let's do it properly next time, okay?"
    p "Sure!"

    scene black with dissolve

    "Eventually you return to town."


    $ renpy.end_replay()
    $ unlock_scene("sp_work_sex")
    $ unlock_achievement("a_sp_work_sex")
    
    $ pass_time(1)
    jump main_map

label sp_basket_sex:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)

    scene black with dissolve

    "You two go to the equipment storage room without getting noticed."
    play sound s_lock
    sp "Let's make sure the door is locked..."

    image cut sp_basket_sex_1 = Movie(play="cut sp_basket_sex_1.webm")
    image cut sp_basket_sex_2 = Movie(play="cut sp_basket_sex_2.webm")
    image cut sp_basket_sex_3 = Movie(play="cut sp_basket_sex_3.webm")
    image cut sp_basket_sex_4 = Movie(play="cut sp_basket_sex_4.webm")
    
    show cut sp_basket_sex_prep with dissolve
    sp "Hehe, we can do whatever we want now."
    sp "Nobody's gonna come."
    p "That's great."
    sp "Come on- I've been waiting for this."
    sp "Sit down there-"
    scene black with dissolve
    "You sit down on a matress, while she partially takes out her uniform."
    sp "Okay- Let me get on top now-"
    show cut sp_basket_sex_1 with dissolve
    "She gets on top of you, with her ass facing your way."
    sp "Oh- That went in really easy!"
    sp "I must have been hornier than I thought, hehe!"
    pt "Damn- Her pussy is really wet!"
    sp "Mmmhm... Y-Yeah, that feels as good as I thought!"
    pt "[sp.name]'s ass... so close to me."
    pt "Fuck, she's so hot!"    
    show cut sp_basket_sex_2 with dissolve    
    pt "The way she moves her ass back and forth-"
    pt "It feels amazing!"
    sp "Mmmh- AaaaAaah..."
    sp "Y-Your cock [p.name]..."
    sp "Is the best!"
    sp "It's hitting me in all the right spots!"
    sp "Mmmh... I'm so wet..."
    sp "Let's try it another way!"
    scene black with dissolve
    p "What?"
    "She suddenly gets up and turns around."
    sp "Lay down, let me be on top again-"    
    show cut sp_basket_sex_3 with dissolve
    sp "Oh- That feels even better!"
    sp "That's it, that's it!"
    pt "F-Fuck- she's going really fast!"
    pt "Her breasts... her toned body..."
    pt "That gets me harder and harder!"
    sp "Mmmmhhhmm-"
    sp "Mh- Aaaah... Umm... Aaah..."
    pt "Her moans echo through the storage room..."
    show cut sp_basket_sex_4 with dissolve    
    pt "Fuck, this feels too good!"
    pt "I can barealy keep up with her-!"
    sp "Oh- Y-Yes!"
    sp "Harder, harder!"
    pt "Her juices area dripping all over my crotch."
    pt "She makes a lewd, wet sound everytime she moves..."
    pt "I can't take it anymore!"
    sp "[p.name]-"
    sp "I- I'm already-!"
    p "M-Me too!"
    sp "Let's do it together!"
    menu:
        "Cum Inside":            
            show cut sp_basket_sex_5_in with cum1
            show cut sp_basket_sex_5_in with cum2
            show cut sp_basket_sex_5_in with cum3
            sp "MMhhmm- AaaAAAaaaahhh~!"
            sp "Mhhm... Aaaah..."
            sp "Your cum..."
            sp "All inside me..."
            sp "That-"
            sp "That feels so good!"
        "Cum Outside":            
            show cut sp_basket_sex_5_out with cum1
            show cut sp_basket_sex_5_out with cum2
            show cut sp_basket_sex_6_out with cum3            
            sp "MMhhmm- AaaAAAaaaahhh~!"
            sp "Mhhm... Aaaah..."
            sp "Your cum..."
            sp "All over me..."
            sp "That-"
            sp "That feels so good!"
    
    $ add_desire("sp",-50)

    scene black with dissolve
    "You clean yourselves up the best you can and get dressed."
    show cut sp_basket_sex_prep with dissolve
    sp "That was {i}sooooo{/i} good!"
    sp "Let's do more of this, okay?"
    p "For sure!"

    scene black with dissolve

    "Eventually you two get out of the room, and go your separate ways."


    $ renpy.end_replay()
    $ unlock_scene("sp_basket_sex")
    $ unlock_achievement("a_sp_basket_sex")
    
    $ pass_time(1)
    jump main_map

label sp_locker_changing:
    pt "I can see someone!"
    
    play music m_sexy

    if(sp.desire<95):
        show cut sporty_changing with dissolve
        pt "It's [sp.name]!"
        pt "She's in her underwear!"
        sp "Hey you guys, wait for me!"
        sp "Save my seat! I'm almost done changing!"
        pt "Damn, [sp.name] is so hot!"
        pt "Look at her toned body!"
        pt "No surprise there, given that she does sports."
        pt "And are those striped panties?"

        if(has_pic("pic sp_changing") == False):
            pt "If I'm fast I can take a picture with my phone..."
            pt "Should I take a picture?"
            menu:
                "Yes":
                    $unlock_pic("pic sp_changing")
                    play sound s_pic
                    scene black
                    show pic sp_changing with pic_flash
                    pause
                    pt "Yes!"
                    pt "I've got a photo of [sp.name]'s body!"
                    pt "It's a shame my angle is so limited..."
                "No":
                    pt "Better not risk it."
            
            scene black with dissolve
            scene bg locker_boy  with dissolve

            pt "Wow, that was great!"
            pt "I need to thank that pervert teacher one of those days."
            pt "I'll just change real quick!"
    else:        
        image cut sp_locker_mast_1 = Movie(play="cut sp_locker_mast_1.webm")
        show cut sp_locker_mast_1 with dissolve
        pt "Wait..."
        pt "She's masturbating!?" with vpunch
        pt "Fuck!"
        pt "She must be so horny to start masturbating right there in the lockers!"
        sp "Uhh..."
        sp "Mmhm..."
        pt "She's even moaning!"
        sp "It-"
        sp "Hmm... it feels so good..."
        pt "She's really going at it!"
        sp "I'm so horny..."
        sp "Hm- Aaaah-"
        pt "Damn, [sp.name] is being so erotic!"
        pt "I need to spend some time with her."
        sp "Aaaah-!"
        sp "I'm- I'm-"
        sp "Mmmhm- AaaaaAAaaahh...!"
        show cut sp_locker_mast_2 with cum1
        show cut sp_locker_mast_2 with cum2
        show cut sp_locker_mast_2 with cum3
        sp "Uhf... Mmh..."
        sp "I- I came..."
        $ add_desire("sp",-20)
        sp "... in the school lockers..."
        sp "Man, this is risky..."

        scene black with dissolve
        $ unlock_achievement("a_locker_masturbation")
        scene bg locker_boy  with dissolve

        pt "[sp.name] is so horny right now..."
        pt "We need to find time to fuck!"
        pt "Now to take care of this boner and change into my uniform..."
    
    jump hallway

label sp_other_girls:
    play music m_calm_2
    p "I've been meaning to ask..."
    p "How do you feel about the other girls?"
    show sp c surprised with dissolve
    sp "Oh- The other girls!?"
    show sp happy with dissolve
    sp "I like them very much!"
    show sp neutral with dissolve
    sp "Why'd you ask?"
    p "Well, I just kinda wanted to know what you think of them."
    show sp surprised with dissolve
    sp "Well..."
    sp "[sh.name] is my best friend, I think you already know that..."
    sp "So there isn't too much to say there..."
    show sp neutral with dissolve
    sp "[ot.name] is really cool!"
    sp "She knows a lot of stuff about anime and things like that!"
    show sp happy with dissolve
    sp "She's a bit shy like [sh.name], but it's kinda like a different flavor..."
    show sp surprised with dissolve
    sp "Oh- and she gets mad if I shout too loud close to her!"
    show sp blush with dissolve
    sp "[sh.name] told me not to do that anymore..."
    p "T-that's understandable..."
    show sp neutral with dissolve
    sp "[pr.name] is also really cool too!"
    sp "She's all so serious and polite-"
    show sp happy with dissolve
    sp "She's got some charm, that one."
    show sp surprised with dissolve
    sp "And [oj.name]!"
    show sp neutral with dissolve
    sp "First I didn't think we'd talk that much..."
    show sp happy with dissolve
    sp "But I was wrong! We chat all the time now!"
    show sp surprised with dissolve
    sp "Also- She's, like- {i}really{/i} rich!"
    sp "I even saw a maid come and pick her up one time!"
    show sp happy with dissolve
    sp "She's really pretty too!"
    p "Well- you seem to be in pretty good terms with them all."
    sp "Yeah."
    if(pr.affection>=5 or ot.affection>=5 or sh.affection>=5 or oj.affection>=5):
        $ talk_other_girls_sp = True
        show sp surprised with dissolve
        sp "Oh, and by the way-"
        stop music
        show sp neutral with dissolve
        sp "You're going out with them too, right?"
        p "Oh-"
        play music m_sexy        
        p "Y-Yeah..."
        p "How did you know?"
        show sp blush with dissolve
        sp "It was kinda obvious..."
        show sp angry with dissolve
        sp "And you know we talk to each other, right?"
        p "You clearly do."
        p "So you don't mind it?"
        show sp neutral with dissolve
        sp "Of course not!"
        show sp happy with dissolve
        sp "I'd probably be doing the same thing if I were you hahaha!"
        show sp neutral with dissolve
        sp "They are all really pretty."
        pt "Well..."
        pt "Seems like [sp.name] was cool with that after all."
        pt "Makes sense for someone like her..."
        pt "Hmm..."
        pt "Now that I know that, I'm having some ideas..."
    p "Well..."
    p "See you back in class, then!"
    show sp happy with dissolve
    sp "Okay!"
    scene black with dissolve
    "After talking with her, you go back the the hallway."
    jump hallway

label sp_see_movie:
    scene black with dissolve
    p "Hey, [sp.name], wanna go and see a movie?"
    sp "A movie? Sure!"
    sp "Let me just put on some clothes-"
    "You wait a little bit by the mall."
    play music m_calm_2
    scene bg movie_snack with dissolve
    "She should be here any second now."
    show bg at blurTransform
    show sp date f surprised with dissolve
    sp "There you are!"
    p "Oh, hey [sp.name]!"
    show sp c happy with dissolve
    sp "Sorry for taking so long- I was a bit of a mess hahaha."
    p "Hey, don't worry."
    p "So, should we get the tickets?"
    show sp neutral with dissolve
    sp "Yep!"

    scene black with dissolve
    "You and [sp.name] end up getting tickets for a comedy movie."
    "You two quickly get to your seats."
    show cut sp_movie with dissolve
    sp "Oooh, this one look like it's gonna be funny."
    sp "Hehe. Hope it's a good one."
    sp "Oh, it's starting already!"
    scene cut sp_movie_screen with dissolve
    "The movie begins."
    "It's about two guys who travel to Las Vegas to escape some sort of mafia."
    "Hijinks ensue."

    scene black with dissolve

    if(sp.desire>=80):
        stop music fadeout 4.0
        show cut sp_movie_horny with dissolve
        sp "Hey."
        p "Hm?"
        sp "I have an idea."
        sp "Are you up to or no?"
        p "Up to what?"
        sp "Trust me."
        sp "Yes or no?"
        play music m_sexy
        pt "Judging by her face, I have an idea of what it might be."
        p "Yes."
        sp "Hehe, I knew it."
        sp "Just stay still and enjoy."
        scene black with dissolve
        "[sp.name] gets on her knees in front of your seat."
        sp "Hehe, I've always wanted to do this..."
        play sound s_clothes
        "She unzips your zipper."
        sp "Oh, you're already so hard!"
        image cut sp_movie_hj_1 = Movie(play="cut sp_movie_hj_1.webm")

        show cut sp_movie_hj_1 with dissolve
        "She pulls out your dick, and starts stroking it."
        pt "Fuck- That's good!"
        sp "[whisper] Hehe... That's hot, isn't it?"
        p "[whisper] Yeah..."
        sp "[whisper] Just don't make too much noise, okay?"
        sp "[whisper] We don't really wanna be found..."
        sp "[whisper] So... how does it feel?"
        p "[whisper] Feels really good."
        sp "[whisper] Hehe, that's good."
        sp "[whisper] Man, I'm starting to get wet to..."
        sp "[whisper] You're about to cum, right?"
        sp "[whisper] I can take care of that."
        pt "Fuck, [sp.name] is so horny..."
        p "[whisper][sp.name]- I'm about to-"
        pt "[whisper]Oh- O-Okay!"
        show cut sp_movie_hj_2 with cum1
        show cut sp_movie_hj_2 with cum2
        show cut sp_movie_hj_2 with cum3
        "As you're about to cum, she starts sucking."
        sp "[whisper]Mmmhm... *slrp* *slrp*"
        sp "[whisper]Mmm... Oh yeah... Y-hou chame a lot..."
        show cut sp_movie_hj_3 with dissolve
        sp "[whisper]Aaaah... Mmmhm..."
        sp "[whisper]That..."
        sp "[whisper]That was cool."
        $ add_desire("sp",15)
        scene black with dissolve
        "After making sure she's clean, [sp.name] quietly goes back to her seat."
        show cut sp_movie_horny with dissolve
        sp "Hehehe, how was that?"
        sp "Did you like it?"
        p "Yeah- it was amazing."
        sp "Hehehe."
        sp "I knew it."
        scene black with dissolve
        "You two try to go back to watching the movie, but by now it's almost ending."
        $ unlock_achievement("a_movie_hj")
    else:
        "The movie ends with the two main characters getting married in Vegas, with the mafia's priest celebrating the marriage."
        scene bg mall at blurTransform
        show sp date c happy
        with dissolve
        sp "Hahahaha, man, that was so funny!"
        sp "When the guy put on that dress- Pffft!"
        sp "I couldn't stop laughing!"
        show sp neutral with dissolve
        sp "Hehehe, that was so fun."
        sp "Let's do more of this together!"
        $ add_desire("sp",5)
        pt "Seems like [sp.name] enjoyed the movie."
        pt "That's good."


    scene black with dissolve
    "You hang out a bit more in the mall, but eventually it's time to leave."
    "You go back to town."
    $ pass_time(1)
    jump main_map

label sp_invite_home:
    play music m_calm_2
    show bg at blurTransform
    show sp uniform c happy 
    with dissolve
    sp "Hey [p.name]!"
    p "Oh, hey [sp.name]!"
    show sp neutral with dissolve
    sp "[jd.name] is really on your ass, huh?"
    p "Yeah..."
    p "Sorry about earlier in the lockers."
    show sp happy with dissolve
    sp "Haha, don't worry man."
    sp "Nothing you could do."
    p "Yeah..."
    show sp blush with dissolve
    sp "By the way..."
    p "Hm?"
    pt "Oh, it's rare to see [sp.name] blushing."
    sp "Ya'know, since we can't do it in school anymore..."
    sp "Don't you wanna do it in my place next time?"
    sp "Since I've already gone to your place..."
    p "Oh!"
    pt "She's inviting me to her place!"
    p "Well, sure!"
    show sp happy with dissolve
    sp "Hehe, great!"
    sp "I'll text you the address!"
    show sp neutral with dissolve
    sp "You can come in any time you want, 'kay?"
    p "Ok then!"
    show sp happy with dissolve
    sp "Hehe."
    if(timeOfDay=="night"):
        show sp neutral with dissolve
        sp "I'll be going then, can't be {i}too{/i} late for work!"
    else:
        show sp neutral with dissolve
        sp "I'll be going then, I promised [sh.name] we'd go shopping today!"
    sp "See ya!"
    $ unlock_sp_home = True
    hide sp with dissolve
    if(timeOfDay=="evening"):
        scene bg hallway_evening with dissolve
    if(timeOfDay=="night"):
        scene bg hallway_night with dissolve
    "[sp.name] leaves the hallway."
    $ renpy.notify("You can now visit "+sp.name+"'s home!")
    return

label sp_invite_home_alt:
    play music m_calm_2
    show bg at blurTransform
    show sp uniform c happy 
    with dissolve
    sp "Hey [p.name]!"
    p "Oh, hey [sp.name]!"
    show sp blush with dissolve
    sp "..."
    p "Hm?"
    pt "Oh, it's rare to see [sp.name] blushing."
    sp "Ya'know, we've already done it at your place and here..."
    sp "Don't you wanna do it in my place next time?"
    p "Oh!"
    pt "She's inviting me to her place!"
    p "Well, sure!"
    show sp happy with dissolve
    sp "Hehe, great!"
    sp "I'll text you the address!"
    show sp neutral with dissolve
    sp "You can come in any time you want, 'kay?"
    p "Ok then!"
    show sp happy with dissolve
    sp "Hehe."
    if(timeOfDay=="night"):
        show sp neutral with dissolve
        sp "I'll be going then, can't be {i}too{/i} late for work!"
    else:
        show sp neutral with dissolve
        sp "I'll be going then, I promised [sh.name] we'd go shopping today!"
    sp "See ya!"
    $ unlock_sp_home = True
    hide sp with dissolve
    if(timeOfDay=="evening"):
        scene bg hallway_evening with dissolve
    if(timeOfDay=="night"):
        scene bg hallway_night with dissolve
    "[sp.name] leaves the hallway."
    $ renpy.notify("You can now visit "+sp.name+"'s home!")
    return


label sp_room:
    $ playIfNotPlaying(m_calm_2)
    scene black with dissolve

    "[sp.name] lets you in."
    if(timeOfDay=='night' or timeOfDay=='midnight'):  
        $ sp_current_outfit = "pajama"              
        show sp pajama f happy with dissolve
        sp "Yo!"
        pt "Oh, she's wearing her pajamas!"
        sp "Glad you came!"
        sp "Come here- let's go to my room!"
    else:
        $ sp_current_outfit = "casual"                  
        show sp casual f happy with dissolve
        sp "Yo!"
        sp "Glad you came!"
        sp "Come here- let's go to my room!"

    scene black with dissolve

    "She brings you to her room."
    
    if(timeOfDay=="morning"):
        scene bg sp_room_day with dissolve
    elif(timeOfDay=="noon"):
        scene bg sp_room_day with dissolve
    elif(timeOfDay=="evening"):
        scene bg sp_room_evening with dissolve
    elif(timeOfDay=="night"):
        scene bg sp_room_night with dissolve
    elif(timeOfDay=="midnight"):
        scene bg sp_room_night with dissolve

    if(timeOfDay=='night' or timeOfDay=='midnight'):        
        show sp pajama f neutral
        show bg at blurTransform
        with dissolve
    else:    
        show sp casual f neutral
        show bg at blurTransform
        with dissolve
    
    sp "Hehe, here we are."



    jump sp_choice_room

label sp_home_sleep:
    play music m_calm_2
    scene black with dissolve
    sp "*yawn*"
    sp "Maaaaaan- I'm tired."
    sp "Let's go to sleep..."
    scene cut sp_sleeping with dissolve
    "[sp.name] sleeps beside you."
    sp "mmmm... noooo, don't do that [sh.name]..."
    sp "...not with [p.name]'s..."
    sp "*mumble mumble*"
    pt "Pffft- She talks while sleeping!"
    pt "Why is this not surprising?"
    $ currentTime = 0
    $ currentDay+=1
    $ update_time()
    $ updateDailyVariables()
    $ add_desire_when_sleep()
    if(weekday=="mon"):
        $ updateWeeklyVariables()
    scene black with dissolve
    "You fall asleep."
    "..."
    "In the morning..."
    scene bg sp_room_day at blurTransform
    show sp casual c happy
    with dissolve
    sp "Hehe, good morning!"
    show sp neutral with dissolve
    sp "Come on sleepy head, we still got stuff to do today!"
    scene black with dissolve
    "You and [sp.name] get ready for the day."
    "Eventually you two go out."
    jump main_map

label sp_home_pajama:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)

    scene black with dissolve


    
    image cut sp_home_pajama_01 = Movie(play="cut sp_home_pajama_01.webm")
    image cut sp_home_pajama_02 = Movie(play="cut sp_home_pajama_02.webm")
    image cut sp_home_pajama_03 = Movie(play="cut sp_home_pajama_03.webm")
    image cut sp_home_pajama_04 = Movie(play="cut sp_home_pajama_04.webm")
    image cut sp_home_pajama_05 = Movie(play="cut sp_home_pajama_05.webm")
    image cut sp_home_pajama_06 = Movie(play="cut sp_home_pajama_06.webm")


    show cut sp_home_pajama_prep with dissolve
    sp "So... what do you think of my pajamas?"
    p "Well- It's very sexy."
    sp "Hehe! Even though it's just an old top and panties?"
    p "Somehow that makes it better."
    sp "Hehe- That's the spirit!"
    scene black with dissolve
    sp "Get on the bed, let me show you something-"
    "You lay down, and [sp.name] climbs on top of you."
    sp "How do you like {i}that{/i}?"
    show cut sp_home_pajama_01 with dissolve
    "She slides your cock inside her."
    pt "Fuck- That feels good!"
    pt "It's already going in so deep!"
    p "Fuck- That feels amazing!"
    pt "And to see her ass bouncing like that..."
    pt "Fuck- She's too good!"
    show cut sp_home_pajama_02 with dissolve
    sp "Oh yeah? You like that?"
    p "Yeah!"
    sp "Hehe~ I like it too [heartEmoji]"
    "She slides up and down your shaft."
    pt "Fuck- her pussy feels amazing!"
    show cut sp_home_pajama_03 with dissolve
    pt "Her toned body..."
    pt "Fuck- She's just too hot!"
    sp "Mmhm... Yeah!"
    sp "Your cock feels really good, [p.name]!"
    sp "Want me to go harder?"
    show cut sp_home_pajama_04 with dissolve
    "You start thrusting instinctively, as if to answer her."
    sp "Oooh yeass~ That's it!"
    sp "Mmmhmm- Y-Yeah- even better than before!"
    sp "Fuck- Your dick is something else [p.name]."
    sp "Gotta- Mmhm- G-get it all the way inside..."
    show cut sp_home_pajama_05 with dissolve
    pt "Now that she's going faster I can see her breasts bouncing-"
    pt "Fuck- The way she moves her body..."
    pt "This is just too sexy!"
    sp "D-Does this feel this good for you too?"
    "She asks in between moans."
    p "F-Fuck yea!"
    sp "Mmhmm- H-Hehe... Great!"
    show cut sp_home_pajama_06 with dissolve
    pt "Fuck it- Even her ass jiggles when she moves!"
    pt "[sp.name] really is something else!"
    pt "So hot..."
    pt "I don't think I can last that much longer-"
    p "[sp.name]- I'm almost-"
    sp "Mmh- S-So you too?"
    sp "Y-Yeah, let's do it together then-"
    sp "Mmh-! I-It always feels good when we cum-"
    show cut sp_home_pajama_07_in with cum1
    show cut sp_home_pajama_07_in with cum2
    show cut sp_home_pajama_07_in with cum3
    sp "Aa- Mmmhhhhhhmmmmmmmmm! AaaaAAAAAaaahh-!"
    $ add_desire("sp",-50)
    sp "... t-together...-!"
    sp "F-Fuck, that one was intense!"
    p "S-Same..."
    sp "Hehe [heartEmoji]"
    scene black with dissolve
    sp "Damn [p.name], why does your cock get even better every time we fuck?"
    p "Probably the same reason why your pussy gets better every time too."
    "[sp.name] blushes slightly."
    sp "W-why does it sound dirtier when {i}you{/i} say it?"
    "You and [sp.name] rest a little bit."

    $ renpy.end_replay()
    $ unlock_scene("sp_home_pajama")
    jump sp_home_sleep

label sp_home_bikini:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)
    
    $ ask_time_of_day([("Day", "morning"), ("Evening", "evening"), ("Night", "night")])
    scene black with dissolve

    
    $ tint_to_show = day_tint
    if timeOfDay=="evening":        
        $ tint_to_show = evening_tint
    if timeOfDay=="night" or timeOfDay=="midnight":        
        $ tint_to_show = night_tint

    image cut sp_home_bikini_01 = Movie(play="cut sp_home_bikini_01.webm")
    image cut sp_home_bikini_02 = Movie(play="cut sp_home_bikini_02.webm")
    image cut sp_home_bikini_03 = Movie(play="cut sp_home_bikini_03.webm")
    image cut sp_home_bikini_04 = Movie(play="cut sp_home_bikini_04.webm")
    image cut sp_home_bikini_05 = Movie(play="cut sp_home_bikini_05.webm")
    image cut sp_home_bikini_06 = Movie(play="cut sp_home_bikini_06.webm")

    show cut sp_home_bikini_prep at tint_to_show with dissolve
    sp "Oh, is that a boner already?"
    sp "You must {i}really{/i} like this bikini then."
    p "It's your fault for looking so hot in it."
    sp "Hehe, in that case..."
    scene black with dissolve
    "[sp.name] bends over her desk."
    sp "Then come."
    show cut sp_home_bikini_03 at tint_to_show with dissolve 
    "You slide your cock inside [sp.name]."
    sp "Hehe! That's the stuff!"
    "You feel the warmth of her wet pussy."
    pt "She was waiting for this, I'm sure..."
    show cut sp_home_bikini_01 with dissolve
    sp "D-damn! Why does it feel better today!?"
    sp "Mmhm-!"
    pt "She's wetter than usual..."
    p "It's the bikini."
    sp "Yeah, it must be the bikini- Mmmhm-!"
    show cut sp_home_bikini_02 with dissolve
    "You keep thrusting inside [sp.name]."
    sp "F-fuck, it' rubbing against my-"
    sp "A-Aaah!"
    "[sp.name] lets out a cute moan as you move."
    sp "Fuck, [p.name], your cock feels so good!"
    show cut sp_home_bikini_01 with dissolve
    sp "Damn it-"
    sp "Come here, let me do something-"
    scene black with dissolve
    play sound s_thud
    "[sp.name] pushes you onto her bed."

    show cut sp_home_bikini_04 at tint_to_show  with dissolve
    "She takes off her bikini panties and gets on top of you."
    sp "Hehe, my turn to move."
    "[sp.name] stares at you with lust in her eyes."
    pt "Fuck, this feels so good!"
    pt "I can feel my cock sliding all the way-"
    sp "Hmmm- Yeess~!"
    sp "That's it!"
    show cut sp_home_bikini_05 with dissolve
    pt "[sp.name]'s athletic body is something else!"
    pt "The way her breasts bounce as she moves-"
    pt "It's so hot!"
    sp "Mmh- Aaaah~"
    "[sp.name] moans with pleasure."
    show cut sp_home_bikini_06 with dissolve
    pt "The way she bounces her ass on my cock-"
    pt "It feels so good!"
    pt "That ass..."
    pt "[sp.name]'s body is straight up unbelievable!"
    pt "I'm almost-"
    show cut sp_home_bikini_04 with dissolve
    sp "You're almost there too, right?"
    sp "Come on- Let's cum together~!"
    show cut sp_home_bikini_07 with cum1
    show cut sp_home_bikini_07 with cum2
    show cut sp_home_bikini_07 with cum3   
    sp "Mmhm- AaaAAAAAAaaAaAAahhh-!"
    $ add_desire("sp",-50)
    sp "Oooh... Aahhh..."
    sp "I can feel it deep inside~"
    sp "Your cum... it's so hot!"
    scene black with dissolve
    "You and [sp.name] rest a little bit."

    $ renpy.end_replay()
    $ unlock_scene("sp_home_bikini")
    jump sp_home_sleep

label sp_counter_sex:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)
    
    scene black with dissolve
    "You wait until it's closing time."



    image cut sp_counter_sex_05 = Movie(play="cut sp_counter_sex_05.webm")
    image cut sp_counter_sex_06 = Movie(play="cut sp_counter_sex_06.webm")
    image cut sp_counter_sex_07 = Movie(play="cut sp_counter_sex_07.webm")
    image cut sp_counter_sex_08 = Movie(play="cut sp_counter_sex_08.webm")
    image cut sp_counter_sex_09 = Movie(play="cut sp_counter_sex_09.webm")
    image cut sp_counter_sex_10 = Movie(play="cut sp_counter_sex_10.webm")

    image cut sp_counter_sex_13 = Movie(play="cut sp_counter_sex_13.webm")
    image cut sp_counter_sex_14 = Movie(play="cut sp_counter_sex_14.webm")
    image cut sp_counter_sex_16 = Movie(play="cut sp_counter_sex_16.webm")

    image cut sp_counter_sex_22 = Movie(play="cut sp_counter_sex_22.webm")

    show cut sp_counter_sex_03 with dissolve
    "[sp.name] instantly looks at you once everyone leaves."
    sp "I think it's safe now."
    sp "Come here."
    scene black with dissolve
    "You get behind the counter with [sp.name]."
    show cut sp_counter_sex_04 with dissolve
    sp "It's all clear!"
    sp "Nobody should come now..."
    p "Yeah... You seem pretty excited about it."
    sp "Duh~! Of course!"
    sp "This is gonna be so {i}hot{/i}!"
    pt "[sp.name] is really into it!"
    sp "What are you waiting for?"
    sp "Come here!"
    scene black with dissolve
    play sound s_clothes
    "You turn [sp.name] towards you and shift her clothes."
    show cut sp_counter_sex_05 with dissolve
    sp "Oh wow- You're not holding back aren't ya?"
    "She giggles."
    pt "She's talking big, but her pussy is already all wet."
    p "Come on, I know you like it."
    sp "I do [heartEmoji] *giggles*"
    show cut sp_counter_sex_06 with dissolve
    "Her pussy lightly squeezes your cock."
    pt "Damn- From this position..."
    pt "I can feel her grinding her clit on my shaft!"
    pt "It doesn't go as deep, but fuck it feels good!"
    sp "Mmhmm... Doing this..."
    sp "On my work's counter..."
    sp "That's so hot!"
    show cut sp_counter_sex_07 with dissolve
    "You continue thrusting inside her, squeezing her ass from behind."
    pt "[sp.name]'s body... It makes me so hard!"
    sp "Mmhmm... Yeah... T-that's it!"
    pt "Fucking her like this... in her work uniform even-"
    pt "That's erotic beyond measure!"
    pt "I can't hold back-"
    play sound s_thud
    scene black with dissolve
    "You turn [sp.name] around and bend her over the counter."
    show cut sp_counter_sex_08 with dissolve
    sp "Oh- F-fuck~!"
    sp "That's- mmhm!"
    sp "Fuck, that's good!"
    pt "Damn- This feels even better!"
    pt "Somehow [sp.name] feels even wetter now..."
    show cut sp_counter_sex_09 with dissolve
    pt "I can feel her pussy adapting to my dick-"
    pt "It's going all the way now in this position!"
    sp "Mmmhmm... S-so deep!"
    sp "Fuck- This is so hot!"
    sp "I always wanted to do this!"
    show cut sp_counter_sex_10 with dissolve
    "*clap* *clap* *clap*"
    "Her round ass claps as you fuck her from behind."
    pt "Fuck- I love [sp.name]'s ass!"
    pt "It looks even bigger from behind like this..."
    sp "Hmmm-! [p.name]!"
    sp "I'm almost there- You can go-"
    stop music
    play sound s_store_bell
    show cut sp_counter_sex_11 with vpunch
    "Suddenly- you hear the door open."
    sp "[whisper]F-fuck, someone's coming!" with vpunch
    p "What!?" with vpunch
    sp "[whisper]Quick- Under the counter!" with vpunch
    play sound s_clothes
    scene black with dissolve
    "You crouch under the counter as [sp.name] fixes her clothes."
    sh_mom_u "Oh, [sp.name]?"
    sh_mom_u "Weren't you supposed have left already, honey?"
    p "Oh? Is that [sm.name]?"
    play music m_sexy
    show cut sp_counter_sex_12 with dissolve
    sp "Oh- B-Boss!"
    sp "I-I got distracted and didn't notice the time hehe~"
    sp "I was just about to close up..."
    sm "I see..."
    sm "You're so dedicated, darling~"
    sm "I'll just get some documents from the storage real quick-"
    sm "Don't let me keep you here, 'kay?"
    sp "Hehe- I-It's okay Boss!"
    show cut sp_counter_sex_13 with dissolve
    pt "..."
    pt "I don't think [sm.name] noticed me."
    pt "But something about this view is distracting me..."
    pt "I think it's time for a prank!"
    scene black with dissolve
    "From below the counter, you start fingering [sp.name]."
    show cut sp_counter_sex_15 with vpunch
    sp "W-What!!?"
    "[sp.name] shouts suddenly."
    sm "[sp.name] dear, you almost scared me!"
    show cut sp_counter_sex_16 with dissolve
    sm "What happened?"
    sm "Your face turned red all of a sudden..."
    sp "Ah- I-It's n-nothing boss!"
    sp "I- Uhf..."
    sp "I-I just remembered I forgot to train this morning!"
    show cut sp_counter_sex_14 with dissolve
    "You keep fingering [sp.name]."
    sp "T-The other girls will y-yell at me for sure hehe..."
    pt "She's holding up really well!"
    pt "But her pussy won't lie- She's soaking wet down here!"
    pt "I bet she's enjoying this too."
    sm "Is that so?"
    sm "Take care then- I feel guilty if you're missing training because of work, you know?"
    sm "You know what- Take tomorrow off. My treat."
    sp "Ah- Mmmhm... T-thanks boss! But I-"
    sm "No need to be shy. I insist."
    scene black with dissolve
    sm "Now I'll just get the documents and go- you should get ready too."
    sp "O-Okay Boss-!"
    show cut sp_counter_sex_17 with dissolve
    "[sm.name] steps away and heads to the storage."
    sp "[whisper]F-fuck [p.name], I almost came in front of my boss!"
    sp "[whisper]T-that was dangerous, you know!?"
    p "[whisper]Sorry- It was just a prank!"
    p "[whisper]I can stop if you want..."
    sp "[whisper]Who told you to stop!?" with vpunch
    sp "[whisper]J-Just... Go easy while she's here, 'kay?"
    pt "Oh?"
    pt "So she {i}is{/i} enjoying this as much as I though..."
    pt "Fuck- [sp.name] is so naughty sometimes."
    scene black with dissolve
    "You keep fingering and teasing [sp.name] while [sm.name] is in the building."
    "You can feel her legs shaking from suppressing her orgasm."
    "After a moment, [sm.name] decides to leave."
    show cut sp_counter_sex_18 with dissolve
    sm "I found what I needed honey- Don't stay too late, okay~?"
    sp "Ohh... O-Okay B-Boss-!"
    sp "I-I'm almost d-done here too~"
    sm "Lovely. See you later honey~"
    scene black with dissolve
    play sound s_store_bell
    show cut sp_counter_sex_19 with dissolve
    sp "O-Okay- [sm.name] j-just left..."
    sp "Fuck [p.name]- That was so good!"
    p "..."
    sp "Hm... [p.name]?"
    pt "Staring at that ass all this time..."
    pt "I can't hold back any longer!"
    show cut sp_counter_sex_20 with vpunch
    "You shove your face between [sp.name]'s ass cheeks."
    show cut sp_counter_sex_22 with vpunch
    sp "Wha- mMhhMM!"
    sp "[p.name]- Y-You're-"
    sp "M-My pussy~!"
    show cut sp_counter_sex_21 with dissolve
    "You furiously eat out her pussy from behind."
    "You let your tongue out like a wild animal, receiving her juices and caressing her pussy."
    sp "F-fuck- Y-Your tongue!"
    sp "I-It's- Mmmhmm!"
    show cut sp_counter_sex_22 with dissolve
    "You feel her legs start to shake."
    sp "Fuck-! Y-Yeah- T-that's the spot!"
    sp "I-I'm gonna- I'm finally gonna-"
    show cut sp_counter_sex_23 with cum1
    show cut sp_counter_sex_23 with cum2
    show cut sp_counter_sex_23 with cum3   
    sp "Mmhm- AaaAAAAAAaaAaAAahhh-!"
    $ add_desire("sp",-75)
    sp "Aaaahhh... U-Uhhhf..."
    sp "F-fuck- Y-You b-bastard..."
    sp "Y-You weren't supposed to eat pussy that well!"
    sp "F-fuck- I can barely stand up-"
    play sound s_thud
    scene black with vpunch
    "[sp.name] collapses on top of you."
    p "W-wait- [sp.name]!"
    sp "Uhf... Aaah... J-just give me a second, 'kay?"

    "You two lie on the floor until she recovers."
    "After a while, she gets up and fixes her clothes."

    $ renpy.end_replay()
    $ unlock_scene("sp_counter_sex")
    $ pass_time(1)

    scene bg fastfood_night at blurTransform
    show sp work c happy
    with dissolve
    sp "Damn! That felt amazing!"
    sp "Hehe, but it was dangerous though."
    sp "Let's be more careful next time, okay?"

    scene black with dissolve

    "Eventually you and [sp.name] part ways."
    "You come back to town."

 
    jump main_map


label sp_pentup_visit:
    $ has_seen =  has_seen_scene("sp_visit_sex")
    stop music fadeout 4.0
    if(timeOfDay=="midnight"):
        scene bg room_midnight with dissolve
    else:
        scene bg room_night with dissolve
    "You get yourself ready to go to sleep."
    play sound s_knock
    "As you're going to bed, you hear someone knocking at your door."
    pt "Huh?"
    pt "Who could it be at at time like this?"
    play sound s_switch
    scene bg room_night_lights
    "You turn the lights back on and go answer the door."
    scene black with dissolve
    p "Uh... Who's there?"
    sp "Yo! It's [sp.name]!"    
    play music m_calm_2
    pt "Oh, [sp.name]!"
    if(has_seen==False):
        pt "But this late at night?"
        pt "That's unexpected."
    else:
        pt "I wonder what it is this time..."
        pt "... though I do have an idea of what it could be."
    "You open the door for her."
    play sound s_sliding_door
    show cut sp_visit_sex_prep with dissolve
    sp "Hey [p.name]!"
    p "Hey [sp.name]!"
    if(has_seen==False):
        p "I didn't expect to see you here."
        p "And this late at night..."
        p "Did something happen?"
        sp "Pft- nah!"
        sp "I'm just dropping by."
        sp "Just missed ya, that's all."
        p "Oh."
    else:
        p "Come in!"
        sp "Sure!"
    
    scene black with dissolve
    "[sp.name] walks past you, getting herself inside."
    scene bg room_night_lights at blurTransform
    show sp casual c surprised
    with dissolve
    sp "Oh, it's just like that time!"
    show sp happy with dissolve
    sp "I thought it would be more of a mess hahaha!"
    show sp surprised with dissolve
    sp "Oh, what's that thing?"
    "She starts pointing at random stuff and asking a bunch of questions."
    pt "No need to tell her to make herself at home, I guess."
    if(has_seen==False):
        p "So..."
        p "What made you come way the way here?"
        show sp neutral with dissolve
        sp "Oh, isn't that obvious!?"
        stop music 
        sp "So we can fuck."
        pt "Oh..."
        show sp happy with dissolve
        sp "We haven't done it these days, so I figured I should just come here."
        play music m_sexy
        show sp horny with dissolve
        sp "Not gonna lie, I've been kinda horny since last time."
        pt "I can tell she's that horny just by that face."
        pt "[sp.name] is so straightforward..."
        pt "And that's part of why I like her."
        sp "So... you wanna do it too, right?"
        p "You bet."
        sp "Hehe, that's good."
        scene black with dissolve
    else:
        p "So..."
        p "I assume you're here to..."        
        play music m_sexy
        show sp horny with dissolve
        sp "... to fuck, yes."
        sp "Hehe, you don't waste time, don't ya?"
        p "As if you wouldn't do the same."
        sp "You got me there."
        sp "Let's do it then."
        scene black with dissolve
    jump sp_visit_sex

label sp_visit_sex:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)
    
    scene black with dissolve

    "You both take off your clothes."
    sp "Oh wow, you're already hard."
    p "And I bet you're already wet."
    sp "Hehe, I am [heartEmoji]"
    sp "Get on the bed, let me suck that cock~"

    image cut sp_visit_sex_01 = Movie(play="cut sp_visit_sex_01.webm")
    image cut sp_visit_sex_02 = Movie(play="cut sp_visit_sex_02.webm")
    image cut sp_visit_sex_03 = Movie(play="cut sp_visit_sex_03.webm")
    image cut sp_visit_sex_04 = Movie(play="cut sp_visit_sex_04.webm")
    image cut sp_visit_sex_05 = Movie(play="cut sp_visit_sex_05.webm")
    image cut sp_visit_sex_06 = Movie(play="cut sp_visit_sex_06.webm")

    show cut sp_visit_sex_01 with dissolve
    "[sp.name] immediately goes for a blowjob."
    sp "Fhuck- Iths sho bhig-"
    "She sucks and licks on your head, as her hands caress your shaft."
    sp "*slrp* Mmhmm..."
    sp "This thaste..."
    sp "*slrp* *slpr*"
    pt "Fuck- Her blowjob feels so good-!"
    show cut sp_visit_sex_02 with dissolve
    pt "As much as it feels good for me, I know she enjoys this too."
    pt "I wonder how wet she is right now..."
    pt "Her pussy... her ass..."
    pt "Fuck, [sp.name]'s body is so damn erotic!"
    sp "*slrp* *slpr*"
    pt "F-fuck-!"
    show cut sp_visit_sex_03 with dissolve
    sp "Mmmhmmm- Whas this precum?"
    sp "Yhou're sho hard~"
    pt "This is dangerous, I almost came!"
    pt "If she keeps up, I won't last for long."
    p "[sp.name]- Uuhff-!"
    sp "Hmm?"
    p "Get on the bed."
    scene black with dissolve
    "You bring her to the bed."
    sp "Oh, so we're moving on already?"
    sp "I can't wait [heartEmoji]"
    "You get on top of her, and begin thrusting hard."
    play sound s_thud
    show cut sp_visit_sex_04 with vpunch
    sp "AaaAaah- Y-Yes!!!"
    sp "T-that's it! Mmhmm- Your cock-!"
    sp "It feels awesome!!!"
    sp "I like this-! S-So hard!"
    sp "Mmmhmmm-!"
    pt "Fuck- Her pussy feels even better than before!"
    pt "Her toned body... from this position..."
    pt "I can't resist it!"
    show cut sp_visit_sex_05 with dissolve
    sp "Mmmhh- S-So deep!"
    sp "I-It's been so long- I almost forgot-"
    sp "That your cock is this fucking good~!"
    sp "Mmmhmm- Y-Yeasss!"
    "Holding her legs, you squeeze your cock into the deepest parts of her pussy."
    show cut sp_visit_sex_06 with dissolve
    sp "Oh yeah- T-that's it!"
    sp "It's filling me up!"
    sp "Mmmhhmmm-!"
    "Her moans turn more aggressive with every second."
    pt "Fuck- Her reactions..."
    pt "And the way she looks at me..."
    pt "Fuck- I can't contain myself anymore!"
    sp "Mmhm- Y-You're gonna cum, right?"
    sp "T-together then! I want it deep inside~!"
    show cut sp_visit_sex_08 with cum1
    show cut sp_visit_sex_08 with cum2
    show cut sp_visit_sex_08 with cum3
    sp "AaAah- OoooOooOOOOoohh~!"
    $ add_desire("sp",-50)
    sp "F-fuuuckk!"
    sp "Aaahh... Uuhf-!"
    sp "T-that was intense..."
    show cut sp_visit_sex_07 with dissolve
    sp "[p.name]'s cock... [p.name]'s cum..."
    sp "All the way inside me..."
    sp "This feels so damn good!"
    
    scene black with dissolve

    sp "So... did you like it?"
    p "Of course. It felt amazing."
    sp "Hehe~"
    sp "It has been so long since last time though..."
    sp "We can't let this happen again!"
   


    $ renpy.end_replay()
    $ unlock_scene("sp_visit_sex")
    jump sp_sleep_together

label sp_sleep_together:
    
    scene black with dissolve
    "You and [sp.name] sleep together."

    $ currentTime = 0
    $ currentDay+=1
    $ update_time()
    $ updateDailyVariables()
    if(weekday=="mon"):
        $ updateWeeklyVariables()
    
    scene black with dissolve
    "..."
    "In the morning..."
    play music m_calm_2
    
    scene bg room_day at blurTransform 
    show sp casual c happy
    with dissolve
    sp "Wake up, sleepy head!"
    p "Oh... Good morning *yawn*"
    sp "So, I gotta go do stuff."
    sp "See you later today?"
    p "Yep. See you later."
    sp "Hehe, great!"
    scene black with dissolve
    "You see [sp.name] off, and start preparing for the day as well."
    jump main_map


## CHOICES

label sp_choice_basketball:
    if(unlock_desire and sp.affection>=9):
        show screen DesireUI("sp")
    show sp basket f neutral with dissolve
    sp "Oh, it's [p.name]!"
    menu:
        "Spend time with [sp.name] [clockEmoji]":
            scene black with dissolve
            "You spend the rest of the morning training [sp.name]."
            scene bg gym_day with dissolve
            show bg at blurTransform
            show sp basket f angry with dissolve
            sp "Huh, it's time already. We gotta hurry up, and get ready for class."
            $add_desire("sp",5)
            scene black with dissolve
            "You and [sp.name] say goodbye and you go back to town."
            $pass_time(1)
            jump sports_center
        #BASKET SEX
        "Ask for Sex [dStart]([sp.desire]/80)[dEnd] [clockEmoji]" if sp.affection>=9 and unlock_desire and sp.desire>=80:
            p "Hey [sp.name], I was thinking..."
            p "Wanna do something lewd?"
            play music m_sexy
            $ has_seen = has_seen_scene("sp_basket_sex")
            if(has_seen == False):
                show sp c surprised with dissolve
                sp "So, sex then?"
                p "Yeah."
                show sp happy with dissolve
                sp "Sure!"
                sp "I've been meaning to ask you too, hehe."
                show sp surprised with dissolve
                sp "Let's go to the equipment room!"
            else:
                show sp c surprised with dissolve
                sp "Oh- Again!?"
                show sp happy with dissolve
                sp "You really don't get tired of it, don't you?"
                p "It's because you're so good."
                sp "Hehe."
                show sp neutral with dissolve
                sp "Meet me at the equipment storage room."

            hide screen DesireUI
            jump sp_basket_sex
            
        "Have Sex [dStartDis]([sp.desire]/80)[dEnd] [clockEmoji] #dis" if sp.affection>=9 and unlock_desire and sp.desire<80:
            pass
        "Never mind":
            pt "Actually, I need to do something first."
            show sp surprised with dissolve
            sp "Oh, ok!"
            hide screen DesireUI
            jump sports_center

label sp_choice_fastfood:
    if(unlock_desire and sp.affection>=9):
            show screen DesireUI("sp")
    sp "Hi there!"
    menu:
        "Spend time with [sp.name] [clockEmoji]":                
            show cut sp_work_3 with dissolve
            sp "Oh, you're gonna wait for me today too?"
            scene black with dissolve
            show cut sp_help_3 with dissolve
            "You wait for [sp.name] and help her close the store."
            pt "Her ass!"
            if(has_pic("pic sp_work") == False):
                pt "If I'm fast I can take a picture with my phone..."
                pt "Should I take a picture?"
                menu:
                    "Yes":
                        $unlock_pic("pic sp_work")
                        play sound s_pic                        
                        hide black
                        show black
                        show pic sp_work with pic_flash
                        pause
                        pt "Yes!"
                        pt "Looks like she didn't notice it."
                        pt "Now I need to act natural."
                    "No":
                        pt "Better not risk it."
            scene bg town_night with dissolve
            show bg at blurTransform
            show sp work c happy with dissolve
            "You walk around town and chat with [sp.name] until it's time for you both to go home."
            $add_desire("sp",5)
            scene black with dissolve
            $pass_time(1)
            jump main_map

        #WORK SEX
        "Ask for Sex [dStart]([sp.desire]/80)[dEnd] [clockEmoji]" if sp.affection>=9 and unlock_desire and sp.desire>=80:
            p "Hey [sp.name], I was thinking..."
            p "When is your next break?"
            show cut sp_work_2 with dissolve
            sp "In a couple of minutes, actually."
            show cut sp_work_3 with dissolve
            sp "Why you ask?"
            play music m_sexy
            p "Maybe we could go for a quickie."
            $ has_seen = has_seen_scene("sp_work_sex")
            if(has_seen == False):
                sp "Oh- You mean-"
                show cut sp_work_4 with dissolve
                sp "That's a bit risky, isn't it?"
                sp "But sure- Meet me in the back in a few minutes."
            else:
                sp "Oh- Again!?"
                show cut sp_work_4 with dissolve
                sp "You really liked it last time, didn't you?"
                p "How could I not?"
                sp "Hehe. Meet me in the back then!"

            hide screen DesireUI
            jump sp_work_sex
            
        "Ask for Sex [dStartDis]([sp.desire]/80)[dEnd] [clockEmoji] #dis" if sp.affection>=9 and unlock_desire and sp.desire<80:
            pass


        #BEHIND THE COUNTER
        "Sex Behind the Counter [dStart]([sp.desire]/100)[dEnd] [clockEmoji]" if sp.affection>=9 and unlock_desire and sp.desire>=100:
            p "Hey [sp.name], I had an idea."
            $ has_seen = has_seen_scene("sp_counter_sex")
            if(has_seen == False):
                sp "Hm? What do you mean."
                play music m_sexy
                p "Let's have sex."
                p "Right here, right now."
                show cut sp_counter_sex_01 with vpunch
                sp "WHHATT-!?"
                sp "Wait- no no no no no, there's clients here!"
                sp "Are you crazy?"
                show cut sp_counter_sex_02 with dissolve
                sp "... but if you can wait until it's closing time..."
                pt "Oh damn! Seems like [sp.name] is into it!"
                pt "I should've expected this from her..."
                p "Okay- Let's wait."
                p "This is gonna be hot."
                sp "I bet it will [heartEmoji]"
            else:
                play music m_sexy
                show cut sp_counter_sex_02 with dissolve
                sp "So, sex, right?"
                p "You read my mind."
                sp "Hehehe, I know you [heartEmoji]"
                sp "Just wait until everyone leaves."


            hide screen DesireUI
            jump sp_counter_sex
            
        "Sex Behind the Counter [dStartDis]([sp.desire]/100)[dEnd] [clockEmoji] #dis" if sp.affection>=9 and unlock_desire and sp.desire<100:
            pass

        "Never mind":
            pt "Actually, I need to do something first."
            sp "Ok!"
            hide screen DesireUI
            jump shopping_district

label sp_choice_park:
    if(unlock_desire and sp.affection>=9):
        show screen DesireUI("sp")
    play music m_calm_2
    menu:
        "Spend time with [sp.name] [clockEmoji]":
            scene black with dissolve
            "You spend the rest of the morning with [sp.name]"
            scene bg park_day with dissolve
            show bg at blurTransform
            show sp casual c surprised with dissolve
            $add_desire("sp",5)
            sp "Oh, it's almost time already!"
            show sp neutral with dissolve
            sp "I should be going then."
            p "Yeah, I should get going too." 
            scene black with dissolve
            "You eventually leave the park."
            $pass_time(1)
            jump main_map
        "Never mind":
            pt "Actually, I need to do something first."
            show sp surprised with dissolve
            sp "Ok!"
            hide screen DesireUI
            jump main_map

label sp_choices_locker_call:

    scene black with dissolve
    "You text [sp.name] and tell her to meet you in the locker room."

    if(unlock_desire and sp.affection>=9):
            show screen DesireUI("sp")
            
    show bg locker_boy at blurTransform
    show sp uniform c happy
    with dissolve

    sp "Hey man!"
    show sp neutral with dissolve
    sp "What's up?"

    menu sp_locker_call_menu:
        ## LOCKER SEX

        "Ask about the other girls" if (sp.affection>=4 and talk_other_girls_sp==False):
            hide screen DesireUI
            jump sp_other_girls

        "Have Sex [dStart]([sp.desire]/80)[dEnd] [clockEmoji]" if sp.affection>=10 and unlock_desire and sp.desire>=80:
            p "Let's have sex."
            show sp surprised with dissolve
            sp "Oh, so that's what you meant!"
            play music m_sexy
            show cut sp_locker_sex_prep with dissolve
            sp "Should have said that sooner."
            hide screen DesireUI
            if(timeOfDay=="morning"):
                $pass_time(1)
            jump sp_locker_sex
            
        "Have Sex [dStartDis]([sp.desire]/80)[dEnd] [clockEmoji] #dis" if sp.affection>=10 and unlock_desire and sp.desire<80:
            pass

        "Threesome [dStart]([sp.desire]/100)[dEnd] [clockEmoji]" if sp.affection>=10 and unlock_desire and sp.desire>=100 and talk_other_girls_sp==True:
                pt "With who?"

                menu:
                    #VIOLET
                    "[pr.name] [dStart]{size=19}[heartEmoji]{/size} [pr.desire]/100[dEnd]" if talk_other_girls_pr == True and pr.desire>=100:
                        $ has_seen = has_seen_scene("pr_sp_threesome")
                        p "So..."
                        p "What do you think of a threesome with [pr.name]?"
                        if(has_seen==False):
                            show sp surprised with vpunch
                            sp "Oh, that's a good idea!"
                            sp "I dunno if [pr.name] is gonna want it though."
                            p "I'm sure she's gonna like it."
                            p "She's shy, but there's a lewd side to her."
                            show sp happy with dissolve
                            sp "Oh, I wanna see that!"                            
                            scene black with dissolve
                        else:
                            show sp surprised with dissolve
                            sp "Oh, again?"
                            show sp happy with dissolve
                            sp "Sure!"
                            sp "It was so fucking hot last time!"
                            scene black with dissolve
                        hide screen DesireUI
                        if(timeOfDay=="morning"):
                            $ pass_time(1)
                        jump pr_sp_threesome
                    "[pr.name] [dStartDis]{size=19}[heartEmoji]{/size} [pr.desire]/100[dEnd] #dis" if talk_other_girls_pr == True and pr.desire<100:
                        pass

                    #MOLLY
                    "[ot.name] [dStart]{size=19}[heartEmoji]{/size} [ot.desire]/100[dEnd]" if talk_other_girls_ot == True and ot.desire>=100:
                        $ has_seen = has_seen_scene("ot_sp_threesome")
                        p "So..."
                        p "What do you think of a threesome with [ot.name]?"
                        if(has_seen==False):
                            show sp happy with vpunch
                            sp "Heck yea!"
                            sp "It's gonna be so hot!"
                            pt "Oh, she's more into it than I thought."
                            show sp neutral with dissolve
                            sp "[ot.name] is so cute- and those big boobs of her~"
                            show sp happy with dissolve
                            sp "Hehe~ It's gonna be so fun!"
                            pt "Well, I'm glad she's excited."
                        else:
                            show sp surprised with dissolve
                            sp "Oh, again?"
                            show sp happy with dissolve
                            sp "Yeah!"
                            sp "It was so good last time!"
                            scene black with dissolve
                        hide screen DesireUI
                        if(timeOfDay=="morning"):
                            $ pass_time(1)
                        jump ot_sp_threesome
                    "[ot.name] [dStartDis]{size=19}[heartEmoji]{/size} [ot.desire]/100[dEnd] #dis" if talk_other_girls_ot == True and ot.desire<100:
                        pass
                    

                    #LILY
                    "[sh.name] [dStart]{size=19}[heartEmoji]{/size} [sh.desire]/100[dEnd]" if talk_other_girls_sh == True and sh.desire>=100:
                        $ has_seen = has_seen_scene("sp_sh_threesome")
                        p "So..."
                        p "What do you think of a threesome with [sh.name]?"
                        if(has_seen==False):
                            show sp surprised with vpunch
                            sp "Oh, that's a good idea!"
                            sp "I dunno if [sh.name] is gonna like it tho."
                            p "Don't worry about it, I think she'll be up for it."
                            show sp happy with vpunch
                            sp "Hehe, if you say so."
                            show sp neutral with dissolve
                            sp "So, should I call her or you'll do it?"
                            p "Leave it to me."
                            show sp happy with dissolve
                            sp "Okay~"
                            
                            scene black with dissolve
                        else:
                            show sp surprised with dissolve
                            sp "Oh, again?"
                            p "Yeah, why not?"
                            show sp neutral with dissolve
                            sp "You really don't get tired of us, do you?"
                            p "How could I? You two are perfect."
                            show sp happy with dissolve
                            sp "Hehe, hard to argue with that."
                            p "Let me call her..."
                            scene black with dissolve
                        hide screen DesireUI
                        if(timeOfDay=="morning"):
                            $ pass_time(1)
                        jump sp_sh_threesome
                    "[sh.name] [dStartDis]{size=19}[heartEmoji]{/size} [sh.desire]/100[dEnd] #dis" if talk_other_girls_sh == True and sh.desire<100:
                        pass

                    #ELIZABETH
                    "[oj.name] [dStart]{size=19}[heartEmoji]{/size} [oj.desire]/100[dEnd]" if talk_other_girls_oj == True and oj.desire>=100:
                        $ has_seen = has_seen_scene("sp_oj_threesome")
                        p "So..."
                        p "What do you think of a threesome with [oj.name]?"
                        if(has_seen==False):
                            show sp surprised with dissolve
                            sp "Oh, that would be fun!"
                            show sp happy with dissolve
                            sp "[oj.name] is really hot!"
                            show sp neutral with dissolve
                            sp "I'm in!"
                            pt "Huh, that was easy."
                            p "Okay, I'll be calling her then..."
                            scene black with dissolve
                        else:

                            show sp happy with dissolve
                            sp "That would be great!"
                            sp "I had a lot of fun last time hehe"
                            p "You sure had."
                            p "So, let me call [oj.name]..."
                            scene black with dissolve
                        hide screen DesireUI
                        if(timeOfDay=="morning"):
                            $ pass_time(1)
                        jump sp_oj_threesome
                    "[oj.name] [dStartDis]{size=19}[heartEmoji]{/size} [oj.desire]/100[dEnd] #dis" if talk_other_girls_oj == True and oj.desire<100:
                        pass

                    
                    "Never mind":
                        jump sp_locker_call_menu

        "Threesome [dStartDis]([sp.desire]/100)[dEnd] [clockEmoji] #dis" if sp.affection>=10 and unlock_desire and sp.desire<100 and talk_other_girls_sp==True:
            pass


        "Never mind":
            p "Actually, I need to do something first."
            show sp happy with dissolve
            sp "Hahaha, nice joke."
            p "..."
            show sp surprised with dissolve
            sp "Wait, you aren't joking?"
            show sp angry with dissolve
            sp "Man, that's not funny."
            hide screen DesireUI
            scene black with dissolve
            scene bg locker_boy with dissolve
            "[sp.name] leaves the locker."
            jump locker_choice_menu

label sp_choice_room:
    if(unlock_desire and sp.affection>=9):
        show screen DesireUI("sp")
    play music m_calm_2

    if(sp.desire>=90):
        show sp c horny with dissolve
        sp "So..."
        sp "What do you wanna do?"
    else:
        show sp c happy with dissolve
        sp "So, now what?"

    menu sp_choice_room_menu:


        "Spend the rest of the day with [sp.name] [clockEmoji]" if(timeOfDay=='morning' or timeOfDay=='noon' or timeOfDay=='evening'):
            show sp happy with dissolve
            sp "I'm so happy you're here [heartEmoji]"

            while (timeOfDay != "midnight"):
                $ pass_time(1)
            scene black with dissolve
            "You spend the rest of the day with [sp.name]."
            "At some point, night falls."
            $ sp_current_outfit = "pajama"
            scene bg sp_room_night at blurTransform with dissolve
            show sp pajama c happy with dissolve
            sp "Today was so much fun!"
            $ add_desire("sp",10)
            jump sp_choice_room

        "Sleep with [sp.name] [clockEmoji]" if(timeOfDay=='midnight' or timeOfDay=='night'):

            if(sp.desire>=90):
                show sp c sad with dissolve
                sp "Eh? Just that?"
                sp "Well... it's okay then."
                show sp neutral with dissolve
                sp "Just spending time with you is enough."
            else:
                show sp c happy with dissolve
                sp "Hehe."
            $ add_desire("sp",5)
            jump sp_home_sleep

        "Have Sex [dStart]([sp.desire]/70)[dEnd] [clockEmoji]" if sp.affection>=10 and unlock_desire and sp.desire>=70 and sp_current_outfit!='casual':
            hide screen DesireUI
            if(sp.desire>=90):
                sp "Hehe... That's what I'm talking about!"
            else:
                show sp happy with dissolve
                sp "Ha! You don't lose a single opportunity, don't you?"
                show sp horny with dissolve
                sp "I like that."

            
            if(sp_current_outfit=="pajama"):
                jump sp_home_pajama
            elif(sp_current_outfit=="bikini"):
                jump sp_home_bikini
            else:
                show cut dv_tent_1 with dissolve
                dv "This outfit has no sex scene yet."
                dv "Check back on future updates."
                hide cut with dissolve
                jump sp_choice_room_menu
            
        "Have Sex [dStartDis]([sp.desire]/70)[dEnd] [clockEmoji] #dis" if sp.affection>=10 and unlock_desire and sp.desire<70 and sp_current_outfit!='casual':
            pass


        "Ask her to wear something else [clothesEmoji]":
            p "Hey [sp.name]."
            p "Could you wear something else?"
            show sp neutral with dissolve
            sp "What do you mean?"
            menu:
                "Casual Outfit" if sp_current_outfit!='casual':
                    p "Why don't you wear your usual clothes?"
                    show sp surprised with dissolve
                    sp "Oh? My usual clothes?"
                    sp "Why?"
                    p "I like them."
                    sp "Well, okay..."
                    $ sp_current_outfit = "casual"
                    hide sp with dissolve
                    "[sp.name] goes to change her clothes."
                    show sp casual f blush with dissolve
                    sp "T-there..."
                    sp "It's embarrassing if you ask for it, y'know!?"
                    jump sp_choice_room

                "Bikini" if sp_current_outfit!='bikini':
                    p "Why don't you wear your bikini?"
                    show sp horny with dissolve
                    sp "Hehe, so you have a thing with bikinis?"
                    p "W-well, I think they're pretty hot..."
                    show sp happy with dissolve
                    sp "Same!"
                    show sp neutral with dissolve
                    sp "Just a sec."
                    $ sp_current_outfit = "bikini"
                    hide sp with dissolve
                    "[sp.name] goes to change her clothes."
                    show sp bikini f happy with dissolve
                    sp "There!"
                    show sp c neutral with dissolve
                    sp "It still feels a bit weird wearing them indoors hahaha."
                    jump sp_choice_room

                "Pajama" if sp_current_outfit!='pajama':
                    p "Could you wear your pajamas?"
                    if(timeOfDay=="night" or timeOfDay=="midnight"):
                        show sp horny with dissolve
                        sp "Hehe... you just wanna see me in my panties again, don't ya?"
                        p "You got me..."
                        sp "Hehe, nice. Wait here."
                        $ sp_current_outfit = "pajama"
                        hide sp with dissolve
                        "[sp.name] goes to change her clothes."
                        show sp f pajama happy with dissolve
                        sp "There we go!"
                        show sp c neutral with dissolve
                        sp "Happy now?"
                        p "You bet I am!"
                        jump sp_choice_room
                    else:
                        show sp happy with dissolve
                        sp "Silly [p.name]!"
                        sp "Pajamas are for nighttime, it's still day!"
                        p "Oh- O-okay..."
                        jump sp_choice_room
                
                "Never mind":
                    jump sp_choice_room_menu

## TEMPLATES
label sp_empty_scene:
    $sceneAffection = 0

    if(sp.affection==sceneAffection):
        $increase_affection("sp",1)
        $pass_time(1)
        jump main_map
    elif(sp.affection>sceneAffection):
        if(unlock_desire and sp.affection>= 9):
            show screen DesireUI("sp")
        menu:
            "Spend time with [sp.name] [clockEmoji]":
                $add_desire("sp",5)
                $pass_time(1)
            "Never mind":
                pt "Actually, I need to do something first."
                hide screen DesireUI
    else:
        "You weren't really supposed to get here"
    
    jump main_map
