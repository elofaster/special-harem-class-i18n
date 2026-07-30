
label ot_break_talk:
    if(ot.affection==-1 and getting_to_know_the_girls==True):
        scene bg rooftop_evening with dissolve
        p "Oh, hey [ot.name]!"
        show bg at blurTransform
        show ot uniform f surprised with dissolve
        ot "Oh!"
        show ot neutral with dissolve
        ot "Hi [p.name]!"
        ot "One second, I'm just finishing this fight."
        "She seems to be playing a turn-based game with some heroic characters"
        p "Is that one of those gacha games?"
        show ot c surprised with dissolve
        play music m_funky
        ot "Oh, it is! Have you heard of Destiny/Great Mission?"
        p "I have! So it's this game huh?"
        show ot happy with dissolve
        ot "Yeah, it's really fun! I've been playing for years now."        
        show ot neutral with dissolve
        ot "Finally got the SSR I wanted these days."  
        show ot happy with dissolve
        ot "And in time for the event too, now I have more gems for whatever they release next!"
        show ot neutral with dissolve
        ot "And with her, my team composition got so much better!"
        show ot happy with dissolve
        ot "Still not meta, but who cares right?"
        show ot serious with dissolve
        ot "The fun is playing with you favorites! Why would you roll for a character based on a tier list?"
        show ot angry with dissolve
        ot "I mean, first of all..."
        stop music
        show ot blush with dissolve
        ot "..."
        show ot sad with dissolve
        ot "Sorry, I talk too much."
        show ot blush with dissolve
        ot "You probably don't even care about this stuff."        
        show ot sad with dissolve
        ot "I mean, why would you? You seem like a popular guy, why would you like something so silly..."
        pt "Oh wow, she looks quite sad all of a sudden."
        menu:
            "Cheer her up":
                p "Oh, I actually really like this game's characters!"
                p "I see fan art of them around the internet all the time, but I haven't played the game myself."
                p "I might try it out one of those days!"        
        show ot happy with dissolve
        play music m_calm_1
        ot "Really? I- I was not bothering you?"
        menu:
            "It was cute":
                p "No, not at all!"
                p "It was kinda cute you geeking out like that!"
                show ot blush with dissolve
                ot "Oh, is that so..."
        p "They're making a manga based on this game, right?"
        show ot serious with dissolve
        ot "It's not a manga, it's a light novel!"
        show ot happy with dissolve
        ot "They should be releasing a new volume at any moment now."
        show ot neutral with dissolve
        ot "I'm kinda obsessed with this stuff..."
        show ot surprised with dissolve
        ot "The girl in the bookstore already calls me by name!"
        p "That's the bookstore by the Shopping District?"
        show ot happy with dissolve
        ot "Oh, yes! They have a bunch of manga and novels and such."
        ot "I go there basically everyday!"
        p "I think I've been there, but I haven't actually bought anything there."
        p "Maybe next time I'll bump into you?"        
        show ot blush with dissolve
        ot "Oh... I mean..."    
        show ot happy with dissolve
        ot "If you do I'll recommend you some cool manga!"
            
        "You keep talking until the break is over."
        show ot surprised with dissolve
        ot "Oh, class should be resuming right now!"
        show ot blush with dissolve
        ot "I didn't even see the time passing!"
        show ot f serious with dissolve
        ot "Let's go!"       
        hide ot with dissolve
        $ increase_affection("ot",1,"Unlocked "+ot.name+"\'s status screen!")
        "You now know each other a bit better."
        scene black with dissolve
        "You both go back to class."
    elif(ot.affection>=0 and getting_to_know_the_girls==True):
        "I still haven't talked with all the other girls, I should focus on them first."
        jump hallway
    else:        
        scene bg rooftop_evening with dissolve
        show bg at blurTransform
        show ot uniform f neutral with dissolve
        jump ot_choice_rooftop

    if(got_changed==False):
        "You got changed quickly and went to class"
        $got_changed =True
    jump class

label ot_shower_tj:

    $start_replay()
    $playIfNotPlaying(m_sexy)
        
    image cut ot_shower_tj_1 = Movie(play="cut ot_shower_tj_1.webm")
    image cut ot_shower_tj_2 = Movie(play="cut ot_shower_tj_2.webm")
    image cut ot_shower_tj_3 = Movie(play="cut ot_shower_tj_3.webm")
    image cut ot_shower_tj_4 = Movie(play="cut ot_shower_tj_4.webm")
    
    image cut ot_shower_tj_6 = Movie(play="cut ot_shower_tj_6.webm")

    scene black with dissolve
    "You and [ot.name] sneak into the showers."
    ot "Okay, let's do this quick."
    "She lowers her swimsuit, exposing her beautiful boobs."
    ot "Get down, let me do this..."
    show cut ot_shower_tj_1 with dissolve
    pt "[ot.name]'s breasts..."
    pt "I'll never get tired of her tit jobs."
    pt "The way the water runs through her body..."
    pt "It makes me go rock hard!"
    ot "I'll start moving, okay?"
    p "Yeah!"
    show cut ot_shower_tj_2 with dissolve
    "[ot.name] squeezes your cock with her breasts."
    pt "Her breasts are so soft..."
    ot "Does it feel good?"
    p "Yeah, it feels amazing!"
    ot "T-That's good then!"
    show cut ot_shower_tj_3 with dissolve
    "She tightens her breasts around you cock."
    pt "Fuck, this feels great!"
    pt "The water makes it feel even better!"
    ot "Your cock... It's getting really hot..."
    ot "Um... I'm starting to get wet too..."
    ot "Should I go faster?"
    p "Yeah."
    show cut ot_shower_tj_4 with dissolve
    "[ot.name] squeezes faster and faster."
    pt "Fuck!"
    "The sound of her breasts against your cock echo through the shower stall."
    ot "It's getting even hotter and harder..."
    ot "You're about to cum, right?"
    p "Y-Yeah, if you keep this up I will..."
    ot "Mmhhhmm- I wanna see you cum..."
    show cut ot_shower_tj_6 with dissolve
    p "F-fuck! At this rate I will-"
    ot "Go ahead! I-I wanna-"
    ot "I want you cum all over me!"
    pt "Fuck, I can't resist-"
    show cut ot_shower_tj_7 with cum1
    show cut ot_shower_tj_7 with cum2
    show cut ot_shower_tj_8 with cum3
    "Cum splashes all over [ot.name]'s face and chest."
    ot "Mmhhmm... All that cum..."
    ot "T-that's so hot..."
    p "Fuck, that felt amazing!"
    ot "Hehe."
    ot "I'm glad we're already in the shower."
    scene black with dissolve
    "You and [ot.name] clean yourselves up."
    "You two quietly leave the showers."

    scene bg swimming_pool with dissolve
    show bg at blurTransform
    show ot swim c neutral with dissolve
    ot "T-that was... hot."
    $ add_desire("ot",15)           
    p "I'm glad you think that too."
    scene black with dissolve
    "Eventually you and [ot.name] go your separate ways."


    window hide
    $ renpy.end_replay()
    $ unlock_scene("ot_shower_tj")
    $ unlock_achievement("a_ot_shower_tj")
    $ pass_time(1)
    jump main_map

label ot_bookstore_talk:
    $sceneAffection = 1
    stop music fadeout 1.0
    scene bg bookstore with dissolve
    p "Hey [ot.name]!"
    show bg at blurTransform
    show ot casual f surprised with dissolve
    ot "Oh, it's [p.name]!"
    if(ot.affection==sceneAffection):
        play music m_happy
        show ot happy with dissolve
        ot "So you've came here too!"
        p "I was passing by and saw the bookstore, figured you might be here."
        p "So, how are you doing?"
        show ot c happy with dissolve
        ot "Oh, I'm doing great!"
        show ot neutral with dissolve
        ot "Today is the release of a new manga I was waiting for..."
        p "That's great! What manga is it?"
        show ot c serious with dissolve
        pt "The name is 'I'm Sorry, I Reincarnated as a Kobold!'."
        show ot happy with dissolve
        ot "Have you heard of it?"
        p "Hm, I don't think so..."
        show ot surprised with dissolve
        ot "It's amazing! I've already read it online, so I know all the details."
        show ot happy with dissolve
        ot "See, it's a subversion of isekai!"
        show ot serious with dissolve
        ot "Of course the main character still gets hit by a truck, so it makes you think it's gonna be the regular deal."        
        show ot neutral with dissolve
        ot "But no! The protagonist turns into a kobold, and is reeeeeally weak."        
        show ot happy with dissolve
        ot "So he doesn't want to fight, and it ends up becoming more of a comedy slice of life."        
        show ot serious with dissolve
        ot "It's genius! I don't like the author's other manga, but this one is really interesting!"
        show ot happy with dissolve
        ot "I think she is really overrated, ever since she released 'Axe Battle Online', but this one seems really good!"
        pt "There she goes again!"
        pt "It's cute the way she gets excited about this stuff."
        pt "Even though this time I don't really know what she's talking about."
        p "Well, seems fun! I'm glad you found something you liked."
        show ot serious with dissolve
        ot "That reminds me!"
        show ot happy with dissolve
        ot "I told you I'd give you a recommendation!"
        show ot neutral with dissolve
        ot "So, anime or manga?"
        p "Well..."
        menu:
            "Anime":
                $ot_anime_or_manga = "anime"
                p "I prefer anime."
                p "I don't read all that much, to be honest."
                stop music
                pause 3
                show ot serious with dissolve
                play music m_tense_2
                ot "Dubs or subs?"
                pt "Why do I suddenly feel some hostility?"
                menu:
                    "Subtitled anime":
                        p "Subs, of course!"
                        p "I can't stand the dubs, they change too much stuff!"
                        play music m_calm_2
                        show ot surprised with dissolve
                        ot "Oh, that's a relief."
                    "Dubbed anime":
                        p "I actually like the dubs..."
                        p "It's easier to sit down and relax without having to read subtitles."
                        show ot angry with dissolve
                        ot "Eeeehhh? Seriously?"
                        pt "Oof, she didn't like that at all."
                        p "... is it this bad?"
                        show ot serious with dissolve
                        ot "Hmpf. Maybe you can still be saved."
                        pt "She's suddenly really serious about this."
            "Manga":
                $ot_anime_or_manga = "manga"
                show ot surprised with dissolve
                ot "Oh, that's great!"
                show ot happy with dissolve
                ot "I prefer manga too, It's just better in every way!"
                show ot neutral with dissolve
                ot "And easier to read when I'm outside as well."
                show ot serious with dissolve
                ot "And you don't have to deal with the anime changing stuff!"
                show ot angry with dissolve
                ot "I hate it so much when that happens!"
                pt "I can tell she's very passionate about this."
        $playIfNotPlaying(m_calm_2)
        show ot neutral with dissolve    
        ot "Ok, moving on..."
        ot "What genre do you prefer?"
        p "Hm..."
        menu:
            "Action":
                p "I'm more into action, something with cool fight scenes."
                show ot serious with dissolve
                ot "Hm... I see..."
                show ot neutral with dissolve
                ot "So I think you'll like 'Half-Copper Sorceress'!"
                show ot happy with dissolve
                ot "It's about two sisters that did some forbidden magic and lost part of their bodies."
                show ot angry with dissolve
                ot "Then they discover a conspiracy, and fight the bad guys."
                show ot neutral with dissolve
                ot "It's a great [ot_anime_or_manga]!"

            "Romance":
                p "I actually like [ot_anime_or_manga] with romance."
                show ot serious with dissolve
                ot "Hm... I see..."
                show ot neutral with dissolve
                ot "So I think you'll like 'Momotaro-sama, Love is Peachy'!"
                show ot serious with dissolve
                ot "It's about two students that like each other, but are too ashamed to say it!"
                show ot happy with dissolve
                ot "It sounds cliche, but the characters are all great, and it's pretty funny too!"
                show ot neutral with dissolve
                ot "It's a great [ot_anime_or_manga]!"
        
        p "Well, it sounds interesting."
        p "If it's your recommendation I'll surely check it out!"
        show ot happy with dissolve
        ot "Hehe, I'm happy you're interested."
        show ot neutral with dissolve
        ot "I actually don't have someone to talk about this... you know, in person."
        show ot happy with dissolve
        ot "So I'm really glad to have you [p.name]!"
        pt "D-did my heart just skip a beat?"
        pt "I guess I'm starting to really like [ot.name]."
        scene black with dissolve
        "You spend the rest of the morning with [ot.name]."
        scene bg bookstore with dissolve
        show bg at blurTransform
        show ot casual c surprised with dissolve
        ot "Oh, look at the time!"
        show ot sad with dissolve
        ot "We need to get ready for class already!"
        show ot serious with dissolve
        ot "Come on, let's go!"
        scene black with dissolve
        "You leave the bookstore with [ot.name]."
        $increase_affection("ot",1)
        $pass_time(1)
        "You're closer to [ot.name]!"
        jump main_map
    elif(ot.affection>sceneAffection):
        jump ot_choice_bookstore
    else:
        "You weren't really supposed to get here"
    
    jump shopping_district

label ot_streaming:
    scene black with dissolve
    "You turn on your computer and start browsing."
    pt "There's probably some interesting people streaming o Tw*ch..."
    "As you look for streams, you see something familiar with less than 10 viewers."
    show cut ot_streaming with dissolve
    ot "Hey guys! Tonight I'm streaming this game..."
    pt "Oh, it's [ot.name]."
    pt "She's playing some multiplayer game."
    pt "There's not a lot of people watching, but she seems to be having fun."
    pt "What should I do?"
    menu:
        "Keep watching":
            show cut ot_streaming_closer with dissolve
            pt "I'm sure it's not intentional, but she keeps her boobs in frame."
            pt "She's not wearing anything revealing, but it's somehow attracting anyway."
            show cut ot_streaming_closer_2 with dissolve
            pt "Those big boobs of her."
            pt "The school uniform don't show too much, but in clothes like this I can see how big they are!"
            show cut ot_streaming with dissolve
            if(ot.affection>=0):
                stop music fadeout 1.0
                pt "Maybe I should talk to her."
                jump ot_streaming_talk

            else:
                pt "I don't think I should interact in chat, it might be awkward."
                pt "Glad she's having fun though."
        "Talk in chat" if ot.affection>=4:
            pt "Maybe I should talk to her."
            jump ot_streaming_talk
        "Go back":
            pt "Well, that's that then."
            pt "I'll look for something else to watch."
    
    $pass_time(1)
    jump my_room

label ot_streaming_talk:
    $sceneAffection = 0

    if(ot.affection==sceneAffection):
        pt "Well... there's basically no one in chat."
        pt "I should interact with her."
        "You enter the chat."
        p "Hey [ot.name]!"
        play music m_happy
        show cut ot_streaming_happy with dissolve
        ot "Hi [p.name]69420, welcome to the stream!"
        pt "Oof, I forgot I had this silly username here."
        ot "How are you? I was just about to play another match!"
        p "I'm fine! You seem to be having a lot of fun though!"
        pt "She doesn't seem to recognize me."
        menu:
            "Tell her it's you":
                p "Oh, it's [p.name] from the course, by the way."
        stop music fadeout 1
        show cut ot_streaming_serious with dissolve
        ot "[p.name] from the course?"
        pause 2
        play music m_funky
        show cut ot_streaming_surprised with vpunch
        ot "EEEEEEHHHHHHHHH!!?"
        ot "H-h-h-how... I mean..."
        ot "Oh my... I'm a mess..."
        ot "S-since when do you watch my s-stream?"
        pt "She's so cute panicking like that!"
        p "I just found you randomly some time ago."
        ot "That's..."
        stop music fadeout 1
        show cut ot_streaming_serious with dissolve
        ot "I feel so..."
        ot "If I'd known you could be watching I would..."
        ot "Sorry for being so silly."
        pt "[ot.name] is really insecure about herself."
        pt "This is the same thing that happened in the rooftop."
        menu:
            "Cheer her up again":
                p "What are you talking about?"
        p "This rocks!"
        p "You're so cute sitting there all gamer-like."
        p "No need to be ashamed!"
        play music m_funky
        show cut ot_streaming_surprised with dissolve
        ot "Are you sure?"
        ot "You don't think I'm ridiculous?"
        p "Of course not! Why would I think that!?"
        p "All I know is that you're really cute and cool and fun to hang out with!"
        show cut ot_streaming with dissolve
        ot "T-thanks!"
        ot "T-that means a lot, really."
        ot "I think you're cool and fun to be around too..."
        show cut ot_streaming_serious with dissolve
        ot "You're sure you don't find this silly?"
        p "I'm 100\% sure!"
        show cut ot_streaming_happy with dissolve
        ot "Ok! If you say so!"
        show cut ot_streaming with dissolve
        ot "Then I'll go back to playing while we chat!"
        ot "I'm trying to get better at this game, but I'm still a bit of a noob."
        scene black with dissolve
        "[ot.name] keeps playing games while chatting with you."
        show cut ot_streaming with dissolve
        ot "I think that's it for tonight!"
        ot "Thanks everyone that watched the stream! I'll be back at the same time tomorrow!"
        p "Until next time!"
        scene black with dissolve
        pt "That went well!"
        pt "Once [ot.name] gets over her insecurity she changes completely."
        pt "She's a really fun and cute girl."
        pt "I wonder if I should meet her in person outside of the course."
        $increase_affection("ot",1)
        "You and [ot.name] got closer!"
        $pass_time(1)
        jump my_room
    elif(ot.affection>sceneAffection):
        jump ot_choice_streaming
    else:
        "You weren't really supposed to get here"
    
    jump my_room

label ot_swimming:
    scene cut ot_pool_1 with dissolve
    pt "Oh, someone's there!"
    pt "I think it's [ot.name]!"
    pt "What should I do?"
    menu:
        "Take a closer look":
            scene cut ot_pool_2 with dissolve
            pt "Wow, [ot.name] looks really good in a swimsuit."
            pt "Look at her boobs!"
            scene cut ot_pool_3 with dissolve
            pt "Oh, looks like she's getting ready to dive in."
            pt "She looks cute with the cap and the glasses."
            play sound s_splash_bg
            scene cut ot_pool_4 with hpunch
            "She jumps into the water."
            pt "She seems to be quite a good swimmer."
            pt "That's a bit unexpected, actually."
            pt "Oh, she's coming back."
            play sound s_splash_sm
            scene cut ot_pool_5 with dissolve
            pt "Wow, look at her ass!"
            pt "[ot.name] sure has an amazing body."
            pt "And the swimsuit helps a lot too."
            scene cut ot_pool_1 with dissolve
            pt "Looks like she's done."
            if(has_pic("pic ot_swim") == False):
                pt "If I'm fast I can take a picture with my phone..."
                pt "Should I take a picture?"
                menu:
                    "Yes":
                        $unlock_pic("pic ot_swim")
                        play sound s_pic                        
                        hide black
                        show black
                        show pic ot_swim with pic_flash
                        pause
                        pt "Yes!"
                        pt "Looks like she didn't notice it."
                        pt "Now I need to act natural."                    
                        scene cut ot_pool_1 with dissolve
                    "No":
                        pt "Better not risk it."

            if(ot.affection>=2):                
                pt "Let's go talk to her."
                jump ot_swimming_talk
            else:                
                pt "Let's go back."
                $pass_time(1)
                jump sports_center
        "Just talk to her" if ot.affection>=4:
            pt "Let's go talk to her."
            jump ot_swimming_talk
        "Go back":
            pt "Well, maybe next time."
            pt "Let's go back."
            jump sports_center

label ot_swimming_talk:
    
    $sceneAffection = 2
    scene bg swimming_pool with dissolve
    p "Hey [ot.name]!"
    show bg at blurTransform
    if(ot.affection==sceneAffection):
        play music m_happy
        show ot swim f surprised with dissolve
        ot "[p.name]!?"
        show ot blush with dissolve
        ot "What are you doing here?"
        p "I was just wandering around, and happened to see you in the pool."
        p "I didn't know you were a such a good swimmer!"
        show ot c neutral with dissolve
        ot "Oh, t-thanks!"
        show cut ot_boobs_wet with dissolve
        "As she comes closer, you notice her big breasts, still wet from the pool."
        pt "Oh god, she's too close. I have to be careful, or else I might get a boner."
        show ot blush
        hide cut with dissolve
        ot "I-is everything alright?"
        p "Oh, y-yes! Great, even!"
        p "A-and you, how are you? I wasn't expecting to see you here."
        show ot happy with dissolve
        ot "I'm good too!"
        show ot neutral with dissolve
        ot "I actually practice swimming here every weekend."
        show ot happy with dissolve
        ot "I'm getting better by the day!"
        show ot neutral with dissolve
        ot "Are you planning on taking swimming lessons?"
        p "Oh, no no."
        p "I just get bored in the weekends, so I wander around town."
        p "I come to the sports center from time to time, and this time I just happened to bump into you."
        show ot serious with dissolve
        ot "In that case you should be practicing some sport!"
        show ot neutral with dissolve
        ot "Since you already come here from time to time, that is."
        p "Can't say the thought hasn't crossed my mind, honestly..."
        p "But I was expecting to get called out by [sp.name], not by you."
        show ot happy with dissolve
        ot "Haha, just because I'm a nerd it doesn't mean I don't take care of myself."
        show ot serious with dissolve
        ot "Even if I barely get out of the house, I still gotta be in shape!"
        show ot neutral with dissolve
        ot "Even if all the fat ends up going to my..."
        stop music
        show ot blush with dissolve
        pause 1
        p "To your...?"
        play music m_funky
        show ot angry with vpunch
        ot "N-nothing! I wasn't supposed to say it out loud!"
        menu:
            "Tease her":
                p "...to you boobs? Is that what you were saying?"
                show ot serious with vpunch
                ot "YES! TO MY BOOBS!"
                show ot angry with vpunch
                ot "ARE YOU HAPPY!?"
                p "Hahhahaha, you're too cute for this world [ot.name]!"
                show ot blush with dissolve
                ot "Heyy... stop making fun of me..."
                p "I'm sorry, I'm sorry, I couldn't help it."
            "Let is slide":
                p "I'll let this one slide, just because she's cute."
        play music m_happy
        p "But I don't know, I don't feel like swimming is really for me."
        pt "Even though it would be great to see all those girls in swimsuits everyday."
        show ot neutral with dissolve
        ot "Well, I'm sure you'll find something to you liking."
        show ot sad with dissolve
        ot "Hm... I don't know how to say this, but I'm kinda finished here..."
        p "Oh, sorry, I don't want to take your time!"
        show ot neutral with dissolve
        ot "Sorry, I'm a bit in a hurry!"
        p "Hm, by the way."
        show ot f with dissolve
        ot "Hm?"
        menu:
            "Ask her on a date":
                p "Would you like to go on a date one of these days?"
        play music m_funky
        show ot surprised with vpunch
        ot "A-a date?"
        show ot blush with dissolve
        ot "What's with that all of a sudden?"
        p "Well, I thought it would be fun to hang out."
        p "Or am I understanding it wrong?"
        show ot surprised with dissolve
        ot "No, no, no! I-I'd love to go on a date with you!"
        show ot neutral with dissolve
        ot "You just got me by surprise, that's all..."
        show ot happy with dissolve
        ot "I'm sure it will be lots of fun!"
        p "It's decided then!"
        p "Now go, I don't want you to be late!"
        p "We can decide the when and where later."
        show ot serious with dissolve
        ot "Oh, ok!"
        show ot neutral with dissolve
        ot "I-I'll be going then!"
        show ot happy with dissolve
        ot "See you later!"
        hide ot with dissolve
        "[ot.name] leaves to the lockers."
        pt "Oh wow, that was easier than I thought it would be."
        pt "She just accepted it right away!"
        pt "T-that's really good!"
        pt "Well... I guess there's no reason to be around here then."
        pt "I'd love to try to peek into the locker room, but there's too much people around here."
        pt "I guess I'll have to keep those boobs in my imagination only."
        scene black with dissolve
        $increase_affection("ot",1)
        "You and [ot.name] got closer!"
        "You go back to town."
        $pass_time(1)
        jump main_map
    elif(ot.affection>sceneAffection):
        jump ot_choice_swimming
    else:
        "You weren't really supposed to get here"
    
    "You get out of the building."
    
    jump sports_center

label ot_send_nude_1:
    $start_replay()
    stop music
    scene black with dissolve
    "Before you fall asleep, your phone rings."
    pt "What could even be at this time?"
    pt "Seems like it's a message from [ot.name]..."
    pt "I wonder what it could be..."
    show cut ot_nude_1 with dissolve
    play music m_sexy
    pause
    pt "Oh, WOW!"    
    "Below the picture there's this message:"
    ot "I saw you looking at my boobs back there at the pool..."
    ot "Is this something you like?"
    ot "No need to answer! I just wanted to send it to you!"
    pt "Yeah, that's definitely something I like."
    pt "She's lewder that I thought!"
    pt "That pervert teacher will like to know about this."
    pt "But that's something for tomorrow."
    scene black with dissolve
    "You go back to sleep, now thinking about [ot.name]."
    pause 1
    $ renpy.end_replay()
    $ unlock_scene("ot_send_nude_1")
    $ unlock_achievement("a_ot_nude_1")
    $ unlock_pic("cut ot_nude_1")
    $ increase_affection("ot",1)

    jump awake_from_sleep

label ot_send_nude_2:
    $start_replay()
    stop music
    scene black with dissolve
    "Before you fall asleep, your phone rings."
    pt "What could even be at this time?"
    pt "Seems like it's a message from [ot.name]..."
    pt "I wonder what it could be..."
    show cut ot_nude_2 with dissolve
    play music m_sexy
    pause
    pt "Oh, WOW!" 
    pt "Fuck, she's so hot!"   
    "Below the picture there's this message:"
    ot "I don't know how to take pictures like this..."
    ot "I-I hope you like it."
    ot "♥"
    pt "Fuck, this is so good!"
    pt "She's showing everything!"
    pt "Damn... [ot.name] is hot."
    pt "Now to take care of this boner..."
    scene black with dissolve
    "You go back to sleep, now thinking about [ot.name]."
    pause 1
    $ renpy.end_replay()
    $ unlock_scene("ot_send_nude_2")
    $ unlock_pic("cut ot_nude_2")
    $ increase_affection("ot",1)
    

    



    jump awake_from_sleep

label ot_send_nude_3:

    $start_replay()

    stop music
    scene black with dissolve
    "Before you fall asleep, your phone rings."
    pt "What could even be at this time?"
    pt "Seems like it's a message from [ot.name]..."
    pt "It is a video this time..."
    pt "I wonder what it could be."
    play music m_sexy
    image cut ot_nude_3 = Movie(play="cut ot_nude_3.webm")
    show cut ot_nude_3 with dissolve
    pause
    pt "Fuck!"
    pt "She's masturbating!"
    "Below the picture there's this message:"
    ot "I can't stop thinking about you..."
    ot "Next time we should do something about this..."
    ot "H-Hope you like it."
    pt "[ot.name], this is just..."
    pt "Amazing!"
    pt "Fuck, I can't wait to do more lewd stuff with her."
    scene black with dissolve
    "You go back to sleep, now thinking about [ot.name]."
    pause 1
    $ renpy.end_replay()
    $ unlock_scene("ot_send_nude_3")
    $increase_affection("ot",1)


    



    jump awake_from_sleep

label ot_send_nude_4:

    $start_replay()

    stop music
    scene black with dissolve
    "Before you fall asleep, your phone rings."
    pt "What could even be at this time?"
    pt "Seems like it's a message from [ot.name]..."
    pt "It is a video this time..."
    pt "I wonder what it could be."
    play music m_sexy
    image cut ot_nude_4 = Movie(play="cut ot_nude_4.webm")
    show cut ot_nude_4 with dissolve
    ot "[p.name]..."
    ot "[p.name]'s cock..."
    ot "I-It's not the same thing-!"
    ot "[p.name]'s cock feels much better!"
    ot "I- I want more..."
    $add_desire("ot",-20)
    pt "Fuck! It's a video of her masturbating!"
    pt "And she's using a dildo no less!"
    pt "I wonder how long she's had that."
    pt "[ot.name]'s giant breasts, bouncing around like that..."
    pt "Fuck, how I want to be that dildo."
    pt "Gotta find some time to have fun with [ot.name] one of these days."
    pt "..."
    pt "Now I need to take care of this boner..."
    scene black with dissolve
    "You go back to sleep, now thinking about [ot.name]."
    pause 1
    $ renpy.end_replay()
    $ unlock_scene("ot_send_nude_4")
    
    jump awake_from_sleep

label ot_date:
    "Hm, going on a date will probably take the whole day..."
    "Where to go?"

    $ date_2_interrupt_note = ""
    if(has_seen_scene("ot_oj_interrupt_sex")):
        $ date_2_interrupt_note = "{color=#fa0}{b}(+ Elizabeth)"
    elif(ot.affection>=9 and oj.affection>=9):
        $ date_2_interrupt_note = "{color=#fa0}{b}(!)"



    menu:
        "To the Anime Event with [ot.name]" if(ot.affection>=4):
            jump ot_date_1
        "To the Water Park with [ot.name] [date_2_interrupt_note]" if(ot.affection>=6):
            jump ot_date_2
        "Play a MMO with [ot.name]" if(ot.affection>=8):
            jump ot_date_3        
        "Call [ot.name] over" if(ot.affection>=9):
            $pass_time(3)
            jump ot_date_sex
        "Never mind":
            jump my_room

label ot_date_1:
    $ went_date_ot = True
    $ sceneAffection = 4
    $ pass_time(3)
    stop music fadeout 4.0
    scene black with dissolve

    ##INITALIZE THE DATE TO CHECK FOR STEPS
    $ init_date_step("ot","1")

    "You text [ot.name]."
    p "Hey [ot.name]!"
    ##STEP 0
    $ set_date_step(0)
    if(has_seen_date_step()==False):
        $ see_date_step()
        p "I've heard that there's some sort of anime event on the mall today."
        p "Wanna go?"
        ot "Oh, there is?"
        ot "S-sure, I wanna go!"
    else:
        p "I think there's that anime even on the mall again."
        p "Wanna go?"
        ot "Oh, is it?"
        ot "Sure, I wanna go!"
    
    
    p "Great!"
    p "Meet you there?"
    ot "Yes!"
    "You get ready and head out to the mall."
    
    if(seen_date_tutorial==False):
        show bg date tutorial with dissolve
        pause
        $seen_date_tutorial = True
    
    scene black with dissolve
    $ start_date(25,50,80,"ot")
    play music m_street
    scene bg building with dissolve
    "You arrive at your destination."
    pt "Hm, it's quite noisy, even from outside."
    pt "The place must be quite busy already."
    pt "I should wait for [ot.name] outside."
    scene black with dissolve
    "..."
    scene bg building with dissolve
    pt "Hm, I think she should have arrived by now..."
    ot "Hi! [p.name]!"
    pt "Oh, there she is!"
    play music m_calm_2
    show bg at blurTransform
    show ot date f neutral  with dissolve
    ot "Sorry I'm late!"
    show ot surprised with dissolve
    ot "I'm really, {i}really{/i} sorry!"
    ot "I took too long to get ready, and then the bus got delayed, and then..."
    p "Hey, don't worry!"
    p "I'm just happy you're here!"
    show ot neutral with dissolve
    ot "I-I'm glad you think so!"
    pt "[ot.name] is looking rather cute in this outfit."
    pt "Should I say something?"
    menu:        
        "You look cute [date_hint_15]":
            p "You're looking really cute in this outfit!"
            $ add_date_score(15)
            show ot surprised with dissolve
            ot "O-oh! T-thanks!"
            show ot blush with dissolve
            ot "I tried a bit more today..."
            show ot happy with dissolve
            ot "I'm glad you like it!"       
            pt "The smile just makes her even cuter."

        "Where's the glasses? [date_hint_10]":
            p "Um, this might sound weird but..."
            p "Where are your glasses?"
            show ot surprised with dissolve
            ot "O-oh! My glasses?"
            show ot blush with dissolve
            ot "I-I'm using my contacts today..."
            ot "Since we're on a date after all..."
            p "Well, you look cute either way!"
            $ add_date_score(10)
            show ot surprised with dissolve
            ot "O-oh! Thanks!"
            ot "I-"
            show ot happy with dissolve
            ot "I'm happy to hear that!"
        "Don't say anything [date_hint_0]":
            pt "Maybe I shouldn't say anything..."

    p "So, why don't we get inside?"
    show ot c neutral with dissolve
    "[ot.name] gets closer to you."
    ot "O-Okay!"

    scene black with dissolve
    "You two get inside the building."
    play music m_street
    scene bg convention with dissolve
    "As you enter the building, you see a sea of people in the main hall."
    p "So that's where all the noise came from."
    show bg at blurTransform
    show ot date c surprised at rightish with dissolve
    
    ##STEP 0
    $ set_date_step(1)
    if(has_seen_date_step()==False):
        $ see_date_step()
        ot "T-there's so many people!"
        p "Right?"
        p "I've heard it was a minor event, so I wasn't expecting to see this much people."
    else:
        ot "I-Its still so crowded!"
        p "Right?"
        p "I guess it wasn't just that day."
        p "I though there would be less people by now."
    show ot sad with dissolve
    ot "Me too..."
    ot "Hmmmm..."
    ot "{size=12}I wasn't expecting this!{/size}"
    pt "[ot.name] seems bothered by something."
    pt "Should I ask if she's alright?"
    menu:        
        "Ask if there's something wrong [date_hint_5]":
            p "Is everything alright?"
            p "You seem a bit worried."
            show ot neutral with dissolve
            ot "O-oh, it's nothing!"
            show ot sad with dissolve
            ot "I don't wanna worry you..."
            pt "Um, seems she doesn't want to talk about it..."
            $ add_date_score(5)
            show ot blush with dissolve
            ot "But t-thanks for asking!"
        "Stay silent [date_hint_0]":
            pt "Maybe I'm just imagining things."
    
    p "Either way..." 
    p "Let's walk around!"
    show ot neutral with dissolve
    ot "S-sure!"
    play music m_calm_2
    scene black with dissolve
    "You and [ot.name] start walking into the crowd."
    scene bg convention with dissolve
    p "Why don't we check that stand over there?"
    show bg at blurTransform
    show ot date c sad with dissolve
    ot "That one on the other side!?"
    p "Yea, is there a problem?"
    show ot date c blush with dissolve
    ot "No, no! I-It's okay...!"
    ot "It's just... there's so many people, and..."
    show ot serious with dissolve
    ot "I-I mean, it's okay!"
    ot "Nothing to worry about!"
    pt "If she says so..."
    hide ot with dissolve
    scene bg convention_crowd with dissolve
    "You take the lead."
    pt "Damn, it's too crowded!" with vpunch
    pt "We can barely walk in here."
    "You take a glance at [ot.name]."
    show bg at blurTransform
    show ot date f surprised with dissolve
    "She's fallen behind."
    ot "I-I'm right behind you!"
    pt "She says that, but she's clearly having trouble navigating the crowd."
    pt "What should I do?"
    menu:
        "Tell her to stay close [date_hint_minus_5]":
            p "Stay close, or we might lose each other!"
            "She nudges some girls aside and comes closer to you."            
            $ add_date_score(-5)
            show ot c serious with dissolve
            ot "Well, I'm trying!"
            ot "But you keep rushing ahead!"
            pt "Oh."
            pt "Well, I guess that one is on me."
            p "S-sorry..."
            show ot neutral with dissolve
            ot "It's okay."
            "[ot.name] follows you closely."
        "Grab her by the hand [date_hint_5]":
            p "Here, let's fix this."
            "You come close to her..."
            show ot c surprised with dissolve
            ot "Hm?"
            "And grab her by the hand."
            show ot blush with vpunch
            ot "Oh...!"
            p "There, now we won't get separated."
            $ add_date_score(5)
            show ot neutral with dissolve
            ot "Um... T-thanks!"
            p "No worries!"
            p "Now, let's move!"
            hide ot with dissolve
            "[ot.name] follows you, holding tight to your hand."
            pt "..."
            pt "Her hands are really soft..."
            
    scene black with dissolve
    
    ##STEP 0
    $ set_date_step(2)
    if(has_seen_date_step()==False):
        $ see_date_step()    
        pt "I'm beginning to think [ot.name] doesn't do well in crowds."
    else:
        pt "[ot.name] still doesn't do well in crowds..."
    pt "Maybe I should take the lead and do my best to make her feel comfortable."
            
    scene bg convention_stand_far with dissolve

    "You pass by some stands."
    "There's a ton of manga, figurines, shirts, and stuff like that for sale."
    "You glance at [ot.name]."
    p "What do you think-"
    show ot date c neutral at rightish with dissolve
    ot "."
    ot ".."
    ot "...!"
    show ot surprised with dissolve
    ot "Oh, sorry! W-what did you say?"
    pt "She seems to be eyeing something from that particular stand."
    p "So..."
    menu:        
        "Let's go there [date_hint_10]":
            p "Let's check out that stand!"
            ot "Which one?"
            p "That one."
            "You point to the stand [ot.name] was looking."
            $ add_date_score(10)
            show ot happy with dissolve
            ot "Oh, that one!"
            ot "Okay~!"
        "Wanna go there? [date_hint_5]":
            p "Wanna go check that stand?"
            show ot blush with dissolve
            ot "O-oh!"
            show ot neutral with dissolve
            ot "... was I staring too much?"
            p "Just a little bit haha."
            p "Come on, let's check it out."
            $ add_date_score(10)
            show ot happy with dissolve
            ot "O-Okay!"
        "What is it? [date_hint_0]":
            p "What is it?"
            show ot blush with dissolve
            ot "O-oh, it's n-nothing!"
            p "Really?"
            p "Because it seems you really wanna check that stand over there."
            show ot surprised with dissolve
            ot "I-I mean... I do! B-but..."
            show ot sad with dissolve
            ot "W-Was it that obvious?"
            p "Just a little bit."
            p "Come on, let's check it out."
            show ot neutral with dissolve
            ot "O-Okay!"
            
    scene black with dissolve
    "You check out the stand."
    scene bg convention_stand with dissolve
    pt "They do have a lot of different stuff."
    pt "The counter is full of shirts, posters, and the like."
    pt "There's a lot of manga in the back, but I don't recognize any of them."
    show ot date c neutral at leftish with dissolve
    ot "E-excuse me!"
    ot "I-is that the o-original M-Magic Warrior Raymars collection?"
    "[ot.name] points to a dusty box set in the back."
    "Clerk" "Let me check..."
    "Clerk" "Yes, it's the original print from Magic Warrior Raymars, by STAPLE."
    "Clerk" "We're selling it for $249,99."
    stop music
    pt "... wait, $250!?"
    pt "Isn't that... a bit too expensive?"
    pt "I mean, it's not even that many volum-"
    play music m_funky
    show ot happy
    ot "Okay then, I'll take it!"
    pt "Eh?? Just like that?" with vpunch
    scene black with dissolve
    "The clerk wraps up the volumes as [ot.name] pays with her credit card."    
    scene bg convention_stand with dissolve
    "Clerk" "Thanks for your purchase!"
    "Clerk" "Enjoy your manga!"
    show ot date c happy at leftish with dissolve
    ot "Thanks!"
    scene black with dissolve
    scene bg convention_stand_far with dissolve
    "You and [ot.name] leave the stand and start walking again."
    pt "T-that was more expensive than I thought it would be."
    pt "And she instantly payed up."
    pt "Maybe she got intimidated by the Clerk?"
    show bg at blurTransform
    show ot date c neutral with dissolve
    ot "Hm?"
    ot "Is something wrong?"
    pt "Maybe I should say something..."
    menu:        
        "$250...!?[date_hint_15]":
            p "I mean, I noticed the price of your manga..."
            p "$250? Isn't that a-"
            show ot surprised with vpunch
            ot "What a steal, right!!?"
            show ot serious with dissolve
            ot "It's worth at least $350, in my opinion."            
            show ot happy with dissolve
            ot "I couldn't believe it when she said it."            
            show ot neutral with dissolve
            ot "Magic Warrior Raymars only had one print, and it's getting {i}reeeeeally{/i} hard to find these days."
            show ot serious with dissolve
            ot "Not to mention this one is in the box still! It's basically in mint condition."            
            pt "Oh."
            pt "I-I thought it was too much..."
            pt "I guess this collector stuff gets real expensive real fast."
            pt "Well, if she's happy, then I'm happy too!"
            show ot neutral with dissolve
            ot "I can't believe I finally have it!"
            $ add_date_score(15)
            show ot happy with dissolve
            ot "Thanks for bringing me here!"                    
            show ot sad with dissolve
            ot "I get really nervous when there's too many people around..."        
            show ot happy with dissolve
            ot "But it's a lot easier when you're here with me."
            pt "She's so cute."
            p "I'm glad you think that."
            ot "Hehe."
        "Wasn't that a bit too expensive? [date_hint_minus_5]":
            p "Wasn't that a bit too expensive?"
            ot "Um...?"
            "She seems a bit confused."
            $ add_date_score(-5)
            show ot sad with dissolve
            ot "Oh... I see..."
            ot "To you this seems like a waste of money, right?"
            p "Wha- hey, that's not what I meant!"
            p "I just didn't know this stuff was this expensive, that's all."
            show ot neutral with dissolve
            ot "... this one was actually a bit cheaper than I was expecting."
            p "Wha- Really?"
            show ot serious with dissolve
            ot "Yep, this collection is, like, $300 online."
            show ot neutral with dissolve
            ot "And this one is still in the box, so..."
            pt "I-I thought it was too much..."
            p "Oh..."
            p "I guess this collector stuff gets expensive real fast, huh?"
            show ot serious with dissolve
            ot "Yep! So I always need to keep an eye for a deal like this!"
            pt "Looks like things got cleared up."
            pt "... still scared how fast she spend $250, but I don't think I should touch on that right now."

        "Don't comment [date_hint_0]":
            p "Oh, it's nothing!"
            p "I spaced out a little bit, sorry."
            show ot serious with dissolve
            ot "Okay."

    stop music fadeout 4.0
    scene black with dissolve
    "You can [ot.name] keep checking the stands."
    "[ot.name] buys some more stuff here and there."
    "Eventually you find a less busy spot to sit down."
    play music m_calm_2
    show cut ot_convention_sit_far with dissolve
    ot "Okay... We finally found somewhere to sit down!"
    show cut ot_convention_sit with dissolve
    "You sit down beside [ot.name]."
    ot "Hehe, I got so much stuff!"
    pt "I can see that."
    "You glance at the heavy bags right by [ot.name]'s side."
    show cut ot_convention_sit_advert with dissolve
    ot "At least this time my parents won't get mad at me..."
    
    ##STEP 0
    $ set_date_step(3)
    if(has_seen_date_step()==False):
        $ see_date_step()
        pt "Oh, that's new."    
        p "I don't think you've ever mentioned your parents before."
        show cut ot_convention_sit_surprised with dissolve
        ot "Oh, I don't think I did."
        p "... do you have a problem with them, or...?"
        show cut ot_convention_sit_surprised with dissolve
        ot "Oh, no, no!"
        show cut ot_convention_sit_advert with dissolve
        ot "I mean, they're very nice to me..."
        show cut ot_convention_sit_sad with dissolve
        ot "I've only been able to live by myself thanks to their help."
        p "Oh, so you also live by yourself?"
        show cut ot_convention_sit with dissolve
        ot "Yep!"
        show cut ot_convention_sit_advert with dissolve
        ot "I mean... my parents still pay my rent and give me an allowance..."
        show cut ot_convention_sit_sad with dissolve
        ot "I was {i}supposed{/i} to find a part-time job, but I haven't even started looking yet..."
    else:
        "You stay silent for a moment."
        show cut ot_convention_sit_advert with dissolve
        ot "I still feel a bit guilty."
        ot "Spending money like this, with my parents money..."
        ot "And I still have no job..."

    show cut ot_convention_sit_shy with dissolve
    ot "Sometimes I feel a little lost..."
    pt "The tone suddenly shifted."
    pt "Maybe I should say something..."
    menu:
        "I know how it is [date_hint_15]":
            p "Hey, I know how it is."
            p "I myself am living on my savings for a little while."
            p "And you're still studying, right?"
            p "I mean, it's not easy to juggle work and studies."
            p "And if you parents can help you with that, then there's no harm."
            $ add_date_score(5)
            show cut ot_convention_sit_advert with dissolve            
            ot "I-I think you're right..."
            ot "It's just..."
            ot "I see [pr.name] and [sp.name], both studying and working..."
            ot "And I feel like I'm a little bit behind..."
            p "Hey, don't compare yourself to them."
            p "I've seen them complaining about their jobs quite a few times."
            p "Besides, they barely have time to, y'know, {i}live{/i}."
            p "I wouldn't envy them."
            p "They don't even have time to watch anime!"
            $ add_date_score(10)
            show cut ot_convention_sit_smile with dissolve
            ot "Hahaha~"
            ot "Y-yeah, I guess you're right."
            ot "Thanks, [p.name]."
            show cut ot_convention_sit with dissolve
            ot "I feel a little bit better now."
        "Maybe you should just try a bit harder [date_hint_minus_10]":
            p "I mean... maybe you should try a bit harder."
            p "Like, [pr.name] and [sp.name] have part-time jobs."
            p "I'm sure they would find a way to help you if you ask them."
            $ add_date_score(-10)
            show cut ot_convention_sit_shy with dissolve
            ot "W-well..."
            show cut ot_convention_sit_advert with dissolve
            ot "I-It's not..."
            show cut ot_convention_sit_sad with dissolve
            ot "It's-"
            pt "I guess that wasn't a good comment..."            
            show cut ot_convention_sit_shy with dissolve
            ot "You-"
            ot "I don't think you'd understand..."
            pt "T-that..."
            pt "Didn't go over well..."


    scene black with dissolve
    "After that, to brighten up the mood, you and [ot.name] take another walk through the event."
    "[ot.name] picks up some more manga, and even a figurine."
    "You also buy some stuff for yourself."
    "Eventually the event ends."


    show bg building with dissolve
    show bg at blurTransform
    show ot date c happy with dissolve
    ot "Today was really fun!"
    ot "Thanks for inviting me, [p.name]!"
    p "Hey, I just wanted to spend some time with you."
    show ot neutral with dissolve
    ot "That reminds me..."
    ot "What do you think about our date?"
    ot "I feel like I ended up enjoying it a bit more then you..."
    pt "She says that, while carrying two full bags of merchandise."
    ot "Well..."    
    menu:
        "I liked it a lot [date_hint_15]":
            p "I liked it a lot!"
            p "I thought it would be a smaller event, but it ended up being a mini-convention."
            p "I had a lot of fun!"
            p "And it's always nice to spend more time with you!"
            $ add_date_score(10)
            show ot blush with dissolve
            ot "T-that's good to hear!"
            show ot neutral with dissolve
            ot "I also really like when I'm with you too..."
        "It was fun [date_hint_10]":
            p "It was fun!"
            p "I mean, it could be a little bit less busy."
            p "But other than that, it was really good!"
            $ add_date_score(5)
            show ot happy with dissolve
            ot "That's good to hear!"
    

    $ end_date()


    if(date_score>=date_next):
        if(ot.affection<=sceneAffection):
            $increase_affection("ot", 1)
        p "So..."
        p "Should we go on another date?"
        show ot happy with dissolve
        ot "Yes!"
        show ot neutral with dissolve
        ot "I'd love to go on another date with you."
        show ot happy with dissolve
        ot "It's always so fun when I'm with you!"
    else:
        pt "But..."
        pt "It seems like [ot.name] isn't really in the mood for another date."
        ot "We might need to come back here one more time."
        pt "Maybe we should try again next weekend."

    if(date_score>=date_sex):
        p "Also..."
        p "Were you thinking of going somewhere else today?"
        show ot neutral with dissolve
        ot "I don't think so..."
        ot "Why do you ask?"
        menu:
            "Invite her to your place":  
                p "You wanna go back to my place?"
                show ot blush with dissolve
                ot "O-Oh, {i}that{/i}!"
                show ot neutral with dissolve
                ot "Um..."
                show ot blush with dissolve
                ot "Y-yes, I'd like too."
                pt "She's so cute."
                p "Ok then! Let's get going!"
                jump ot_date_sex
            "Never mind":
                p "Actually, I just remembered that I have stuff to do today."
                ot "O-okay?"
    
    scene black with dissolve
    "You and [ot.name] go your separate ways."
    "You come back to your apartment."

    jump my_room

label ot_date_2:
    $ went_date_ot = True
    $ sceneAffection = 6
    $ pass_time(3)
    stop music fadeout 4.0
    scene black with dissolve

    

    ##INITALIZE THE DATE TO CHECK FOR STEPS
    $ init_date_step("ot","2")
    
    "You text [ot.name]."
    p "Hey [ot.name]!"
    $ set_date_step(0)
    if(has_seen_date_step()==False):
        $ see_date_step()
        p "I've heard that there's a water park just outside the town."
        p "Wanna go?"
        ot "Oh, I've heard about that too!"
        ot "Yes, I wanna go!"
        p "Ok!"
    else:
        p "Wanna go to that water park again?"
        p "The one just out of town?"
        ot "Yes, I'd love to!"
    p "Why don't we meet at the bus stop?"
    ot "Okay!"

    "You get ready and head out."
    
    $ start_date(15,60,80,"ot")
    play music m_calm_2
    scene bg town_day with dissolve
    "You arrive at  the bus stop."
    show bg at blurTransform
    show ot date f neutral with dissolve
    pt "Oh, [ot.name] is already here."
    p "Hey, [ot.name]!"
    show ot happy with dissolve
    ot "Hey [p.name]!"
    "You approach her."
    show ot c neutral with dissolve
    p "Were you waiting for too long?"
    show ot surprised with dissolve
    ot "Oh, no! I've just arrived too!"
    p "That's good then."
    pt "Should I say something else?"
    menu:
        "Compliment [date_hint_10]":
            p "By the way, you look really beautiful today."
            ot "Oh-!"
            $ add_date_score(10)
            show ot happy with dissolve
            ot "Thanks!"
            show ot neutral with dissolve
            ot "I-I'm glad you think that!"
        "Flirt  [date_hint_15]":
            p "By the way, you're looking very hot today."            
            ot "Oh-!"
            $ add_date_score(15)  
            show ot blush with dissolve
            ot "T-Thanks!"
            ot "Y-you l-look very hot too..."
            show ot sad with dissolve
            ot "{size=12}A-and n-not j-just today..."
            pt "Wait, what was that?"
        "Say nothing [date_hint_0]":
            pt "Maybe I shouldn't say anything."

    "You hear the sound of a bus arriving."
    show ot surprised with dissolve
    ot "Oh, I think that's our bus!"

    scene black with dissolve

    "You get on the bus and sit down beside [ot.name]."
    scene cut ot_bus with dissolve
    $ set_date_step(1)
    if(has_seen_date_step()==False):
        $ see_date_step()
        ot "It shouldn't be too far away, right?"
        p "Yeah, it's barely out of town."
        p "Or so I've heard, at least."
        p "You've said you know the place?"
        scene cut ot_bus_surprised with dissolve
        ot "Oh, I've just heard of it."
        scene cut ot_bus with dissolve
        ot "They had some pretty cute commercials when they first opened."    
        scene cut ot_bus_neutral with dissolve
        ot "I've wanted to go for some time, but I've never got an excuse..."    
        scene cut ot_bus_smile with dissolve
        ot "So thanks for inviting me!"
    else:
        ot "The water park..."
        scene cut ot_bus_smile with dissolve
        ot "I'm so glad we're going there again!"
        ot "Thanks for inviting me!"
    pt "[ot.name] is so cute."
    pt "I'm glad she likes the idea of the water park."
    pt "Let's hope it's not too crowded this time."

    scene black with dissolve
    scene cut ot_bus_neutral with dissolve

    pt "It's a short trip, but we should at least strike some conversation."
    pt "What should we talk about?"
    menu:
        "About anime [date_hint_10]":
            p "So, are you watching any new anime?"
            $ add_date_score(10)
            scene cut ot_bus_surprised with dissolve
            ot "I am!"
            scene cut ot_bus with dissolve
            ot "I just found out about this anime, 'My new life as a student: all routes lead to failure'!"
            scene cut ot_bus_surprised with dissolve            
            ot "It's actually from last season, but I somehow missed it."
            scene cut ot_bus_smile with dissolve
            ot "See, it's about this otome game villainess that gets transported into the real world..."
            scene cut ot_bus_surprised with dissolve
            ot "But she gets put into a high schoolers body!"
            scene cut ot_bus_neutral with dissolve
            ot "So she had to learn how to navigate the real world..."
            scene cut ot_bus_angry with dissolve
            ot "But she can't get good grades!"
            scene cut ot_bus with dissolve
            ot "I've just finished the current season, but I've heard that the manga is better."
            scene cut ot_bus_smile with dissolve
            ot "So I'll go back and read the manga one of these days."
            pt "She's so cute when she's geeking out like that."
            scene black with dissolve
            "You and [ot.name] keep chatting about anime."

        "About school [date_hint_minus_5]":
            p "So, how you're dealing with school?"
            $ add_date_score(-5)            
            scene cut ot_bus_angry with dissolve
            ot "Uh... School..."
            ot "I thought I would be done with studying once I graduated high school..."
            ot "But here we are again."
            pt "Hm, that suddenly brought down the mood."
            pt "Maybe I should change the subject."
            scene black with dissolve
            "You and [ot.name] keep talking about something else."

        "About her [date_hint_0]":
            p "So, how are you doing?"
            scene cut ot_bus_surprised with dissolve
            ot "Oh, me?"
            scene cut ot_bus_neutral with dissolve
            ot "I-I'm fine, I guess."
            ot "Not much happened during the week."
            ot "Honestly, it's been kinda boring."
            scene cut ot_bus with dissolve
            ot "But at least now we can get to our date!"
            show cut ot_bus_neutral with dissolve
            ot "I've been looking forward for this all week."
            pt "That's so cute of her."
            scene black with dissolve
            "You and [ot.name] keep talking about random things."


    "The bus gets to the water park in no time."
    "You both get your tickets and get inside."

    scene bg waterpark_day with dissolve
    $ set_date_step(1)
    if(has_seen_date_step()==False):
        $ see_date_step()
        pt "Oh, it's quite big."
        pt "And not too busy."
        show bg at blurTransform
        show ot date c happy at rightish with dissolve
        ot "Aaaah- It's beautiful!"
        ot "Look at the size of that pool!"
        pt "[ot.name] seems excited about the place."
    else:
        pt "I forgot it was this big."
        show bg at blurTransform
        show ot date c happy at rightish with dissolve
        ot "Hehe~ This place never gets old!"
        pt "[ot.name] is still excited about the place."

    pt "That's a good sign."
    p "So, what should we do first?"
    show ot serious with dissolve
    ot "I wanna get in the pool!"
    show ot neutral with dissolve
    ot "So I guess we need to change, right?"
    p "I guess you're right."
    p "Let's find the changing rooms."

    scene black with dissolve

    "You find the changing rooms, and get into your trunks."
    scene bg waterpark_changing with dissolve
    pt "[ot.name] is taking a bit too long though."
    p "Um... [ot.name]?"
    p "Is everything alright?"
    ot "Oh- It is, it's nothing!"
    ot "I- I just..."
    $ set_date_step(2)
    if(has_seen_date_step()==False):
        $ see_date_step()
        ot "Well, I got a new swimsuit..."
        ot "But I don't know if it's good."
        ot "G-Give me a second and I'll head out."
        p "Ok."
        pt "."
        pt ".."
        pt "..."
        pt "I wonder what kind of swimsuit it is..."
        ot "O-okay..."
        show bg at blurTransform
        show ot swim2 f neutral with dissolve
        ot "I-I think I'm ready."
        pt "Oh- Wow!"
        pt "So it's that kind of swimsuit!"
        show cut ot_waterpark_changing_close with dissolve
        pt "Damn, look at her boobs!"
        pt "This is surprisingly fitting for her."
        pt "It's hard to look away."
        pt "I was expecting something more like her training swimsuit..."
        pt "But this is even better!"
    else:
        ot "I-I forgot this swimsuit was a bit..."
        ot "... revealing?"
        ot "I'm a little bit embarrassed..."
        p "Hey, it's okay, you've done this before."
        pt "And if I remember correctly..."
        ot "O-Okay- I'm going out..."
        show bg at blurTransform
        show ot swim2 f neutral with dissolve
        ot "I-I think I'm ready."
        pt "Oh- Wow!"
        pt "Yeah, just as I remember!"
        show cut ot_waterpark_changing_close with dissolve
        pt "Damn, look at her boobs!"
        pt "This is surprisingly fitting for her."
        pt "It's hard to look away."


    hide cut 
    show ot blush 
    with dissolve
    ot "Is it that bad?"
    p "Oh, no no!"
    p "In fact..."
    menu:
        "It's cute [date_hint_minus_5]":
            p "It's really cute."
            $ add_date_score(-5)
            show ot sad with dissolve
            ot "Hm... cute?"
            ot "T-that's not exactly what I was going for..."
            pt "Looks like [ot.name] didn't like that."
            pt "I need to pick my words more carefully."
        "It's beautiful [date_hint_10]":
            p "It's really beautiful!"
            p "If fits you so well!"
            $ add_date_score(10)
            show ot happy with dissolve
            ot "I-If you say so!"
            pt "She instantly brightens up as I say that."
            pt "I guess she was just insecure again."       
        "It's sexy [date_hint_15]":
            p "It's really sexy."
            $ add_date_score(5) 
            show ot blush with dissolve
            ot "R-Really!?"
            ot "Y-you think so?"
            p "Yeah, but not in a vulgar way."
            p "It look really good on you!"
            p "I like it a lot."            
            $ add_date_score(15) 
            show ot happy with dissolve
            ot "I-If you say so!"
            pt "Well, [ot.name] already has a pretty hot body."
            pt "... but this swimsuit is doing something to me...."            

    p "So, should we get to the pool?"
    show ot serious with dissolve
    ot "Y-yes!"
    scene black with dissolve

    ##INTERRUPTED BY ELIZABETH

    if(oj.affection>=9):
        call ot_date_2_interrupt from _call_ot_date_2_interrupt


    "You get to the pool."
    scene cut ot_waterpark_standing with dissolve
    ot "Hehe, this is gonna be fun!"
    pt "Looks like [ot.name] really likes swimming."
    pt "I guess that's not surprising, since she actually does it for sport on the weekends."
    ot "Let's get in!"
    
    
    scene black with dissolve

    "You and [ot.name] get in the pool."
    scene cut ot_waterpark_swimming_smile with dissolve
    ot "Hehe, the water is really nice."
    show cut ot_waterpark_swimming_happy with dissolve
    ot "This is so goooooodd..."
    pt "She's really into it!"
    stop music fadeout 4.0
    show cut ot_waterpark_swimming_angry with dissolve
    ot "You know what this means, right?"
    p "Um... no?"
    play music m_funky
    play sound s_splash_bg
    scene cut ot_waterpark_swimming with vpunch
    ot "SPLASH FIGHT!!!"
    play sound s_splash_bg
    "She splashes water all over you." with vpunch
    pt "W-what... I wasn't expecting that!"
    menu:
        "Complain [date_hint_minus_10]":
            p "Y'know, I wasn't expecting this from you."
            p "You can't just throw water like that all of a sudden."
            $add_date_score(-10)
            scene cut ot_waterpark_swimming_angry with dissolve
            ot "Boooooooo!"
            ot "[p.name] doesn't know how to have fun!"
            p "H-Hey, I didn't say that!"
            ot "Booooooooo~"
            scene black with dissolve
            "[ot.name] got a bit irritated."
        "Laugh [date_hint_5]":            
            p "Pffft-"
            p "Hahaha!"
            p "I wasn't expecting that one."
            p "Well played."
            $add_date_score(5)            
            scene cut ot_waterpark_swimming_happy with dissolve
            ot "Hehe, of course not."
            ot "It's my secret technique after all!"
            scene black with dissolve
            "You and [ot.name] continue being silly and playing in the water."
        "REVENGE! [date_hint_10]":
            p "That's unacceptable!"
            scene cut ot_waterpark_swimming_angry with dissolve
            ot "What?"
            p "I need..."
            play sound s_splash_bg
            p "REVENGE!!!" with vpunch
            "You splash water on [ot.name]."
            scene cut ot_waterpark_swimming_happy with dissolve
            ot "Hehe, that's the spirit!"
            $add_date_score(10)       
            play sound s_splash_bg
            scene cut ot_waterpark_swimming with vpunch
            "You two keep splashing water at each other."
            scene black with dissolve
    stop music fadeout 4.0
    scene black with dissolve
    "You spend a good time swimming with [ot.name]."
    play music m_calm_1
    scene bg waterpark_day with dissolve
    p "Hm, maybe we should get something to snack on."
    p "All this moving around got me a little bit hungry."
    show bg at blurTransform
    show ot swim2 c happy at rightish with dissolve
    ot "I was thinking the same thing!"
    show ot neutral with dissolve
    ot "I think I saw something over there!"
    scene black with dissolve
    "You two sit down at a snack bar nearby and get something to eat."

    scene cut ot_waterpark_sitting_sparkle with dissolve
    ot "Oooh~ This looks so tasty!"
    ot "I shouldn't be eating this kind of stuff, but it looks so delicious!"
    scene cut ot_waterpark_sitting_blush with dissolve
    ot "Um- But if I let myself go-"
    ot "I can't keep eating like that!"
    menu:
        "Just enjoy yourself [date_hint_10]":
            p "Hey, it's no use worrying about that."
            p "Just enjoy yourself! You deserve it."
            p "And besides, you're already quite beautiful."
            p "It's not a snack that's gonna change that."
            $add_date_score(10)
            scene cut ot_waterpark_sitting_smile with dissolve
            ot "Hehe, thanks."
            ot "T-that means a lot coming from you."
        "Tease her [date_hint_5]":
            p "I don't think this is a problem for you, right?"
            p "Since, y'know, it all goes to your boobs."
            play music m_funky
            $add_date_score(5)
            scene cut ot_waterpark_sitting_blush with vpunch
            ot "Eeeeehh- You remember that!?"
            p "It's kinda hard to forget, honestly."
            ot "Hmpf..."
            ot "B-but even then..."
            ot "I-I should still take it easy though..."
            
    scene black with dissolve
    play music m_calm_2
    "You and [ot.name] talk casually while enjoying your meals."
    scene cut ot_waterpark_sitting with dissolve
    pt "Maybe it's time for me to ask a question."
    pt "What should I ask about..."
    menu:
        "About swimming [date_hint_10]":
            p "So, I noticed you really like swimming."
            $add_date_score(10) 
            scene cut ot_waterpark_sitting_smile with dissolve
            ot "Yes! I love it!"
            scene cut ot_waterpark_sitting with dissolve
            ot "Ever since I was a kid, really."
            ot "My parents put me in a swim class when I was little..."
            scene cut ot_waterpark_sitting_smile with dissolve
            ot "And I haven't stopped ever since!"
            p "Hm, I see."
            p "So that's why you practice on the weekends too."
            scene cut ot_waterpark_sitting with dissolve
            ot "Yep!"
            ot "I don't really join any competitions or anything..."
            scene cut ot_waterpark_sitting_smile with dissolve
            ot "I guess I just like swimming."
            p "That  sounds fun."
            scene cut ot_waterpark_sitting with dissolve
            ot "It is!"

        "About the other girls [date_hint_5]":
            p "So, what do you think about the other girls?"
            scene cut ot_waterpark_sitting_blush with dissolve
            ot "Y-you mean [sp.name], and the other girls from the course?"
            p "Yeah."
            scene cut ot_waterpark_sitting_smile with dissolve
            ot "Well..."
            $add_date_score(5) 
            ot "They all seem really nice..."
            ot "Even though I don't really talk to them too much."
            scene cut ot_waterpark_sitting_blush with dissolve
            ot "Oh, except for [pr.name]!"
            scene cut ot_waterpark_sitting with dissolve
            ot "We've actually practiced together before!"
            scene cut ot_waterpark_sitting_smile with dissolve
            ot "She used to swim with us when we were younger, and she was really good!"
            scene cut ot_waterpark_sitting with dissolve
            ot "So it's easier for me to talk with her."
            ot "Since we already know each other a little bit."
            pt "Oh, I see."
            pt "If I remember well the two of them were talking when I first joined the course."
            pt "Makes sense if they already knew each other before."

    

            





    scene black with dissolve
    "You and [ot.name] keep chatting."
    "Before you realize, the day has come to an end."

    scene bg town_evening with dissolve
    "Eventually you get back to town."
    show bg at blurTransform
    show ot date c happy with dissolve
    ot "Today was really fun!"
    ot "Thanks for bringing me there [p.name]!"
    p "Hey, don't mention it."
    p "I also had a lot of fun today."
    p "And it's always fun to spend time with you."
    show ot blush with dissolve
    ot "Um..."
    "[ot.name] shuffles around close to you."
    pt "It seems like she's expecting something..."
    menu:
        "Kiss her [date_hint_15]":
            "You come closer to [ot.name]."
            show ot sad with dissolve
            ot "I-Is it really okay if we do this?"
            p "Hm? Why wouldn't it be?"
            ot "I-I mean..."
            "She reaches a bit closer."
            show ot neutral with dissolve
            ot "I-I want to do it too..."
            show ot kiss with dissolve
            "She reaches for a kiss."
            scene black with dissolve
            "You go for it."
            "Your lips touch, but there's also something else."
            pt "H-her tongue!"
            pt "I thought this would be an innocent kiss, but she's french kissing from the get go!"
            "Your tongues dance around each other."
            "You can feel her warm breath on your face."
            ot "mmmHmmm..."
            "Your hear a soft moan in between your kiss' lewd sounds."
            ot "Uuuaa~"
            "You keep kissing for about a minute."
            "Eventually [ot.name] breaks your kiss."
            scene bg town_evening
            show bg at blurTransform
            show ot date c kiss
            with dissolve
            show ot neutral with dissolve
            ot "T-that was..."
            $ add_date_score(15)
            ot "Really good."
            p "Same."
            p "I think that was really good too."
            show ot happy with dissolve
            ot "Hehe."
            pt "I can tell she's really happy with that kiss."
            pt "Well, not just her."

        "Don't kiss [date_hint_minus_5]":
            pt "Maybe I shouldn't do it."
            $ add_date_score(-5)
            show ot sad with dissolve
            ot "..."
            pt "Seem like [ot.name] was expecting something else."


    $ end_date()

    if(date_score>=date_next):
        if(ot.affection<=sceneAffection):
            $increase_affection("ot", 1)
        p "So..."
        p "Should we go on another date?"
        show ot happy with dissolve
        ot "Yes!"
        show ot neutral with dissolve
        ot "I'd love to go on another date with you."
        show ot happy with dissolve
        ot "It's always so fun when I'm with you!"
    else:
        pt "But..."
        pt "It seems like [ot.name] isn't really in the mood for another date."
        ot "We might need to come back here one more time."
        pt "Maybe we should try again next weekend."

    if(date_score>=date_sex):
        p "Also..."
        p "Were you thinking of going somewhere else today?"
        show ot neutral with dissolve
        ot "I don't think so..."
        ot "Why do you ask?"
        menu:
            "Invite her to your place":  
                p "You wanna go back to my place?"
                show ot blush with dissolve
                ot "O-Oh, {i}that{/i}!"
                show ot neutral with dissolve
                ot "Um..."
                show ot blush with dissolve
                ot "Y-yes, I'd like too."
                pt "She's so cute."
                p "Ok then! Let's get going!"
                jump ot_date_sex
            "Never mind":
                p "Actually, I just remembered that I have stuff to do today."
                ot "O-okay?"
    
    scene black with dissolve
    "You and [ot.name] go your separate ways."
    "You come back to your apartment."

    jump my_room

label ot_date_3:
    $ went_date_ot = True
    $ sceneAffection = 8
    $ pass_time(3)

    stop music fadeout 4.0
    scene black with dissolve

    
    ##INITALIZE THE DATE TO CHECK FOR STEPS
    $ init_date_step("ot","3")

    $ set_date_step(0)
    if(has_seen_date_step()==False):
        $ see_date_step()
        "You remember [ot.name] taking about playing an MMO."
        pt "Hm, I have nothing else to do today..."
        pt "Maybe I could start playing that game [ot.name] was talking about..."
        "You text her."
        p "Hey [ot.name]!"
        p "Are you still playing that game?"
        ot "Hi [p.name]!"
        ot "Oh, you mean Last Dream XXV!?"
        p "Yeah, the MMO, right?"
        ot "Yeah! I play it all the time!"
        ot "Why do you ask?"
        p "Well, I had nothing else to do today..."
        p "I'm thinking about checking it out."
        play music m_funky
        ot "OOOOHHH~ THAT IS AWESOME!" with vpunch
        ot "WE CAN PLAY TOGETHER!!!"
        ot "OH, THIS IS GONNA BE SO MUCH FUN!"
        ot "Have you downloaded it yet!?"
        pt "She seems very excited about this."
        p "Downloading it right now..."
        stop music fadeout 4.0
        "You quickly download and install the game."
    else:
        "You wonder if [ot.name] is still playing that MMO."
        pt "Hm, I have nothing else to do today..."
        "You text [ot.name]."
        p "Hey [ot.name]!"
        p "Are you still playing that game?"
        ot "You mean Last Dream XXV!?"
        p "Yeah. Maybe we can play a little bit."
        play music m_funky
        ot "OOOOHHH~ OF COURSE!" with vpunch
        ot "I'LL LOG IN RIGHT NOW!"
        stop music fadeout 4.0
        "You log into the game."

        



    $ start_date(10,80,80,"ot")


    $ set_date_step(1)
    if(has_seen_date_step()==False):
        $ see_date_step()
        pt "So... first thing I need to do is create a character..."
    
        play music m_calm_2
        scene cut rpg_char_maker with dissolve

        pt "This game has a weird mix of sci-fi and fantasy, huh?"
        pt "The game recommends this Warrior class for new players..."
        pt "Let's go with that!"
        pt "Hm... I should pick a name for my character."
        pt "What name should I pick?"
    else:
    
        play music m_calm_2
        scene cut rpg_char_maker with dissolve
        pt "Hmm... I can rename my character if I want to."
        pt "What name should I pick?"


    $ ot_date_name = "[p.name]"
    menu:
        "[p.name] [date_hint_0]":
            $ot_date_name = p.name
        "[p.name]69420 [date_hint_minus_5]":
            $ot_date_name = p.name+"69420";
        "xXxThe_DestructorxXx [date_hint_5]":
            $ot_date_name = "xXxThe_DestructorxXx"
        "[p.name], the Brave [date_hint_5]":
            $ot_date_name = p.name+", the Brave"
        "[p.name] Swiftblade [date_hint_10]":
            $ot_date_name = p.name+" Swiftblade"


    $ prpg_name = ot_date_name;

    pt "Let's go with [ot_date_name]."
    pt "Okay, and with this it should be done!"
    "System" "Welcome {color=#ff0}[ot_date_name]{/color}."
    "System" "Teleporting to the main hub in 3..."
    "System" "Teleporting to the main hub in 2..."
    "System" "Teleporting to the main hub in 1..."
    
    play sound s_teleport
    scene white with dissolve
    pause 1
    scene bg rpg_main with dissolve
    play sound s_thud
    scene bg rpg_main with vpunch
    "System" "Welcome to {color=#0ff}Last Dream XXV{/color}!"
    pt "Well, here I am."
    pt "[ot.name] said she would be waiting for me in the spawn location..."

    otr "[p.name]?"
    pt "Hm?"
    show bg at blurTransform
    show ot rpg f neutral with dissolve
    $ set_date_step(2)
    if(has_seen_date_step()==False):
        $ see_date_step()
        pt "Oh, that must be [ot.name]'s character!"
        prpg "[ot.name]?"
        show ot happy with dissolve
        otr "Yep, that's me!"
    else:
        pt "Oh, that's [ot.name]!"
        show ot happy with dissolve
        otr "Hello~!"
    

    if(ot_date_name == p.name):
        show ot c surprised with dissolve
        otr "Oh!"
        otr "You named your character after yourself."
        prpg "Yeah."
        prpg "Is that weird?"
        show ot neutral with dissolve
        otr "I mean... kinda?"
        show ot surprised with dissolve
        otr "I-I mean, there's nothing wrong with it!"
        show ot neutral with dissolve
        otr "We don't usually do that, but there's nothing wrong with it."

    if(ot_date_name == p.name+"69420"):
        show ot c serious with dissolve
        $ add_date_score(-5)
        otr "What's up with your name?"
        otr "You really aren't taking this seriously, aren't you?"
        prpg "Well..."
        prpg "I thought it was funny."
        show ot angry with dissolve
        otr "Then you gotta work on your sense of humor."
        show ot neutral with dissolve
        otr "I mean..."
        otr "Let's move on."
        pt "I guess she didn't like my choice of name."

    if(ot_date_name == "xXxThe_DestructorxXx"):
        show ot c surprised with dissolve
        otr "Oh!"
        play music m_funky
        show ot c neutral with dissolve
        otr "N-nice name..."
        prpg "What? Something wrong with it?"
        show ot c neutral with dissolve
        otr "Oh, of course not."
        show ot c serious with dissolve
        otr "C'mon, let's find you a black trench coat."
        otr "Maybe some dark corner for you to stand around in..."        
        show ot c surprised with dissolve
        otr "Oh, there's a black eye liner cosmetic we can get for cheap too!"
        prpg "You're making fun of me."
        prpg "I see that now."
        $add_date_score(5)
        show ot happy with dissolve
        otr "Hahahaha."
        otr "Sorry, sorry, I couldn't resist."
        show ot neutral with dissolve
        otr "It's ok, I'll stop."
            
    if(ot_date_name == p.name+", the Brave"):
        show ot c surprised with dissolve
        otr "Oh!"
        otr "[prpg]..."
        $ add_date_score(5)        
        show ot happy with dissolve
        otr "That's a cool name!"
        prpg "Well, thanks."
        otr "Hehe."
            
            
    if(ot_date_name == p.name+" Swiftblade"):
        show ot c surprised with dissolve
        otr "Oh, what a cool name!"
        $ add_date_score(10)
        show ot serious with dissolve
        otr "[prpg]..."
        show ot happy with dissolve
        otr "Yep, that's definitely cool!"
        show ot serious with dissolve
        otr "It makes sense with your class, and it's fun to say."
        show ot happy with dissolve
        otr "Good choice of name!"


    play music m_calm_1
    prpg "By the way..."
    pt "[ot.name]'s character is actually really interesting."
    pt "I'm sure she spent a lot of time picking and choosing cosmetics for her."
    pt "In that case..."
    prpg "[otr.name]..."
    show ot neutral with dissolve
    otr "Hm?"

    menu:
        "Why are you a cat girl? [date_hint_minus_5]":
            prpg "Why are you a cat girl?"
            $add_date_score(-5)
            show ot angry with dissolve
            otr "W-what?"
            show ot serious with dissolve
            otr "Because they're cute, of course!"
            show ot angry with dissolve
            otr "Do you have a problem with that?"
            pt "Wow, she got defensive really quickly."
            prpg "Oh, no, no, of course not."
            show ot serious with dissolve
            otr "Hmpf."
        "You look so cool [date_hint_10]":
            prpg "You character looks so cool!"
            $ add_date_score(10)
            show ot happy with dissolve
            otr "Hehe, thanks!"
            otr "I grided a lot for some of these cosmetics."
            show ot serious with dissolve
            otr "The cat ears themselves are exclusive to an event..."
            show ot sad with dissolve
            otr "I mean... I could go without the tail..."
            show ot serious with dissolve
            otr "But what kind of cat doesn't have a tail, right?"
            show ot neutral with dissolve
            otr "So I kinda {i}had{/i} to get both..."
            show ot blush with dissolve
            otr "Oh-"
            otr "A-anyway..."
            show ot neutral with dissolve
            otr "T-thanks!"
        "You look so pretty [date_hint_10]":
            prpg "You character looks so pretty!"
            $add_date_score(10)
            show ot blush with dissolve
            otr "D-do you think so?"
            show ot neutral with dissolve
            otr "I-I tried to make it look a little bit like me..."
            prpg "That's why it looks so pretty."
            show ot blush with dissolve
            otr "O-Oh..!"
            otr "T-thanks!"


    show ot neutral with dissolve
    otr "Either way..."
    
    $ set_date_step(3)
    if(has_seen_date_step()==False):
        $ see_date_step()
        otr "Let me add you."
        "System" "{color=#ff0}[otr.name]{/color} sent you a friend request!"
        prpg "Oh, right."
        "System" "You and {color=#ff0}[otr.name]{/color} are now friends!"
        show ot happy with dissolve
        otr "Hehe."
        show ot neutral with dissolve
        otr "Okay, now we can go on a quest together."
        show ot serious with dissolve
        otr "You'll need to go on a short tutorial first, but I can help you with that."
        prpg "Ok then."
        prpg "Where should I go?"
        show ot neutral with dissolve
        otr "There's a teleport right there, follow me."
        scene bg rpg_teleport with dissolve
        "You and [otr.name] go to the teleport terminal."
        show bg at blurTransform
        show ot rpg c neutral at leftish with dissolve
        otr "Okay, here's the terminal."
        otr "You can go anywhere from one of these."
        show ot serious with dissolve
        otr "Though I think you can only go to the tutorial at the moment."
        show ot neutral with dissolve
        otr "Just go through the terminal, I'll be right behind you."
        prpg "Ok."
    else:
        show ot serious with dissolve
        otr "We might have to run that beginner dungeon again..."
        otr "At least until you level up."
        prpg "Huh. So the grinding starts now."
        show ot neutral with dissolve
        otr "Kinda..."
        scene bg rpg_teleport with dissolve
        "You and [otr.name] go to the teleport terminal."
        show bg at blurTransform
        show ot rpg c neutral at leftish with dissolve
        otr "Okay, here we go."


    "You interact with the terminal."
    "System" "Quest {color=#0f0} Hunt 5 Giant Crabs (Tutorial){/color} started."
    "System" "Teleporting to the quest map in 3..."
    "System" "Teleporting to the quest map in 2..."
    "System" "Teleporting to the quest map in 1..."
    play sound s_teleport
    scene white with dissolve
    pause 1
    scene bg rpg_lake with dissolve
    play sound s_thud
    scene bg rpg_lake with vpunch

    pt "Ok, here I am."
    "System" "Friend {color=#ff0}[otr.name]{/color} is teleporting to your location..."
    $ set_date_step(4)
    if(has_seen_date_step()==False):
        $ see_date_step()
        pt "Hm, she can teleport to me."
        pt "That's convenient."
    play sound s_teleport
    show bg at blurTransform
    show ot rpg f neutral with dissolve
    pt "There she is."
    show ot c neutral with dissolve
    otr "Okay."
    if(has_seen_date_step()==False):
        $ see_date_step()
        otr "Let me explain how combat works."
    else:
        otr "Let me remind you how combat works."
    menu:
        "Listen carefully [date_hint_5]":
            otr "So, this game's combat is a bit unforgiving."
            otr "You really don't want to get surrounded by enemies."
            otr "It's also really easy to just die, so watch out for that."
            otr "Also, use your skills carefully."
            otr "They have a really long cooldown, so don't try spamming them."
            otr "There's also..."
            "[otr.name] explains everything you need to know."
            prpg "Ok then, I think I got it."
            $add_date_score(5)
            show ot happy with dissolve
            otr "Hehe. I'm sure you can do it."
        "No need to explain [date_hint_0]":
            prpg "I think I'll get the hang of it by trying myself."
            show ot surprised with dissolve
            otr "Oh, okay!"

    otr "Either way, I'll be right here if you need me."
    otr "If you get in trouble I'll join in."
    prpg "Thanks."

    hide ot with dissolve

    pt "So, I guess I should head towards that area..."

    play music m_battle
    scene cut ot_rpg_crabs with dissolve
    "As you approach the quest area, some giant crabs spawn in."

    pt "Ok. Combat time."
    if(has_seen_date_step()==False):
        pt "This is the tutorial, so it shouldn't be this hard."
    else:
        pt "I've already done this once, it shouldn't be too hard."
    pt "How should I go about this?"
    menu:
        "Lure one out [date_hint_10]":
            pt "Ok, [ot.name] said I shouldn't get surrounded."
            pt "I should be able to lure them one by one."
            "As you approach the crabs, one of them starts chasing you."
            show r crab with dissolve
            pt "Ok, it seems to be getting closer."
            pt "The other ones aren't following..."
            pt "Which mean I should-"
            play sound s_swing
            prpg "Strike!"
            play sound s_thud
            show r crab with vpunch
            play sound s_swing
            prpg "And again!"
            play sound s_thud
            show r crab with vpunch
            play sound s_swing
            prpg "And again!!!"
            play sound s_thud
            show r crab with vpunch
            hide r with dissolve
            "System" "Giant Crab defeated (1/5)"
            "[otr.name] shouts from the distance:"
            $add_date_score(10)            
            otr "That's it! You're doing great!"
            prpg "Thanks!"
            scene black with dissolve
            "You lure the crabs one by one until all of them are gone."
        "Rush in [date_hint_minus_5]":
            pt "Ok, I should rush in!"
            scene bg rpg_lake with vpunch
            prpg "Here I go!"
            show bg at blurTransform
            show r crab_team with dissolve
            "The crabs surround you."
            prpg "Wait."
            play sound s_thud
            show r with vpunch
            play sound s_thud
            show r with vpunch
            play sound s_thud
            show r with vpunch
            prpg "F-fuck, I can't move!"
            play sound s_thud
            show r with vpunch
            play sound s_thud
            show r with vpunch
            play sound s_thud
            show r with vpunch
            prpg "They stunlocked me!"
            play sound s_thud
            show r with vpunch
            play sound s_thud
            show r with vpunch
            play sound s_thud
            show r with vpunch
            prpg "I'm gonna di-"
            play sound s_swing
            show cut ot_rpg_saving with vpunch
            play sound s_swing
            show cut ot_rpg_saving with vpunch
            play sound s_swing
            show cut ot_rpg_saving with vpunch
            play sound s_swing
            show cut ot_rpg_saving with vpunch
            play sound s_swing
            show cut ot_rpg_saving with vpunch
            "[otr.name] dashes in to save you!"
            hide cut with dissolve
            play sound s_thud
            hide r with dissolve
            pause 1
            prpg "Wow."
            prpg "She took them down so easily."
            show ot rpg c serious at rightish with dissolve
            $add_date_score(-5)
            otr "See? That's exactly what you {i}shouldn't{/i} be doing."
            otr "What did I tell you?"
            prpg "Um... I thought it would be a bit easier..."
            show ot angry with dissolve
            otr "It would, if you didn't rush in like that."
            show ot neutral with dissolve
            otr "Either way, let's continue."
        "Ask for Molly's help [date_hint_0]":
            prpg "Um... can you help me out [otr.name]?"
            show ot rpg c surprised at rightish with dissolve
            otr "Oh!"
            otr "I guess I can."
            show ot neutral with dissolve
            otr "Hmmm... If that's the case..."
            show ot serious with dissolve
            otr "Let's take them one by one!"
            otr "You take the ones on the left, I take the ones on the right."
            prpg "Roger that!"
            scene black with dissolve
            show cut ot_rpg_saving with dissolve
            "You and [otr.name] take down the crabs together."

    stop music fadeout 4.0
    scene black with dissolve
    play music m_calm_2
    scene bg rpg_lake with dissolve
    show bg at blurTransform
    show ot rpg f neutral with dissolve
    $ set_date_step(4)
    if(has_seen_date_step()==False):
        $ see_date_step()
        otr "... and this should be it for the tutorial."
        show ot happy with dissolve
        otr "Now we can start playing properly!"
        prpg "That's nice."
        prpg "But aren't you, like, really high level?"
        show ot surprised with dissolve
        otr "Oh, don't worry, when we go on a dungeon everyone gets scaled down."
        otr "So, like, it's still fun for everyone."
        show ot happy with dissolve
        otr "I'll still be a bit stronger because of my gear, but it should still be balanced."
        show ot neutral with dissolve
        otr "... I hope so, at least."
        show ot sad with dissolve
        otr "It's kinda my first time playing with someone else..."
        prpg "Well, let's figure it out then."
        show ot happy with dissolve
        otr "Yeah!"
    else:
        otr "... and this should be it for the first part."
        show ot happy with dissolve
        otr "Now we can go to the proper dungeon!"
        show ot blush with dissolve
        otr "I'll try not to mess up this time..."
        prpg "I'm sure we'll have fun either way."
        show ot happy with dissolve
        otr "O-Okay!"



    scene black with dissolve
    "You and [otr.name] go back to the main hub."
    scene bg rpg_teleport with dissolve
    prpg "Ok, so we should go on this {color=#f00}Bone Dungeon{/color}, right?"
    show bg at blurTransform
    show ot rpg c neutral at leftish with dissolve
    otr "Yep, it's that one."
    prpg "Ok, let's go there."
    stop music fadeout 4.0
    "System" "Preparing to enter {color=#f00}Bone Dungeon{/color}..."
    "System" "Scaling all players to the appropriate level..."
    "System" "Teleporting to dungeon map in 3..."
    "System" "Teleporting to dungeon map in 2..."
    "System" "Teleporting to dungeon map in 1..."
    
    play sound s_teleport
    scene white with dissolve
    scene white with dissolve
    scene bg rpg_dungeon with dissolve
    play sound s_thud
    scene bg rpg_dungeon with vpunch    
    play music m_tense_1
    pause 1
    prpg "Here we are."
    prpg "This place looks ominous..."
    prpg "What a tone shift."
    show bg at blurTransform
    show ot rpg f neutral at leftish with dissolve
    otr "Okay, let's go."
    show ot serious with dissolve
    otr "Watch out for the enemies."
    otr "If I remember right these ones should be weak, but there are a lot of them."
    prpg "Noted."
    "You and [otr.name] walk around the dungeon halls."
    prpg "Well, this doesn't look so dange-"
    play music m_battle
    scene bg rpg_dungeon with cum3
    show r skelly as skelly1 at left with dissolve
    show r skelly as skelly2 at right with dissolve
    show r skelly as skelly3 at center with dissolve
    "Three skeletons appeared!"
    otr "Get them!"
    pt "Ok, what should I do?"
    menu:
        "Play aggressively [date_hint_10]":
            pt "They're weak, so I should..."
            play sound s_swing
            pt "Rush in!" with vpunch
            play sound s_thud
            hide skelly3 with dissolve
            pt "One down!"
            play sound s_swing
            pt "And again!" with vpunch
            play sound s_thud
            hide skelly2 with dissolve
            play sound s_swing
            pt "And again!!!" with vpunch
            play sound s_thud
            hide skelly1 with dissolve
            prpg "Ooof..."
            prpg "They're dead!"
            $add_date_score(10)
            show ot rpg f happy at rightish with dissolve
            otr "Hehe, you already got the hang of it!"
            show ot neutral with dissolve
            otr "Watch out, there should be more of them!"
            scene bg rpg_dungeon with cum3
            show r skelly as skelly1 at left with dissolve
            show r skelly as skelly2 at right with dissolve
            show r skelly as skelly3 at center with dissolve
            "More skeletons appear!"
            prpg "Okay then, let's take them down!"            
        "Play defensively [date_hint_5]":
            prpg "Let's be careful..."
            "You slowly approach the enemies."
            pt "I'll block their attacks first..."
            play sound s_thud
            show r skelly as skelly3 with vpunch
            play sound s_thud
            show r skelly as skelly3 with vpunch
            play sound s_thud
            show r skelly as skelly3 with vpunch
            prpg "Now, counterattack!"
            play sound s_swing
            prpg "Take that!" with vpunch
            play sound s_thud
            hide skelly3 with dissolve
            prpg "Okay, one down..."
            prpg "Now, one more time..." 
            play sound s_thud
            show r skelly as skelly2 with vpunch
            play sound s_thud
            show r skelly as skelly2 with vpunch
            prpg "Counterattack!"
            play sound s_swing
            prpg "Hyaaaaa!" with vpunch
            play sound s_thud
            hide skelly2 with dissolve
            prpg "And the last one..." 
            play sound s_thud
            show r skelly as skelly1 with vpunch
            prpg "Final blow!!!"
            play sound s_swing
            prpg "HYAAAAAA!" with vpunch
            play sound s_thud
            hide skelly1 with dissolve
            prpg "Ooof..."
            prpg "They're dead!"
            $add_date_score(5)
            show ot rpg f happy at rightish with dissolve
            otr "Hehe, you're getting good!"
            show ot serious at rightish with dissolve
            otr "You can be a little bit more aggressive though, you'll take less damage that way."
            prpg "Noted!"
            show ot neutral with dissolve
            otr "Watch out, there should be more of them!"
            scene bg rpg_dungeon with cum3
            show r skelly as skelly1 at left with dissolve
            show r skelly as skelly2 at right with dissolve
            show r skelly as skelly3 at center with dissolve
            "More skeletons appear!"
            prpg "Okay then, let's take them down!"          
    
    stop music fadeout 4.0
    scene black with dissolve
    "Eventually you and [otr.name] defeat the enemies."
    play music m_tense_1
    scene bg rpg_dungeon with dissolve
    prpg "That was a tough one."
    show bg at blurTransform
    show ot rpg f serious with dissolve
    otr "Yeah, that was harder than I expected."
    otr "If I had all my levels this would be a breeze."
    show ot happy with dissolve
    otr "But it's more fun this way!"
    prpg "It sure is."
    prpg "Let's move on?"
    show ot serious with dissolve
    otr "Let's go!"

    stop music fadeout 4.0
    scene black with dissolve

    "You and [otr.name] venture deeper in the dungeon."
    "You dispatch more and more waves of enemies."
    "You two are having a lot of fun."

    play music m_tense_1
    scene bg rpg_dungeon with dissolve
    show bg at blurTransform
    show ot rpg f neutral with dissolve
    otr "Okay, this should be the last one before the boss."
    show ot serious with dissolve
    otr "We have to play very carefully around the boss."
    show ot surprised with dissolve
    otr "If we mess up he can one-shot us."
    prpg "That sounds hard."
    show ot serious with dissolve
    otr "It's kinda supposed to be."
    show ot neutral with dissolve
    otr "If everything fails, I have a spell that can help us out."
    otr "I just don't know if I'll have enough time to cast it."
    otr "So, keep that in mind."
    prpg "Roger that!"
    
    "You and [otr.name] move into the final chamber."
    "As you step into the room..."
    play music m_battle
    scene cut ot_rpg_boss with cum3
    "The dungeon boss has appeared!"
    "{color=#f00}Bloodbone, the Archlich" "WRRROOOOOAAAAHHHH!" with vpunch
    prpg "I-It's a giant skull!"
    otr "Sure is!"
    otr "Now watch out, he's gonna get you!"
    "The boss readies his attack."
    otr "Dodge!"
    play sound s_evil_magic
    "Two fireballs come at you!"
    scene cut ot_rpg_boss with hpunch
    "You dodge to the side!"
    pt "Hm, this one is gonna be hard!"
    pt "What should I do?"
    menu:
        #"Play aggressively [date_hint_minus_10]":
        #    $add_date_score(-10)
        #"Play defensively [date_hint_5]":
        #    $add_date_score(5)
        "Support Molly [date_hint_10]":
            prpg "[otr.name]!"
            prpg "I'll draw his attention while you ready your spell!"
            otr "R-roger that!"
            show cut ot_rpg_boss_close with dissolve
            "You get in range of the boss."
            play sound s_evil_magic
            "He throws more fireballs at you!"
            prpg "Dodge!" with hpunch
            play sound s_thud
            prpg "Block!" with vpunch
            "[otr.name] starts reading her spell..."
            pt "That last one dealt more damage than I was expecting..."
            pt "I should try to dodge instead of blocking..."
            play sound s_evil_magic
            "The boss throws more fireballs at you!"
            prpg "Dodge!" with hpunch
            prpg "Dodge!!!" with hpunch
            play sound s_thud
            prpg "Block!" with vpunch
            play sound s_swing
            prpg "Counterattack!!!"
            play sound s_thud
            show cut ot_rpg_boss_close with vpunch
            pt "F-fuck, that dealt almost no damage!"
            pt "[otr.name] is still casting her spell..."
            pt "I don't think I can tank this much longer..."
            play sound s_evil_magic
            "The boss throws more fireballs at you!"
            pt "F-fuck!"
            play sound s_thud
            prpg "Block!" with vpunch
            play sound s_thud
            prpg "Block!" with vpunch
            prpg "Dodge!" with hpunch
            pt "My health is dangerously low..."
            pt "Come on, [otr.name]!"
            play sound s_evil_magic
            "The boss throws more fireballs at you!"
            pt "Fuck- I can't tank this-"
            stop music
            play sound s_holy_magic
            scene white with dissolve
            prpg "What-"
            play sound s_swing
            pause 0.1
            play sound s_swing
            pause 0.1
            play sound s_swing
            pause 0.1
            play sound s_swing
            pause 0.1
            play sound s_thud
            pause 0.2
            play sound s_thud
            pause 0.2
            play sound s_thud
            pause 0.2
            play sound s_swing
            pause 0.2
            play sound s_swing
            pause 0.2
            play sound s_swing
            pause 0.2
            play sound s_holy_magic
            pause 0.2
            play sound s_holy_magic
            pt "What was that!?"
            scene bg rpg_dungeon with cum3
            scene bg rpg_dungeon with cum3
            scene bg rpg_dungeon with cum3
            play sound s_thud
            scene bg rpg_dungeon with vpunch
            "The boss disappears behind a whole screen of numbers and effects."
            prpg "Wow."
            show ot rpg f surprised with dissolve
            otr "Oh."
            play music m_funky
            show ot blush with dissolve
            $ set_date_step(4)
            if(has_seen_date_step()==False):
                $ see_date_step()            
                otr "I didn't think that would kill it in one hit..."
                prpg "Hahahaha!"
                prpg "Well, I'm glad it did, because I was just about to die back there!"
                show ot surprised with dissolve
                otr "What? Already?"
                otr "But it didn't even enter it's second phase..."
                prpg "I have a feeling I might be a bit underleveled for this boss."
                
            else:
                otr "I one-shotted it again."
                otr "And I made sure to cast the spell at a lower level..."
                prpg "Well, I'm glad it did, because I was just about to die back there!"
                show ot surprised with dissolve
                otr "What? Again?"
                otr "But it didn't even enter it's second phase..."
                prpg "Oh."
                prpg "I totally forgot about that."
                prpg "I might still be underleveled for this boss."

            show ot happy with dissolve
            otr "That's... a possibility hahaha."
            show ot neutral with dissolve
            otr "I should've held back a little bit."
            otr "Umm... I guess we should go back to the hub, right?"
            prpg "Yep!"
            $ add_date_score(10)

    stop music fadeout 4.0
    scene black with dissolve
    "You and [otr.name] get teleported to the main hub."
    play sound s_teleport
    play music m_calm_1
    show bg rpg_teleport with dissolve
    show bg at blurTransform
    show ot rpg f sad with dissolve
    otr "Sorry for ruining the boss fight..."
    if(has_seen_date_step()==False):
        otr "I was sure that spell wouldn't kill it in one hit..."
    else:
        otr "I was sure that spell wouldn't kill it in one hit... again..."
    prpg "Hey, it's ok!"
    prpg "Like I said, I was almost dying there."
    prpg "Besides, it still was really cool."
    prpg "I was sure we're gonna wipe there."
    show ot neutral with dissolve
    otr "But we made it! That's what's important!"
    prpg "That's all thanks to you!"
    show ot happy with dissolve
    otr "Hehe."

    show ot surprised with dissolve
    otr "So, did you check your loot?"
    prpg "Oh, I didn't."
    prpg "Let me check."
    "You open up your inventory."
    show r rpg_crystal with dissolve
    
    $ set_date_step(4)
    if(has_seen_date_step()==False):
        $ see_date_step()      
        prpg "All I dropped was this {color=f0f}Bloodbone Crystal{/color}..."
        prpg "Is it worth something?"
        hide r
        play music m_funky
        show ot c blush with vpunch
        otr "EEEEEEEHHHHHHH???"
        prpg "What?"
        otr "T-that item is really, {i}really{/i} rare!"
        otr "It's used for some really strong endgame gear!"
        otr "I-It's like... less than one in a thousand chance to drop!"
        prpg "Oh."
    else:
        prpg "Umm... [otr.name]..."
        prpg "I think I dropped that rare item again..."
        hide r
        play music m_funky
        show ot c blush with vpunch
        otr "EEEEEEEHHHHHHH???"
        otr "AAAGAAAAIIN????"
        prpg "Yea..."
    prpg "I guess I got lucky."
    show ot serious with dissolve
    otr "Lucky is an understatement."
    show ot neutral with dissolve
    otr "So, what are you gonna do with it?"
    prpg "Hmmm... Let's see..."
    menu:
        "Give it to her [date_hint_15]":
            prpg "Here, take it."
            $ add_date_score(15)
            show ot blush with dissolve
            otr "Wait- WHAAAATT??"
            otr "Y-You can't just g-give it away like that!"
            prpg "Well, I guess I can."
            prpg "Besides, you'll probably have a better use for it."
            prpg "As payment I just want you to help me out from time to time."
            show ot neutral with dissolve
            otr "Um... Okay..."
            show ot happy with dissolve
            otr "Thank you so, so much!"
            otr "I'll help you out whenever you need!"
            show ot serious with dissolve
            otr "Oh- With this I can craft a {color=f0f}Soul Reaper Katana{/color}..."
            show ot happy with dissolve
            otr "Thank you!!!"
            pt "It's nice to see her happy that way."
        "Keep to sell [date_hint_5]":
            prpg "Hm... I think I'll try to sell it."
            prpg "It should probably fetch a high price, right?"
            $add_date_score(5)
            show ot sad with dissolve
            otr "I guess that's the smartest choice..."
            show ot neutral with dissolve
            otr "The gold should cover for all your gear until at least mid-game."
            show ot happy with dissolve
            otr "Lucky you!"
        "It's mine! [date_hint_minus_5]":
            prpg "Lucky me!"
            prpg "I guess I'll just keep it until I need it."
            $add_date_score(-5)
            show ot serious with dissolve
            otr "So you're gonna hoard it?"
            prpg "Well... kinda?"
            prpg "You said it was good for endgame, right?"
            prpg "I guess I should wait until then."
            show ot neutral with dissolve
            otr "Well, if you say so..."
            otr "If I were you I'd sell it, but you do you."
            show ot serious with dissolve
            otr "It's your loot after all."

    play music m_calm_2
    scene black with dissolve
    "You and [otr.name] hand out in the main hub for a bit."
    show bg rpg_main with dissolve
    show bg at blurTransform
    show ot rpg f blush with dissolve
    otr "So..."
    otr "What did you think of the game?"
    otr "Did you like it? Are you gonna keep playing? Did you have fun?"
    pt "It's kinda cute she getting nervous like that."
    menu:
        "It was fun [date_hint_10]":
            prpg "It was fun!"
            $ add_date_score(10)
            show ot neutral with dissolve
            otr "I-I'm glad you think that..."
            show ot surprised with dissolve
            otr "T-that's good!"
            prpg "It sure is! hahaha"
        "It was awesome! Thanks! [date_hint_15]":
            prpg "It was awesome!"
            prpg "The game is really fun, the mechanics are tight..."
            prpg "And I always love to spend time with you!"
            prpg "Thanks for introducing me to the game!"
            $add_date_score(15)
            show ot blush with dissolve
            otr "O-oh... T-thanks good to know!"
            otr "I-I think we can play together from time to time then?"
            prpg "Of course!"
            prpg "Whenever you want to!"
            show ot happy with dissolve
            otr "Okay then!"
            otr "It's gonna be so much fun!"
        "Not my thing [date_hint_minus_5]":
            prpg "Well, the game is fun and all..."
            prpg "But I guess it really isn't my thing."
            $add_date_score(-5)
            show ot sad with dissolve
            otr "Oh...."
            otr "T-that's a shame..."
            otr "I thought you'd really like it..."
            show ot neutral with dissolve
            otr "But it's okay, this type of game really isn't for everyone."
            otr "Thanks for trying it out at least!"
  
    $ end_date()

    if(date_score>=date_sex):        
        if(ot.affection<=sceneAffection):
            $increase_affection("ot", 1)
        
        prpg "Well then..."   
        prpg "Are you doing something else tonight?"
        show ot neutral with dissolve
        otr "Hm, I don't think so."
        menu:
            "Invite her to your place":
                prpg "Wanna come to my place?"
                play music m_sexy
                show ot blush with dissolve
                otr "O-Oh!"
                show ot neutral with dissolve
                otr "I-I'd love to!"
                prpg "That's great!"
                prpg "I'll be waiting for you then."
                show ot happy with dissolve
                otr "Okay~"
                jump ot_date_sex
            "Never mind":
                prpg "Actually, I just remembered that I have stuff to do today."
                otr "Oh- Okay."
    else:
        pt "We've had a good time, but it doesn't seem like [ot.name] is in the mood."
        pt "Let's try again next week!"
        
    scene black with dissolve
    
    "You and [ot.name] log off."
    jump my_room

label ot_date_sex:
    $start_replay()
    
    $ has_seen = has_seen_scene("ot_date_sex")
    
    stop music
    scene black with dissolve
    "You and [ot.name] get to your apartment."
    play music m_sexy
    scene bg room_night with dissolve
    p "Here we are." 
    play sound s_switch
    scene bg room_night_lights
    "You turn on the lights."
    show ot date c neutral at rightish with dissolve
    ot "O-Okay..."
    p "Is there something wrong?"
    show ot blush with dissolve
    ot "N-no, no! I'm..."
    if (has_seen==False):
        ot "I'm just a bit nervous..."
        show ot neutral with dissolve
        ot "I didn't think we'd be doing stuff like this so soon..."
        p "Is that a problem?"
        show ot blush with dissolve
        ot "No, it isn't!"
        show ot neutral with dissolve
        ot "I wanna do this too..."
        ot "I'm just..."
        ot "Not used to this kind of stuff..."
        p "Hey, it's ok. We can stop whenever you like."
    else:
        ot "I'm still getting used to this stuff..."
        show ot neutral with dissolve
        ot "I wanna do it too..."

    
    scene black with dissolve

    image cut ot_sex_01 = Movie(play="cut ot_sex_01.webm")
    image cut ot_sex_02 = Movie(play="cut ot_sex_02.webm")
    image cut ot_sex_03 = Movie(play="cut ot_sex_03.webm")
    image cut ot_sex_04 = Movie(play="cut ot_sex_04.webm")
    image cut ot_sex_05 = Movie(play="cut ot_sex_05.webm")
    image cut ot_sex_06 = Movie(play="cut ot_sex_06.webm")
    image cut ot_sex_07 = Movie(play="cut ot_sex_07.webm")

    image cut ot_sex_10 = Movie(play="cut ot_sex_10.webm")
    image cut ot_sex_11 = Movie(play="cut ot_sex_11.webm")


    show cut ot_sex_01 with dissolve
    "You steal a glance at [ot.name]'s breasts."
    if(has_seen==False):
        pt "... not gonna lie, they seem bigger up close."
    else:
        pt "... they're as big as always."
    ot "Um..."
    ot "We should probably take off our clothes, right..."
    play sound s_clothes
    show cut ot_sex_02 with dissolve
    pt "[ot.name]'s breasts!"
    p "Wow, they're amazing!"
    ot "T-thanks...!"
    pt "Damn..."
    ot "I should take off the bra too, right?"
    ot "Just... give me a second."   
    pt "[ot.name]'s naked breasts... I'm about to see them!"
    ot "Okay..." 
    show cut ot_sex_03 with dissolve
    pause 4.0
    show cut ot_sex_04 with dissolve
    pt "Fuck! Her breasts are huge!"
    if(has_seen==False):
        pt "They're even bigger than I thought!"
    pt "They look so soft..."
    p "Do you mind if I-"
    ot "You can touch them."
    ot "I-If you want to..."
    show cut ot_sex_05 with dissolve
    "You get closer to [ot.name]."
    p "You are amazing, [ot.name]."
    ot "T-thanks!"
    p "You still seem a bit nervous."
    p "Just tell me if you want me to stop."
    ot "Okay..."
    show cut ot_sex_06 with dissolve
    "You get a hold of her boobs."
    pt "Damn! They're heavy!"
    pt "And soft!"
    ot "Um... your hands..."
    ot "... feel good!"
    pt "Her boobs... are so erotic!"
    ot "You can be a little rougher..."
    p "You're sure?"
    ot "Y-yeah!"
    show cut ot_sex_07 with dissolve
    "You pinch and pull her nipples."
    ot "Um- Aaaah!"
    show cut ot_sex_06 with dissolve
    p "Was that too much?"
    ot "No, no! T-that..."
    ot "That felt good!"
    show cut ot_sex_07 with dissolve
    "You go back to pinching and pulling her nipples."
    ot "Oh- Mhhhmm!"
    ot "T-that... That is good!"
    ot "Um- Aaah... Hmm!"
    pt "[ot.name]'s moans are cute, but also erotic!"
    ot "Uh- K-Keep going!"
    ot "Mmm..."
    pt "This is so good..."
    p "[ot.name]..."
    show cut ot_sex_05 with dissolve
    ot "Um...?"
    p "I wanna see more."
    ot "Uh- Okay!"
    ot "I can take off my skirt too..."
    show cut ot_sex_08 with dissolve
    if(has_seen==False):
        ot "T-this is a bit embarrassing..."
        p "If that's too much we can-"
        ot "It's okay!"
        ot "I-I want you to see..."
    else:
        ot "It's still a little bit embarrassing, but-"
        ot "I still want you to see..."
    $add_desire("ot",15)
    play sound s_clothes
    show cut ot_sex_09 with dissolve
    pt "[ot.name]'s panties!"
    pt "Fuck, sometimes I forget how amazing [ot.name]'s body is."
    show cut ot_sex_10 with dissolve
    p "Fuck, this is so hot."
    pt "[ot.name]'s pussy..."
    pt "Right there, behind a pretty piece of fabric."
    pt "This is so erotic."
    show cut ot_sex_11 with dissolve
    ot "Um... was that good?"
    p "Fuck yea, you're so hot [ot.name]!"
    ot "T-thanks!"

    if(_in_replay is None):
        if(ot.affection<=6):
            ot "Um..."
            ot "Please don't get mad..."
            p "Um?"
            ot "I-I think this is enough for now..."
            pt "Damn, just when it was starting to get good."
            pt "Well, there's nothing I can do about it."
            pt "If she's uncomfortable, she's uncomfortable."
            p "Hey, it's okay."
            p "We can stop here."
            ot "Okay..."
            stop music fadeout 4.0
            play sound s_clothes
            scene black with dissolve
            "[ot.name] gets dressed again."
            scene bg room_night_lights
            show bg at blurTransform
            show ot date c neutral 
            with dissolve
            ot "I still wanna do more lewd stuff..."
            show ot blush with dissolve
            ot "But I'm sorry! I can't do it today!"
            p "Hey, it's ok! Don't worry about it!"
            p "There's no rush here."
            show ot neutral with dissolve
            ot "T-thanks for understanding."
            scene black with dissolve
            "You wait outside with [ot.name] until she finds a cab back home."
            scene bg room_night with dissolve
            pt "Well, that was a bit anticlimactic."
            pt "But I'm sure next time we can go further."
            pt "She seems to be getting more comfortable anyway."
            pt "Well, either way, a win is a win."
            pt "Now, to take care of this boner..."
            scene black with dissolve
            $pass_time(1)
            jump my_room
        else:
            menu:
                "Continue":
                    p "Should we keep going?"
                    ot "Y-yes!"                
                "Stop here":
                    scene black with dissolve
                    "You decide to stop here."
                    "You wait outside with [ot.name] until she finds a cab back home."
                    $pass_time(1)
                    jump my_room

    ot "I wanna try something I saw in a doujinshi once..."
    ot "S-sit down and take off your pants..."
    play sound s_clothes
    scene black with dissolve
    "You pull out your dick and sit by the side of the bed."
    "[ot.name] gets in between your legs."

    image cut ot_sex_12 = Movie(play="cut ot_sex_12.webm")
    image cut ot_sex_13 = Movie(play="cut ot_sex_13.webm")
    image cut ot_sex_14 = Movie(play="cut ot_sex_14.webm")
    image cut ot_sex_15 = Movie(play="cut ot_sex_15.webm")
    image cut ot_sex_16 = Movie(play="cut ot_sex_16.webm")
    image cut ot_sex_17 = Movie(play="cut ot_sex_17.webm")
    image cut ot_sex_18 = Movie(play="cut ot_sex_18.webm")
    image cut ot_sex_19 = Movie(play="cut ot_sex_19.webm")
    
    image cut ot_sex_22 = Movie(play="cut ot_sex_22.webm")

    show cut ot_sex_12 with dissolve
    "She sandwiches your cock between her boobs."
    if(has_seen == False):
        ot "I-It's bigger than I thought!"
    else:
        ot "It's bigger then what I remember!"
    ot "Um..."
    ot "Let's see if this works..."
    show cut ot_sex_13 with dissolve
    pt "[ot.name]'s soft breasts..."
    pt "The way she's softly pressing them against my shaft..."
    pt "It feels good!"
    show cut ot_sex_14 with dissolve
    ot "I think that's how I should do it, right?"
    ot "Does it feel good?"
    p "Y-yeah! This feels amazing!"
    pt "The softness of her breasts, squeezing and grinding against my cock..."
    pt "Coupled with the erotic sight of her breasts..."
    pt "Feels like a dream!"
    show cut ot_sex_15 with dissolve
    "She keeps moving, squeezing the shaft, stopping right before the glans."
    ot "T-this feels kinda good too..."
    ot "Your hot and hard cock in between my boobs..."
    ot "Am I doing it right?"
    p "Y-yeah, you are."
    ot "C-can I try something else?"
    "You nod."
    show cut ot_sex_16 with dissolve
    "She alternates her breasts."
    pt "Fuck, this feels good!"
    ot "It's getting a bit wet..."
    if(has_seen == False):
        ot "That is precum, right?"
    else:
        ot "Precum already..."
    ot "This means this feels good, right?"
    pt "[ot.name], it feels amazing!"

    show cut ot_sex_17 with dissolve
    pt "The way she's juggling my cock in between her breasts..."
    pt "The constant pleasure makes me so hard!"
    pt "And her breasts..."
    pt "They look so erotic!"
    p "Hey [ot.name]... if we keep this up I might cum!"
    ot "It's okay, I want you to cum too!"
    ot "Um... In that case I should go faster, right?"
    p "Y-yeah-"
    show cut ot_sex_18 with dissolve
    "She starts moving faster, and squeezing harder and harder."
    pt "Fuck, this feels to good!"
    ot "L-Like this, right?"
    p "Y-yeah...!"
    ot "I don't know why..."
    ot "But this feels really good too..."
    show cut ot_sex_19 with dissolve
    pt "[ot.name]'s gigantic breasts, squeezing down my cock..."
    pt "Fuck, this is too much for me to handle."
    p "[ot.name], I'm -"
    ot "Yes! I wanna see you cum!"
    ot "I wanna see you cum [p.name]!"
    show cut ot_sex_20 with cum1
    show cut ot_sex_20 with cum2
    show cut ot_sex_21 with cum3
    ot "Oh-!"
    "Cum splashes onto her face."
    show cut ot_sex_22 with dissolve
    ot "You came... a lot."
    p "T-that's thanks to you."
    ot "Hehe, that's good."
    ot "This..."
    ot "I like this a lot too..."
    $ add_desire("ot",15)
    if(_in_replay is None):
        if(ot.affection<=8):
            ot "But... Um..."
            ot "Please don't get mad..."
            p "?"
            ot "I-I think this is enough for now..."
            pt "Damn, just when it was starting to get good."
            pt "Well, there's nothing I can do about it."
            pt "If she's uncomfortable, she's uncomfortable."
            p "Hey, it's okay."
            p "We can stop here."
            ot "Okay..."
            stop music fadeout 4.0
            play sound s_clothes
            scene black with dissolve
            "[ot.name] gets dressed again."
            scene bg room_night_lights
            show bg at blurTransform
            show ot date c neutral 
            with dissolve
            ot "I still wanna do more lewd stuff..."
            show ot blush with dissolve
            ot "But I'm sorry! I can't do it today!"
            p "Hey, it's ok! Don't worry about it!"
            p "There's no rush here."
            show ot neutral with dissolve
            ot "T-thanks for understanding."
            scene black with dissolve
            "You wait outside with [ot.name] until she finds a cab back home."
            scene bg room_night with dissolve
            pt "Well, that was a bit anticlimactic."
            pt "But I'm sure next time we can go further."
            pt "She seems to be getting more comfortable anyway."
            pt "Well, either way, a win is a win."
            pt "At least I came this time!"
            pt "Gotta be prepared for multiple turns next time."
            scene black with dissolve
            $pass_time(1)
            jump my_room
        else:
            menu:
                "Continue":
                    ot "Um... I guess we can keep going, right?"
                    p "Of course!"

                "Stop here":
                    scene black with dissolve
                    "You decide to stop here."
                    "You wait outside with [ot.name] until she finds a cab back home."
                    $pass_time(1)
                    jump my_room

    scene black with dissolve
    "You give [ot.name] a tissue to clean up her face."
    p "Get on the bed, now it's my turn."
    
    image cut ot_sex_23 = Movie(play="cut ot_sex_23.webm")
    image cut ot_sex_24 = Movie(play="cut ot_sex_24.webm")
    image cut ot_sex_25 = Movie(play="cut ot_sex_25.webm")
    image cut ot_sex_26 = Movie(play="cut ot_sex_26.webm")
    image cut ot_sex_27 = Movie(play="cut ot_sex_27.webm")
    image cut ot_sex_28 = Movie(play="cut ot_sex_28.webm")
    image cut ot_sex_29 = Movie(play="cut ot_sex_29.webm")
    image cut ot_sex_30 = Movie(play="cut ot_sex_30.webm")
    image cut ot_sex_31 = Movie(play="cut ot_sex_31.webm")

    image cut ot_sex_33_in = Movie(play="cut ot_sex_33_in.webm")
    image cut ot_sex_33_out = Movie(play="cut ot_sex_33_out.webm")

    
    "[ot.name] takes off her panties, and get on the bed."
    show cut ot_sex_23 with dissolve
    pt "[ot.name]'s pussy..."
    pt "Just seeing it makes me so hard."
    if(has_seen == False):
        ot "Um... be gentle..."
        p "Don't worry."
    else:
        ot "Go on..."
    p "I'll put it in."
    ot "O-Okay..."
    show cut ot_sex_24 with dissolve
    pause 0.9
    show cut ot_sex_25 with dissolve
    ot "Aaaaah-"
    ot "I-It's in!"
    pt "[ot.name]'s insides..."
    pt "Her pussy feels so hot and wet..."
    pt "It's hugging my cock really tight!"
    if(has_seen == False):
        p "Are you ok?"
        ot "Y-yeah!"
        ot "Your cock inside me... it feels good!"
        ot "I'm just- aaah- not used to it..."
        ot "{size=14}... it's so different from my dildo...{/size}"
    else:
        ot "Your cock inside me... it feels good!"
        ot "{size=14}... it's way better than my dildo...{/size}"
        
    p "Should I start moving?"
    ot "Y-yeah!"
    show cut ot_sex_26 with dissolve
    "You gently start moving back and forth."
    ot "Um... Aaah!"
    ot "Mmmhmm!"
    pt "[ot.name]'s little moans..."
    pt "They're so erotic!"
    show cut ot_sex_27 with dissolve
    pt "Her boobs jiggle every time I thrust..."
    pt "Fuck, this feels so good!"
    ot "Hmm- Aaah!"
    ot "T-this... is really good!"
    ot "S-sex feels great!"
    show cut ot_sex_28 with dissolve
    "You start going faster."
    ot "Oh- Mhhm!"
    ot "Aaah- Mmhmm..."
    ot "T-that g-good!"
    ot "K-keep- Mmhmm..."
    ot "Keep going!"
    show cut ot_sex_29 with dissolve
    pt "[ot.name]'s body is amazing!"
    pt "She's so wet, and if feels so good..."
    pt "I can't control myself anymore..."
    show cut ot_sex_30 with dissolve
    ot "Um- Aaaah!"
    ot "W-whoa- T-this... Mmhmm!"
    "You thrust faster and faster."
    pt "Her boobs... bouncing around like that..."
    pt "Are so erotic!"
    show cut ot_sex_31 with dissolve
    ot "[p.name]... I-I think..."
    ot "I-If you keep this up- Mmhmm!"
    ot "I-I think I'm gonna cum!"
    p "I'm almost there too!"
    ot "T-that's g-great!"
    ot "L-let's cum together!"

    menu:
        "Cum inside":
            show cut ot_sex_32_in with cum1
            show cut ot_sex_32_in with cum2
            show cut ot_sex_32_in with cum3
            ot "Mhm- Aaaaaaahhhhh!"
            ot "T-this is so goooooood!"
            pt "Fuck, [ot.name] is out of this world..."
            show cut ot_sex_33_in with dissolve
            "Cum drips from [ot.name] as you pull out."
            ot "Y-you came so much..."
            ot "Uff- I can feel it inside..."
            ot "T-this was amazing!"
        "Cum outside":
            show cut ot_sex_32_out with cum1
            show cut ot_sex_32_out with cum2
            show cut ot_sex_33_out with cum3
            ot "Mhm- Aaaaaaahhhhh!"
            ot "Ooh- Mhhhm..."
            ot "Y-your cum... all over me..."
            ot "I-I love it..."
    $add_desire("ot",-50)
    scene black with dissolve
    "You two rest a little bit together."
    "After a while, [ot.name] gets dressed again."
    scene bg room_night_lights with dissolve
    show bg at blurTransform
    show ot date c neutral with dissolve
    ot "T-this was really really good..."
    show ot blush with dissolve
    ot "L-Let's do more of this, okay?"
    p "Of course!"
    scene black with dissolve
    "You wait outside with her until she finds a cab."
    scene bg room_night with dissolve 
    pt "That was straight up amazing!"
    pt "[ot.name] is really something else..."
    pt "She's a bit shy, but she's lewder then she looks like."
    pt "We're gonna have so much fun together."
    pt "Fuck, I can't wait to do this again."
    scene black with dissolve


    window hide
    $ renpy.end_replay()
    $ unlock_scene("ot_date_sex")
    $ pass_time(1)

    jump my_room

label ot_locker_sex_prep:
    $ sceneAffection = 10
    
    $ has_seen = has_seen_scene("ot_locker_sex")

    stop music fadeout 4.0
    pt "Okay, time to change..."
    pt "Wait..."
    play music m_funky
    show ot uniform f neutral with dissolve
    show bg at blurTransform
    pt "[ot.name]!?"
    if(has_seen==False):
        pt "What is she doing here!?"
        show ot c blush with dissolve
        ot "Ooh- H-Hi [p.name]!"
        p "[ot.name]?"
        p "What are you doing here?"
        ot "Oh- T-that!"
    else:
        show ot c blush with dissolve
        ot "H-Hi [p.name]..."
    
    show ot sad with dissolve
    ot "Y-You see..."
    ot "I-It's been some time since we've had sex..."
    ot "And m-"
    show ot blush with dissolve
    ot "M-Masturbating isn't cutting it anymore... so..."

    if(will_jd_cockblock()==True):
        if(has_seen==True):
            $ who_cockblock = "ot"
            jump jd_cockblock_locker

    $ playIfNotPlaying(m_sexy)
    show cut ot_locker_sex_prep with dissolve
    ot "D-Do you wanna have sex?"
    ot "L-Like... Right now?"

    
    if(ot.affection<sceneAffection):
        $ increase_affection("ot", 1)

    pt "Oh wow!"
    pt "She's not wearing any panties!"
    pt "Fuck, she must be so wet right now..."
    pt "But we're still in school..."
    pt "What should I do?"


    menu:
        "Have sex":
            if timeOfDay=="morning":
                $ pass_time(1)
            p "How could I say no?"
            p "Lay on the ground."
            ot "O-Okay..."
            jump ot_locker_sex

        

        "Ask for something else" if (has_seen_scene("ot_locker_sex")):
            p "I'm actually thinking of something else..."
            scene black with dissolve
            if(unlock_desire and ot.affection>=9):
                show screen DesireUI("ot")            
            show bg locker_boy at blurTransform
            show ot uniform c neutral
            with dissolve
            ot "What is it?"
            jump ot_locker_call_menu


        "It's too risky":
            p "Hmm... how to even say that..."
            p "I think it's too risky to do it in school."
            p "I'm sure you'll understand..."
            play music m_funky
            scene bg locker_boy at blurTransform
            show ot uniform c blush
            with vpunch
            ot "O-Oh y-yeah."
            ot "Y-You're right..."
            show ot sad with dissolve
            ot "S-sorry for suggesting that..."
            p "Hey, hey, it's ok!"
            p "It's just that it's risky in school..."
            show ot blush with dissolve
            ot "Y-You're right..."
            scene bg locker_boy with dissolve
            "She gets out of the lockers feeling a bit disappointed."            
            scene black with dissolve
            scene bg locker_boy  with dissolve
            jump locker_choice_menu

label ot_locker_sex:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)

    scene black with dissolve

    "You both get on the ground."
    "Your insert into [ot.name] with no resistance."
    
    image cut ot_locker_sex_01 = Movie(play="cut ot_locker_sex_01.webm")
    image cut ot_locker_sex_02 = Movie(play="cut ot_locker_sex_02.webm")
    image cut ot_locker_sex_03 = Movie(play="cut ot_locker_sex_03.webm")
    image cut ot_locker_sex_04 = Movie(play="cut ot_locker_sex_04.webm")

    show cut ot_locker_sex_01 with dissolve
    ot "Mhm... Aaaahh..."
    "[ot.name] lets out soft moans as you thrust into her."
    pt "Damn, [ot.name]'s boobs are amazing!"
    pt "The way they move every time I thrust..."
    ot "Mhm.. Aaah... MMh-!"
    pt "[ot.name]'s soft little moans..."
    pt "They're so cute!"
    show cut ot_locker_sex_02 with dissolve
    ot "It..."
    ot "It feels really good..."
    ot "S-Sex... Mhm- I-Is really good!"
    pt "[ot.name] must be really horny..."
    p "I'll start going faster, ok?"
    ot "Y-Yeah..."
    show cut ot_locker_sex_03 with dissolve
    ot "Ooh- Aaahh!"
    ot "Mmmmhmm-...!"
    pt "Fuck, this feels amazing!"
    pt "She is so wet right now..."
    ot "Mh- Oooh...!"
    ot "[p.name]... T-That's it..."
    ot "T-That's the spot...!"
    show cut ot_locker_sex_04 with dissolve
    "Her breasts bounce up and down with your movement."
    pt "[ot.name]'s breasts are so erotic..."
    pt "Her whole body is straight up amazing!"
    ot "Ooh- Mmhm..!"
    ot "Mmmh- [p.name]..."
    ot "I might..."
    ot "I-I'm about to cum...!"
    p "Let's do it together then!"
    ot "Y-Yes...!"
    ot "T-Together!"
    menu:
        "Cum inside":
            show cut ot_locker_sex_05_in with cum1
            show cut ot_locker_sex_05_in with cum2
            show cut ot_locker_sex_05_in with cum3
            ot "Ooh- AaaaAAAAaaaAaaahhh...!"
            ot "T-this..."
            ot "Y-your cum..."
            ot "Deep inside me..."
            ot "S-Sex is really amazing!"
        "Cum outside":
            show cut ot_locker_sex_05_out with cum1
            show cut ot_locker_sex_05_out with cum2
            show cut ot_locker_sex_06_out with cum3            
            ot "Ooh- AaaaAAAAaaaAaaahhh...!"
            ot "T-this..."
            ot "Y-your cum..."
            ot "All over me me..."
            ot "S-Sex is really amazing!"

    
    
    scene black with dissolve
    "After some time, you clean yourselves up."

    $ renpy.end_replay()
    $ add_desire("ot",-50)
    $ unlock_scene("ot_locker_sex")   

    scene bg locker_boy at blurTransform
    show ot uniform c blush
    with dissolve
    ot "That-"
    ot "That was really good."
    ot "We..."
    ot "We could do this more often..."
    
    scene black with dissolve
    if(got_changed==False):
        "Eventually, you got changed and went to class."
        $got_changed =True
    
    jump class

label ot_sit_behind:
    show cut sit_ot with dissolve
    pt "Okay, here I am."
    if(ot.affection<4):
        pt "[ot.name] seems to be paying attention, I'll try not to bother her."
        pt "She's such a nice girl. And with big boobs no less!"
        pt "Being so close to her if filling me with lewd thoughts..."

    $ isCommando = ot.desire>=90

    if(isCommando==False):
        $ skirtUp = WeightedChoice([
                                    ("yes", 0.3),
                                    ("no", 0.7)
                                    ])

        if(fakeLuck==True or ot.desire>=70):
                $skirtUp = "yes"

        if(skirtUp=="no"):
            show cut sit_ot_skirt with dissolve
            pt "She's got a fine ass, though."
            pt "I can't start having lewd thoughts right now."
            pt "Class is gonna be hard..."
        
        else:
            show cut sit_ot_panties with dissolve
            pt "HER PANTIES!"
            pt "Her skirt folded over when she sat down!"
            pt "Did she notice?"
            pt "This is a great opportunity."

            menu:
                "Drop an eraser":
                    pt "I gotta be subtle about this..."
                    "You drop your eraser, but nobody seems to notice it."
                    pt "Now to retrieve it..."
                    show cut sit_ot_close with dissolve
                    pt "She's... right there..."
                    pt "Such a cute ass!"
                    pt "I gotta resist the urge!"
                    if(has_pic("pic ot_class_panties") == False):
                        pt "If I'm fast I can take a picture with my phone..."
                        pt "Should I take a picture?"
                        menu:
                            "Yes":
                                $unlock_pic("pic ot_class_panties")
                                play sound s_pic                        
                                hide black
                                show black
                                show pic ot_class_panties with pic_flash
                                pause
                                pt "Yes!"
                                pt "Looks like she didn't notice it."
                                pt "Now I need to act natural."
                            "No":
                                pt "Better not risk it."
                
                    scene cut sit_ot with dissolve
                    "You retrieve your eraser and sit down."
                    pt "Great, now I have a boner..."
                "Do nothing":
                    pt "I should leave it. She's gonna notice sooner or later."

    if(isCommando==True):
        stop music fadeout 4.0
        show cut sit_ot_commando_1 with dissolve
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
                show cut sit_ot_commando_2 with dissolve
                pt "Fuck!"
                pt "She's not wearing anything at all!"
                pt "... is this on purpose?"
                pt "Or did she just forget them, somehow?"
                pt "..."
                pt "[ot.name]'s bare ass is just..."
                pt "Damn, I wanna mess with her so bad."
                pt "But it's to risky to do anything in class."                
                show cut sit_ot_commando_1 with dissolve
                "You get back to your seat."
                pt "Well..."
                pt "At least I have a nice view for the class."
                show cut sit_ot_commando_3 with dissolve
                pt "...!"
                pt "Wait..."
                pt "Did she notice me!?"
                pt "She's blushing..."            
                $ add_desire("ot",5)
                pt "So it was on purpose!?"    
                scene black with dissolve
                show cut sit_ot with dissolve
                "She gets back to her original position."
                pt "[ot.name]..."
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

label ot_locker_changing:
    pt "I can see someone!"
    
    play music m_sexy

    if(ot.desire<95):
        show cut otaku_changing with dissolve
        pt "It's [ot.name]!"
        pt "She's not wearing a bra!"
        pt "Her breasts are amazing!"
        ot "I shouldn't have stayed up playing all night..."
        ot "Hope I'm not too late..."
        pt "Damn, look at her boobs!"
        pt "[ot.name] is so hot..."

        if(has_pic("pic ot_changing") == False):
            pt "If I'm fast I can take a picture with my phone..."
            pt "Should I take a picture?"
            menu:
                "Yes":
                    $unlock_pic("pic ot_changing")
                    play sound s_pic
                    scene black
                    show pic ot_changing with pic_flash
                    pause
                    pt "Yes!"
                    pt "I've got a photo of [ot.name]'s body!"
                    pt "It's a shame my angle is so limited..."
                "No":
                    pt "Better not risk it."
            
            scene black with dissolve
            scene bg locker_boy  with dissolve

            pt "Wow, that was great!"
            pt "I need to thank that pervert teacher one of those days."
            pt "I'll just change real quick!"
    else:        
        image cut ot_locker_mast_1 = Movie(play="cut ot_locker_mast_1.webm")
        show cut ot_locker_mast_1 with dissolve
        pt "Wait..."
        pt "She's masturbating!?" with vpunch
        pt "Fuck!"
        pt "She must be so horny to start masturbating right there in the lockers!"
        ot "Mmmh... Y-Yes..."
        ot "Mmmhm- Aaah!"
        pt "I can hear her moaning..."
        ot "T-this..."
        ot "Hmm- T-this feels so good!"
        ot "Oooh...!"
        pt "Fuck, look at her breasts!"
        pt "And she's really going at it!"
        ot "Aah- Hhhm..."
        ot "I'm-"
        ot "I'm gonna cum...!"
        ot "Mmhnm-...!"
        show cut ot_locker_mast_2 with cum1
        show cut ot_locker_mast_2 with cum2
        show cut ot_locker_mast_2 with cum3
        ot "Mmhm- AaaAAAAaaahhh...!"
        ot "I- I came..."
        ot "That- That was good..."
        $ add_desire("ot",-20)
        ot "I-In the school lockers even..."
        ot "Just like that doujinshi..."

        scene black with dissolve        
        $ unlock_achievement("a_locker_masturbation")
        scene bg locker_boy  with dissolve

        pt "[ot.name] is so horny right now..."
        pt "We need to find time to fuck!"
        pt "Now to take care of this boner and change into my uniform..."
    
    jump hallway

label ot_shower_sex:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)

    scene black with dissolve
    "You follow her into the showers, taking care to not be noticed."
    
    image cut ot_shower_sex_1 = Movie(play="cut ot_shower_sex_1.webm")
    image cut ot_shower_sex_2 = Movie(play="cut ot_shower_sex_2.webm")
    image cut ot_shower_sex_3 = Movie(play="cut ot_shower_sex_3.webm")
    image cut ot_shower_sex_4 = Movie(play="cut ot_shower_sex_4.webm")


    show cut ot_shower_sex_prep with dissolve
    ot "We managed to get in..."
    ot "We don't have much time, okay?"
    p "Okay."
    p "..."
    p "You look really good in a swimsuit."
    ot "Oh- T-thanks...!"
    ot "T-that..."
    ot "That means a lot..."

    scene black with dissolve
    "You turn on the shower to drown out the sounds."
    "[ot.name] leans against the wall."

    show cut ot_shower_sex_1 with dissolve
    ot "Mmh- AaAah!"
    ot "I-It... It went in so easy!"
    p "It's because you're so wet."
    p "And not just because of the water..."
    ot "S-shut up...!"
    ot "Mmhm- T-There's no way I wouldn't get wet..."
    ot "Uhm... aAah... Mmmh..."
    pt "[ot.name] is already moaning quite a lot..."
    pt "She must be really into it."
    show cut ot_shower_sex_2 with dissolve
    pt "[ot.name]'s body is just spectacular!"
    pt "And her swimsuit defines it on all the best places." 
    ot "Mmhm... A-Aaah..."
    pt "Her pussy feels amazing!"
    pt "She's even more wet than usual..."
    pt "Is it because we're doing in the showers?"
    ot "[p.name]..."
    ot "Y-You can go faster..."
    show cut ot_shower_sex_3 with dissolve
    p "Roger that!"
    "You start going faster and faster."
    ot "Aaa- Mmhm! Y-You're..."
    ot "You're going too fast!"
    p "Is that bad?"
    ot "N-No... I-It..."
    ot "It feels really good!"
    ot "It..."
    ot "It's really good!" 
    show cut ot_shower_sex_4 with dissolve
    pt "[ot.name]'s breasts bounce every time I thrust!"
    pt "Seeing her from behind like that..."
    pt "That's an amazing view!" 
    ot "[p.name]..."
    ot "We don't have much time..."
    ot "I'm..."
    show cut ot_shower_sex_3 with dissolve
    ot "I'm almost there!"
    p "I'm close too..."
    ot "L-Let's do it!"
    ot "L-Let's cum together!"

    menu:
        "Cum inside":
            show cut ot_shower_sex_5_in with cum1
            show cut ot_shower_sex_5_in with cum2
            show cut ot_shower_sex_5_in with cum3
            ot "MMmmmh- OooOohhhh..!"
            ot "Mmmhhhmmm...!"
            ot "All inside me..."
            ot "T-That... Uhm..."
            ot "That was straight out of a hentai!"
        "Cum outside":
            show cut ot_shower_sex_5_out with cum1
            show cut ot_shower_sex_5_out with cum2
            show cut ot_shower_sex_6_out with cum3
            ot "MMmmmh- OooOohhhh..!"
            ot "Mmmhhhmmm...!"
            ot "All over me..."
            ot "T-That... Uhm..."
            ot "That was straight out of some doujinshi..."

    
    $ add_desire("ot",-50)

    scene black with dissolve
    "You clean yourselves up and leave the showers."

    show bg swimming_pool at blurTransform
    show ot swim c neutral
    with dissolve
    ot "T-Thankfully nobody noticed..."
    show ot serious with dissolve
    ot "T-This is dangerous!"
    ot "What if we got caught!?"
    ot "We can't keep doing that!"
    p "Well, to be fair..."
    p "I only asked."
    p "You're the one that accepted it."
    show ot surprised with dissolve
    ot "Ah..."
    show ot blush with dissolve
    ot "I-I guess you're right..."

    
    scene black with dissolve

    "You spend the rest of the morning with [ot.name]."
    "Eventually you go back to town."

    $ renpy.end_replay()
    $ unlock_scene("ot_shower_sex")
    $ unlock_achievement("a_ot_shower_sex")

    
    $ pass_time(1)
    jump main_map

label ot_rooftop_bj:
    $ start_replay()
    
    $ has_seen = has_seen_scene("ot_rooftop_bj")

    $ playIfNotPlaying(m_sexy)


    scene black with dissolve
    "You two go to a corner of the rooftop."
    "[ot.name] gets on her knees."

    
    image cut ot_rooftop_bj_1 = Movie(play="cut ot_rooftop_bj_1.webm")
    image cut ot_rooftop_bj_2 = Movie(play="cut ot_rooftop_bj_2.webm")
    image cut ot_rooftop_bj_3 = Movie(play="cut ot_rooftop_bj_3.webm")
    image cut ot_rooftop_bj_4 = Movie(play="cut ot_rooftop_bj_4.webm")
    image cut ot_rooftop_bj_5 = Movie(play="cut ot_rooftop_bj_5.webm")
    
    
    show cut ot_rooftop_bj_1 with dissolve
    ot "We gotta be quick, okay?"
    p "If you say so..."
    ot "Umm..."
    ot "Y-You're really hard already..."
    p "How could I not?"
    ot "Well..."
    ot "T-That's fair..." 
    show cut ot_rooftop_bj_2 with dissolve
    "[ot.name] unbuttons her shirt and starts sucking."
    if(has_seen==False):
        ot "*slrp* Ahm I dhoing it rhigh?"
    else:
        ot "*slrp* Dho you lhike that?"
    pt "Fuck, her blowjob feels great!"
    pt "She's moving her tongue against my shaft..."
    p "I-It feels amazing!"
    if(has_seen==False):
        p "When did you learn to do that...?"
    show cut ot_rooftop_bj_3 with dissolve
    if(has_seen==False):
        ot "*slrp* There's this dhoujshinhi..."
    else:
        ot "*slrp* Jhust lhike that  dhoujshinhi..."
    ot "*slrp* *slrp*"
    "She keeps sucking while stroking you cock."
    pt "She's really good at it!"
    p "Hey [ot.name]..."
    p "Can you take off your bra?"
    ot "Ohkhay..."
    show cut ot_rooftop_bj_4 with dissolve
    "She shifts her bra, and starts sucking harder." 
    pt "Fuck! She's really going at it!"
    ot "*slrp* *ghuhh* *slrrp*"
    pt "Those lewd sounds whenever she moves!"
    pt "Her boobs also bounce around with her movement..."
    show cut ot_rooftop_bj_5 with dissolve
    pt "I'll never get tired of seeing [ot.name]'s boobs."
    pt "Her breasts are amazing!" 
    ot "*slrrrpp* *slrp* *slrp*"
    pt "She's going really hard..."
    p "[ot.name]... if you keep this up..."
    p "I'm gonna cum at any time..."
    show cut ot_rooftop_bj_4 with dissolve
    ot "Gho ahead..."
    ot "Whe ahre ahlmost out ohf thime..."
    pt "Fuck- I can't take it anymore!"

    show cut ot_rooftop_bj_6 with cum1
    show cut ot_rooftop_bj_6 with cum2
    show cut ot_rooftop_bj_7 with cum3
    
    ot "Mmmh- Ooh!"
    ot "You came so much..."
    $ add_desire("ot",15)
    ot "It went everywhere..."
    ot "Did it feel good?"
    p "Of course! You are amazing [ot.name]!"
    ot "Hehe."
    ot "Now I need to find a way to clean this up..."
    
    scene black with dissolve

    "You two do your best to clean up, and return to class."

    $ renpy.end_replay()
    $ unlock_scene("ot_rooftop_bj")
    $ unlock_achievement("a_ot_rooftop_bj")
    jump class

label ot_private_stream:
    $ start_replay()
    $ has_seen = has_seen_scene("ot_private_stream")

    image cut ot_private_stream_1 = Movie(play="cut ot_private_stream_1.webm")
    image cut ot_private_stream_2 = Movie(play="cut ot_private_stream_2.webm")
    image cut ot_private_stream_3 = Movie(play="cut ot_private_stream_3.webm")
    image cut ot_private_stream_4 = Movie(play="cut ot_private_stream_4.webm")

    show cut ot_private_stream_prep_1 with dissolve
    ot "Oh- Just one minute guys-"
    ot "I just got a message..."
    ot "Umm... It's from [p.name]."
    $ playIfNotPlaying(m_sexy)
    show cut ot_private_stream_prep_2 with dissolve
    if(has_seen==False):
        ot "EEeeeeh~! Y-You wanna do what!?"
    else:
        ot "Eeehh~! You wanna do that again!?"
    ot "..."
    show cut ot_private_stream_prep_1 with dissolve
    ot "Um... Y-You're sure!?"
    ot "..."
    show cut ot_private_stream_prep_2 with dissolve
    ot "O-Okay..."
    show cut ot_streaming_happy with dissolve
    ot "H-Hey everyone- I'm gonna end the stream a bit earlier today..."
    ot "See you tomorrow!"
    scene black with dissolve
    "She ends the current stream, then goes into a call with just you."
    show cut ot_private_stream_prep_3 with dissolve
    ot "W-We're private now..."
    p "That's good."
    if(has_seen==False):
        ot "If you waited a little bit we could do this in person, you know?"
        p "Yeah, but I couldn't resist..."
        p "It's also hot in its own way, right?"
        p "I mean- You've send me nudes before-"
        ot "Y-You're right..."
        p "So..."
        p "Will you show these boobs for me?"
        ot "Y-Yes..."
    else:        
        ot "Y-You really like this sort of thing, don't you?"
        p "Yeah, of course!"
        p "It's really hot!"
        p "Don't you agree?"
        ot "Y-You're right..."
        p "So..."
        p "Will you show these boobs again for me?"
        ot "Y-Yes..."
    play sound s_clothes
    show cut ot_private_stream_prep_4 with dissolve
    p "Wow, they never cease to amaze me."
    ot "You like them so much..."
    ot "A-Are you hard right now?"
    p "Yeah."
    ot "I'm starting to get wet too..."
    scene black with dissolve
    "You two start masturbating together."

    
    show cut ot_private_stream_1 with dissolve
    ot "Mmmhmm..."
    ot "Aaaahh-"
    "[ot.name] keeps massaging her breasts while masturbating."
    ot "[p.name]... I want you to be here with me..."
    ot "Do you like what you see?"
    p "Yeah, of course!"
    p "Your body is amazing [ot.name]!"
    ot "Mmh- I'm glad you like it~"
    p "You're so hot."
    p "Why don't you show me more?"
    ot "M-More?"
    ot "You mean- Mmmhm- Down there?"
    p "Yea."
    ot "Okay~"
    scene black with dissolve
    "[ot.name] moves her webcam to below her desk."
    show cut ot_private_stream_2 with dissolve
    ot "Mmmhm- I-is that better?"
    p "Fuck, yes!"
    pt "Damn- [ot.name]'s pussy is in full view!"
    pt "She's rubbing it so gently..."
    p "You're amazing [ot.name]!"
    ot "Mmh- T-thanks!"
    show cut ot_private_stream_4 with dissolve
    "[ot.name] starts going faster."
    ot "Mmh- T-This feels so good!"
    ot "[p.name]-"
    ot "I want [p.name]'s cock...!"
    pt "Fuck, she's going so fast!"
    pt "I can hear the wet noises every time she moves!"
    pt "This is so lewd..."
    ot "[p.name]..."
    scene black with dissolve
    "She returns the camera to its original place."
    show cut ot_private_stream_3 with dissolve
    ot "[p.name]... I'm almost there..."
    ot "I wanna cum for you...!"
    "She starts moving even faster after that."
    pt "She's so hot!"
    pt "Her breasts are bouncing around like crazy!"
    ot "[p.name]...-!"
    ot "I'm cumming-"
    show cut ot_private_stream_5 with cum1
    show cut ot_private_stream_5 with cum2
    show cut ot_private_stream_5 with cum3
    ot "Mmmhmm- AAaaaAAAaaaahhh!"
    ot "Uhhf... Uhf..."
    $ add_desire("ot",-20)
    ot "Masturbating with you..."
    ot "It's so good!"
    p "Damn, you were great [ot.name]!"
    ot "T-Thanks..."
    ot "Uhf... A-Aaah..."
    ot "T-That was... intense..."

    scene black with dissolve

    "You talk a little bit more, but eventually you disconnect."
    pt "That was hotter than I expected!"
    pt "It's always nice to see [ot.name]'s lewd side like that."

    $ renpy.end_replay()
    $ unlock_scene("ot_private_stream")
    $ unlock_achievement("a_ot_private_stream")
    $ pass_time(1)
    jump my_room

label ot_other_girls:
    play music m_calm_2
    p "Hey, [ot.name]."
    show ot c neutral with dissolve
    ot "Hm?"
    p "I've been meaning to ask..."
    p "How do you feel about the other girls?"
    show ot surprised with dissolve
    ot "The other girls, you say?"
    show ot happy with dissolve
    ot "We've become friends already!"
    show ot sad with dissolve
    ot "Which is funny, because I'm not really good with this kind of thing..."
    show ot neutral with dissolve
    ot "But [pr.name] being there helped a lot!"
    ot "Since we already know each other from the swimming classes, that is."
    show ot sad with dissolve
    ot "[oj.name] still scares me a little bit..."
    show ot neutral with dissolve
    ot "But [pr.name] always tells me she's more friendly than she looks like..."
    show ot surprised with dissolve
    ot "Oh, and [sp.name] and [sh.name]!"
    show ot happy with dissolve
    ot "They're always together, which is really fun."
    show ot neutral with dissolve
    ot "They look like really, {i}really{/i} good friends!"
    show ot serious with dissolve
    ot "[sp.name] is a little bit loud for me sometimes, honestly..."
    show ot happy with dissolve
    ot "But I've been hanging out with [sh.name]!"
    show ot neutral with dissolve
    ot "So..."
    show ot happy with dissolve
    ot "You could say we're doing really well!"
    p "That's good to know!"
    if(pr.affection>=5 or sp.affection>=5 or sh.affection>=5 or oj.affection>=5):
        $ talk_other_girls_ot = True
        show ot serious with dissolve
        ot "B-But... since you asked..."
        stop music
        show ot blush with dissolve
        ot "You're going on dates with them too... right?"
        play music m_sexy        
        p "Oh- Y-Yes..."
        p "We've been going out sometimes..."
        show ot surprised with dissolve
        ot "Oh, that explains it!"
        show ot neutral with dissolve
        ot "Sometimes they start talking about you- and I'm always not sure what to say..."
        p "Does it bother you?"
        show ot surprised with dissolve
        ot "Hm?"
        show ot blush with dissolve
        ot "Oh- no, no! It doesn't!"
        show ot neutral with dissolve
        ot "I-I mean, it bothered me not knowing what was going on..."
        ot "But I don't really mind it at all."
        show ot blush with dissolve
        ot "[whisper]It kinda feels like a hentai game, tho..."
        ot "[whisper]... and that's not bad either..."
        p "What did you say?"
        show ot serious with dissolve
        ot "Oh- N-Nothing!"
        pt "Hmm, [ot.name] is really cool with it."
        pt "That starts giving me some ideas..."
    p "Well..."
    p "See you back in class, then!"
    show ot happy with dissolve
    ot "Sure!"
    scene black with dissolve
    "After talking with her, you go back the the hallway."
    jump hallway

label ot_see_movie:
    scene black with dissolve
    p "Hey, [ot.name], wanna go and see a movie?"
    ot "Oh- a movie?"
    ot "I'd love to!"
    ot "Let me just get ready and I'll meet you there!"
    "You wait a little bit by the mall."
    play music m_calm_2
    scene bg movie_snack with dissolve
    "She should be here any second now."
    show bg at blurTransform
    show ot date f happy with dissolve
    ot "[p.name]!"
    p "Oh, hey [ot.name]!"
    show ot c happy with dissolve
    ot "Hehe, here I am."
    show ot surprised with dissolve
    ot "So, what are we gonna see?"
    p "Whatever you want to."
    show ot surprised with dissolve
    ot "Oh! If so..."
    show ot blush with dissolve
    ot "There's this movie from this anime..."
    p "Perfect."
    p "Let's get going then?"
    show ot happy with dissolve
    ot "Yes!"

    scene black with dissolve
    "You and [ot.name] end up getting tickets for that anime movie."
    "You two quickly get to your seats."
    show cut ot_movie with dissolve
    ot "Hehe."
    p "Hm? Something wrong?"
    ot "No. I'm just happy that I can come with you to watch this kind of thing."
    ot "I usually come alone..."
    p "Well, you don't have to do so anymore."
    ot "Thanks to you!"
    
    scene cut ot_movie_screen with dissolve
    "The movie begins."
    "It's a spinoff movie from a popular anime. You're somewhat familiar."
    "Seems like a standard shonen movie, maybe with a bit of comedy thrown in there."
    
    scene black with dissolve


    if(ot.desire>=80):
        stop music fadeout 4.0
        show cut ot_movie_horny with dissolve
        ot "Mmmm..."
        ot "I just thought about something crazy..."
        p "Hm?"
        play music m_sexy
        ot "It's a bit lewd tho..."
        p "I'm all ears."
        ot "I mean... there's no one around us..."
        ot "I wanna do something..."
        p "That sounds fun."
        scene black with dissolve
        "[ot.name] gets on her knees in front of your seat."
        ot "J-Just stay still, okay?"
        play sound s_clothes
        "She unzips your pants and pulls out your cock."
        ot "Oh... so hard..."
        image cut ot_movie_hj_1 = Movie(play="cut ot_movie_hj_1.webm")

        show cut ot_movie_hj_1 with dissolve        
        "She starts stroking your cock."
        pt "Fuck-"
        pt "[ot.name] is giving me a handjob in the middle of a movie..."
        pt "Who would think she'd be this naughty!"
        ot "[whisper]I-It's really hard..."
        ot "[whisper]Y-you can't make any noise, okay?"
        "She keeps stroking."
        ot "[whisper]T-This looks so good..."
        ot "[whisper]Doing this in the middle of the theather..."
        ot "[whisper]That's such a naughty thing!"
        ot "[whisper]T-tell me when you're about to cum, okay?"
        p "[whisper]I'm almost there already..."
        ot "[whisper]Oh- O-Okay..."
        ot "[whisper]Go ahead-"
        show cut ot_movie_hj_2 with cum1
        show cut ot_movie_hj_2 with cum2
        show cut ot_movie_hj_2 with cum3
        ot "MMmmmmhmm-"
        ot "*slrp* *slrp*"
        ot "Sho much chum..."
        pt "F-fuck, she's sucking me dry!"
        show cut ot_movie_hj_3 with dissolve
        ot "T-there..."
        ot "W-was that good?"
        p "It was amazing."
        ot "Hehe..."
        ot "I think it was pretty hot too..."
        $ add_desire("ot",15)
        scene black with dissolve
        "After making sure she's clean, [ot.name] quietly goes back to her seat."
        show cut ot_movie_horny with dissolve
        ot "That was..."
        ot "... something else, really."
        ot "... so naughty..."
        scene black with dissolve
        "You two try to go back to watching the movie, but by now it's almost ending."
        $ unlock_achievement("a_movie_hj")
    else:
        "Most of the movie was quite good, but the ending was really confusing, almost nonsensical."
        scene bg mall at blurTransform
        show ot date c serious
        with dissolve
        ot "THEY CHANGED THE ENDING!" with vpunch
        ot "It was supposed to end with the hero going to space! He was supposed to sacrifice himself!"
        show ot angry with dissolve
        ot "I can't believe they did this..."
        "She mumbles to herself about the movie some more."
        show ot neutral with dissolve
        ot "Well... But that's kinda expected..."
        show ot surprised with dissolve
        ot "At least the animation was amazing!"
        $ add_desire("ot",5)
        pt "She says she's dissapointed with the ending, but she was having a lot of fun in there."
        pt "I don't know enough about the franchise to say anything other than... well, that was a confusing one."
        pt "But [ot.name] seems to be in a good mood."
        pt "She's seems to be having fun complaining about the ending."

        
    scene black with dissolve
    "You hang out a bit more in the mall, but eventually it's time to leave."
    "Eventually you go back to town."
    $ pass_time(1)
    jump main_map


label ot_invite_home:
    play music m_calm_2
    show bg at blurTransform
    show ot uniform c neutral 
    with dissolve
    ot "Hey [p.name]!"
    p "Oh, hey [ot.name]!"
    show ot blush with dissolve
    ot "S-Sorry about earlier in the lockers..."
    show ot sad with dissolve
    ot "Y-You didn't get into trouble because of me, did you?"
    p "No, don't worry."
    p "[jd.name] seemly bought out little lie."
    show ot surprised with dissolve
    ot "Oh yeah- Here's your charger back!"
    "She hands back your phone charger."
    p "Oh yeah, okay."
    p "And if you {i}actually{/i} forget it some time, you can borrow mine."
    show ot serious with dissolve
    ot "Ha! Do you think I'm an amateur!?"
    show ot happy with dissolve
    ot "I always bring a power bank hehe."
    p "Oh- Yeah, that would make sense."
    show ot serious with dissolve
    ot "Yeah! Like I said- there's this event with an exclusive character, and unless I pay I have to-"
    show ot surprised with dissolve
    ot "Oh!"
    "She stops suddenly as if she's just remembered something."
    show ot blush with dissolve
    ot "B-By the way [p.name]..."
    ot "Um... Since we can't to do it here in the school..."
    ot "D-Do you wanna come to my apartment next time?"
    ot "Y-You know... so we can... do it."
    pt "Oh, she's asking me to go to her place!"
    pt "... to do lewd stuff, no less."
    p "Well, sure!"
    p "I'd love to."
    show ot happy with dissolve
    ot "Hehe."
    ot "I'll send you the address then!"
    show ot blush with dissolve
    ot "Y-You can come at any time, okay?"
    ot "... but it might be a bit messy sometimes, okay?"
    ot "J-just letting you know."
    p "Haha, okay, don't worry."
    show ot happy with dissolve
    ot "Okay! I'll be going home then!"
    ot "See you later!"
    $ unlock_ot_home = True
    hide ot with dissolve
    if(timeOfDay=="evening"):
        scene bg hallway_evening with dissolve
    if(timeOfDay=="night"):
        scene bg hallway_night with dissolve
    "[ot.name] leaves the hallway."
    $ renpy.notify("You can now visit "+ot.name+"'s home!")
    return

label ot_invite_home_alt:
    play music m_calm_2
    show bg at blurTransform
    show ot uniform c neutral 
    with dissolve
    ot "Hey [p.name]!"
    pt "Oh, hey [ot.name]!"
    show ot blush with dissolve
    ot "B-By the way [p.name]..."
    ot "D-Do you wanna come to my apartment next time?"
    ot "Y-You know... so we can... do it."
    pt "Oh, she's asking me to go to her place!"
    pt "... to do lewd stuff, no less."
    p "Well, sure!"
    p "I'd love to."
    show ot happy with dissolve
    ot "Hehe."
    ot "I'll send you the address then!"
    show ot blush with dissolve
    ot "Y-You can come at any time, okay?"
    ot "... but it might be a bit messy sometimes, okay?"
    ot "J-just letting you know."
    p "Haha, okay, don't worry."
    show ot happy with dissolve
    ot "Okay! I'll be going home then!"
    ot "See you later!"
    $ unlock_ot_home = True
    hide ot with dissolve
    if(timeOfDay=="evening"):
        scene bg hallway_evening with dissolve
    if(timeOfDay=="night"):
        scene bg hallway_night with dissolve
    "[ot.name] leaves the hallway."
    $ renpy.notify("You can now visit "+ot.name+"'s home!")
    return



label ot_room:
    $ playIfNotPlaying(m_calm_2)
    scene black with dissolve

    "[ot.name] lets you in."
    if(timeOfDay=='night' or timeOfDay=='midnight'):    
        $ ot_current_outfit = "pajama"            
        show ot pajama f happy with dissolve
        ot "Hey [p.name]!"
        pt "Oh, she's wearing her pajamas!"
        ot "Hehe, I'm so happy you came!"
        show ot blush with dissolve
        ot "D-don't mind the mess, okay?"
    else:    
        $ ot_current_outfit = "casual"        
        show ot casual f happy with dissolve
        ot "Hey [p.name]!"
        ot "Hehe, I'm so happy you came!"
        show ot blush with dissolve
        ot "D-don't mind the mess, okay?"

    scene black with dissolve

    "She brings you to her room."
    
    if(timeOfDay=="morning"):
        scene bg ot_room_day with dissolve
    elif(timeOfDay=="noon"):
        scene bg ot_room_day with dissolve
    elif(timeOfDay=="evening"):
        scene bg ot_room_evening with dissolve
    elif(timeOfDay=="night"):
        scene bg ot_room_night with dissolve
    elif(timeOfDay=="midnight"):
        scene bg ot_room_night with dissolve

    if(timeOfDay=='night' or timeOfDay=='midnight'):        
        show ot pajama f neutral
        show bg at blurTransform
        with dissolve
    else:    
        show ot casual f neutral
        show bg at blurTransform
        with dissolve
    
    ot "H-Here we are."
    jump ot_choice_room

label ot_home_sleep:
    play music m_calm_2
    scene black with dissolve
    ot "I'm getting sleepy..."
    ot "C-can we sleep, like-"
    ot "Hugging each other?"
    p "Of course!"
    "You both go to sleep."
    scene cut ot_sleeping with dissolve
    pt "[ot.name] looks so cute sleeping like that."
    pt "She's lighter than I thought. I can barely feel her weight on top of me."
    pt "So soft as well..."
    pt "This is so..."
    pt "... comfortable..."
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
    scene bg ot_room_day at blurTransform
    show ot casual c serious
    with dissolve
    ot "Hey, wake up [p.name]!"
    ot "There's stuff to do today!"
    show ot neutral with dissolve
    ot "We can't spend the whole day in bed, you know?"
    scene black with dissolve
    "You and [ot.name] get ready for the day."
    "Eventually you two go out."
    jump main_map

label ot_home_pajama:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)

    scene black with dissolve
    ot "I've been waiting for this..."

    
    image cut ot_home_pajama_01 = Movie(play="cut ot_home_pajama_01.webm")
    image cut ot_home_pajama_02 = Movie(play="cut ot_home_pajama_02.webm")
    image cut ot_home_pajama_03 = Movie(play="cut ot_home_pajama_03.webm")
    image cut ot_home_pajama_04 = Movie(play="cut ot_home_pajama_04.webm")
    image cut ot_home_pajama_05 = Movie(play="cut ot_home_pajama_05.webm")
    image cut ot_home_pajama_06 = Movie(play="cut ot_home_pajama_06.webm")

    play sound s_clothes
    show cut ot_home_pajama_prep with dissolve
    "[ot.name] unbuttons her pajama."
    ot "You know..."
    ot "...I'm not wearing anything below this..."
    pt "Fuck-"
    pt "I don't know why- but this sounds so hot!"
    pt "And her breasts out in the open like this..."
    pt "In her own room..."
    pt "Fuck- I'm hard already!"
    p "Get on the bed."
    ot "Hehe... Yes!"
    scene black with dissolve
    "[ot.name] bends over on top of the bed."
    ot "It opens back here as well-"
    pt "Fuck!"
    "As soon as she lowers the pajama, you insert your cock into her."
    show cut ot_home_pajama_01 with vpunch
    ot "Oooh- S-So sudden!"
    pt "Fuck! [ot.name]'s pussy feels amazing!"
    pt "She's this wet already..."
    pt "Not doing it in school must have affected her..."
    ot "Mmmhm- F-Feels so good!"
    show cut ot_home_pajama_02 with dissolve
    ot "Mmhm- T-that's it...!"
    ot "[p.name]'s penis... feels so good inside me!"
    ot "Mmmhmm-!"
    ot "This is much better than masturbating-!"
    show cut ot_home_pajama_03 with dissolve
    pt "Her big breasts hang down in this position."
    pt "The way they move every time I thrust..."
    pt "Fuck- Molly's body is obscene!"
    pt "Seeing that, I can't stop myself from-"
    show cut ot_home_pajama_04 with vpunch
    ot "Oh- mHhm-!"
    pt "... picking up the speed!"
    ot "Mmh- T-This feels even better!"
    ot "Mmmhmmmm~!"
    pt "She's getting even more wet!"
    show cut ot_home_pajama_05 with dissolve
    pt "Fuck- The way her breasts bounce now..."
    pt "They're so big and soft!"
    pt "I wish I had a better view from this position..."
    pt "Fuck- They just make me want to fuck [ot.name] even harder!"
    show cut ot_home_pajama_06 with dissolve
    ot "Mmmhm- aaAAaahh-!"
    pt "And her butt as well..."
    pt "[ot.name] has an amazing body!"
    pt "Even in these loose pajamas..."
    pt "Fuck- I don't think I can hold on much longer-!"
    show cut ot_home_pajama_04 with dissolve
    ot "Mmmhm- [p.name]...!"
    ot "I- aaAaah- I'm almost there-!"
    pt "If she says that-"
    p "I'm on the edge as well!"
    ot "L-Let's do it toge-"
    show cut ot_home_pajama_07_in with cum1
    show cut ot_home_pajama_07_in with cum2
    show cut ot_home_pajama_07_in with cum3
    ot "AaaaAAAAAaaahh~"
    $ add_desire("ot",-50)
    "You release before she finishes her sentence, and you two orgasm together."
    ot "Ahhh... Mmhm..."
    ot "Fwa..."
    ot "[p.name]'s cum... inside me..."
    ot "That was something else..."
    scene black with dissolve
    "You and [ot.name] rest a little bit."

    $ renpy.end_replay()
    $ unlock_scene("ot_home_pajama")
    jump ot_home_sleep

label ot_home_anal:    
    $ start_replay()
    $ has_seen = has_seen_scene("ot_home_anal")    
    $ ask_time_of_day([("Day", "morning"), ("Evening", "evening"), ("Night", "night")])
    $ playIfNotPlaying(m_sexy)

    scene black with dissolve

    "[ot.name] leaves the room to prepare herself."
    pt "Gotta give her as much time she needs."
    

    
    $ tint_to_show = day_tint
    if timeOfDay=="evening":        
        $ tint_to_show = evening_tint
    if timeOfDay=="night" or timeOfDay=="midnight":
        $ tint_to_show = night_tint

    image cut ot_home_anal_01 = Movie(play="cut ot_home_anal_01.webm")
    image cut ot_home_anal_02 = Movie(play="cut ot_home_anal_02.webm")
    image cut ot_home_anal_03 = Movie(play="cut ot_home_anal_03.webm")
    image cut ot_home_anal_04 = Movie(play="cut ot_home_anal_04.webm")
    image cut ot_home_anal_05 = Movie(play="cut ot_home_anal_05.webm")
    image cut ot_home_anal_06 = Movie(play="cut ot_home_anal_06.webm")
    image cut ot_home_anal_07 = Movie(play="cut ot_home_anal_07.webm")
    image cut ot_home_anal_08 = Movie(play="cut ot_home_anal_08.webm")
    image cut ot_home_anal_09 = Movie(play="cut ot_home_anal_09.webm")
    image cut ot_home_anal_10 = Movie(play="cut ot_home_anal_10.webm")
    image cut ot_home_anal_11 = Movie(play="cut ot_home_anal_11.webm")
    image cut ot_home_anal_12 = Movie(play="cut ot_home_anal_12.webm")
    image cut ot_home_anal_13 = Movie(play="cut ot_home_anal_13.webm")
    image cut ot_home_anal_14 = Movie(play="cut ot_home_anal_14.webm")
    image cut ot_home_anal_15 = Movie(play="cut ot_home_anal_15.webm")
    image cut ot_home_anal_16 = Movie(play="cut ot_home_anal_16.webm")

    "After a moment..."
    show cut ot_home_anal_prep at tint_to_show with dissolve
    ot "O-Okay, I'm ready..."
    pt "D-damn, she's wearing just her bra!"
    pt "I wasn't expecting that..."
    pt "I guess we'll dive straight into it then."
    p "Are you okay?"
    ot "Yeah, I'm ready."
    scene black with dissolve
    "[ot.name] bends over her bed."
    show cut ot_home_anal_01 at tint_to_show with dissolve 
    pt "[ot.name] has such a cute butt!"
    pt "Her body never fails to impress me."
    pt "And to be doing anal with her..."
    pt "This makes it even hotter!"
    show cut ot_home_anal_02 with dissolve
    ot "B-be gentle, okay!?"
    if(has_seen==False):
        ot "I-It's my first time back there..."
        ot "I don't want it to hurt..."
    else:
        ot "I'm still not used to it..."
        ot "D-do it like last time, okay?"
    p "Don't worry, we'll take it slow."
    ot "O-Okay..."
    scene black with dissolve
    pt "Well, let's start with the lube."
    "You squeeze a good amount on your fingers, and reach for [ot.name]'s butt."
    show cut ot_home_anal_03 at tint_to_show with dissolve 
    "You massage her asshole while spreading the lube."
    pt "To be messing with her asshole like this..."
    pt "This is making me hard as diamonds!"
    ot "Mhm-!"
    "You feel her sphincter tightening as you press deeper."
    p "Is everything okay?"
    show cut ot_home_anal_04 with dissolve
    ot "Y-Yes... I-It's-"
    ot "I-It's starting to feel good already..."
    pt "Oh, I haven't even put it in yet."
    pt "She might actually like anal more than I expected."
    p "Okay..."
    show cut ot_home_anal_05 with dissolve
    p "I think this should be enough."
    "You stare at [ot.name]'s lubed up butt."
    pt "Fuck, it looks too good."
    pt "I don't think I can wait anymore."
    scene black with dissolve
    "You pull out your penis."
    show cut ot_home_anal_06 at tint_to_show with dissolve
    p "I think you're ready, [ot.name]."
    ot "O-Okay..."
    p "I'll slide it in."
    ot "J-Just be gentle-!"
    show cut ot_home_anal_07 with dissolve    
    pause 1.3
    show cut ot_home_anal_08 with dissolve
    ot "Mmmhmm-!"
    "You smoothly insert inside [ot.name]'s anus."
    p "I-It's tight!"
    "You feel [ot.name]'s asshole tightening around your cock."
    show cut ot_home_anal_09 with dissolve
    ot "Mhmmm- I-I can feel it inside!"
    p "How does it feel?"
    ot "I-It feels... tight..."
    ot "... but good."
    pt "Yeah, she definitely enjoys this."
    ot "Hmm...."
    ot "I-It's okay..."
    ot "... if you start to move..."
    p "If you say so."
    show cut ot_home_anal_10 with dissolve
    "You start gently thrusting your hips."
    ot "Mmmh-! Aaah-"
    ot "T-that-"
    ot "T-that's good-!"
    pt "D-damn, this feels amazing!"
    pt "It's different from the usual-"
    pt "But it's good!"
    show cut ot_home_anal_11 with dissolve
    ot "Mmmhm... A-Aaah- Ummm!"
    "[ot.name] starts moaning."
    pt "Those moans..."
    pt "I can tell she's enjoying herself."
    show cut ot_home_anal_12 with dissolve
    "You keep thrusting deep inside her."
    pt "She tightens up every time I thrust it deeper!"
    ot "Mmhm- A-Ahh- [p.name]!"
    ot "Y-Your cock... even in there..."
    ot "It- Mmhm-!"
    ot "I-It feels so good!"
    pt "That's it- I can't control myself anymore!"
    show cut ot_home_anal_13 with dissolve
    "You begin moving faster."
    ot "Oooh- Mmh! [p.name], t-that-!"
    ot "T-that's too- Mmmhmm- T-that's too fast!"
    pt "Her ass keeps tightening up around my cock!"
    ot "B-But why does it feel so good~!?"
    show cut ot_home_anal_14 with dissolve
    ot "Aaah- Mmm- AaAaah-!"
    ot "Ooh- T-this is too good! Aaaahh~!"
    ot "K-Keep going!"
    ot "Mmhmmmm-!"
    show cut ot_home_anal_15 with dissolve
    "You hear the sounds of your fucking echoing through the room."
    pt "She's loosening up..."
    pt "I bet she's really wet down there as well."
    pt "Fuck it- This view is so erotic!"
    ot "Aaah- [p.name]- Mmhmm!"
    show cut ot_home_anal_16 with dissolve
    ot "Oh no, I-I'm going crazy!"
    ot "I can't believe it- Mmhmm!"
    ot "I'm almost there!"
    ot "I-I'm cumming from my b-butt~!"
    p "F-fuck-!"
    show cut ot_home_anal_17 with cum1
    show cut ot_home_anal_17 with cum2
    show cut ot_home_anal_17 with cum3   
    ot "AaaAAAAAAaaAaAAahhh-!"
    "You cum deep inside her."
    $ add_desire("ot",-50)
    ot "Oooh... Uhff..."
    show cut ot_home_anal_18 with dissolve
    ot "A-anal..."
    ot "W-why is it so good!?"
    ot "I-I can't believe it..."
    scene black with dissolve
    "After a moment, you clean yourselves up."
    ot "I-I think I really like anal..."
    ot "L-Let's do this again another time, okay?"
    p "Sure!"
    "You and [ot.name] rest a little bit."

    $ renpy.end_replay()
    $ unlock_scene("ot_home_anal")
    jump ot_home_sleep

label ot_home_fancy_swimsuit:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)
    
    $ ask_time_of_day([("Day", "morning"), ("Evening", "evening"), ("Night", "night")])
    scene black with dissolve
    
    $ tint_to_show = day_tint
    if timeOfDay=="evening":        
        $ tint_to_show = evening_tint
    if timeOfDay=="night" or timeOfDay=="midnight":        
        $ tint_to_show = night_tint

    image cut ot_home_fancy_swimsuit_01 = Movie(play="cut ot_home_fancy_swimsuit_01.webm")
    image cut ot_home_fancy_swimsuit_02 = Movie(play="cut ot_home_fancy_swimsuit_02.webm")
    image cut ot_home_fancy_swimsuit_03 = Movie(play="cut ot_home_fancy_swimsuit_03.webm")
    image cut ot_home_fancy_swimsuit_04 = Movie(play="cut ot_home_fancy_swimsuit_04.webm")
    image cut ot_home_fancy_swimsuit_05 = Movie(play="cut ot_home_fancy_swimsuit_05.webm")
    image cut ot_home_fancy_swimsuit_06 = Movie(play="cut ot_home_fancy_swimsuit_06.webm")

    show cut ot_home_fancy_swimsuit_prep at tint_to_show with dissolve
    ot "I-It's still a bit embarrassing..."
    p "But you look so good!"
    ot "Yeah- But wearing them around the house."
    ot "F-feels a bit lewd."
    pt "And it is!"
    scene black with dissolve
    "You and [ot.name] get on the bed."

    show cut ot_home_fancy_swimsuit_01 at tint_to_show with dissolve 
    "She starts riding on your cock."
    ot "Ow- I-It's hitting so deep!"
    ot "Mmhm... Aaah..."
    pt "[ot.name]'s already so wet."
    pt "Her body is straight up amazing!"
    pt "And this swimsuit makes it all look even more sexy..."
    show cut ot_home_fancy_swimsuit_02 with dissolve
    ot "Mmhmm- Aaah!"
    "[ot.name] bounces on your cock."
    pt "Fuck- The way her boobs jiggle with each movement..."
    pt "It's so erotic!"
    pt "Somehow they look even bigger than usual-"
    pt "Is it all the swimsuit?"
    show cut ot_home_fancy_swimsuit_03 with dissolve
    "You hear wet sounds as you thrust."
    pt "[ot.name]'s pussy feels so good!"
    pt "The way she's gently moving-"
    pt "Fuck, it's hitting all the best parts!"
    ot "Ooh... mHm-!"
    ot "I-It feels so goooodd~!"
    show cut ot_home_fancy_swimsuit_04 with vpunch
    "[ot.name] picks up the speed."
    pt "F-Fuck, that was too sudden!"
    ot "Aaah- Mmhmm-!"
    ot "[p.name]'s cock~ Aaah-!"
    ot "I-It's so good! I want it more~"
    pt "She's lost it! She's going too fast!"
    show cut ot_home_fancy_swimsuit_06 with dissolve
    pt "Damn, her breasts are bouncing all over the place!"
    pt "I want to play with them so much!"
    ot "Mmhmm- aaAaAahh..."
    "[ot.name] moans harder and harder."
    pt "F-fuck, this feels too good!"
    show cut ot_home_fancy_swimsuit_05 with dissolve
    "She instinctively picks up the pace."
    ot "Aaah- [p.name]! T-This is too good!"
    ot "I-I... I can't control my hips!"
    p "It feels amazing [ot.name]!"
    p "If you keep this up, I-"
    ot "Mmhm-! M-Me too!"
    ot "I'm almost- Almost~"
    p "F-fuck!"
    show cut ot_home_fancy_swimsuit_07 with cum1
    show cut ot_home_fancy_swimsuit_07 with cum2
    show cut ot_home_fancy_swimsuit_07 with cum3   
    ot "Mmhm- AaaAAAAAAaaAaAAahhh-!"
    $ add_desire("ot",-50)
    ot "Uhff... Aaah..."
    ot "I-It's all- Uhf..."
    ot "All inside me- [p.name]'s cum..."
    ot "It feels so good [heartEmoji]"
    scene black with dissolve
    "You and [ot.name] rest a little bit."

    $ renpy.end_replay()
    $ unlock_scene("ot_home_fancy_swimsuit")
    jump ot_home_sleep

label ot_home_streaming:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)
    
    $ ask_time_of_day([("Day", "morning"), ("Evening", "evening"), ("Night", "night")])
    scene black with dissolve
    
    $ tint_to_show = day_tint
    if timeOfDay=="evening":        
        $ tint_to_show = evening_tint
    if timeOfDay=="night" or timeOfDay=="midnight":        
        $ tint_to_show = night_tint

    image cut ot_home_streaming_01 = Movie(play="cut ot_home_streaming_01.webm")
    image cut ot_home_streaming_02 = Movie(play="cut ot_home_streaming_02.webm")
    image cut ot_home_streaming_03 = Movie(play="cut ot_home_streaming_03.webm")
    image cut ot_home_streaming_04 = Movie(play="cut ot_home_streaming_04.webm")
    image cut ot_home_streaming_05 = Movie(play="cut ot_home_streaming_05.webm")
    image cut ot_home_streaming_06 = Movie(play="cut ot_home_streaming_06.webm")

    show cut ot_home_streaming_prep at tint_to_show with dissolve
    ot "I still don't get why you'd ask for these clothes..."
    p "It's because you look cute!"
    p "All nerdy and gamer-like."
    ot "... and you find it sexy?"
    p "In a way, yeah!"
    p "Come here, let me show you."
    scene black with dissolve
    play sound s_clothes
    "You bring [ot.name] to the floor and remove her pants."
    ot "W-wait, t-that's-!"
    show cut ot_home_streaming_01 at tint_to_show with dissolve 
    "You slide out her panties, and insert inside her."
    ot "OooOOOooohh~!"
    "Your penis slides all the way inside."
    pt "[ot.name]'s already that wet..."
    pt "She must have been expecting this since I showed up."
    ot "Mmhm... Y-Yess..."
    ot "It feels so good~"
    show cut ot_home_streaming_02 with dissolve
    "She moves her hips to match your speed."
    pt "Damn, [ot.name]'s pussy feels amazing!"
    pt "I can feel her contracting as I thrust..."
    ot "Mmhmm... Aaahh..."
    pt "And from the way she's moaning, I can tell [ot.name] enjoys it too."
    show cut ot_home_streaming_03 with dissolve
    "Her breasts bounce up and down as you thrust."
    pt "Her boobs look so good!"
    pt "Something about this position makes them look even hotter!"
    ot "Uhhff... Hmm-!"
    "[ot.name]'s moans are getting harder..."
    pt "Maybe it's time to pick up the speed!"
    scene black with dissolve
    ot "W-Wait, what are you doing!!?"
    show cut ot_home_streaming_04 at tint_to_show  with dissolve
    "You pick up [ot.name] by the hips and raise her into a bridge position."
    ot "A-Aaahh- I'm almost falling- Mmhm!"
    ot "B-But it's hitting so deep- Aaah!"
    ot "Mmhm... Aaah!"
    pt "I can feel [ot.name]'s weight in my arms..."
    pt "Fuck, this is so good!"
    show cut ot_home_streaming_05 with dissolve
    pt "[ot.name]'s boobs are bouncing all over the place!"
    pt "And her pussy- It's somehow even tighter!"
    ot "Aaah- Mmhmm-!"
    ot "I-I'm- Aaahhh..."
    ot "I-It's tiring- but it's so good~!"
    show cut ot_home_streaming_06 with dissolve
    ot "[p.name]...!"
    ot "I-I can't hold it!"
    ot "I'm- I'm gonna cum if we continue!"
    "She says that while moaning and breathing hard."
    pt "Fuck- The way she looks at me..."
    pt "The way her breasts jiggle..."
    pt "The way her pussy tightens around my cock..."
    p "I-I'm cumming too!"
    show cut ot_home_streaming_07 with cum1
    show cut ot_home_streaming_07 with cum2
    show cut ot_home_streaming_07 with cum3   
    ot "Mmhm- AaaAAAAAAaaAaAAahhh-!"
    $ add_desire("ot",-50)
    ot "Uhfff... Aaah..."
    ot "Oh~ T-This feels so good!"
    ot "I-I'm almost-"
    play sound s_thud
    scene black with vpunch
    "[ot.name] falls to the ground."
    p "[ot.name]! Are you okay!?"
    ot "Uhf... Y-yeaah..."
    ot "I-I just need to... rest..."
    
    "You and [ot.name] rest a little bit."

    $ renpy.end_replay()
    $ unlock_scene("ot_home_streaming")
    jump ot_home_sleep


label ot_stream_dildo:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)
    $ has_seen = has_seen_scene("ot_stream_dildo")    
    
    scene black with dissolve

            
    "[ot.name] sets herself up to begin the stream."
    p "Before you start..."
    "You crouch and hide yourself under the table."
    if(has_seen==False):
        ot "W-what!?"
        ot "W-why are you down there!?"
        p "Just start the stream."
        p "Trust me."
        ot "Hmmm..."
    else:
        ot "..."
        ot "I don't know- What if someone notices?"
        p "If that happens just close the stream like last time."
        p "This is gonna be hot. Trust me."
        ot "Hmm..."

    image cut ot_stream_dildo_02 = Movie(play="cut ot_stream_dildo_02.webm")
    image cut ot_stream_dildo_04 = Movie(play="cut ot_stream_dildo_04.webm")
    image cut ot_stream_dildo_07 = Movie(play="cut ot_stream_dildo_07.webm")
    image cut ot_stream_dildo_08 = Movie(play="cut ot_stream_dildo_08.webm")
    image cut ot_stream_dildo_09 = Movie(play="cut ot_stream_dildo_09.webm")
    image cut ot_stream_dildo_10 = Movie(play="cut ot_stream_dildo_10.webm")
    image cut ot_stream_dildo_10_alt = Movie(play="cut ot_stream_dildo_10_alt.webm")
    image cut ot_stream_dildo_11 = Movie(play="cut ot_stream_dildo_11.webm")

    show cut ot_stream_dildo_01 with dissolve
    "She begins her livestream."
    ot "H-Hi everyone!"
    ot "I had some extra time and decided to stream right now..."
    ot "L-Let's play some games!"
    pt "I can tell she's embarrassed already."
    pt "I would love to see her face right now..."
    show cut ot_stream_dildo_02 with dissolve
    pt "But I can't complain about this view."
    ot "O-Okay! So we'll continue playing Friendworld again!"
    ot "Last time we were building this part of our base..."
    pt "She sounds so cute when streaming."
    pt "But now is the time to tease her a little bit..."
    scene black with dissolve
    "You reach for her sweatpants..."
    play sound s_clothes
    show cut ot_stream_dildo_03 with dissolve
    "... and slide them off in a single movement."
    ot "Wha- W-wait!" with vpunch
    "[ot.name] jumps in place in surprise."
    show cut ot_stream_dildo_04 with dissolve
    pt "There it is!"
    pt "[ot.name]'s naked pussy..."
    pt "I knew she wasn't wearing panties!"
    pt "I wonder if someone on her stream noticed..."
    show cut ot_stream_dildo_06 with dissolve
    ot "Erm?"
    ot "Oh- No- no, it's nothing!"
    ot "I-I just though I saw something-"
    ot "L-let's just keep playing, okay?"
    show cut ot_stream_dildo_04 with dissolve
    pt "[ot.name] is talking to chat like normal."
    pt "Let's see how long she can keep this up."
    show cut ot_stream_dildo_05 with dissolve
    if(has_seen==False):
        pt "Good thing I brought {i}this{/i}."
    else:
        pt "Time for {i}this{/i}."
    pt "Let's see how [ot.name] reacts."
    show cut ot_stream_dildo_07 with vpunch
    "You quickly insert the dildo inside [ot.name]."
    
    if(has_seen==False):
        ot "Ah-! W-what!?" with vpunch
    else:        
        ot "Ah-! W-what!? A-Already!?" with vpunch
    pt "The dildo went in with no resistance."
    pt "As I thought, she was already wet."
    pt "She's getting off from this!"
    show cut ot_stream_dildo_08 with dissolve
    ot "Uh- Ah- L-Let's try to capture this one..."
    ot "Uhf... Uhhff..."
    ot "Uh!? M-My face?"
    ot "T-there's nothing wrong guys, I swear..."
    ot "Hmmm-! L-L-let's focus on the game-!"
    show cut ot_stream_dildo_07 with dissolve
    pt "Her breath is getting heavier."
    pt "And she's hiding her moans pretty well."
    pt "I wonder what happens if I do..."

    show cut ot_stream_dildo_09 with vpunch
    pt "...{i}this{/i}!"
    ot "Mhhmmm-!"
    "[ot.name] lets out a cute moan."
    pt "Her pussy gets wetter with every thrust."
    pt "Her legs are starting to shake as well..."
    pt "She must be so horny!"
    show cut ot_stream_dildo_10 with dissolve
    ot "Umm- Aaahh-!"
    ot "Mmmmhmmm...!"
    pt "Wait... she's moaning on stream!"
    ot "Ah- S-sorry guys-"
    ot "I'll have to go now-"
    play sound s_btn_click
    scene black with dissolve
    "[ot.name] closes the stream."
    show cut ot_stream_dildo_10_alt with dissolve
    ot "[p.name]-! T-that- Mmhmm-!"    
    if(has_seen==False):
        ot "W-when did you get that dild- Aaah!"
    else:
        ot "I-I knew it- I had to close- Mmmhm!"
    ot "Hmmm- T-That feels so good!"
    ot "Uhf... Aaah..."
    ot "I-I can't take it anymore!"
    show cut ot_stream_dildo_09 with dissolve
    pt "She closed the stream..."
    pt "So there's no need to hold back!"
    show cut ot_stream_dildo_11 with dissolve
    "You thrust the dildo as hard as you can."
    ot "Aaah-! Mmmhmm-!"
    ot "T-that's it-! Mhmm-!"
    ot "Oohf- T-that's so hot!"
    ot "I'm almost- I'm-"
    ot "I'm cumming~!"
    show cut ot_stream_dildo_12 with cum1
    show cut ot_stream_dildo_12 with cum2
    show cut ot_stream_dildo_12 with cum3   
    ot "Mmhm- AaaAAAAAAaaAaAAahhh-!"
    $ add_desire("ot",-75)
    ot "Ahhh... Uhf..."
    ot "[p.name]... T-that was crazy..."
    ot "W-why did it feel so good?"
    ot "I-I hope no one recorded that..."

    scene black with dissolve
    "You let [ot.name] catch her breath."

    if(has_seen==False):
        play music m_funky
        scene bg ot_room_night at blurTransform
        show ot streaming c angry
        with vpunch

        ot "THAT WAS TOO RISKY!!!"
        pt "Oof- [ot.name] is yelling at me..."
        p "Come on- It was hot!"
        p "I saw how wet you got- You liked it as well!"
        show ot serious with dissolve
        ot "T-that's not the point!"
        ot "That was dangerous!"
        show ot horny with dissolve
        ot "N-No matter how good it felt..."

        scene black with dissolve


    "You and [ot.name] spend the rest of the day together."


    $ renpy.end_replay()
    $ unlock_scene("ot_stream_dildo")
    jump ot_home_sleep


label ot_pentup_visit:
    $ has_seen =  has_seen_scene("ot_visit_sex")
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
    ot "H-Hey [p.name]! It's [ot.name]!"    
    play music m_calm_2
    pt "Oh, [ot.name]!"
    if(has_seen==False):
        pt "But this late at night?"
        pt "That's unexpected."
    else:
        pt "I wonder what it is this time..."
        pt "... though I do have an idea of what it could be."
    "You open the door for her."
    play sound s_sliding_door
    show cut ot_visit_sex_prep with dissolve
    ot "Um... Hii~!"
    p "Hey [ot.name]!"
    if(has_seen==False):
        p "I didn't expect to see you here."
        p "And this late at night..."
        ot "Sorry... I felt like seeing you..."
        ot "But like, in real life."
        ot "Is that too weird?"
        p "No, of course not."
        p "Here, come in."
    else:
        p "Come in!"
        p "Let's talk inside."
        ot "Okay!"
    
    scene black with dissolve
    "You welcome [ot.name] into your place."
    scene bg room_night_lights at blurTransform
    show ot casual c neutral
    with dissolve
    ot "Hehe, it's just like that time you brought me here."
    p "Hm?"
    ot "Your apartment, that is."
    p "Well, you got me by surprise. So don't mind the mess."
    ot "I'm not one to talk, hahaha."
    if(has_seen==False):
        show ot serious with dissolve
        ot "But what I wanted to say is..."
        play music m_funky
        show ot angry with vpunch
        ot "It's been forever since we had sex!"
        ot "I-I'm at my limit here!" with vpunch
        ot "I'm tired of just masturbating by myself!" with vpunch
        ot "It doesn't cut it anymore!" with vpunch
        pt "Ooohh...!"
        pt "Damn, she's really horny!"
        pt "Come to think of it, it's been a while since me and [ot.name] had proper sex."        
        play music m_sexy
        show ot horny with dissolve
        ot "So I was thinking that, like..."
        ot "Maybe we could do it tonight..."
        ot "I-If you want it..."
        pt "Oh wow!"
        pt "To make [ot.name] leave her home and come all the way over here..."
        pt "She must be really pent up...!"
        pt "Has it really been that long since we had sex?"
        pt "In that case..."
        p "Of course I do!"
        p "You could have said it sooner, you know?"
        show ot blush with dissolve
        ot "W-well..."
        ot "It {i}is{/i} a little bit embarrassing..."
        p "Don't worry about that."
        p "Come here."
        scene black with dissolve
    else:
        play music m_sexy
        show ot serious with dissolve
        ot "..."
        ot "... it happened again, didn't it?"
        p "Well..."
        show ot horny with dissolve
        ot "It's been long enough already..."
        pt "Yeah, it's just like last time, then."
        p "I guess I'll have to make up for it tonight."
        show ot serious with dissolve
        ot "You better!"
        pt "She looks so cute when she's angry."
        p "Come here."
        show ot horny with dissolve
        ot "O-Okay..."
        scene black with dissolve
    jump ot_visit_sex

label ot_visit_sex:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)
    
    scene black with dissolve

    "Before you notice, you and [ot.name] are already half undressed."
    ot "[p.name]'s cock..."
    ot "L-Let me try this thing, okay?"

    image cut ot_visit_sex_01 = Movie(play="cut ot_visit_sex_01.webm")
    image cut ot_visit_sex_02 = Movie(play="cut ot_visit_sex_02.webm")
    image cut ot_visit_sex_03 = Movie(play="cut ot_visit_sex_03.webm")
    image cut ot_visit_sex_04 = Movie(play="cut ot_visit_sex_04.webm")
    image cut ot_visit_sex_05 = Movie(play="cut ot_visit_sex_05.webm")
    image cut ot_visit_sex_06 = Movie(play="cut ot_visit_sex_06.webm")

    show cut ot_visit_sex_01 with dissolve
    "[ot.name] gets in between your legs, and begin caressing your cock."
    ot "It's so hard... and hot..."
    pt "She's really pent up, but she wants to give me a hand job first."
    pt "... but I bet this gets her horny too."
    ot "[p.name]..."
    "She looks directly into your eyes."
    ot "Which one feels better, my hands or my boobs?"
    p "Oh-?" 
    show cut ot_visit_sex_02 with dissolve
    pt "Her breasts..."
    pt "I guess she usually goes for a tit job, huh?"
    pt "But it's nice to just watch her boobs bounce around with her movement..."
    pt "Her hands feel really good too..."
    p "B-Both feel amazing. You know how to use both of them."
    ot "Hehe~"
    show cut ot_visit_sex_03 with dissolve
    pt "[ot.name]'s whole body is so fucking hot, though."
    pt "Her tits, her legs, her butt..."
    pt "Her entire body is just that erotic."
    pt "Fuck- I'm getting even harder just imagining things!"
    p "[ot.name]- Come here."
    scene black with dissolve
    ot "Eehh-!?"
    "You move towards her, and lay her on the bed."
    ot "Ohh- I-It's getting in~!"
    show cut ot_visit_sex_04 with dissolve
    "You fuck her from behind."
    ot "OoOooh~ T-This position~!"
    ot "I-It's all the way in- Mmhmm!"
    pt "Fuck- Her pussy feels amazing!"
    pt "I can feel the tip of my cock hitting her deepest parts..."
    pt "Damn, this feels good!"
    show cut ot_visit_sex_06 with dissolve
    ot "Aaah... Mmhmmm-!"
    ot "[p.name]'s big cock~!"
    ot "Mmhmm-! L-Like this!"
    ot "I-I really like it like this~!"
    "Her pussy manages to get even wetter than before."

    show cut ot_visit_sex_05 with dissolve
    pt "Every time I thrust, her boobs-"
    pt "Fuck, they look so good!"
    pt "I can't help to go even harder..."
    ot "Aaah- Mmhmm-!"
    ot "[p.name]- I'm almost-!"
    "You can feel [ot.name]'s body preparing for an orgasm."
    pt "She was so pent-up... Let's end this the right way!"
    "With one final deep thrust, you both orgasm at the same time."
    show cut ot_visit_sex_08 with cum1
    show cut ot_visit_sex_08 with cum2
    show cut ot_visit_sex_08 with cum3
    ot "Mmmmhmmmmm- AaaaAAAAaAAaaahhh~"
    $ add_desire("ot",-50)
    ot "Aaaah... [p.name]..."
    ot "I'm- I-I almost fainted..."
    ot "It feels so gooooodd~!"
    show cut ot_visit_sex_07 with dissolve
    pt "Her legs are still shaking..."
    ot "So much cum..."
    ot "I can feel the warmth inside me~"
    ot "That's so lewd..."

    scene black with dissolve

    ot "[p.name]..."
    p "Hm?"
    ot "... way better than just masturbating by ourselves, right?"
    p "You bet."
    ot "Hehe~"
    ot "L-Let's do it more often, okay?"

    pause

   


    $ renpy.end_replay()
    $ unlock_scene("ot_visit_sex")
    jump ot_sleep_together

label ot_sleep_together:
    
    scene black with dissolve
    "You and [ot.name] sleep together."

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
    show ot casual c sad
    with dissolve
    ot "*yawn*"
    ot "Uuughh... Wish I could stay a little bit more..."
    show ot neutral with dissolve
    ot "But there's stuff to do today."
    p "Yeah, unfortunately."
    ot "By the way, [p.name]."
    p "Hm?"
    show ot blush with dissolve
    ot "Yesterday was..."
    ot "... really good."
    p "For me too."
    show ot happy with dissolve
    "She smiles."
    ot "I'll be going then!"
    ot "See you later!"
    scene black with dissolve
    "You see [ot.name] off, and start preparing for the day as well."
    jump main_map




# INTERRUPTS

label ot_date_2_interrupt:
    scene black with dissolve
    "As you walk through the water park, you notice something."
    scene cut ot_date_2_interrupt_02 with dissolve
    pt "Wait..."
    pt "Is that [oj.name]?"
    pt "I didn't think she'd be here."
    scene cut ot_date_2_interrupt_01 with dissolve
    pt "Looking closer, that's definitely [oj.name] and [md.name]."
    pt "I wonder what they're doing here."
    scene cut ot_date_2_interrupt_03 with dissolve
    pt "[oj.name] is wearing a fancy swimsuit..."
    pt "Somehow it's sexier than her usual one!"
    show cut ot_date_2_interrupt_04 with dissolve
    pt "It's unusual to see [md.name] without her maid outfit too."
    pt "Her body is something else."
    scene cut ot_date_2_interrupt_02 with dissolve
    pt "Looks like [ot.name] hasn't noticed them."
    pt "What should I do?"
    menu:
        "Ignore them":
            pt "I better just ignore them for now..."
            scene black with dissolve
            return

        "Go talk to [oj.name] (ends the date)":
            pt "Maybe we should go and talk to her."
            $ end_date()
            $ renpy.notify("The date has been interrupted!")
            p "Hey [ot.name]."
            show cut at blurTransform
            show ot swim2 c neutral at rightish 
            with dissolve
            ot "Hm?"
            p "Isn't that [oj.name]?"
            show ot surprised with dissolve
            ot "Where?"
            p "Right over there."
            p "Let's go talk to her."
            show ot blush with dissolve
            ot "O-Okay...!"
            
            scene black with dissolve
            p "Hey, [oj.name]!"
            oj "Hm?"
            scene bg ot_date_2_interrupt_with_md at blurTransform 
            show oj swim2 f neutral
            with dissolve
            oj "Oh, hey [p.name]."
            oj "I didn't think I'd see you here."
            show ot swim2 c blush at rightish2
            with dissolve
            ot "Oh- H-Hey [oj.name]-!"
            show oj happy with dissolve
            oj "Oh, hi [ot.name]!"
            oj "Nice to see you!"
            scene black with dissolve
            "You three start talking with each other."
            scene bg ot_date_2_interrupt_with_md at blurTransform 
            show oj swim2 c happy at leftish
            show ot swim2 c neutral at rightish
            with dissolve
            oj "Oh, so you two are on a date."
            show oj neutral with dissolve
            oj "That explains it."
            p "Yeah, we heard of this Water Park sometime ago, and we decided to come."
            show ot happy with dissolve
            ot "It's very pretty!"
            ot "And the water seems nice too!"
            show oj happy with dissolve
            oj "It sure does!"
            pt "[oj.name] seems way more friendly with [ot.name] than what I would expect."
            pt "That's a good thing, right?"
            show oj neutral with dissolve
            oj "So, why don't we get in?"
            oj "It's no use to come to a water park and not enjoy the pool."
            ot "Yeah~!"
            pt "[ot.name] looks excited to get in."
            pt "That's cute."
            p "Let's go then."
            scene black with dissolve
            play sound s_splash_sm
            "You three get in the water, and play in the pool."
            "After some time..."
            play music m_funky
            show cut ot_date_2_interrupt_05 with dissolve
            oj "Fufufu..."
            "[oj.name] stares at [ot.name]."
            ot "W-what's wrong?"
            oj "Nothing."
            oj "..."
            oj "They're beautiful, you know that?"
            ot "Eeehh~!" with vpunch
            oj "Fufu, no need to be ashamed."
            oj "That's a good thing."
            oj "I'm sure [p.name] loves it~"
            ot "Eh-! M-M-Maybe?"
            ot "T-t-thanks!? I-I guess?"
            oj "You're welcome~"
            stop music fadeout 4.0
            scene black with dissolve



            if(ot.affection>=10 and oj.affection>=10 and talk_other_girls_ot and talk_other_girls_oj):
                "After playing around, you three get out of the pool."
                play music m_sexy
                scene bg waterpark_changing at blurTransform with dissolve
                show oj swim2 c horny at leftish
                with dissolve
                oj "You know..."
                oj "All this swimming around got me in the mood."
                show ot swim2 c blush at rightish with vpunch
                ot "Eeehh~!"
                oj "Come on, I can't be the only one."
                oj "I bet [p.name]'s been thinking about it this whole time."
                p "Well..."
                p "I can't say the thought hasn't crossed my mind..."
                oj "I knew it."
                show ot serious with vpunch
                ot "B-But we're in p-public!"
                show oj neutral with dissolve
                oj "The changing room is right there."
                show ot blush with dissolve
                ot "W-well..."
                show ot horny with dissolve
                ot "I-I mean... If it's safe..."
                show oj horny with dissolve
                oj "What do you think [p.name]?"
                menu:
                    "Let's do it":
                        show oj happy with dissolve
                        oj "I knew you'd agree."
                        jump ot_oj_interrupt_sex
                    "It's too risky":
                        p "I think that's too risky."
                        p "We can do it another time."
                        show oj angry with dissolve
                        oj "Hmpf, you're no fun..."
                        show ot sad with dissolve
                        ot "[p.name] is right..."
                        stop music fadeout 4.0
                        scene black with dissolve
            else:
                pt "Hm... I wonder if something could've happened if we three were closer."

            "You enjoy the Water Park until the evening."
            "When time comes, you three go your separate ways."
            "You come back to your apartment."
            $ pass_time(1)
            jump my_room



        



##CHOICES

label ot_choice_rooftop:
    if(unlock_desire and ot.affection>=9):
        show screen DesireUI("ot")
    ot "Oh, hi [p.name]!"
    if(will_jd_cockblock()==True):
        pt "Maybe it's best to not do anything naughty while [jd.name] is out there."
    menu:
        "Spend time with [ot.name] [clockEmoji]":
            "You talked with [ot.name] during your break."
            $ add_desire("ot",5)
            show ot surprised with dissolve
            ot "Oh, class should be resuming right now!"
            show ot blush with dissolve
            ot "I didn't even see the time passing!"
            show ot f serious with dissolve
            ot "Let's go!"       
            hide ot with dissolve
            if(got_changed==False):
                "You got changed quickly and went to class"
                $got_changed =True
            
            jump class

        "Ask about the other girls" if (ot.affection>=4 and talk_other_girls_ot==False):
            hide screen DesireUI
            jump ot_other_girls

        ## ROOFTOP BLOWJOB

        "Ask for a Blowjob [dStart]([ot.desire]/20)[dEnd] [clockEmoji]" if ot.affection>=9 and unlock_desire and ot.desire>=20 and will_jd_cockblock()==False:
            
            $ has_seen = has_seen_scene("ot_rooftop_bj")

            p "Hey [ot.name]..."
            p "Since it's just the two of us here..."
            p "Wanna do some naughty stuff?"
            play music m_sexy
            show ot c surprised with dissolve
            if(has_seen==False):
                ot "Eeeehh-!?"
                ot "B-But the break is almost over!"
                p "We could do it quick."
                show ot blush with dissolve
                ot "Hm..."
                ot "I guess I could give you a b-blowjob..."
                pt "Fuck yes! A blowjob from [ot.name]!"
                ot "C-Come over here..."
            else:
                ot "Eeeehh-!? A-Again?"
                p "Yeah."
                p "I mean- It worked out last time."
                show ot blush with dissolve
                ot "I-I think you're right..."
                ot "We might have time for a blowjob..."
                pt "Fuck yes! A blowjob from [ot.name]!"
                ot "C-Come over here..."
            hide screen DesireUI
            jump ot_rooftop_bj
            
        "Ask for a Blowjob [dStartDis]([ot.desire]/20)[dEnd] [clockEmoji] #dis" if ot.affection>=9 and unlock_desire and ot.desire<20 and will_jd_cockblock()==False:
            pass


        "Never mind":
            pt "Actually, I need to do something first."
            show ot blush with dissolve
            ot "Oh! Ok!"
            hide screen DesireUI
            jump hallway

label ot_choice_bookstore:
    if(unlock_desire and ot.affection>=9):
        show screen DesireUI("ot")
    menu:
        "Spend time with [ot.name] [clockEmoji]":
            "You spend some time with [ot.name]."
            $ add_desire("ot",5)
            $ pass_time(1)
            jump shopping_district
        "Never mind":
            pt "Actually, I need to do something first."
            hide screen DesireUI
            jump shopping_district

label ot_choice_streaming:
    if(unlock_desire and ot.affection>=9):
        show screen DesireUI("ot")
    play music m_happy            
    p "Hey [ot.name]!"
    show cut ot_streaming_happy with dissolve
    ot "Hi [p.name]! I'm happy you're back!"
    ot "Checking out the stream tonight?"
    menu:
        "Spend time with [ot.name] [clockEmoji]":                
            p "Yeah, I've got some time to kill, and what better way to do it then chatting with you?"
            ot "Hihi, you're too nice!"
            $add_desire("ot",5)
            scene black with dissolve
            "You spend the rest of the night on [ot.name]'s stream."
            $pass_time(1)
            jump my_room

        ## PRIVATE STREAM

        "Ask for a Private Stream [dStart]([ot.desire]/70)[dEnd] [clockEmoji]" if ot.affection>=9 and unlock_desire and ot.desire>=70:
            pt "Maybe we could do something lewd through the webcam..."
            pt "I'll send a text to [ot.name] asking if she wanna do a lewd private for me."

            hide screen DesireUI
            jump ot_private_stream
            
        "Ask for a Private Stream [dStartDis]([ot.desire]/70)[dEnd] [clockEmoji] #dis" if ot.affection>=9 and unlock_desire and ot.desire<70:
            pass

        "Never mind":
            p "Actually, I need to do something first."
            p "Have fun on the stream!"
            hide screen DesireUI
            jump my_room

label ot_choice_swimming:
    if(unlock_desire and ot.affection>=9):
        show screen DesireUI("ot")
    show ot swim f happy with dissolve
    ot "Hey, it's [p.name]!"
    menu:
        "Spend time with [ot.name] [clockEmoji]":
            show cut ot_boobs_wet with dissolve
            "You spend the morning talking to [ot.name]."
            $add_desire("ot",5)                    
            scene black with dissolve
            $pass_time(1)
            jump sports_center

        # TITJOB

        "Ask for a titjob [dStart]([ot.desire]/15)[dEnd] [clockEmoji]" if ot.affection>=9 and unlock_desire and ot.desire>=15:
            $ has_seen = has_seen_scene("ot_shower_tj")
            play music m_sexy
            p "So, [ot.name]..."
            show ot c neutral with dissolve
            ot "Hm?"
            p "Why don't we do some naughty stuff?"
            show ot surprised with dissolve
            if(has_seen==False):
                ot "Wait, here!?"
                p "Yeah."
                show ot serious with dissolve
                ot "But it's too risky!"
                ot "What if someone sees us!?"
                p "I'm sure nobody's gonna see us."
                show ot blush with dissolve
                ot "Well..."
                ot "I guess we could sneak into the showers..."
                p "That would work!"
            else:
                ot "Wait- A-Again!?"
                p "Yeah, why not?"
                p "I mean-"
                p "It was fine last time..."
                show ot blush with dissolve
                ot "Well..."
                ot "I guess you're right..."
            
            show ot surprised with dissolve
            ot "B-But we need to be fast!"
            show ot neutral with dissolve
            ot "F-follow me..."
            hide screen DesireUI
            jump ot_shower_tj
            
        "Ask for a titjob [dStartDis]([ot.desire]/15)[dEnd] [clockEmoji] #dis" if ot.affection>=9 and unlock_desire and ot.desire<15:
            pass

        #POOL SEX
        "Have Sex [dStart]([ot.desire]/70)[dEnd] [clockEmoji]" if ot.affection>=9 and unlock_desire and ot.desire>=70:
            $ has_seen = has_seen_scene("ot_shower_sex")
            p "Hey [ot.name]..."
            show ot c neutral with dissolve
            ot "Um?"
            p "Wanna do something lewd?"
            play music m_sexy
            show ot blush with dissolve
            ot "S-Something lewd?"
            ot "Y-You mean... s-sex!?"
            p "Yeah."
            show ot serious with dissolve
            ot "But it's too risky!"
            if(has_seen == False):
                ot "What if someone sees us!"
                p "If we go into the showers I'm sure nobody's gonna notice."
            else:
                ot "We barely made it last time!"
                p "We just need to be a bit more careful."
                p "I'm sure it's gonna work out."
            show ot blush with dissolve
            if(has_seen == False):
                ot "T-that..."
                ot "That might work..."
            else:
                ot "If you say so..."
            show ot neutral with dissolve
            ot "F-Follow me then!"
            show ot serious with dissolve
            ot "But be subtle about it!"
            hide screen DesireUI
            jump ot_shower_sex
            
        "Have Sex [dStartDis]([ot.desire]/70)[dEnd] [clockEmoji] #dis" if ot.affection>=9 and unlock_desire and ot.desire<70:
            pass

        "Never mind":
            p "Actually, I need to do something first."
            show ot neutral with dissolve
            ot "Ok!"
            hide screen DesireUI
            scene black with dissolve
            jump sports_center

label ot_choices_locker_call:

    scene black with dissolve
    "You text [ot.name] and tell her to meet you in the locker room."

    if(unlock_desire and ot.affection>=9):
            show screen DesireUI("ot")
            
    show bg locker_boy at blurTransform
    show ot uniform c neutral
    with dissolve

    ot "D-Did..."
    ot "Did you call me?"

    menu ot_locker_call_menu:
        ## LOCKER SEX

        "Ask about the other girls" if (ot.affection>=4 and talk_other_girls_ot==False):
            hide screen DesireUI
            jump ot_other_girls

        "Have Sex [dStart]([ot.desire]/80)[dEnd] [clockEmoji]" if ot.affection>=10 and unlock_desire and ot.desire>=80:
            p "Let's have sex."
            show ot surprised with dissolve
            ot "Oh, so that's-"
            show ot blush with dissolve
            ot "T-That's what you meant..."
            play music m_sexy
            show cut ot_locker_sex_prep with dissolve
            ot "L-Let's do it..."
            hide screen DesireUI
            if(timeOfDay=="morning"):
                $pass_time(1)
            jump ot_locker_sex
            
        "Have Sex [dStartDis]([ot.desire]/80)[dEnd] [clockEmoji] #dis" if ot.affection>=10 and unlock_desire and ot.desire<80:
            pass

        "Threesome [dStart]([ot.desire]/100)[dEnd] [clockEmoji]" if ot.affection>=10 and unlock_desire and ot.desire>=100 and talk_other_girls_ot==True:
                pt "With who?"

                menu:
                    #VIOLET
                    "[pr.name] [dStart]{size=19}[heartEmoji]{/size} [pr.desire]/100[dEnd]" if talk_other_girls_pr == True and pr.desire>=100:
                        $ has_seen = has_seen_scene("pr_ot_threesome")
                        p "So..."
                        p "What do you think of a threesome with [pr.name]?"
                        if(has_seen==False):
                            show ot blush with vpunch
                            ot "W-wait, a t-thresome-!?"
                            ot "With [pr.name]!?" with vpunch
                            p "Yeah, I think it's gonna be fun."
                            show ot sad with dissolve
                            ot "B-But I don't know if she's gonna-"
                            p "Actually, I think she's up for it."
                            p "... I think."
                            show ot neutral with dissolve
                            ot "Well... if you say so..."
                            show ot blush with dissolve
                            ot "I-I think I would l-like that, yes..."
                            p "Cool!"
                            p "Let me call [pr.name]..."
                            scene black with dissolve
                        else:
                            show ot surprised with dissolve
                            ot "A-again?"
                            p "Yeah. Last time was fun, wasn't it?"
                            show ot blush with dissolve
                            ot "I-I mean, y-yeah..."
                            ot "B-But I-I don't know if [pr.name] enjoyed it..."
                            p "Of course she did!"
                            p "Don't worry about that."
                            show ot neutral with dissolve
                            ot "If you say so..."
                            p "Great! Let me call [pr.name]..."
                            scene black with dissolve
                        hide screen DesireUI
                        if(timeOfDay=="morning"):
                            $ pass_time(1)
                        jump pr_ot_threesome
                    
                    "[pr.name] [dStartDis]{size=19}[heartEmoji]{/size} [pr.desire]/100[dEnd] #dis" if talk_other_girls_pr == True and pr.desire<100:
                        pass

                    
                    #AMY
                    "[sp.name] [dStart]{size=19}[heartEmoji]{/size} [sp.desire]/100[dEnd]" if talk_other_girls_sp == True and sp.desire>=100:
                        $ has_seen = has_seen_scene("ot_sp_threesome")
                        p "So..."
                        p "What do you think of a threesome with [sp.name]?"
                        if(has_seen==False):
                            show ot blush with vpunch
                            ot "W-wait, with [sp.name]-!?"
                            p "Yeah."
                            p "I have a feeling she'd be really into it."
                            ot "Well..."
                            show ot neutral with dissolve
                            ot "I-I mean, with [sp.name]..."
                            p "Anything wrong with her?"
                            show ot surprised with dissolve
                            ot "N-No!"
                            ot "I-I just..."
                            show ot neutral with dissolve
                            ot "She's such an extrovert, so I get a little bit..."
                            p "Shy?"
                            show ot blush with dissolve
                            ot "Y-Yeah..."
                            p "Come on, there's no need to be shy."
                            p "I'm sure you'll like it."
                            ot "If you say so..."
                            scene black with dissolve
                        else:
                            show ot surprised with dissolve
                            ot "A-again?"
                            p "Yeah. Or did you not like last time?"
                            show ot blush with dissolve
                            ot "N-No- Last time was actually really good..."
                            ot "I-"
                            ot "I'll prepare myself then!"
                            pt "[ot.name] is so cute."
                            p "Great! Let me call [sp.name]..."
                            scene black with dissolve
                        hide screen DesireUI
                        if(timeOfDay=="morning"):
                            $ pass_time(1)
                        jump ot_sp_threesome
                    "[sp.name] [dStartDis]{size=19}[heartEmoji]{/size} [sp.desire]/100[dEnd] #dis" if talk_other_girls_sp == True and sp.desire<100:
                        pass

                    #LILY
                    "[sh.name] [dStart]{size=19}[heartEmoji]{/size} [sh.desire]/100[dEnd]" if talk_other_girls_sh == True and sh.desire>=100:
                        $ has_seen = has_seen_scene("ot_sh_threesome")
                        p "So..."
                        p "What do you think of a threesome with [sh.name]?"
                        if(has_seen==False):
                            show ot blush with vpunch
                            ot "W-wait, with [sh.name]-!?"
                            p "Yeah."
                            ot "Well- I think..."
                            show ot neutral with dissolve
                            ot "I think it can be fun..."
                            pt "Seems like this one isn't gonna take a lot of convincing."
                            p "Oh, that's good."
                            p "I think it's gonna be a ton of fun."
                            p "Let me call [sh.name] then..."
                            scene black with dissolve
                        else:
                            show ot surprised with dissolve
                            ot "A-again?"
                            p "Yeah. Or did you not like last time?"
                            show ot blush with dissolve
                            ot "N-No- Last time was actually really good..."
                            ot "I-"
                            ot "I'll prepare myself then!"
                            pt "[ot.name] is so cute."
                            p "Great! Let me call [sh.name]..."
                            scene black with dissolve
                        hide screen DesireUI
                        if(timeOfDay=="morning"):
                            $ pass_time(1)
                        jump ot_sh_threesome
                    
                    "[sh.name] [dStartDis]{size=19}[heartEmoji]{/size} [sh.desire]/100[dEnd] #dis" if talk_other_girls_sh == True and sh.desire<100:
                        pass

                    #ELIZABETH
                    
                    "[oj.name] [dStart]{size=19}[heartEmoji]{/size} [oj.desire]/100[dEnd]" if talk_other_girls_oj == True and oj.desire>=100:
                        $ has_seen = has_seen_scene("ot_oj_threesome")
                        p "So..."
                        p "What do you think of a threesome with [oj.name]?"
                        if(has_seen==False):
                            show ot surprised with vpunch
                            ot "[oj.name]-!?"
                            p "Yeah."
                            ot "Well- S-She..."
                            show ot sad with dissolve
                            ot "S-She's a bit scary..."
                            p "She only {i}looks{/i} like that."
                            p "Everything is gonna work out, you'll see."
                            show ot blush with dissolve
                            ot "A-Are you sure?"
                            p "Yeah, you can trust me."
                            ot "If you say so..."
                            scene black with dissolve
                        else:
                            show ot surprised with dissolve
                            ot "A-again?"
                            p "Yeah. Last time it was pretty great."
                            show ot blush with dissolve
                            ot "W-Well, y-you're not wrong..."
                            show ot neutral with dissolve
                            ot "Let's do it then!"
                            scene black with dissolve
                        hide screen DesireUI
                        if(timeOfDay=="morning"):
                            $ pass_time(1)
                        jump ot_oj_threesome
                    
                    "[oj.name] [dStartDis]{size=19}[heartEmoji]{/size} [oj.desire]/100[dEnd] #dis" if talk_other_girls_oj == True and oj.desire<100:
                        pass

                    
                    "Never mind":
                        jump ot_locker_call_menu


        "Threesome [dStartDis]([ot.desire]/100)[dEnd] [clockEmoji] #dis" if ot.affection>=10 and unlock_desire and ot.desire<100 and talk_other_girls_ot==True:
            pass


        "Never mind":
            p "Actually, I need to do something first."
            show ot surprised with dissolve
            ot "Wait..."
            show ot serious with dissolve
            ot "So why did you call?"
            hide screen DesireUI
            scene black with dissolve
            scene bg locker_boy with dissolve
            "[ot.name] leaves the locker."
            jump locker_choice_menu


label ot_choice_room:
    if(unlock_desire and ot.affection>=9):
        show screen DesireUI("ot")
    play music m_calm_2

    if(ot.desire>=90):
        show ot c horny with dissolve
        ot "So..."
        ot "What do you wanna do?"
    else:
        ot "So... what do you wanna do?"

    menu ot_choice_room_menu:

        "Spend the rest of the day with [ot.name] [clockEmoji]" if(timeOfDay=='morning' or timeOfDay=='noon' or timeOfDay=='evening'):
            show ot happy with dissolve
            ot "I'm so happy you're here [heartEmoji]"

            while (timeOfDay != "midnight"):
                $ pass_time(1)
            scene black with dissolve
            "You spend the rest of the day with [ot.name]."
            "At some point, night falls."
            $ ot_current_outfit = "pajama"
            scene bg ot_room_night at blurTransform with dissolve
            show ot pajama c happy with dissolve
            ot "Today was so much fun!"
            $ add_desire("ot",10)
            jump ot_choice_room


        "Sleep with [ot.name] [clockEmoji]" if(timeOfDay=='midnight' or timeOfDay=='night'):
            if(ot.desire>=90):
                show ot surprised with dissolve
                ot "Oh- J-Just sleep?"
                show ot neutral with dissolve
                ot "O-Okay..." 
            else:
                show ot happy with dissolve
                ot "Hehe, okay!"
            $ add_desire("ot",5)
            jump ot_home_sleep

        "Have Sex [dStart]([ot.desire]/70)[dEnd] [clockEmoji]" if ot.affection>=10 and unlock_desire and ot.desire>=70 and ot_current_outfit!='casual':
            hide screen DesireUI
            if(ot.desire>=90):
                show ot happy with dissolve
                ot "Hehe... just what I was expecting..."
            else:
                show ot horny with dissolve
                ot "Sure~"
            
            if(ot_current_outfit=="pajama"):
                jump ot_home_pajama
            elif(ot_current_outfit=="fancy_swimsuit"):
                jump ot_home_fancy_swimsuit
            elif(ot_current_outfit=="streaming"):
                jump ot_home_streaming
            else:
                show cut dv_tent_1 with dissolve
                dv "This outfit has no sex scene yet."
                dv "Check back on future updates."
                hide cut with dissolve
                jump ot_choice_room_menu
            
        "Have Sex [dStartDis]([ot.desire]/70)[dEnd] [clockEmoji] #dis" if ot.affection>=10 and unlock_desire and ot.desire<70 and ot_current_outfit!='casual':
            pass


        "Anal Sex [dStart]([ot.desire]/90)[dEnd] [clockEmoji]" if ot.affection>=10 and unlock_desire and ot.desire>=90 and has_lube:
            hide screen DesireUI

            
            $ has_seen = has_seen_scene("ot_home_anal")
            if(has_seen==False):
                p "Hey, [ot.name]."
                show ot neutral with dissolve
                ot "Hm?"
                play music m_sexy
                p "Do you wanna try anal?"
                show ot surprised with vpunch
                ot "ANAL!?"
                p "Only if you want to."
                show ot blush with dissolve
                ot "Well..."
                ot "I've always been curious..."
                ot "And I've played a little bit there just by myself..."
                show ot surprised with vpunch
                ot "B-But I've never done the real thing!"
                show ot blush with dissolve
                ot "D-Don't you need, like, {i}tons{/i} of lube for that?"
                p "Don't worry, I've got that."
                show item lube with dissolve
                "You show her the lube you've brought."
                hide item with dissolve
                show ot horny with dissolve
                ot "Oh."
                show ot serious with dissolve
                ot "... you came prepared for this, didn't you?"
                p "A little bit, yes."
                show ot neutral with dissolve
                ot "Okay..."
                ot "J-Just wait I little bit while I get prepared, okay?"
                p "Take your time."

            else:
                p "Why don't we do anal again?"
                show ot surprised with dissolve
                ot "A-again!?"
                p "Yeah! Didn't you like it last time?"
                show ot blush with dissolve
                ot "... i did."
                p "So...?"
                show ot neutral with dissolve
                ot "O-Okay, let me get ready..."
            scene black with dissolve

            jump ot_home_anal
            
        "Anal Sex [dStartDis]([ot.desire]/90)[dEnd] [clockEmoji] #dis" if ot.affection>=10 and unlock_desire and ot.desire<90 and has_lube:
            pass


        "Sex during Stream [dStart]([ot.desire]/100)[dEnd] [clockEmoji]" if ot.affection>=10 and unlock_desire and ot.desire>=100 and has_dildo:
            hide screen DesireUI
            
            $ has_seen = has_seen_scene("ot_stream_dildo")
            if(has_seen==False):
                p "Hmm... I just had an idea."
                show ot neutral with dissolve
                ot "What is it?"
                p "Why don't you start one of your streams right now?"
                show ot surprised with dissolve
                ot "Eh? My stream?"
                ot "Well- O-Okay... But why?"
                p "Don't worry about it- It's gonna be fun."
                show ot serious with dissolve
                ot "Why do I have a feeling you're planning something?"
                "You look at her with a mischievous expression."
                show ot blush with dissolve
                ot "Okay then- Let me just get ready."

            else:
                p "Hey... what about your stream?"
                show ot serious with dissolve
                ot "What about it?"
                p "You know..."
                p "We could do that thing again..."
                show ot angry with dissolve
                ot "T-that was too risky!"
                p "Yeah- But you came a lot that time."
                p "It was hot, wasn't it?"
                show ot horny with dissolve
                ot "W-well..."
                ot "M-Maybe if we're more careful this time..."
                ot "L-Let me get ready first, okay?"
            

            jump ot_stream_dildo
            
        "Anal Sex [dStartDis]([ot.desire]/100)[dEnd] [clockEmoji] #dis" if ot.affection>=10 and unlock_desire and ot.desire<100 and has_dildo:
            pass


        "Ask her to wear something else [clothesEmoji]":
            p "Hey [ot.name]."
            p "Could you wear something else?"
            show ot neutral with dissolve
            ot "What do you mean?"
            menu:
                "Casual Outfit" if ot_current_outfit!='casual':
                    p "Why don't you wear your usual clothes?"
                    ot "My usual clothes?"
                    ot "Well, okay..."
                    $ ot_current_outfit = "casual"
                    hide ot with dissolve
                    "[ot.name] goes to change her clothes."
                    show ot f casual neutral with dissolve
                    ot "These ones?"
                    pr "Yeah."
                    show ot c neutral with dissolve
                    ot "Okay, I'm wearing them."
                    jump ot_choice_room

                "Fancy Swimsuit" if ot_current_outfit!='fancy_swimsuit':
                    p "Why don't you wear that fancy swimsuit of yours?"
                    ot "Hm? The one from the water park?"
                    p "Yeah, that one is really hot!"
                    show ot blush with dissolve
                    ot "O-Okay..."
                    $ ot_current_outfit = "fancy_swimsuit"
                    hide ot with dissolve
                    "[ot.name] goes to change her clothes."
                    show ot f swim2 neutral with dissolve
                    ot "T-this one?"
                    p "Yeah!"
                    p "You look so good on those."
                    show ot blush with dissolve
                    ot "T-thanks!"
                    show ot c neutral with dissolve
                    ot "I'm glad you like them."
                    jump ot_choice_room

                "Streaming Hoodie" if ot_current_outfit!='streaming':
                    p "Why don't you wear your hoodie?"
                    ot "Which one?"
                    p "The one you wear on your streams."
                    ot "Well, okay..."
                    $ ot_current_outfit = "streaming"
                    hide ot with dissolve
                    "[ot.name] goes to change her clothes."
                    show ot f streaming neutral with dissolve
                    ot "This one, right?"
                    p "Yes!"
                    p "You look so good dressed like that."
                    show ot c happy with dissolve
                    ot "D-do you really think so?"
                    p "Yeah!"
                    jump ot_choice_room

                "Pajama" if ot_current_outfit!='pajama':
                    p "Could you wear your pajamas?"
                    if(timeOfDay=="night" or timeOfDay=="midnight"):                        
                        ot "Well... 'kay..."
                        $ ot_current_outfit = "pajama"
                        hide ot with dissolve
                        "[ot.name] goes to change her clothes."
                        show ot f pajama neutral with dissolve
                        ot "There it is."
                        show ot c happy with dissolve
                        ot "Pretty cute, right?"
                        p "Yeah they are!"
                        ot "Hihi [heartEmoji]"
                        jump ot_choice_room
                    else:
                        show ot serious with dissolve
                        ot "It's too early to be using pajamas!"
                        p "Oh- O-okay..."
                        jump ot_choice_room
                
                "Never mind":
                    jump ot_choice_room_menu


## TEMPLATES

label ot_empty_scene:
    $sceneAffection = 0

    if(ot.affection==sceneAffection):
        $increase_affection("ot",1)
        $pass_time(1)
        jump main_map
    elif(ot.affection>sceneAffection):
        if(unlock_desire and ot.affection>=9):
            show screen DesireUI("ot")
        menu:
            "Spend time with [ot.name] [clockEmoji]":
                $add_desire("ot",5)
                $pass_time(1)
            "Never mind":
                pt "Actually, I need to do something first."
                hide screen DesireUI
    else:
        "You weren't really supposed to get here"
    
    jump main_map

