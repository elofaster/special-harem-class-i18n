##SAMANTHA STUFF

label sm_fastfood_talk:
    "You approach her." 
    play music m_tense_2
    show cut sm_fastfood_2 with dissolve
    if(met_sm==False):
        sh_mom_u "Oh, if it isn't [sh.name]'s handsome friend!"
        p "Um, hello."
        sh_mom_u "I'm very sorry for that other day, I don't know what's gotten into [sh.name]."
        sh_mom_u "I believe I owe you an introduction!"
        sm "I'm [sm.name], [sh.name]'s mother."
        p "I'm [p.name]. Nice to meet you."
        sm "My pleasure."
        $ unlock_achievement("a_sm_meet")
        $ met_sm = True
    else:
        sm  "Oh, if it isn't [p.name]!"
    sm "What brings you here today?"
    sm "If you're looking for [sh.name], she should be training in the Sports Center."
    p "I see."
    if(sm.affection==0):
        p "I just happened to be around these parts."
        p "I don't usually see you here without [sh.name], so I got curious."
        sm "What a cute little thing to be curious by!"
        sm "This is the time I like to do my duties here on the Restaurant."
        sm "It's the owner's job to keep an eye on everything, after all."
        sm "Since we don't have all that many customers in the morning, that's when I prefer to come by."
    else:
        p "But I came looking for you."
        sm "Fufu, that makes me happy."
        sm "And look at our luck- there's no one else here."
    show cut sm_fastfood_1 with dissolve
    "You notice that there isn't anyone else in the Restaurant at the moment."
    show cut sm_fastfood_2 with dissolve
    p "You're right, I didn't notice that before."
    menu:
        "Stay a bit more":
            if(sm.affection==0):
                sm "Now, [p.name]..."
                sm "Since it's just the two of us here at the moment..."
                sm "Do you want to see something interesting?"
                menu:
                    "Yes":
                        play music m_sexy
                        p "Well... yes."
                        sm "Very good!"
                        sm "Now, I don't want you to feel ashamed, something like this is very natural."
                        sm "But I can't fail to notice that you've been staring at my breasts for some time."
                        p "...!"
                        sm "And since I know you're a curious boy..."
                        show cut sm_fastfood_3 with dissolve
                        sm "I've decided to satisfy your curiosity a little bit."
                        pt "Wait... why is she doing this!?"
                        pt "Is she gonna flash her boobs!?"
                        sm "Oh my, you are getting red already!"
                        sm "Now, pay attention, since we're in public this will be a bit quick."
                        sm "... are you ready?"
                        menu:
                            "Yes":
                                p "Y-Yes."
                        sm "Ok then..."
                        show cut sm_fastfood_4 with dissolve
                        pause 2
                        show cut sm_fastfood_3 with dissolve
                        pt "Her breasts! They are bigger than I imagined!"
                        pt "And is she wearing no bra under that top!?"
                        sm "What do you think? Have you had enough to fulfill your curiosity?"
                        menu:
                            "Yes":
                                p "Y-yes ma'am."
                                show cut sm_fastfood_2 with dissolve
                                sm "Good!"
                                sm "Consider this a small welcome gift from me to you."
                                sm "Something for you to think about when you're alone..."
                                sm "Now... didn't you have somewhere to go?"
                                p "Oh... yes... I might..."
                                sm "I don't wanna keep you, go on then."
                                p "Um... ok... see you later..."
                                sm "Don't forget to think about me."
                                scene black with dissolve
                                "You leave the place."
                                pt "That was crazy!"
                                pt "She's a straight up nympho!"
                                pt "I'll have a lot to think about now..."
                            "No":
                                p "What if I haven't?"                                
                                sm "Oh, my!"
                                sm "In that case..."
                                show cut sm_fastfood_5 with dissolve
                                sm "I guess I'm gonna have to show you something even better."
                                "She smiles with a devious smile."
                                sm "Fufu. Who would guess that [sh.name]'s friend would be so bold..."
                                p "I mean..."
                                p "Well... I-I don't really know what else to say..."
                                sm "Fufu. I like you."
                                if(sm.affection==0):
                                    $ increase_affection("sm", 1)
                                sm "Come with me, there's a place here where we can be alone."
                                $ pass_time(1)
                                jump sm_fastfood_tj
                    "No":
                        p "I actually need to do something else right now."
                        sm "Oh, I see."
                        sm "Better leave it to another time, then."
                        sm "Make sure to come by whenever you feel like it!"
                        sm "A friend of [sh.name] is a very important person to me as well."
                        scene black with dissolve
                        "You leave the place."
            else:
                sm "And since it's just the two of us..."
                show cut sm_fastfood_5 with dissolve
                sm "Would you like to do something more exciting?"
                pt "I think I know what that means..."
                menu:
                    "Yes":
                        p "Of course. How could we let such an opportunity pass by?"
                        sm "Fufu, I like the way you think."
                        sm "Follow me."
                        jump sm_fastfood_tj
                    "No":
                        p "Actually- I can't."
                        p "I have to go now."
                        sm "What a shame, then."
                        $ pass_time(1)
                        jump shopping_district
                                
        "Leave":
            p "Well... I should be going then."
            sm "Oh, I see."
            sm "Make sure to come by whenever you feel like it!"
            sm "A friend of [sh.name] is a very important person to me as well."
            scene black with dissolve
            "You leave the place."
        
    $ pass_time(1)
    jump shopping_district

label sm_fastfood_tj:
    $ has_seen = has_seen_scene("sm_fastfood_tj")
    $ start_replay()
    $ playIfNotPlaying(m_sexy)

    scene black with dissolve
    "You follow [sm.name] to the storage room."
    play sound s_lock
    sm "There... now no one's gonna bother us."
    show cut sm_fastfood_tj_prep with dissolve
    if(has_seen==False):
        sm "Get your cock out, I'm gonna do something really fun for you."
        pt "Wow, she wastes no time!"
    else:
        sm "Get your beautiful cock out."
        sm "You already know how this goes."
    p "Yes ma'am."
    play sound s_clothes
    scene black with dissolve
    "You undress your pants."
    image cut sm_fastfood_tj_1 = Movie(play="cut sm_fastfood_tj_1.webm")
    image cut sm_fastfood_tj_2 = Movie(play="cut sm_fastfood_tj_2.webm")
    image cut sm_fastfood_tj_3 = Movie(play="cut sm_fastfood_tj_3.webm")
    image cut sm_fastfood_tj_4 = Movie(play="cut sm_fastfood_tj_4.webm")
    
    if(has_seen==False):
        sm "Oh, wow!"
        sm "Such a beautiful cock!"
        sm "Hmmm... It's been some time since I've had a big one like this..."
        sm "Come here."
    else:
        sm "Such a beautiful cock.."
        sm "I've been looking forward to seeing it again."
        sm "Don't waste any time, come here."

    show cut sm_fastfood_tj_1 with dissolve
    "[sm.name] gets closer, squeezing your penis in between her breasts."
    if(has_seen==False):
        sm "You've seen my breasts already..."
        sm "So how about how they feel?"
    else:
        sm "We've done this already..."
        sm "But you still seem to be enjoying it all, hm?"
        sm "Fufufu..."
    sm "Do you like that?"
    "Her big, soft breasts caress your cock."
    pt "Fuck- this feels really good!"
    pt "Her gigantic breasts..."
    sm "Fufu- You don't even have to say it."
    sm "I can see it in your face."
    sm "My breasts are wonderful, aren't them?"
    show cut sm_fastfood_tj_2 with dissolve
    "She gently moves her breast, squeezing your cock from shaft to tip."
    sm "Look at you..."
    sm "You really like that, don't you?"
    sm "I don't blame you..."
    sm "My breasts really are that amazing."
    "She says that with such confidence..."
    sm "But your cock..."
    sm "That sure is something else."
    if(has_seen==True):
        sm "I'm really glad to have it again."
    sm "Let's see what it does when I do this-"
    show cut sm_fastfood_tj_3 with dissolve
    "She starts moving faster!"
    "She squeezes her breasts with enough pressure to completely cover your dick."
    pt "D-Damn!"
    pt "That feels completely different!"
    sm "Oh~ Did you just get harder?"
    sm "Hmmm... Yes, you did."
    sm "Such a hard cock between my breasts..."
    sm "You're starting to get me wet, [p.name]."
    sm "I wanna see how long you can go on like this..."
    show cut sm_fastfood_tj_4 with dissolve
    pt "Fuck- The way her boobs bouce around..."
    pt "Suck soft, big, naughty boobs-"
    pt "Getting a titjob from someone like [sm.name]..."
    pt "Feels like a dream!"
    sm "Oh~"
    sm "Is that precum?"
    sm "Seems like you're ready to go, huh?"
    p "Y-Yeah..."
    sm "Don't hold back."
    sm "You can cum whenever you like."
    sm "I'll take care of that [heartEmoji]"
    pt "Fuck- If she says that-!"
    show cut sm_fastfood_tj_5 with cum1
    show cut sm_fastfood_tj_5 with cum2
    show cut sm_fastfood_tj_5 with cum3
    sm "*slrp* *slrrp*"
    pt "F-Fuck- She's swallowing it all!"
    sm "Hhhhmmm... Mmmhm- Y-yeshh..."
    pt "Her tongue is moving around while she's sucking-!"
    pt "F-Fuck!"
    sm "Mmmmm..."
    show cut sm_fastfood_tj_6 with dissolve
    sm "Ooooh, yeees. That was quite a load."
    sm "You came so much..."
    sm "Hhhmmm... the taste of a nice cock..."
    sm "Fufu."
    
    if(has_seen==False):
        sm "I like you."
        p "T-Thanks?"
        sm "Fufu... you're cute."
    else:
        sm "Yes, just like last time..."
        sm "I really like you, [p.name]."
        p "Umm... T-Thanks?"
    sm "Come on- get dressed again."
    sm "I still have a store to manage."
    p "Oh- Yes- S-Sorry!"
    sm "Don't worry about that..."
    sm "The pleasure was mine [heartEmoji]"

    
    scene black with dissolve
    pt "Fuck!"
    pt "[sm.name] is- damn."
    pt "She's straight up amazing!"
    pt "I'm looking forward for the next time we meet..."
    "You eventually leave the shop and return to town."
    $ renpy.end_replay()

    $ pass_time(1)
    $ unlock_scene("sm_fastfood_tj")
    $ unlock_achievement("a_sm_fastfood_tj")
    
    jump main_map

label sm_clothing_talk:
    $ sceneAffection = 1
    play music m_calm_2
    if(sm.affection==sceneAffection):
        show bg clothing_store with dissolve
        p "Hey, [sm.name]!"
        show bg at blurTransform
        show sm casual f happy with dissolve
        sm "Oh, if it isn't [p.name]."
        show sm c neutral with dissolve
        sm "What brings you here?"
        p "I was just hanging around here."
        p "And you?"
        p "I usually only see you at the Restaurant..."
        show sm happy with dissolve
        sm "Me? I'm just doing some light shopping."
        "You notice she's carrying some bags from a bunch of different stores."
        p "Oh, I see."
        show sm neutral with dissolve
        sm "Since you're here-"
        sm "Why don't you keep me company while I'm finishing here?"
        show sm happy with dissolve
        sm "I'd love to have a chat with you."
        pt "Oh- Seems she wants to talk."
        pt "I don't know why, but I assumed she'd want to do something lewd all of a sudden."
        pt "... that's pretty shallow of me, if I think about it."
        p "Sure, I can keep you company."
        scene black with dissolve
        "[sm.name] spends some time looking at some products."
        "You're mostly silent while that happens."
        show bg clothing_store at blurTransform
        show sm casual c neutral
        with dissolve
        ot "So, how are things with [sh.name]?"
        "She breaks the silence, casually asking you while still browsing the store."
        p "Well, things are going well, I think."
        p "We've been going on some dates, meeting here and there."
        sm "Hmmmmmm..."        
        show sm happy with dissolve
        sm "She's been talking a lot about you lately."
        sm "I've insisted for her to invite you to dinner one of these days- but she always shoots me down."
        show sm surprised with dissolve
        sm "I don't know why that is..."
        p "..."
        p "Might have to do with what we've done last time..."
        pt "Wait- Did I say that out loud!?"
        show sm surprised with dissolve
        sm "Oh, that little thing?"
        show sm neutral with dissolve
        sm "But that was just a small gift from me to you..."
        sm "She can't be possibly worried about that."
        sm "Must be something else..."
        pt "... what?"
        pt "I've suspected it before, but that confirms it."
        pt "She's really got a warped view of sex, it seems."
        pt "It was a goddamn tit job! That's not a \"little thing\"!"
        show sm happy with dissolve
        sm "Either way... I'd love to have you at our home one of these days."
        sm "Talk about that with [sh.name] for me, okay?"
        $ increase_affection("sm",1)
        p "Well, I'll see what I can do."
        "She stops browsing the items and turns to you."
        show sm neutral with dissolve
        sm "Hmm, I think that's all. I just need to try out something in the changing room."
        sm "Would you be an angel and wait for me a little bit?"
        p "Oh, okay."
        scene bg clothing_store with dissolve
        "She goes to the changing room, carrying the other shopping bags."
        pt "Huh, now that I think about it..."
        pt "The store is quite empty, isn't it?"
        pt "Must be the time."
        sm "Heeey, [p.name]..."
        "You hear [sm.name] calling you from the changing rooms."
        p "Oh, y-yes?"
        sm "Would you come here for a second? I need your help with something..."
        p "Ok."
        scene black with dissolve
        "As you pass by the changing rooms..."
        play music m_sexy
        show cut sm_changing_sex_prep_1 with dissolve
        sm "What do you think?"
        p "Wha- [sm.name]-!" with vpunch
        p "W-what are you doing!?"
        sm "Just trying out my new lingerie... don't you see?"
        sm "So, what do you think?"
        sm "How sexy am I?"
        pt "Wha-"
        pt "Of course she'd do something like this."
        pt "She really is a nymphomaniac..."
        pt "What should I do?"
        menu:
            "Play along with her":
                jump sm_changing_sex
            "Turn around and give an excuse":
                scene black with dissolve
                p "W-well, y-you look pretty good."
                "You say that while turning around."
                p "I'll be waiting for you at the register, ok?"
                "You get away from the changing rooms."
                pt "F-fuck, what was she thinking?"

        "After some time, [sm.name] returns, now back in her regular clothes."
        "You exchange a bit of small talk, but eventually you both leave the store."
        pt "[sm.name]..."
        pt "I need to be careful around her..."
        $ pass_time(1)
        jump shopping_district
    else:        
        jump sm_choice_clothing

label sm_choice_clothing:
    #if(unlock_desire and sp.affection>=9):
    #    show screen DesireUI("sp")
    
    show bg clothing_store at blurTransform
    show sm casual f neutral 
    with dissolve
    sm "Oh, if it isn't [p.name]!"
    menu:
        "Spend time with [sm.name] [clockEmoji]":
            scene black with dissolve
            "You spend the time with [sm.name]."
            #$ add_desire("md",5)
            $ pass_time(1)
            jump shopping_district
        #TENNIS SEX
        "Have sex" if sm.affection>=2:
            p "Hey [sm.name]..."     
            $ has_seen = has_seen_scene("sm_changing_sex")
            if(has_seen == False):
                p "About that thing the other day..."
                play music m_sexy
                sm "Fufu. Have you changed your mind?"   
                p "Y-Yeah..."
                sm "Fufu- You're so cute."
                sm "Follow me."

            else:                
                show sm horny with dissolve
                sm "Let me guess..."
                play music m_sexy
                sm "You wanna have sex again?"   
                p "Yeah..."
                sm "Fufu- Follow me."    

            #hide screen DesireUI
            jump sm_changing_sex
            
        "Never mind":
            pt "Actually, I need to do something first."
            show md neutral with dissolve
            md "I see."
            #hide screen DesireUI
            jump shopping_district

label sm_changing_sex:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)
    $ has_seen = has_seen_scene("sm_changing_sex")
    if(has_seen == False):
        p "Oh wow, you look sexy as fuck!"
    else:
        scene black with dissolve
        "You follow her to the changing rooms."    
        show cut sm_changing_sex_prep_1 with dissolve
        sm "So what do you think? How sexy am I?"
        p "You look sexy as fuck!"

    show cut sm_changing_sex_prep_2 with dissolve
    pt "Such skimpy lingerie..."
    pt "Those make her breasts look even bigger than they already are..."
    show cut sm_changing_sex_prep_3 with dissolve
    pt "And the stockings and the garter..."
    pt "Fuck, that's so sexy!"
    pt "[sm.name]'s got an ungodly body..."
    
    show cut sm_changing_sex_prep_1 with dissolve
    sm "So..."
    sm "Will you come inside and {i}help{/i} me?"
    pt "How could I say no to that..."
    
    image cut sm_changing_sex_01 = Movie(play="cut sm_changing_sex_01.webm")
    image cut sm_changing_sex_02 = Movie(play="cut sm_changing_sex_02.webm")
    image cut sm_changing_sex_03 = Movie(play="cut sm_changing_sex_03.webm")
    image cut sm_changing_sex_04 = Movie(play="cut sm_changing_sex_04.webm")
    image cut sm_changing_sex_05 = Movie(play="cut sm_changing_sex_05.webm")
    image cut sm_changing_sex_06 = Movie(play="cut sm_changing_sex_06.webm")
    image cut sm_changing_sex_07 = Movie(play="cut sm_changing_sex_07.webm")
    image cut sm_changing_sex_08 = Movie(play="cut sm_changing_sex_08.webm")

    scene black with dissolve
    "You step into the changing room and close the curtains behind you."
    sm "Here, try this out first..."
    "She grabs your hand, and buries into her chest."
    show cut sm_changing_sex_01 with dissolve
    "Almost unconsciously, you begin groping her breasts."
    pt "They're so soft!"
    pt "Heavy, warm, but soft..."
    sm "Fufu... you seem to be having fun..."
    if(has_seen==False):
        sm "Last time you didn't have the chance to touch them, right?"
    else:
        sm "Fufu, this is just like last time, isn't it?"    
    sm "Enjoy them as much as you can."
    sm "Being groped by such strong, handsome hands..."
    sm "Is quite nice, fufu."
    pt "[sm.name]'s breasts are amazing..."
    pt "I can't get enough of them!"
    sm "Here, this will help."
    play sound s_clothes
    scene black with dissolve
    "She shifts up her bra, revealing her naked breasts."
    show cut sm_changing_sex_02 with dissolve
    pt "My hands... on her soft, warm skin..."
    pt "Her breasts look even bigger than before!"
    sm "Isn't this better?"
    p "Y-Yes ma'am."
    sm "Fufufu..."
    sm "You're so cute."
    if(has_seen==False):
        pt "I can't believe I'm doing this..."
    else:
        pt "I can't believe I'm doing this again..."
    pt "Her giant breasts, her pink nipples... all right in front of me!"
    pt "This is unreal!"
    sm "Mmmhmm... this feels good..."
    sm "But I know a way for us to feel even better."
    "She says that with a devious smile."
    scene black with dissolve
    "She sits you down in a stool and starts removing your clothes."
    play sound s_clothes
    sm "We won't be needing those anymore..."
    show cut sm_changing_sex_04 with dissolve
    "She gets on top of you, and with one motion she inserts your hard cock inside her."
    pt "Oh- Fuck!"
    "She immediately starts moving in a sensual rhythm."
    sm "Mmmmhmm... Such a big cock..."
    sm "It feels so good having it inside me-"
    if(has_seen==False):
        sm "Your've got an impressive cock, [p.name]."
    else:
        sm "I've been looking forward to do this again..."
        sm "Mmmhm... such a nice cock..."
    sm "I'm gonna enjoy this [heartEmoji]"
    "Her body evenvellops you in every possible way."
    show cut sm_changing_sex_03 with dissolve
    pt "F-fuck! Her pussy feel incredible!"
    pt "It's squeezing my cock from tip to shaft!"
    pt "And her breasts..."
    pt "So close to my face..."
    pt "D-Damn, [sm.name] is so erotic!"
    sm "Mmmmhm... Y-Yess..."
    sm "Does it feel good...?"
    sm "Fufu, why am I even asking."
    sm "Of course it does [heartEmoji]"
    show cut sm_changing_sex_05 with dissolve
    "You feel a rush of pleasure every time she moves."
    pt "Her pussy is so wet!"
    "You can hear lewd splashing sounds with every thrust."
    pt "Having her in my arms like this... her whole weight over me..."
    pt "Fuck, that feels so good!"
    sm "Fufu..."
    scene black with dissolve
    "She suddenly gets up, and changes position."
    sm "Let's try it like this..."
    show cut sm_changing_sex_06 with dissolve
    "She turns around and sit on top of you again."
    sm "Mmmhmm, yes..."
    sm "That feels better..."
    pt "[sm.name]'s ass... it's now facing me..."
    pt "There isn't an inch of her body that isn't absolutely erotic!"
    sm "Here, just follow my movements..."
    pt "The way she moves-"
    pt "Fuck, it's caressing my cock in ways I never knew were possible!"
    sm "Mmmhh... Yes, that's it..."
    show cut sm_changing_sex_07 with dissolve
    "Her breasts bounce around with every movement."
    "She moved up and down, smearing your cock in her wet juices."
    sm "Feels good, doesn't it?"
    p "Fuck yeah!"
    sm "Fufu... such enthusiasm!"
    sm "I guess I can't say much..."
    sm "I'm pretty happy with this too [heartEmoji]"
    sm "Now... for the grand finale..."
    show cut sm_changing_sex_08 with dissolve
    "She picks up the pace and starts moving faster and faster."
    p "Oh- F-fuck!"
    "A new rush of sensations comes flowing from your cock."
    p "D-Damn-"
    p "[sm.name]- I-If you keep this up-"
    sm "Go ahead!"
    sm "Spray your hot cum all inside me!"
    sm "I wanna feel it all the way-"
    p "F-fuck!"
    menu:
        "Cum Inside":
            pass
        "Cum Outside":
            "As you prepare to take it out..."
            play sound s_thud
            sm "No way!" with vpunch
            play sound s_thud
            sm "I told you to come inside!" with vpunch
            pt "Fuck- she won't let me take it out!"
    show cut sm_changing_sex_09 with cum1
    show cut sm_changing_sex_09 with cum2
    show cut sm_changing_sex_09 with cum3
    sm "Oooh~ Yeeeeeeessss~!"
    sm "Hmmm... All that cum..."
    sm "From such an amazing cock..."
    sm "Fufu, this is heaven!"
    scene black with dissolve

    "After some time, you two get cleaned up."
    "[sm.name] returns back to her regular clothing."

    scene bg clothing_store at blurTransform
    show sm casual c horny
    with dissolve
    sm "Fufufu... [heartEmoji]"
    show sm neutral with dissolve
    sm "Let's do this again another time, okay?"

    scene black with dissolve
    "Shortly after that, you go your separate ways."
    pt "Fuck, [sm.name]!"
    pt "She's amazing!"

    $ renpy.end_replay()

    $ pass_time(1)
    $ unlock_scene("sm_changing_sex")
    $ unlock_achievement("a_sm_changing_sex")
    
    jump main_map

label sm_nude:
    $ start_replay()
    stop music
    scene black with dissolve
    "Before you fall asleep, your phone rings."
    pt "Weird. I wasn't expecting any messages right now."
    pt "Let's check..."
    "???" "Hey cutie [heartEmoji]"
    pt "Hm. Looks like a scam..."
    pt "Oh, here comes another one."
    "???" "This is [sm.name]. I got your phone from [sh.name]."
    sm "Are you asleep?"
    pt "Oh, fuck! It's [sm.name]!"
    pt "What could she want this late at night?"
    pt "Let's answer her..."
    p "I'm here."
    "Typing ..."
    sm "Oh, that's great!"
    sm "See... I was just about to sleep, when I thought of you [heartEmoji]"
    sm "So I wanted to give you a little present [heartEmoji]"
    "Typing ..."
    sm "Here it is!"
    pt "She attached a picture."
    play music m_sexy       
    image cut sm_nude_3 = Movie(play="cut sm_nude_3.webm")
    show cut sm_nude_1 with dissolve
    pause
    pt "Oh, damn!"
    pt "Fuck, look at her breasts!"
    pt "She's got an amazing body..."
    hide cut with dissolve
    sm "Hope you like my little gift sweetie."
    sm "Sleep well [heartEmoji]"
    pt "Fuck, she's so hot."
    pt "..."
    pt ".."
    pt "."
    pt "Actually..."
    pt "Knowing [sm.name], she wouldn't stop here."
    pt "Maybe I should press on."
    p "Wow, you look so hot."
    p "Really wish I could see more of you."
    pt "Maybe this will do?"
    pt "Let's see what she says."
    "..."
    ".."
    "."
    "Typing ..."
    sm "Oh, naughthy tonight, are we?"
    sm "I don't wanna spoil you, but..."
    "..."
    ".."
    "Typing ..."
    pt "Moment of truth..."
    sm "Here's a bit more for you:"
    pt "She attached another picture..."
    show cut sm_nude_2 with dissolve
    pause
    pt "Fuck! Her pussy is in full view!"
    pt "I don't think I got this good look at it even when we fucked."
    pt "Damn- she's so hot."    
    hide cut with dissolve
    "Typing ..."
    sm "What do you think of that, sweetie?"
    p "You look absolutely gorgeous."
    pt "Can I get away with pushing her a little bit further?"
    p "If I were there I'd be all over you right now."
    pt "..."
    pt "... was that too much?"
    "Typing ..."
    sm "I would love that [heartEmoji]"
    sm "... are you touching yourself right now?"
    pt "Well, if I wasn't before, I sure am now!"
    p "Yea."
    sm "Okay... this is gonna be the last one, okay?"    
    "..."
    ".."
    "."
    pt "Hm. She's taking a bit too long."
    "..."
    ".."
    "."
    "Typing..."
    pt "There it is!"
    sm "This is for you [heartEmoji]"
    sm "Good night, sweetie [heartEmoji]"
    sm "See you again any of these days [heartEmoji]"
    pt "And there's a video this time..."
    
    show cut sm_nude_3 with dissolve
    pause
    pt "Fuck, she's masturbating!"
    pt "How can a woman be so hot like that..."
    pt "Damn."
    pt "I don't think I can hold this back anymore..."
    
    pt "I need to take care of this boner..."
    hide cut with dissolve

    "..."
    
    $ renpy.end_replay()
    $ unlock_scene("sm_nude")
    $ unlock_pic("cut sm_nude_1")
    $ unlock_pic("cut sm_nude_2")
    $ increase_affection("sm",1)
    pt "... now I need to try to get some sleep."
    jump awake_from_sleep

label sm_pool:
    stop music fadeout 4.0
    scene black with dissolve
    $ has_seen = has_seen_scene("sm_pool")
    "You head towards the swimming pool."
    pt "At this time there shouldn't be anyone-"
    play music m_calm_2
    show cut sm_pool_01 with dissolve
    pt "... oh."
    pt "There's someone at the pool."
    pt "And just her, in fact."
    show cut sm_pool_02 with dissolve
    pt "It's a bit far away, but I can tell she has a great body."
    pt "She's coming this way."
    play sound s_splash_bg
    show cut sm_pool_03 with vpunch
    "The woman suddenly rises from the pool's edge."
    pt "Wait- That's [sm.name]!"
    pt "Fuck- She looks even hotter in a swimsuit!"
    if(has_seen==False):
        pt "Since when does she come here!?"
    scene black with dissolve
    show cut sm_pool_05 with dissolve
    sm "Oh?"
    sm "Could that be [p.name]~?"
    pt "She saw me already."
    pt "Better not ignore her."
    p "Oh, hi [sm.name]."
    p "Nice seeing you here."
    sm "Come darling, get closer."
    sm "I can barely hear you from over there."
    pt "What should I do?"
    menu:
        "Get closer":
            pass
        "Go back":
            p "Actually [sm.name], I'm in a bit of a hurry."
            p "See you later!"
            sm "Oh?"
            sm "What a shame~"
            scene black with dissolve
            "You decide to go back."
            $ pass_time(1)
            jump sports_center
            
    scene black with dissolve
    "You get close to the edge of the pool."
    show cut sm_pool_04 with dissolve
    $ unlock_scene("sm_pool")
    sm "That's much better."
    sm "So, how have you been lately?"
    p "Well, the same as ever."
    if(has_seen==False):
        p "And you? I didn't know you came here."
        sm "Fufu~ I'm just practicing a little bit."
        sm "I'm still a bit rusty, compared to my prime."
        sm "But I can't really leave the pool for good."
        p "Your prime? What do you mean?"
        sm "Oh, didn't [sh.name] tell you?"
        sm "I used to be part of the swim team way back in college."
        sm "Still got a few trophies stashed somewhere, fufu~"
        p "Oh- I didn't know that."
        pt "... me and [sh.name] don't really talk about [sm.name] that much."
        pt "To be fair, [sm.name] can be quite unpredictable."
        pt "I'm surprised she didn't do anything crazy this time."
    else:
        p "And you? Getting back into swimming?"
        sm "Fufu~ I wish."
        sm "I'm just enjoying the pool."
        sm "Relaxing a little bit from work."

    sm "Also, [p.name]..."
    p "Huh?"
    sm "Did you notice?"
    sm "It's just us here right now."
    "You take a look around."
    scene bg swimming_pool with dissolve
    pt "Aside from us, the entire building seems to be empty."
    show cut sm_pool_04 with dissolve
    p "I guess you're right."
    sm "Since that's the case..."
    play music m_sexy
    sm "Do you wanna see something fun? [heartEmoji]"
    pt "And there it is."
    pt "I bet it's gonna be something lewd."
    pt "What should I say?"
    menu:
        "Say yes":
            p "Yeah."
        "Refuse":
            p "Actually... maybe now isn't the time."
            sm "Oh? You're sure?"
            sm "I bet you would love it [heartEmoji]."
            p "M-Maybe another time..."
            scene black with dissolve
            "You decide to go back."
            $ pass_time(1)
            jump sports_center
    
    sm "Fufu~ I knew it."
    sm "Just stay here for a second..."
    play sound s_splash_sm
    show cut sm_pool_dive with dissolve
    "[sm.name] dives into the pool."
    pt "I can't really tell what she's doing down there..."
    pt "She seems to-"
    play sound s_splash_bg
    show cut sm_pool_06 with vpunch
    sm "There~!"
    p "Wha-!"
    pt "Fuck! Her breasts!"
    pt "Is she crazy!? What if someone comes in!?"
    sm "So... how do you like them?"
    sm "You've seen them before, but..."
    sm "I'm sure you don't mind seeing them again [heartEmoji]"
    show cut sm_pool_07 with dissolve
    pt "[sm.name]'s breasts..."
    pt "They're so big and soft!"
    pt "And her wet skin, being pulled by that tight swimsuit..."
    pt "Fuck- This is too erotic!"
    "An erection instantly takes shape inside your pants."
    show cut sm_pool_06 with dissolve
    sm "Fufu- I think someone else liked this as well."
    "She stares directly at your crotch."
    sm "I would love to play a bit more with your beautiful cock, but..."
    play sound s_splash_sm
    show cut sm_pool_dive with dissolve
    "She dives again."
    play sound s_splash_bg
    show cut sm_pool_04 with dissolve
    "And resurfaces with her swimsuit on."
    pt "What-?"
    sm "Oh? Are you disappointed?"
    sm "You're so cute."
    pt "Well... I thought this would lead somewhere else..."
    sm "But I'm just teasing you, honey."
    sm "I'm sure sex on the pool would be amazing- especially with you."
    sm "But there's people coming our way."
    "You hear sounds of people coming into the building."
    p "Oh-"
    sm "There honey. I'll go back to my swimming."
    sm "Try to hide that beautiful boner when you turn around, or else people will notice [heartEmoji]"
    play sound s_splash_bg
    show cut sm_pool_01 with dissolve
    "She dives back into the pool."
    pt "Fuck- [sm.name] is such a tease!"
    pt "I should go back now..."
    scene black with dissolve
    "You exit the building, trying to suppress an erection."



    $ pass_time(1)
    jump sports_center


# ALICE STUFF
label md_bar_talk:

    if(met_md==False):
        stop music fadeout 4.0
        scene black with dissolve
        "You walk in the direction of the bar."
        show cut md_bar_far with dissolve
        pt "What... who's that girl?"
        pt "If I didn't know any better I'd say it was..."
        pt "Wait."
        pt "..."
        play music m_funky
        pt "Is that [md.name]!?" with vpunch
        pt "It's so strange seeing her without her uniform."
        pt "I should go talk to her."
        "You approach her."
        p "[md.name]?"
        play music m_calm_1
        show cut md_bar_close_oh with dissolve
        md "Oh, it's [p.name]!"
        show cut md_bar_close with dissolve
        md "I didn't expect to see you here!"
        md "How are you!?"
        p "Oh- Well, I'm doing great!"
        p "And you?"
        md "I'm good!"
        show cut md_bar_close_smile with dissolve
        md "Taking the edge of work, as you can see, hahaha."
        pt "Oh. So that's how she's like when she's not working."
        pt "She's way more casual than I imagined."
        pt "She also called me [p.name] instead of Master [p.name]."
        p "I almost didn't recognize you!"
        p "You're so different from when you're with [oj.name]."
        show cut md_bar_close_sad with dissolve
        md "I see what you mean."
        show cut md_bar_close_oh with dissolve
        md "I try my best when I'm working!"
        md "A maid is supposed to be serious and silent, y'know?"
        show cut md_bar_close_sad with dissolve
        md "And- Well, that's a bit tiring."
        p "I can imagine that."
        p "[oj.name] really doesn't make it easy for you."
        md "Yeah, she's a pain in the ass sometimes."
        show cut md_bar_close with dissolve
        md "But she's a good person deep down."
        show cut md_bar_close_sad with dissolve
        md "Even if she ends up taking it out on me sometimes..."
        p "I see..."
        show cut md_bar_close with dissolve
        md "Hey... Wanna get some drinks?"
        p "Yeah, of course!"
        pt "It's interesting to see this other side of [md.name]..."
        pt "She's surprisingly cute!"
        $ md.affection== 1
        $unlock_achievement("a_md_meet")
        $met_md = True
    else:
        scene black with dissolve
        "You walk in the direction of the bar."
        show cut md_bar_far with dissolve
        pt "Oh, [md.name] is here."
        p "Hey, [md.name]!"
        play music m_calm_1
        show cut md_bar_close with dissolve
        md  "Oh, hey [p.name]!"
        md "Wanna get some drinks?"
        p "Yeah, of course!"
    

    scene black with dissolve
    "You get some drinks with [md.name]."
    "You talk about a lot of different stuff."
    "She seems to be into it."
    play music m_calm_2
    show cut md_bar_exit_1 with dissolve
    md "Well, that was fun!"
    md "I'm a little bit tipsy, actually."
    md "Hmm... Since the bar is kinda empty..."
    play music m_sexy
    md "Wanna have a quick one in the bathroom?"
    pt "Oh wow, she's bold!"
    pt "What should I do?"
    menu:
        "Accept":
            p "Of course!"
            md "Follow me then..."
            jump r_md_bathroom_sex
        "Decline":
            p "I-I don't think that would be a good idea..."
            play music m_calm_2
            md "That's a shame."
            md "See you later then!"

    p "See you later!"
    p "Let's do this again some time."
    md "Sure!"
    show cut md_bar_ass with dissolve
    "[md.name] turns around and head to the exit."
    pt "Damn, she's even hotter when she's dressed like this."
    show cut md_bar_ass_2 with dissolve 
    pt "Her ass..."
    pt "Fuck, she's got a really good ass."
    pt "I should get closer to her some time."

    scene black with dissolve
    "After some time, you too leave the night club."        
    $pass_time(1)
    jump main_map

label r_md_bathroom_sex:
    $ sceneAffection = 0
    $ start_replay()

    scene black with dissolve
    "You and [md.name] quietly go to the bathrooms."

    
    $ playIfNotPlaying(m_sexy)

    show cut r_md_bathroom_sex_prep with dissolve
    md "Thankfully there's no one here..."
    md "We're lucky that it's a slow day."
    md "Since [oj.name] isn't here..."
    md "Tonight I'm all yours."
    pt "Damn."
    pt "[md.name] seems even hornier than last time."
    p "Bend over there, then."
    md "Yes, {i}master..."

    scene black with dissolve
    
    image cut r_md_bathroom_sex_1 = Movie(play="cut r_md_bathroom_sex_1.webm")
    image cut r_md_bathroom_sex_2 = Movie(play="cut r_md_bathroom_sex_2.webm")
    image cut r_md_bathroom_sex_3 = Movie(play="cut r_md_bathroom_sex_3.webm")
    image cut r_md_bathroom_sex_4 = Movie(play="cut r_md_bathroom_sex_4.webm")

    "She bends over and supports herself against a wall."
    md "I wanna feel good~"
    "You approach her with no hesitation."
    show cut r_md_bathroom_sex_1 with dissolve
    md "Oooh~!"
    md "M-Master's cock~!"
    md "It's- Mmmhm-!"
    md "It's even better than I thought!"
    pt "[md.name]'s pussy feel amazing!"
    pt "I've been wanting to fuck her ever since that time with [oj.name]..."
    pt "But I haven't realized that [md.name] had such an erotic body!"
    pt "Her pussy... her ass... her slender figure..."
    pt "She's so hot!"
    show cut r_md_bathroom_sex_2 with dissolve
    md "Mmmhmmm... Aaaaahhhh~"
    md "Master's cock... in my pussy..."
    md "It's filling me all the way~!"
    md "I'm so happy-!"
    md "Mmmhmmm!"
    md "You're making me feel so good~!"
    pt "She really starts being submissive when it comes to sex, huh?"
    pt "Let's exploit that~"
    p "Let me show you how it's done-"
    show cut r_md_bathroom_sex_3 with dissolve
    "Suddenly, you start thrusting harder and harder."
    md "Ohhh- Y-Yeesss!"
    md "M-master's rough cock... pounding against my pussy!"
    md "M-Master... Is going so haaaaard~"
    md "I love it so much!"
    pt "She's getting tighter and wetter every time I thrust..."
    pt "She's really enjoying this!"
    show cut r_md_bathroom_sex_4 with dissolve
    md "Oh- M-Master...!"
    md "F-Fuck me more!"
    md "Fuck me harder!"
    md "I wanna-"
    md "I wanna feel your cum...!"
    md "Mmmmhmmm~!"
    pt "Fuck, if she keeps moaning like that..."
    pt "I can't take it anymore!"
    p "Here it comes!"
    md "Y-yeees, pleeeeasee~!"
    menu:
        "Cum Inside":
            show cut r_md_bathroom_sex_5_in with cum1
            show cut r_md_bathroom_sex_5_in with cum2
            show cut r_md_bathroom_sex_5_in with cum3
            md "Oooohh~ Mmmmmmhmmmmm aaaAAAaaaahhhh!"
            md "M-Master's cum..."
            md "All the way inside me..."
            md "It feels so gooooood~"

        "Cum Outside":
            show cut r_md_bathroom_sex_5_out with cum1
            show cut r_md_bathroom_sex_5_out with cum2
            show cut r_md_bathroom_sex_6_out with cum3
            
            md "Oooohh~ Mmmmmmhmmmmm aaaAAAaaaahhhh!"
            md "M-Master's cum..."
            md "All over my body..."
            md "It feels so gooooood~"

    scene black with dissolve
    "After some time you get dressed again and head out."

    play music m_club
    show cut md_bar_exit_1 with dissolve
    md "That was really good..."
    md "Let's do this again..."
    md "{i} M a s t e r ~"
    
    if(md.affection==sceneAffection):
        $ increase_affection("md", 1)

    scene black with dissolve

    pt "Fuck, [md.name] is something else."
    pt "She turns into a total sub when it's time for sex, huh?"
    pt "That explains a lot the situation with Elizabeth."
    pt "Maybe I can push this a bit further next time..."

    pt "Eventually you go back to town."

    

    $ renpy.end_replay()

    $ pass_time(1)
    $ unlock_scene("r_md_bathroom_sex")
    $ unlock_achievement("a_r_md_bathroom")
    
    jump main_map
    
label md_tennis_talk:
    $ sceneAffection = 1
    play music m_calm_2
    if(md.affection==sceneAffection):
        show md uniform f surprised with dissolve
        md "Oh- Master [p.name]!"    
        show md c neutral with dissolve
        md "Good morning."
        md "You must be looking for Miss [oj.name], correct?"
        md "She's training over ther-"
        p "Oh, no. I came looking for you."
        show md surprised with vpunch
        md "Eh-?"
        show md neutral with dissolve
        md "I-I mean..."
        md "I see."
        md "I'm glad you were able to find me then."
        md "Is there anything I can do for you?"
        pt "She's being a little bit too formal..."
        pt "I though she would be more casual like she was in the bar."
        pt "Did I get something wrong?"
        p "Hey..."
        p "You don't need to be so formal with me anymore, you know?"
        show md serious with dissolve
        md "I can't."
        md "I'm working right now."
        md "A maid is supposed to be calm and collected at all times, always ready to serve their Master."
        show md sad with dissolve
        md "So... I'm sorry. I can't talk with you like I normally would..."
        pt "Oh- so that's the deal."
        p "But [oj.name] is training {i}waaaay{/i} over there."
        p "I think you can relax a little bit, right?"
        show md serious with dissolve
        md "Technically... no."
        show md neutral with dissolve
        md "Miss [oj.name] might need me at any time, so I can't relax."
        md "You don't need to worry about me- I'm already used to that."
        p "That's a shame..."
        show md happy with dissolve
        md "But I do enjoy your company anyway."
        pt "She's got such a beautiful smile..."
        pt "But this is still bothering me..."
        p "I think I have an idea."
        show md neutral with dissolve
        md "Hm?"
        play music m_funky
        p "HEY, [oj.name]!" with vpunch
        "You shout at her."
        show md surprised with dissolve
        md "Eeeehh-?"
        hide md
        show oj tennis f surprised at center
        show md uniform c sad at right
        with dissolve
        oj "Wha- [p.name]!?"
        show oj serious with dissolve
        oj "Can't you see I'm in the middle of training!?"
        p "Yeah- Sorry!"
        p "So- Real quick-"
        p "Mind if I borrow [md.name] for a little bit?"
        show md surprised with vpunch
        md "W-Wait, [p.name]- What are you doing?"
        show oj angry with dissolve
        oj "Uh? Borrow her?"
        oj "Umm... I don't see why not..."
        p "Okay, thanks!"
        p "Let's go [md.name]-"
        show oj surprised with vpunch
        oj "W-Wait, where are you taking her?"
        p "Don't worry about it."
        oj "But you can't-"
        p "Hey, don't worry about it."
        p "We'll be back in no time."
        show oj blush with dissolve
        oj "Hmpf-"
        oj "If you say so..."
        show oj serious with dissolve
        oj "I play better without her eyeing me, anyway."
        hide oj with dissolve
        oj "Just bring her back before my training ends!"
        "She goes back to playing."
        show md blush at center with dissolve
        md "Umm..."
        p "There, now you can be yourself for a little bit."
        p "Let's go over there-"
        show md happy with dissolve
        md "Fufu- Hahahahaha."
        md "I think [oj.name] really can't resist you, can't she?"
        show md neutral with dissolve
        md "Thanks- I kinda needed a little break."
        p "I could see that."
        $ increase_affection("md",1)
        show md happy with dissolve
        md "Hehe, thanks [p.name]."
        p "Don't mention it!"
        p "So- since you're with me now..."
        p "What do you wanna do?"
        p "We could go anywhere you want!"
        show md neutral with dissolve
        md "Ummmm...."
        play music m_sexy
        show md horny with dissolve
        md "Mmm... I think I have an idea..."
        pt "Oh- I think I recognize those eyes."
        md "There's those unused spa rooms here..."
        md "I can get us there if you want."
        md "{i}M a s t e r ~"
        pt "Yeah- Exactly as I though."
        pt "Let's see..."
        menu:
            "Accept":
                p "I think that's a great idea."
                md "Fufu- Let's get going then..."
                jump md_tennis_sex
            "Decline":
                p "Uuuhhh..."
                p "That's not what I was thinking..."
                play music m_funky
                show md blush with vpunch
                md "Oh- S-Sorry!"
                md "I- Umm..."
                md "I though that was what you meant by taking a break..."
                scene black with dissolve
                "After clearing out that misunderstanding, you spend some time with [md.name]."
                "You chat about a lot of stuff, just like that time in the bar."
                pt "Her real personality really shines through when she's not working, huh?"
                "Eventually you return her to [oj.name], and you go back to town."

        $ pass_time(1)
        jump sports_center
    else:        
        jump md_choice_tennis

label md_choice_tennis:
    #if(unlock_desire and sp.affection>=9):
    #    show screen DesireUI("sp")
    show md uniform f neutral with dissolve
    md "Oh, Master [p.name]!"
    menu:
        "Spend time with [md.name] [clockEmoji]":
            scene black with dissolve
            "You spend the time with [md.name]."
            #$ add_desire("md",5)
            $ pass_time(1)
            jump sports_center
        #TENNIS SEX
        "Have sex" if md.affection>=2:
            p "Hey [md.name], I was thinking..."
            p "Wanna do something lewd?"
            play music m_sexy
            $ has_seen = has_seen_scene("md_tennis_sex")
            if(has_seen == False):
                show md c surprised with dissolve
                md "Oh~"
                show md horny with dissolve
                md "Sure... {i}Master{/i}..."
            else:
                show md c surprised with dissolve
                md "Oh~"
                show md horny with dissolve
                md "Sure... {i}Master{/i}..."

            #hide screen DesireUI
            jump md_tennis_sex
            
        "Never mind":
            pt "Actually, I need to do something first."
            show md neutral with dissolve
            md "Understood!"
            #hide screen DesireUI
            jump sports_center

label md_tennis_sex:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)

    scene black with dissolve
    "[md.name] manages to get you to the unused rooms."
    play sound s_clothes
    "She quickly starts taking off her clothes."
    show cut md_tennis_sex_prep with dissolve
    md "I'm all yours, {i}Master..."
    pt "[md.name]'s body... I never get tired of seeing it."
    pt "Such a slender, delicate body."
    pt "It gives me all sorts of ideas..."
    scene black with dissolve
    p "Come here."
    md "Yeeees~"
    "You two lay on one of the beds."
    
    image cut md_tennis_sex_1 = Movie(play="cut md_tennis_sex_1.webm")
    image cut md_tennis_sex_2 = Movie(play="cut md_tennis_sex_2.webm")
    image cut md_tennis_sex_3 = Movie(play="cut md_tennis_sex_3.webm")
    image cut md_tennis_sex_4 = Movie(play="cut md_tennis_sex_4.webm")


    show cut md_tennis_sex_1 with dissolve    
    "Your cock slides in with no resistance."
    md "Mmmh- Oooh-!"
    md "Y-Your cock... Master's cock!"
    "You can tell she was already wet before you put it in."
    pt "[md.name] must have been really horny..."
    md "Mmmh... A-aaahh..."
    pt "Her pussy feels amazing!"    
    show cut md_tennis_sex_2 with dissolve
    pt "It tightens around me every time I move..."
    pt "It's soft and wet- But firm at the same time."
    pt "Fuck, it feels so good!"
    md "Mmmhmm... M-master..."
    md "I love Master's cock-! Mmmh-!"
    md "M-My pussy loves Master's cock!"
    show cut md_tennis_sex_3 with dissolve
    "You turn her to the side, and start thrusting harder than before."
    md "Oooh~ Mmhm-!"
    md "Y-Yeess! F-Fuck me hard, Master!"
    md "T-this... Mmhm-!"
    md "This feels so good~!"
    "Her small breasts jiggle around every time you thrust."
    pt "Fuck, she's so hot!"   
    show cut md_tennis_sex_4 with dissolve
    md "Mmmhmm~ A-aaah!"
    md "Y-yess~ K-Keep going like this!"
    md "M-Make me yours, Master!"
    md "I want-"
    md "I want to be all yours!"
    pt "Fuck! If she says that-"
    pt "I can't really hold back!"
    show cut md_tennis_sex_3 with dissolve
    "You go faster and faster until you hit your limit."
    md "Mhhhmm~! M-Master...!"
    md "I'm-"
    md "I'm almost there-!"
    p "Me too!"   
    
    menu:
        "Cum Inside":
            show cut md_tennis_sex_5_in with cum1
            show cut md_tennis_sex_5_in with cum2
            show cut md_tennis_sex_5_in with cum3
            md "Oooohh~ Mmmmmmhmmmmm aaaAAAaaaahhhh!"
            md "T-that's it..."
            md "M-Master's cum..."
            md "All the way inside me..."
            md "I looooove that~"

        "Cum Outside":
            show cut md_tennis_sex_5_out with cum1
            show cut md_tennis_sex_5_out with cum2
            show cut md_tennis_sex_6_out with cum3
            md "Oooohh~ Mmmmmmhmmmmm aaaAAAaaaahhhh!"
            md "T-that's it..."
            md "M-Master's cum..."
            md "All over my body..."
            md "I looooove that~"

    scene black with dissolve
    "After some time you get dressed again and head out."

    show bg tennis_day at blurTransform
    show md uniform c horny
    with dissolve
    md "Fufu, that was really good..."
    md "I can't wait to do this again."
    stop music
    show md surprised at right
    show oj tennis f serious at center
    with vpunch
    oj "So there you are!"
    play music m_funky
    show oj c angry with dissolve
    oj "What took you two so long!?"
    p "Oh-"
    p "N-Nothing- we were just... hanging out!"
    show oj c angry at leftish2
    show md blush at rightish2
    with dissolve
    md "Y-yes... W-we were just... hanging out, so to say..."
    oj "Hmmmm~"
    oj "You two were doing lewd stuff, weren't you?"
    p "..."
    p "M-maybe."
    oj "Hmpf." with vpunch
    oj "Let's go, [md.name]"
    show md sad with dissolve
    md "Y-Yes, Miss."
    hide md
    show oj blush at center with dissolve
    oj "..."
    oj "N-Next time just tell me, okay?"
    oj "I-I don't like being left out..."

    scene black with dissolve
    "[oj.name] and [md.name] leave the Tennis Court."
    pt "That..."
    pt "That turned out better than I expected."
    "Eventually you go back to town."   

    $ renpy.end_replay()

    $ pass_time(1)
    $ unlock_scene("md_tennis_sex")
    $ unlock_achievement("a_md_tennis_sex")
    
    jump main_map
 
label md_nude:
    $ start_replay()
    stop music
    scene black with dissolve
    "Before you fall asleep, your phone rings."
    pt "Weird. I wasn't expecting any messages right now."
    pt "Let's check..."
    md "Hey [p.name]! Sorry for the late night message..."
    pt "Oh, it's [md.name]!"
    md "Turns out I had to work overnight today..."
    md "So everyone is asleep and I'm getting a bit bored."
    md "So I'm sending this little gift for you to find tomorrow morning:"
    pt "And then she attached a picture..."    
    image cut md_nude_3 = Movie(play="cut md_nude_3.webm")

    play music m_sexy
    show cut md_nude_1 with dissolve
    pause
    pt "Oh, damn!"
    pt "She's flashing her breasts!"
    pt "If she's at work, she's gotta be at [oj.name]'s house, right?"
    pt "She is so hot and naughty..."
    hide cut with dissolve
    pt "Hm..."
    pt "I think she expected me to read the message only when I woke up."
    pt "Maybe I can get something more if I answer her now."
    p "Wow [md.name], you look so hot!"
    p "And flashing like that while you're at work..."
    p "That's risky, but hot!"
    pt "And now to wait for her to answer..."
    "..."
    ".."
    "."
    "Typing..."
    md "Oh, you're awake!"
    md "You were supposed to see that only in the morning..."
    p "Well, I saw it now lol"
    p "You're still bored?"
    "Typing..."
    md "Yes..."
    p "So why don't you show me more of you?"
    "Typing..."
    md "Eh- That's too risky..."
    pt "Figures."
    pt "But I have still one card up my sleeve."
    "..."
    p "Do it for your {i}master{/i}."
    "..."
    ".."
    "."
    "Typing..."
    md "Yes, master."
    md "What else do you want to see?"
    pt "Just like magic."
    p "I want to see your ass."
    md "Hmm... that's gonna be tricky."
    p "Leave your phone on the table and bend over over the couch. Then raise your skirt."
    "..."
    ".."
    "."
    pt "She's taking too long to answer..."
    pt "Did I manage to scare her off?"
    "..."
    ".."
    "."
    "Typing..."
    md "Here it is, master."
    show cut md_nude_2 with dissolve
    pause
    pt "Fuck!"
    pt "She really went and did it!"
    pt "Such a nice, round ass."
    pt "And to do that while working..."
    pt "Fuck, this is so hot!"
    hide cut with dissolve
    pt "She seems to be in [oj.name]'s living room."
    pt "Let's see."
    p "Now I want you to undress and start masturbating."
    "..."
    "Typing..."
    md "Master, that's too risky!"
    md "If I do that and someone wakes up..."
    pt "Hm. She's right..."
    pt "But if I'm not mistaken, there should be only [oj.name] there."
    pt "So it's actually kinda safe..."
    pt "So I can push a little bit."
    p "This is an order."
    "..."
    md "Yes, master."
    pt "Yes, she's gonna do it!"
    "..."
    ".."
    "."
    pt "She's taking a bit long..."
    "Typing..."
    md "Done, master. What else would you like me to do?"
    pt "And this time it's a video..."
    show cut md_nude_3 with dissolve
    pause
    pt "Fuck! She really went and did it!"
    pt "Her almost naked like that, masturbating while [oj.name] sleeps..."
    pt "Fuck, this is so hot!"
    pt "Shame she filmed it from so far away..."
    hide cut with dissolve
    p "I want to see it closer now."
    "..."
    ".."
    "."
    pt "Weird, she didn't answer."
    "..."
    ".."
    "."
    p "[md.name]?"
    "..."
    ".."
    "."
    pt "She's not answering..."
    pt "Fuck, did she actually get caught?"
    pt "I can't even imagine what [oj.name] would do to her..."
    pt "Damn-"
    pt "I think there's nothing I can do now..."

    
    $ renpy.end_replay()
    $ unlock_scene("md_nude")
    $ unlock_pic("cut md_nude_1")
    $ unlock_pic("cut md_nude_2")
    $ increase_affection("md",1)
    pt "After taking care of a boner, you end up going to sleep."
    jump awake_from_sleep


#RANDOM TALK

label r_aryn_park_talk:
    stop music fadeout 4.0
    ar_u "{size=8}Heeeeeelp!"
    pt "...?"
    pt "Did I hear something?"
    play music m_tense_2
    ar_u "{size=14}Somebody heeeeeelp~!"
    pt "Is someone asking for help?"
    pt "The sound comes from the outskirts of the park..."
    pt "Someone might be in danger!"
    scene black with dissolve
    "You go check out the sound."
    stop music fadeout 4.0

    if(met_ar==False):
        show cut r_aryn_park_far with dissolve
        pt "..."
        ar_u "Heeeeeelp~"
        play music m_funky
        pt "You're kidding me, right?"
        $ unlock_achievement("a_ar_fence_sex")
        ar_u "Heeeelp meee~ I'm stuuuu~ck!"
        ar_u "Would a strong, handsome man help meeee~!"
        pt "Is she stuck on a fence!?"
        pt "How could she even-"
        pt "This is ridiculous!"        

        menu:
            "Get closer":
                image cut r_aryn_park_ass = Movie(play="cut r_aryn_park_ass.webm")

                show cut r_aryn_park_close with dissolve
                p "Hey, I heard you calling."
                p "How can I help?"
                show cut r_aryn_park_face with dissolve
                ar_u "Oh, someone is there!"
                ar_u "I'm stuuuuu~ck!"
                ar_u "Please help me, handsome stranger!"
                p "... sure..."
                show cut r_aryn_park_ass with dissolve
                ar_u "I'm so glad you've arrived..."
                ar_u "Who knows what would happen if I got found like this..."
                ar_u "With my {i}beautiful{/i}, {i}juicy{/i} ass sticking out like that..."
                ar_u "I'm in {i}danger{/i}, don't you see??"
                "She says that while gently wiggling her ass."
                pt "She can't be serious."
                show cut r_aryn_park_face with dissolve
                ar_u "What would I do if someone would {i}fuck{/i} me like this?"
                ar_u "Fuck me with their {i}big, girthy{/i} cock..."
                ar_u "How {i}horrible{/i} would that be~"
                ar_u "Would you do that to me, stranger?"
                ar_u "Would you be such a {i}terrible{/i} person and {i}fuck me hard{/i} where I am?"
                show cut r_aryn_park_ass with dissolve
                pt "..."
                pt "I-I think I got her message."
                pt "What should I do?"

                menu:
                    "Fuck her":
                        play music m_sexy
                        pt "..."
                        pt "You know what? Who cares!"
                        pt "Let's play her game."
                        p "Oh, I'll help you out, for sure."
                        play sound s_clothes
                        scene black with dissolve
                        "You get close and strip her clothes."
                        ar_u "Oooh~ What did you do to my clooo~thes...!"
                        ar_u "You're such a {i}terrible{/i} stranger!"
                        p "You haven't seen anything yet!"

                        image cut r_aryn_park_sex_1 = Movie(play="cut r_aryn_park_sex_1.webm")
                        image cut r_aryn_park_sex_2 = Movie(play="cut r_aryn_park_sex_2.webm")
                        image cut r_aryn_park_sex_3 = Movie(play="cut r_aryn_park_sex_3.webm")
                        image cut r_aryn_park_sex_4 = Movie(play="cut r_aryn_park_sex_4.webm")

                        image cut r_aryn_park_sex_6 = Movie(play="cut r_aryn_park_sex_6.webm")

                        show cut r_aryn_park_sex_1 with dissolve
                        "You whip out your dick and start thrusting."
                        ar_u "Oooohh~ What a nic-"
                        ar_u "I-I mean, {i}baaaad{/i} cock you have...!"
                        pt "She actually has got a pretty nice ass."
                        pt "And her pussy... it feels great!"
                        ar_u "Ooohh~ Mmmhm!"
                        ar_u "Your cock- It's really biiiiig~!"
                        ar_u "I can feel it filling my insides!"
                        show cut r_aryn_park_sex_2 with dissolve
                        ar_u "This feel really {i}goooood~{/i}!"
                        pt "She's getting wetter by the second!"
                        pt "Is this her kink?"
                        pt "... not that I'm complaining."
                        ar_u "What would I do if you went {i}even faster{/i}?"
                        ar_u "I'm so {i}defenseless..."
                        pt "Well..."
                        pt "She's asking for it!"
                        show cut r_aryn_park_sex_4 with dissolve
                        "You start thrusting even faster."
                        ar_u "Oooh, y-yeees~!"
                        ar_u "That's really it!"
                        pt "Her pussy feels amazing!"
                        pt "And such a nice, round ass..."
                        pt "She's incredible!"
                        pt "Her pussy is sucking me in!"
                        show cut r_aryn_park_sex_3 with dissolve                    
                        ar_u "This feels so {i}goooood~!"
                        ar_u "K-keep going! T-this is {i}iiiit~!"
                        ar_u "I-I can feel it!"
                        ar_u "I-It's coming!"
                        ar_u "I'm gonna cum with a stranger!"
                        pt "Damn- I'm gonna cum too!"
                        show cut r_aryn_park_sex_5 with cum1
                        show cut r_aryn_park_sex_5 with cum2
                        show cut r_aryn_park_sex_5 with cum3
                        ar_u "Mmmhmm... Aaaaahh~!"
                        ar_u "All this cuuumm~ Inside meeee~"
                        ar_u "I'm so {i}defenseless..."
                        show cut r_aryn_park_sex_6 with dissolve
                        "You take out your cock."
                        ar_u "Your cum..."
                        ar_u "It's all over my insides!"
                        ar_u "You're such a {i}bad{/i} stranger!"
                        scene black with dissolve
                        "After that, you help her out of the fence."
                        pt "It was surprisingly easy to get her out."
                        pt "I guess she wasn't really stuck, after all."                        
                        $ unlock_scene("r_aryn_park_sex")
                    "Just help her":
                        pt "I don't think I should do anything with her..."
                        p "Hey, I'll just help you out."
                        p "Come here."
                        scene black with dissolve
                        "You help her out of the fence."
                        pt "It was surprisingly easy to get her out of there."
                        pt "I guess she wasn't really stuck."
                        "After some time, you leave the park."
                        $pass_time(1)
                        jump main_map
                
                if(timeOfDay=="morning"):
                    scene bg park_day with dissolve
                elif(timeOfDay=="noon"):
                    scene bg park_day with dissolve
                elif(timeOfDay=="evening"):
                    scene bg park_evening with dissolve
                    
                show bg at blurTransform
                show r aryn_2 with dissolve 
                ar_u "Wow stranger, you've really got a nice cock!"
                ar_u "Thanks for the {i}help~{/i}!"
                p "Don't mention it."
                ar "The name is [ar.name], by the way."
                p "Oh, I'm [p.name]."
                ar "[p.name], huh?"
                ar "Maybe I'll need your {i}help{/i} another time..."           
                $ met_ar = True
            
            "Ignore her":
                pt "I shouldn't get any closer..."
                pt "She'll figure a way out eventually."
        scene black with dissolve
        $pass_time(1)
        jump main_map
    else:
        show cut r_aryn_park_far with dissolve
        pt "..."
        ar "Heeeeeelp~"
        play music m_funky
        pt "... it's [ar.name] again."
        $ unlock_achievement("a_ar_fence_sex")
        ar "Heeeelp meee~ I'm stuuuu~ck!"
        ar "Would a strong, handsome man help meeee~!"
        pt "That's somehow even less convincing than last time."
        pt "What should I do?"
        menu:
            "Get closer":
                jump r_aryn_park_sex      

            
            "Ignore her":
                pt "I shouldn't get any closer..."
                pt "She'll figure a way out eventually."
        scene black with dissolve
        $pass_time(1)
        jump main_map

label r_aryn_beach_talk:
    scene black with dissolve
    stop music
    "As you're taking a walk through the beach..."
    ar_u "AaaaaaAAaahhh-!"
    ar_u "S-Somebody heeeeelp meeeee-"
    pt "Wait."
    pt "I recognize that voice."

    jump r_aryn_beach

label r_aryn_pool_talk:
    scene black with dissolve
    stop music fadeout 4.0
    play sound s_splash_bg
    "As you walk into the pools, you hear wild splashing sounds."
    play sound s_splash_sm
    ar_u "*glub* *glub* *splash*"
    play sound s_splash_bg
    show cut r_aryn_pool_1 with dissolve
    pt "Wait..."
    play music m_tense_2
    pt "Someone is drowning!" with vpunch
    pt "Damn-"
    pt "And there's no one else here!"
    scene black with vpunch
    "You run to the edge of the poll."
    show cut r_aryn_pool_2 with vpunch
    play sound s_splash_sm
    ar "*glub* H-Help- *glub* *glub*"
    pt "Wait- it's [ar.name]!?"
    pt "What is she even doing here-"
    show cut r_aryn_pool_3 with dissolve
    "Suddenly, she stops moving."
    pt "Goddamn-"
    play sound s_splash_bg
    scene black with vpunch
    "You jump in the pool."
    "You grab [ar.name] and drag her out of the pool."
    show cut r_aryn_pool_4 with dissolve
    pt "Fuck, what do I do?"
    pt "Looks like she's not breathing..."
    pt "I don't know how to do CPR!"
    pt "Is the mouth thing first?"
    scene black with dissolve
    "You reach close to her, and prepare to do mouth-to-mouth."
    show cut r_aryn_pool_5 with dissolve
    scene black with dissolve
    pt "I don't really know how to do this..."
    stop music fadeout 4.0
    "Your mouths connect, but you notice something weird."
    pt "Wait..."
    play music m_sexy
    pt "Is this her tongue!?"
    "Her tongue moves lewdly around yours, in a sloppy french kiss."
    pt "Wha-"
    "You try to move back, but she sucks you back in."
    ar "Mmmh... Mwaaah-"
    "You manage to escape her surprise kiss."
    show cut r_aryn_pool_6 with vpunch
    p "The fuck, [ar.name]!!?"
    ar "Ooohh, my {i}heeeeeroooo...{/i}"
    ar "Your kiss brought me back to life!"
    p "[ar.name], that's not funny!"
    ar "I'm so lucky to have a {i}handsome{/i}, {i}strong{/i} man to save me..."
    pt "She's not listening to me."
    ar "It makes my heart beat out of control!"
    show cut r_aryn_pool_7 with dissolve
    "She grabs your hand and puts it in her chest."
    ar "Can't you feel it?"
    pt "Damn- Her breasts are really soft..."
    pt "They fit perfectly in my hand-"
    pt "Fuck- I'm starting to get hard..."
    show cut r_aryn_pool_6 with dissolve
    ar "Such {i}strong{/i} hands..."
    ar "I wonder what else is that {i}strong{/i}..."
    pt "..."
    pt "I see where this is going."

    $ unlock_achievement("a_aryn_pool_sex")    

    
    pt "What should I do?"
      
    menu:
        "Play along":
            p "Well... I can show you something else."
            ar "Yeees!"
            ar "My {i}saviour~"

        "Stop here":
            p "Okay- Glad you're safe."
            p "But this stops here."
            p "You scared me there for a second."
            ar "Fufu... At least I got your attention [heartEmoji]"
            scene black with dissolve
            "You help [ar.name] get up, and leave the swimming pool."
            pt "Fuck, she's crazy!"
            $ pass_time(1)
            jump main_map
                
    jump r_aryn_pool_sex

label r_chika_talk:
    stop music
    show cut r_chika_surprise with vpunch

    if(met_chika == False):
        chika_u "Oh-!"
        play music m_calm_2
        chika_u "It's the guy from that other time."
        p "Oh-"
        pt "She remembered me..."
        pt "This is a good thing, right?"
        pt "Maybe I should strike some conversation."
        p "Hey there!"
        p "You come here often?"
        show cut r_chika_smile with dissolve
        chika_u "Quite a bit, actually."
        chika_u "I'm always looking for more references."
        $ met_chika = True
        chika "The name's [chika.name], by the way."
        p "Oh- I'm [p.name]."
        chika "[p.name]... That sounds like a hentai protagonist's name."
        p "Uh- R-really?"
        p "Is that even a good thing?"
        chika "Of course it is."
        show cut r_chika_surprise with dissolve
        chika "Oh- I didn't tell you, right?"
        chika "I'm a doujinshi artist, myself."
        p "That explains it..."
        show cut r_chika_smile with dissolve
        chika "I guess it does, hihi."
        pt "So she draws hentai, huh?"
        pt "I guess that answers why she'd be in the adult section..."
        pt "Either way... it still feels a bit embarrassing."
        chika "So, [p.name]..."
        chika "See- I've got this new scene I'm working on..."
        chika "But simply I can't get in the headspace for the protagonist..."
        play music m_sexy
        show cut r_chika_lewd with dissolve
        chika "Do you wanna be my reference?"
        pt "Oh... That's unexpected."
        pt "I bet it's gonna be something lewd."
        pt "What should I do?"
    else:
        chika "Oh-!"
        play music m_calm_2
        show cut r_chika_smile with dissolve
        chika "It's [p.name]!"
        chika "I guess we meet again!"
        p "Hey there!"
        p "How you're doing?"
        chika "Well..."
        chika "I still need more references for that one scene..."
        play music m_sexy
        show cut r_chika_lewd with dissolve
        chika "Wanna help me out?"
        pt "I bet it's gonna be something lewd."
        pt "What should I do?"

        
    
    menu:
        "Accept":

            p "Well... sure!"
            chika "Yes!"
            chika "Follow me then..."

            jump r_chika_sex

        "Decline":
            p "Sorry, but I was just about to head out."
            show cut r_chika_surprise with dissolve
            chika "Oh- What a shame!"
            show cut r_chika_smile with dissolve
            chika "See you later then!"
            scene black with dissolve
            "Eventually you leave the store."
            $ pass_time (1)
            jump main_map

label r_isabelle_talk:
    stop music

    if(met_isa==False):
        isa_u "Hey!" with vpunch
        play music m_tense_2
        show cut r_isabelle_field_sex_prep_1 with dissolve
        isa_u "What do you think you're doing!?" with vpunch
        pt "Oh, I didn't notice her!"
        pt "She's not happy with me."
        show cut r_isabelle_field_sex_prep_2 with dissolve
        pt "She's got an amazing body though..."
        pt "Those uniforms do amazing work!"
        pt "Look at her curves!"
        pt "Are all girls in this town this hot!?"
        show cut r_isabelle_field_sex_prep_1 with vpunch
        isa_u "Hey, answer me!"
        p "Oh- Umm... I was just looking around."
        isa_u "Tell me another one."
        isa_u "I saw it in your eyes!"
        isa_u "You were perving out over my friends!"
        isa_u "You creep!"
        pt "Fuck, so she noticed."
        if(p.cha>=4):
            pt "But I might be able to try something out..."
        else:
            pt "I don't think I have enough charisma to turn this around..."

        menu:
            "Compliment her" if (p.cha>=4):
                play music m_sexy
                p "I mean, your friends are hot and all."
                p "But I'm more interested in you."
                show cut r_isabelle_field_sex_prep_3 with vpunch
                isa_u "W-what do you mean?"
                p "Well, you're really beautiful."
                p "And you've got an amazing body too."
                p "I'd rather keep looking at you instead of them."
                show cut r_isabelle_field_sex_after with dissolve
                isa_u "D-do..."
                isa_u "Do you really mean that?"
                pt "Bingo."
                pt "Her defenses dropped instantly."
                p "Yeah, of course!"
                p "You're way prettier than the other girls."
                show cut r_isabelle_field_sex_prep_3 with dissolve
                isa_u "Oh- Um..."
                isa_u "T-Thanks..."
                isa_u "Y-You..."
                show cut r_isabelle_field_sex_after with dissolve
                isa_u "You're pretty handsome too..."
                pt "Oh wow."
                pt "She did a complete 180."

                menu:
                    "Have Sex":
                        p "Hey."
                        p "Are you busy, by any chance?"
                        isa_u "N-No, I'm free."
                        p "Wanna do something naughty?"
                        show cut r_isabelle_field_sex_prep_3 with vpunch
                        isa_u "D-Do you mean- s-sex and stuff!?"
                        p "Yeah."
                        isa_u "I-..."
                        isa_u "I mean..."
                        show cut r_isabelle_field_sex_after with dissolve
                        isa_u "F-Follow me..."
                        scene black with dissolve
                        "You follow the girl to a remote part of the Training Center."
                        show cut r_isabelle_field_sex_prep_4 with dissolve
                        isa_u "I think we can do it here..."
                        isa_u "Nobody comes to this part."
                        p "That's good to know."
                        scene black with dissolve
                        "You get closer to the girl, and lay her against the bench."
                        "She slides her bloomers to the side, allowing your penis in."

                        image cut r_isabelle_field_sex_1 = Movie(play="cut r_isabelle_field_sex_1.webm")
                        image cut r_isabelle_field_sex_2 = Movie(play="cut r_isabelle_field_sex_2.webm")
                        image cut r_isabelle_field_sex_3 = Movie(play="cut r_isabelle_field_sex_3.webm")
                        image cut r_isabelle_field_sex_4 = Movie(play="cut r_isabelle_field_sex_4.webm")

                        show cut r_isabelle_field_sex_1 with dissolve
                        isa_u "Oooh-"
                        isa_u "Mmmhmm...!"
                        isa_u "I-It's so big!"
                        "Your cock slides with no resistance."
                        pt "Damn, she's really wet!"
                        pt "And her pussy feels amazing!"
                        isa_u "T-that-"
                        isa_u "That feels good!"
                        show cut r_isabelle_field_sex_2 with dissolve
                        "You keep thrusting."
                        isa_u "S-sex... Mmhm-"
                        isa_u "S-sex is really good!"
                        "She says that, in between moans."
                        pt "Who would guess she'd be this horny?"
                        pt "Her body is amazing though..."
                        isa_u "L-let..."
                        isa_u "Let me take my shorts off..."
                        scene black with dissolve
                        "She takes off her shorts, and shifts her top up."
                        show cut r_isabelle_field_sex_3 with dissolve
                        "You go back in, even faster now."
                        isa_u "Oh- Y-Yeees!"
                        isa_u "T-that..."
                        isa_u "T-that feels even better!"
                        isa_u "It's going in so deep..."
                        isa_u "This feels amazing!"
                        pt "Damn... her breasts bounce with each of my thrusts!"
                        pt "Her body really is something else..."
                        show cut r_isabelle_field_sex_4 with dissolve
                        isa_u "Oooh... Mmmhm-!"
                        isa_u "Y-yes... T-that's it!"
                        isa_u "Ah- Mmmhm... Aaah!"
                        pt "She's moaning a lot more..."
                        pt "Could she be...?"
                        isa_u "T-this..."
                        isa_u "I'm- Mhm!"
                        isa_u "I'm almost there!"
                        p "Me too."
                        isa_u "We-"
                        isa_u "L-Let's go together!"

                        menu:
                            "Cum Inside":
                                show cut r_isabelle_field_sex_5_in with cum1
                                show cut r_isabelle_field_sex_5_in with cum2
                                show cut r_isabelle_field_sex_5_in with cum3
                                isa_u "Oh- Yeeeeeeees!"
                                isa_u "Mmmh... T-that feels so good!"
                                isa_u "It's all-"
                                isa_u "It's all inside me..."

                            "Cum Outside":
                                show cut r_isabelle_field_sex_5_out with cum1
                                show cut r_isabelle_field_sex_5_out with cum2
                                show cut r_isabelle_field_sex_6_out with cum3
                                isa_u "Oh- Yeeeeeeees!"
                                isa_u "Mmmh... T-that feels so good!"
                                isa_u "It's all-"
                                isa_u "It's all over me..."
                        
                        
                        scene black with dissolve
                        $ unlock_achievement("a_isa_running_sex")                       
                        $ unlock_scene("r_isabelle_field_sex")
                        "You clean yourselves up and return to the Running Field."

                        show cut r_isabelle_field_sex_after with dissolve
                        isa_u "T-that..."
                        isa_u "That was something else."
                        isa_u "Um..."
                        isa "The name is [isa.name], by the way..."
                        $ met_isa = True
                        p "Oh, right. I'm [p.name]."
                        isa "[p.name]..."
                        isa "If you, you know..."
                        isa "Wanna do this again..."
                        isa "You know where to find me, okay?"
                        p "Of course!"
                        isa "Now I need to go..."
                        isa "See you later then!"

                    "Never mind":
                        p "..."
                        isa_u "A-anyway..."
                        isa_u "Now I need to go..."
                    
                scene black with dissolve
                "She goes away."
                "Eventually you also leave the Running Field."         
            
            "Go away":
                p "Um... sorry, I'll leave."
                isa_u"You better!" with vpunch
                scene black with dissolve
                "You leave the Running Field."

                
                
        $ pass_time(1)
        jump sports_center
    else:
        isa "[p.name]!"
        play music m_calm_2
        show cut r_isabelle_field_sex_after with dissolve
        pt "Oh, it's [isa.name]."
        isa "Hi there..."
        isa "What are you doing here?"
        menu:
            "Have Sex":
                play music m_sexy
                p "I was looking for you."
                isa "Oh... T-that's good..."
                isa "Y-you.."
                isa "Wanna do it again?"
                p "Of course."
                isa "F-Follow me then..."
                jump r_isabelle_field_sex
                
                       
            
            "Never mind":
                p "I was just looking around."
                isa "I see..."
                p "Well, I'll be leaving then."
                p "See you later!"
                isa "O-Ok!"
                scene black with dissolve
                "You leave the Running Field."
                
        $ pass_time(1)
        jump sports_center

label r_rachel_talk:
    $ unlock_apartment_building = True
    stop music fadeout 4.0

    if(met_rachel==False):
        scene black with dissolve
        "You go inside the building, and head to your apartment."
        "As you are going up the stairs, you notice something in the hallway."
        play music m_calm_2
        show cut r_rachel_hallway_1 with dissolve        
        rachel_u "Umm... That's not good, that's not good!"
        rachel_u "Please say she's home- please say she's home!"
        "She keeps knocking on the door, but no one comes."
        rachel_u "Uhh... Did you have to go out {i}the very day{/i} I lose my keys!?"
        pt "Looks like she's in trouble."
        pt "Maybe I should reach out and try to help."
        p "Umm... hey there."
        p "Is something wrong?"
        show cut r_rachel_hallway_2 with vpunch
        rachel_u "...!"
        "She jumps in surprise."
        rachel_u "Ooh- I-It's nothing!"
        rachel_u "I-I just forgot my keys- and my roommate isn't home..."
        show cut r_rachel_hallway_3 with dissolve
        rachel_u "S-So I guess there {i}is{/i} something wrong, actually..."
        pt "Oh, she's cute."
        pt "I don't remember having such a pretty girl as a neighbor."
        pt "Maybe I should socialize a bit more..."
        show cut r_rachel_hallway_4 with dissolve
        rachel_u "Um... "
        rachel_u "I-I don't think we know each other."
        p "Oh- I don't think so."
        p "I'm [p.name]."
        p "My place is on the next floor."
        show cut r_rachel_hallway_3 with dissolve
        rachel_u "I-I see..."
        show cut r_rachel_hallway_4 with dissolve
        $ met_rachel = True
        rachel "My name is [rachel.name]."
        rachel "Nice to meet you."
        rachel "I've moved in with a friend a few weeks ago..."
        p "Oh, so that's why I didn't remember you. You're new."
        show cut r_rachel_hallway_3 with dissolve
        rachel "You could say that."
        p "So..."
        p "Do you know when your friend is coming back?"
        rachel "I don't know..."
        rachel "I texted her earlier, but she didn't see it yet..."
        show cut r_rachel_hallway_4 with dissolve
        rachel "Knowing her, she's gonna get home only late at night..."
        rachel "I'm so unlucky..."
    else:
        scene black with dissolve
        "As you pass by [rachel.name]'s floor..."
        play music m_calm_2
        show cut r_rachel_hallway_1 with dissolve    
        rachel "Not again, not again!"
        rachel "Come on- How can I be so unlucky!"
        pt "Looks like [rachel.name] is in trouble again."
        p "Hey [rachel.name]."
        show cut r_rachel_hallway_2 with dissolve
        rachel "Oh- H-Hey [p.name]..."
        show cut r_rachel_hallway_4 with dissolve
        rachel "I guess I'm locked out again..."
        p "Looks like luck really isn't on your side."
        rachel "It isn't..."
        rachel "And my roommate will probably arrive only late at night..."
        rachel "... again."
        


    pt "Well- it sucks to be in this situation."
    pt "Maybe I could help her out and let her stay in my place?"
    pt "Until her friend arrives, that is."
    pt "What should I do?"
    
    menu:
        "Invite her in":
            if(rachel_invited==False): 
                p "Well, since you need to wait for her anyway..."
                p "We could wait together in my place, if you want to."
                show cut r_rachel_hallway_2 with vpunch
                rachel "W-w-wait- o-on your home?"
                p "Only if you want to."
                p "I guess that's better than waiting here on the hallway though..."
                show cut r_rachel_hallway_3 with dissolve
                rachel "That's true..."
                show cut r_rachel_hallway_4 with dissolve
                rachel "But are you sure?"
                rachel "I'd hate to be a bother..."
                p "It's no bother at all!"
                rachel "If you say so..."
                rachel "Yeah- That would help a lot..."

                scene black with dissolve
                "You and [rachel.name] go up the stairs and enter your apartment."
                show cut r_rachel_room_1 with dissolve
                rachel "Thanks for letting me stay a little bit..." 
                show cut r_rachel_room_2 with dissolve
                rachel "I sure hope my friend doesn't take too long."
                p "Don't worry, you can stay as long as you need to."
                p "I'd say you could even spend the night here if you want-"
                p "But you know, only one bed."
                show cut r_rachel_room_4 with vpunch
                rachel "Oh- yeah- yeah- that would be..."
                show cut r_rachel_room_2 with dissolve
                rachel "A little bit troublesome..."
                rachel "[whisper]...but maybe not a bad idea..."
                p "What did you say?"
                show cut r_rachel_room_4 with vpunch
                rachel "Oh- N-Nothing!"
                show cut r_rachel_room_2 with dissolve
                rachel "I mean-"
                show cut r_rachel_room_1 with dissolve
                rachel "Y-You live by yourself here, huh?"
                rachel "The apartment looks way less crammed when it's just one person-"
                p "Yeah, it's just me."
                p "Rent is cheap, so I can't complain about the size."
                p "But I can see it being annoying having to share such a small flat with another person."
                show cut r_rachel_room_2 with dissolve
                rachel "Y-Yeah- It kinda is..."
                rachel "I wasn't even supposed to be living here, but-"
                stop music fadeout 6.0
                show cut r_rachel_room_3 with dissolve
                rachel "Well..."
                rachel "Things didn't really work out..."
                rachel "..."
                pt "She gets silent suddenly."
                pt "Hmm... Whatever it is, it seems to be bothering her."
                p "Do you wanna talk about it?"
                rachel "Well- It's just..."
                play music m_tense_2
                rachel "I was supposed to move in with my boyfriend, but-"
                rachel "W-we broke up."
                p "Oh."
                pt "Okay, I can see how that would upset a girl..."
                rachel "I had everything planned already-"
                rachel "But we broke up at the last minute..."
                rachel "S-so that's why I had to move in with a friend..."
                p "And then you end up moving downstairs."
                rachel "Y-Yeah..."
                show cut r_rachel_room_1 with dissolve
                rachel "That's really embarrassing, isn't it?"
                show cut r_rachel_room_2 with dissolve
                rachel "I-I don't even know why I'm telling you that..."
                p "Hey, that's not embarrassing at all!"
                p "Sometimes stuff just doesn't work out."
                p "There's no shame in that."
                rachel "Um... I guess you're right."
                p "Besides, you're young, pretty and cool."
                p "I'm sure you'll find someone in no time."
                play music m_calm_2
                show cut r_rachel_room_1 with dissolve
                rachel "Ooh- T-thanks..."
                show cut r_rachel_room_2 with dissolve
                rachel "It's kinda nice hearing that, actually..."
                p "Hey, I'm just saying as I see it."
                rachel "T-Thanks."
                
                scene black with dissolve

                "You and [rachel.name] chat for a bit."
                "You end up talking about anime, out of all things."
                pt "Turns out she's a bit of a nerd, actually."
                $ rachel_invited = True
            else:
                p "So..."
                p "Wanna wait for her in my place again?"
                show cut r_rachel_hallway_4 with dissolve
                rachel "If that wouldn't bother you..."
                p "It doesn't."
                rachel "If you say so..."
                rachel "Yeah- That would help a lot..."
                
                scene black with dissolve
                "You and [rachel.name] go up the stairs and enter your apartment."
                show cut r_rachel_room_1 with dissolve
                rachel "Thanks for letting me stay a little bit..." 


            

            
            if(rachel_had_sex==False):
                
                show cut r_rachel_room_1 with dissolve
                rachel "Anyways..."
                rachel "You're actually really nice, [p.name]."
                p "Well, thanks."
                rachel "When you invited me back then I thought you'd just want to have sex and stuff like that..."
                show cut r_rachel_room_2 with dissolve
                rachel "But you actually heard me out, and stayed with me."
                show cut r_rachel_room_1 with dissolve
                rachel "Thanks."
                pt "Wait- she thought I just wanted sex and came here either way..."
                pt "Should I try my chances?"
            else:
                show cut r_rachel_room_1 with dissolve
                rachel "You really helped me out."           
                p "Hey, don't mention it."
                pt "That's about the time we ended up fucking that other time."
                pt "Should I mention sex again?"



            menu:
                "Mention sex":
                    if(rachel_had_sex==False):                
                        p "Hey, don't mention it."
                        p "But you know-"
                        p "Sex isn't really off the table, either."
                        stop music
                        show cut r_rachel_room_4 with dissolve
                        rachel "O-Oh-"
                        p "Only if you want, though."
                    else:
                        p "Also..."
                        p "Do you wanna do something else tonight?"
                        stop music
                        show cut r_rachel_room_4 with dissolve
                        rachel "O-Oh-"
                        rachel "Y-You mean sex, r-right?"
                        p "Yeah."
                        p "Only if you want, though."
                    
                    play music m_sexy
                    show cut r_rachel_room_2 with dissolve
                    rachel "Well..."
                    rachel "T-that doesn't sound like a bad idea..."
                    pt "Jackpot!"
                    rachel "I've actually been kinda horny lately, so..."
                    p "I know how it is."
                                     
                    jump r_rachel_sex



                "Ignore it":                
                    p "Hey, don't mention it."
                    scene black with dissolve
                    "She stays a little bit more, but eventually gets a text from her friend."
                    show cut r_rachel_room_1 with dissolve
                    rachel "Seems like she arrived already..."
                    rachel "I'll get going then."
                    rachel "Thanks for the company, [p.name]!"
                    p "See you around!"
                    scene black with dissolve
                    "She goes back to her place."

        "Don't invite her":
            p "Well... So there really isn't anything I can do."
            p "Hope your friend gets home soon!"
            show cut r_rachel_hallway_3 with dissolve
            rachel "Oh- T-thanks..."
            p "I'll get going then."
            p "See you around!"
            show cut r_rachel_hallway_4 with dissolve
            rachel "S-Same..."
            scene black with dissolve
            "You leave [rachel.name] behind, and head to your apartment."

            

    
    $ pass_time (1)
    jump my_room

label r_serenity_talk:
    show cut serenity_bar_1 with dissolve
    "You notice someone looking at your from the bar."
    if(met_serenity==False):
        "Your eyes meet more than once."
        pt "Hmm, seems like she's interested in something."
        pt "That's a good time to approach her."
        show cut serenity_bar_2 with dissolve
        "You sit beside her at the bar."
        p "Hey there."
        serenity_u "Hi!"
        serenity_u "You're a handsome one."
        p "Oh- Thanks!"
        p "You're really beautiful as well."
        show cut serenity_bar_3 with dissolve
        serenity_u "I'm glad you think that."
        "She says with a playful smile."
        show cut serenity_bar_2 with dissolve
        serenity_u "So, what's your name? It's my first time seeing you here."
        p "Name's [p.name]."
        serenity_u "[p.name]... that's a nice name, hihi."
        serenity "I'm [serenity.name]."
        serenity "You're new here, right?"
        p "Well, I think so."
        p "Started coming here only recently."
        serenity "That makes sense."
        serenity "Wanna get some drinks?"
        p "Of course!"
        p "The first ones are on me."
        show cut serenity_bar_3 with dissolve
        serenity "Fufu, what a gentleman."
        $ met_serenity = True
    else:
        pt "Oh, it's [serenity.name]."
        show cut serenity_bar_2 with dissolve
        "You approach her."

    scene black with dissolve
    "You and [serenity.name] get some drinks."
    "You start by making small talk, but in no time you're laughing together."

    
    show cut serenity_bar_3 with dissolve    
    
    "She seems to be having fun."
    serenity "Hey..."
    if(serenity_had_sex == False):
        serenity "I know somewhere fun we could go near here."
        p "Sounds interesting. Where?"
        serenity "It's a love hotel a few blocks from here."
        serenity "I've heard they have some toys we can try out too."
        serenity "Wanna check it out?"
        pt "Oh- wow."
        pt "Suggesting that in such a matter-of-fact way..."
        pt "She's a bold one!"
    else:
        serenity "Since we're already here..."
        serenity "Wanna go back to that place from last time?"
        pt "Oh- she's quick tonight."

    
    p "What should I say..."
    menu:
        "Accept":            
            p "Sure!"
            show cut serenity_bar_4 with dissolve
            serenity "That's great!"
            serenity "Why don't we get going then?"
            $ serenity_had_sex = True
            stop music fadeout 4.0
            jump r_serenity_sex

        "Decline":
            p "I'd love to..."
            p "But I need to get going right about now."
            serenity "Hmm, what a shame."
            scene black with dissolve
            "You end up leaving the nightclub."

    if(timeOfDay=="night"):
        $ pass_time(1)
        jump main_map
    
    if(timeOfDay=="midnight"):
        "You get back to your apartment and go to sleep."
        jump go_to_sleep

label r_find_girl_in_beach:
    show cut beach_night_swimming_1 with dissolve
    if(seen_beach_girl_times==0):
        "There's a girl swimming close to the beach."
        pt "Wait..."
        pt "IS SHE NAKED??"
        pt "Should I keep looking?"
        menu:
            "Yes":
                show cut beach_night_swimming_2 with dissolve
                "She's playing around with the water, alone."
                pt "She seems like she's having a lot of fun."
                pt "I don't think she can see me though."
                show cut beach_night_swimming_3 with dissolve
                pt "Wow, look at her tits!"
                pt "The way the moonlight illuminates her body..."
                pt "It's kinda more beautiful than erotic."
                pt "Still hot though."
                if(has_pic("pic other_beach_night_girl") == False):
                    pt "If I'm fast I can take a picture with my phone..."
                    pt "Should I take a picture?"
                    menu:
                        "Yes":
                            $unlock_pic("pic other_beach_night_girl")
                            play sound s_pic
                            scene black
                            show pic other_beach_night_girl with pic_flash
                            pause
                            pt "Yes!"
                            pt "I've got a photo of her!"
                            pt "I should leave now..."
                        "No":
                            pt "Better not risk it."
                $unlock_achievement("a_night_swimming")
                scene black with dissolve
                "You leave the beach, giving the girl some space."
                pt "I wonder if I'll see her again."
                $ seen_beach_girl_times += 1
            "No":
                pt "That's right, better leave her be."

    elif(seen_beach_girl_times==1):
        pt "There's that girl again."
        pt "She's swimming there without a care in the world."
        if(p.cha>=4):
            pt "Should I go swimming as well?"
            menu:
                "Yes":
                    scene black with dissolve
                    play sound s_clothes
                    "You get off your clothes and get into the water."
                    show cut beach_night_swimming_2 with dissolve
                    play sound s_splash_sm
                    pt "She didn't notice me yet."
                    pt "Let's try getting a bit closer."
                    play sound s_splash_sm
                    "You swim closer to the girl."
                    play music m_funky
                    show cut beach_night_swimming_4 with vpunch
                    skinnydipgirl "Huh-!"
                    skinnydipgirl "W-Who's there!?" with vpunch
                    p "Oh- Hey there!"
                    p "I didn't know there was someone else here..."
                    skinnydipgirl "Uh- Sorry-"
                    skinnydipgirl "I gotta go-!"                    
                    play sound s_splash_sm
                    scene black with dissolve
                    "The girl swims away and runs into the beach."
                    pt "..."
                    pt "That wasn't very smooth, wasn't it?"
                    pt "I gotta be more subtle next time..."
                    "Eventually you leave the beach yourself."
                    $ seen_beach_girl_times += 1
                "No":
                    pt "That's right, better leave her be."
        else:
            pt "Maybe I could go swimming with her..."
            pt "But I think I'd need more charisma for that."
            scene black with dissolve
            "You leave the beach, giving the girl some space."

    elif(seen_beach_girl_times==2):
        pt "There's that girl again."
        pt "She's swimming there without a care in the world."
        pt "Should I go swimming as well?"
        menu:
            "Yes":
                scene black with dissolve
                play sound s_clothes
                "You get off your clothes and get into the water."
                show cut beach_night_swimming_2 with dissolve
                play sound s_splash_sm
                pt "She didn't notice me yet."
                pt "Let's try getting a bit closer."
                play sound s_splash_sm
                "You swim closer to the girl."
                stop music
                show cut beach_night_swimming_4 with vpunch
                skinnydipgirl "Huh-!"
                skinnydipgirl "W-Who's there!?"
                p "Oh- Hey!"
                p "It's you again!"
                play music m_calm_2
                show cut beach_night_swimming_5 with dissolve
                skinnydipgirl "Uh... Hi..."
                p "It's such a beautiful night, isn't it?"
                skinnydipgirl "Y-Yeah..."
                skinnydipgirl "I thought so to..."
                p "Is everything ok?"
                p "I can leave if you want to."
                show cut beach_night_swimming_4 with dissolve
                skinnydipgirl "Oh- N-No need!"
                skinnydipgirl "It's just that I'm not used to..."
                skinnydipgirl "Well..."
                skinnydipgirl "Have company..."
                p "Is that a problem?"
                show cut beach_night_swimming_5 with dissolve
                skinnydipgirl "Maybe a little bit..."
                show cut beach_night_swimming_4 with dissolve
                skinnydipgirl "I-I'll be leaving you then!"
                play sound s_splash_sm
                scene black with dissolve
                "The girl swims away and runs into the beach."
                pt "Huh. She seems to be really shy."
                pt "Not really what I expected from someone that goes skinny dipping in the middle of the night."
                pt "Oh, well..."
                pt "Maybe it's gonna be better next time?"
                
                $ seen_beach_girl_times += 1
            "No":
                pt "That's right, better leave her be."

    elif(seen_beach_girl_times==3):
        pt "There's that girl again."
        pt "She's swimming there without a care in the world."
        pt "Should I go swimming as well?"
        menu:
            "Yes":
                scene black with dissolve
                play sound s_clothes
                "You get off your clothes and get into the water."
                show cut beach_night_swimming_2 with dissolve
                play sound s_splash_sm
                pt "She didn't notice me yet."
                pt "Let's try getting a bit closer."
                play sound s_splash_sm
                "You swim closer to the girl."
                show cut beach_night_swimming_4 with vpunch
                stop music
                skinnydipgirl "W-Who's there!?"
                play music m_calm_2
                show cut beach_night_swimming_5 with dissolve
                skinnydipgirl "Oh- Hey...."
                p "Hey there!"
                p "Beautiful night, isn't it?"
                skinnydipgirl "Yes, it is..."
                skinnydipgirl "That's why I went swimming..."
                p "Me too!"
                p "It's just so freeing swimming at night."
                skinnydipgirl "You're right..."
                skinnydipgirl "You're..."
                skinnydipgirl "All naked too?"
                p "Well, yeah."
                p "It isn't skinny dipping if you aren't fully naked."
                skinnydipgirl "I-I see..."
                play music m_sexy
                show cut beach_night_swimming_6 with dissolve
                skinnydipgirl "E-Even down there...?"
                pt "Oh. That was unexpected."
                pt "I see where this is going..."
                p "Yeah, aren't you?"
                skinnydipgirl "Y-Yes- But..."
                p "... any reason why you're asking that?"
                skinnydipgirl "N-Nothing-!"
                skinnydipgirl "I was just thinking out loud..."
                skinnydipgirl "It's just that I usually swim by myself..."
                skinnydipgirl "But with a partner, there's more things we could do-"
                skinnydipgirl "..."
                show cut beach_night_swimming_4 with vpunch
                skinnydipgirl "Oh- B-But I don't mean-"
                skinnydipgirl "I- I-"
                skinnydipgirl "I was just thinking out loud again..."
                pt "Seems like she's thinking about something lewd."
                pt "Should I keep going or should I ignore it?"
                menu:
                    "Keep Going":
                        p "Are you sure?"
                        p "Because we might be thinking of the same thing."
                        show cut beach_night_swimming_6 with dissolve
                        skinnydipgirl "Oh..."
                        p "What were you thinking about?"
                        skinnydipgirl "Well..."
                        skinnydipgirl "I've always wanted to try having sex underwater..."
                        skinnydipgirl "B-But I've never had the opportunity..."
                        p "Oh, hey, I've always wanted to try it too."
                        show cut beach_night_swimming_5 with dissolve
                        skinnydipgirl "R-Really?"
                        p "Yeah."
                        p "Wanna do it?"
                        show cut beach_night_swimming_6 with dissolve
                        skinnydipgirl "Y-Yes..."
                        $ seen_beach_girl_times += 1
                        jump r_skinnydipping_sex
                    "Ignore":
                        pt "That's right, better not keep poking."
                        p "Okay."
                        p "I'll go swim over there!"
                        show cut beach_night_swimming_6 with dissolve
                        skinnydipgirl "Oh- R-Really?"
                        skinnydipgirl "T-that's a shame..."
                        scene black with dissolve
                        "You swim by yourself a little bit, then return to the beach."
            "No":
                pt "That's right, better leave her be."

    elif(seen_beach_girl_times>=4):
        pt "There's that girl again."
        pt "She's swimming there without a care in the world."
        pt "Should I go swimming as well?"
        menu:
            "Yes":
                scene black with dissolve
                play sound s_clothes
                "You get off your clothes and get into the water."
                show cut beach_night_swimming_2 with dissolve
                play sound s_splash_sm
                pt "She didn't notice me yet."
                pt "Let's try getting a bit closer."
                play sound s_splash_sm
                "You swim closer to the girl."
                show cut beach_night_swimming_4 with vpunch
                stop music
                show cut beach_night_swimming_4 with vpunch
                skinnydipgirl "Huh-!"
                skinnydipgirl "W-Who's there!?"
                play music m_calm_2
                show cut beach_night_swimming_6 with dissolve
                skinnydipgirl "Oh- Hey!"
                p "Hey there!"
                p "Nice meeting you here again."
                skinnydipgirl "S-Same..."            
                show cut beach_night_swimming_5 with dissolve    
                skinnydipgirl "I feel awkward asking, but..."
                show cut beach_night_swimming_6 with dissolve
                skinnydipgirl "D-Do you wanna have sex again?"
                menu:
                    "Yes":
                        p "Yeah, of couse!"
                        skinnydipgirl "That's good..."
                        jump r_skinnydipping_sex
                    "No":
                        p "Sorry, maybe not today."
                        show cut beach_night_swimming_4 with dissolve
                        skinnydipgirl "I-I see..."
                        p "I'll go swim over there!"
                        show cut beach_night_swimming_6 with dissolve
                        skinnydipgirl "Oh- R-Really?"
                        skinnydipgirl "T-that's a shame..."
                        scene black with dissolve
                        "You swim by yourself a little bit, then return to the beach."

                $ seen_beach_girl_times += 1
            "No":
                pt "That's right, better leave her be."
    

    if(timeOfDay=="night"):
        $pass_time(1)
        jump main_map
    
    if(timeOfDay=="midnight"):
        "You get back to your apartment and go to sleep."
        jump go_to_sleep
 
label r_exhib_girl:

    $ has_seen = has_seen_scene("r_exhib")

    if(has_seen and renpy.random.random()<0.5):
        jump r_exhib_dildo

    stop music fadeout 4.0
    pt "The park is really quiet this late."
    pt "I don't think there would be anyone-"

    image cut r_exhib_07 = Movie(play="cut r_exhib_07.webm")
    image cut r_exhib_08 = Movie(play="cut r_exhib_08.webm")
    image cut r_exhib_09 = Movie(play="cut r_exhib_09.webm")
    image cut r_exhib_10 = Movie(play="cut r_exhib_10.webm")
    image cut r_exhib_11 = Movie(play="cut r_exhib_11.webm")
    image cut r_exhib_12 = Movie(play="cut r_exhib_12.webm")


    play music m_tense_2
    show cut r_exhib_02 with dissolve
    scene black
    show cut r_exhib_02
    if(has_seen):
        pt "Wait, is it that girl again?"
    else:
        pt "Wait, is that a girl?"
        pt "What is she doing here?"
    $ unlock_achievement("a_exhib_girl")
    show cut r_exhib_03 with dissolve
    pt "She's looking around..."
    pt "Seems like she's suspicious of something."
    pt "Should I go and talk to her?"
    menu:
        "Talk to her":
            if((has_seen_scene("r_exhib") or has_seen_scene("r_exhib_dildo")) and p.cha>=5):
                pt "I've seen her playing with herself already..."
                pt "She's horny as fuck!"
                pt "If I press the right buttons..."
                scene black with dissolve
                "You walk up to her."
                show cut r_exhib_fail with dissolve
                p "Hey! Glad to see you here again."
                exhibgirl "...! W-what do you m-mean!?" with vpunch
                p "Don't worry, I won't call the police or anything."
                p "In fact..."
                "You subtly gesture towards your bulge."
                p "... I wanna help you."
                show cut exhib_before_invite_stand with dissolve
                "She stares at your crotch."
                exhibgirl "*gulp*"
                play sound s_clothes
                show cut exhib_invite_stand with dissolve
                exhibgirl "I-I've always wanted to do this..."
                pt "Fuck! She's up for it!"
                pt "This is gonna be good..."
                $ exhib_previous_scene = "stand"
                jump r_exhib_sex
            else:
                pt "Yeah, I should talk to her."
                pt "It's dangerous for her to be alone at this hours."            
                show cut r_exhib_fail with dissolve
                p "Hey, are you alrigh-"
                exhibgirl_u "Eeeek!"
                scene bg park_midnight with vpunch
                "She gets startled by you and runs away."
                p "..."
                p "The hell is wrong with that girl!?"
                pt "Either way, I should go back home already."
                scene black with dissolve
                "You get back home and go to sleep."            
                jump go_to_sleep

        "Watch from a distance":
            pt "I guess I should should keep an eye on her."

        "Leave her alone":
            pt "Whatever she's doing, it's not of my business."
            pt "I should go back home already."
            scene black with dissolve
            "You get back home and go to sleep."           
            jump go_to_sleep

    jump r_exhib
    

label r_mikan_talk:

    if(mikan_meet_times==0):
        show cut food_court_mikan_02 with dissolve
        mikan_u "...!"
        pt "Oh, she noticed me."
        pt "Wait, is she coming here!?"
        scene bg food_court at blurTransform
        show mikan casual f surprised
        with dissolve
        mikan_u "Oooh, you're so handsome!"
        p "Eh- T-thanks!?"
        show mikan happy with dissolve
        mikan_u "Hehehe."
        show mikan c surprised with dissolve
        mikan "I'm [mikan.name]!"
        p "I-I'm [p.name]."
        show mikan happy with dissolve
        mikan "Hehe, you look like a [p.name]!"
        show mikan surprised with dissolve
        mikan "You're so handsome, I wanna squish you!"
        p "Oh- Well, you're very pretty too!"
        show mikan happy with dissolve
        mikan "Thank you~!"
        show mikan horny with dissolve
        mikan "So... [p.name]..."
        mikan "I know of a place nobody comes here in the mall..."
        play music m_sexy
        mikan "Do you wanna... do {i}something{/i} there?"
        pt "I have a feeling this is gonna be good."
        p "Sure..."
        mikan "Hehe, follow me."
        $ mikan_meet_times += 1
        scene black with dissolve
        "[mikan.name] leads you through the mall's hallways."
        p "You're sure no one comes here?"
        show cut r_mikan_hall_1 with dissolve
        mikan "Yeah."
        mikan "I used to work here, y'know?"
        mikan "This corner here has no cameras nor anything."
        mikan "People used to come here for all kinds of stuff, hehe."
        p "I see..."
        show cut r_mikan_hall_2 with dissolve
        mikan "Come on, what are you waiting for?"
        mikan "Drops those pants!"
        mikan "We gotta be quick!"
        jump r_mikan_hj
    elif(mikan_meet_times==1):
        show cut food_court_mikan_02 with dissolve
        mikan "Oh, it's [p.name]!"
        "She gets up and walks towards you."        
        scene bg food_court at blurTransform
        show mikan casual f happy
        with dissolve
        mikan "Hi there!"
        p "Oh, hi [mikan.name]."
        show mikan c surprised with dissolve
        mikan "I guess you managed to avoid them last time, right?"
        p "Yeah- I somehow escaped."
        p "But you didn't have to leave me there like that..."
        show mikan happy with dissolve
        mikan "Hehe, sorry!"
        mikan "I didn't want to get caught too, y'know..."
        p "Hmpf, I see..."
        show mikan horny with dissolve
        mikan "Speaking of that..."
        play music m_sexy
        mikan "Do you wanna continue where we left off?"
        pt "There it is."
        p "Well... sure!"
        mikan "Hehe, follow me."
        $ mikan_meet_times += 1
        scene black with dissolve
        "You follow [mikan.name] one more time."
        
        show cut r_mikan_hall_1 with dissolve
        mikan "Here we are."
        show cut r_mikan_hall_2 with dissolve
        mikan "This time I want to use my boobs."
        mikan "Take off your pants..."           
        jump r_mikan_tj
    elif(mikan_meet_times==2):
        show cut food_court_mikan_02 with dissolve
        mikan "Oh, it's [p.name]!"
        "She gets up and walks towards you."        
        scene bg food_court at blurTransform
        show mikan casual f happy
        with dissolve
        mikan "Hi again!"
        p "Hi [mikan.name]."
        show mikan c surprised with dissolve
        mikan "I'm so glad you're back!"
        mikan "Did you manage to escape?"
        p "Yeah- Somehow."
        p "You left me out there again..."
        show mikan happy with dissolve
        mikan "Hehe, sorry!"
        show mikan horny with dissolve
        mikan "But you know..."
        play music m_sexy
        mikan "Why don't we finish that today?"
        mikan "I have a feeling nobody's gonna bother us now."
        p "Well... sure!"
        mikan "Hehe, let's go."
        $ mikan_meet_times += 1
        scene black with dissolve
        "You follow [mikan.name] once again."
        
        show cut r_mikan_hall_2 with dissolve
        mikan "Here we are."
        mikan "Let's get right to it..."       
        jump r_mikan_sex   
    else:
        show cut food_court_mikan_02 with dissolve
        mikan "Oh, it's [p.name]!"
        scene bg food_court at blurTransform
        show mikan casual c horny
        with dissolve
        mikan "So... what do you wanna do today?"
        menu:
            "Hand job":
                mikan "Ummm... Okay!"
                mikan "Just follow me..."
                scene black with dissolve
                "[mikan.name] leads you through the mall's hallways."
                jump r_mikan_hj
            "Tit job":
                mikan "Ummm... Okay!"
                mikan "Just follow me..."
                scene black with dissolve
                "[mikan.name] leads you through the mall's hallways."
                jump r_mikan_tj
            "Sex":
                mikan "Ummm... Okay!"
                mikan "Just follow me..."
                scene black with dissolve
                "[mikan.name] leads you through the mall's hallways."
                jump r_mikan_sex
            "Never mind":
                p "Actually- I have something else to do."
                show mikan happy with dissolve
                mikan "'kay!"
                scene black with dissolve
                jump shopping_mall


label r_shameless_first:
    "As you enter the alleyway, you notice someone."
    show cut shameless_exhib_01 with dissolve
    play music m_calm_2
    pt "That's a beautiful girl right there."
    pt "I've never seen her before."
    pt "But to be fair, not a lot of people come here."
    pt "Well, I don't wanna look like a creep, so I better go."
    scene black with dissolve
    "You continue walking."
    "Just as you pass by her..."
    show cut shameless_exhib_02 with dissolve
    shameless_u "Hey cutie."
    p "Uh... hi."
    pt "Did she notice me staring at her?"
    shameless_u "Say... not a lot of people come here, do they?"
    p "Well..."
    p "I've seen some people walking around in the evening..."
    p "But it's mostly deserted at night."
    shameless_u "Is that so?"
    p "Pretty much."
    shameless_u "Hmmm... good to know."
    shameless_u "Then I'll stay here for a while."
    shameless_u "Thanks [heartEmoji]"
    p "Uh- You're welcome."
    scene black with dissolve
    "You make your way towards town."
    pt "What does she mean by staying there?"
    pt "Could it be that she's up to something?"
    pt "Either way, not my business."

    if(shameless_exhib_counter==0):
        $ shameless_exhib_counter += 1
    jump main_map

label r_shameless_look:
    
    scene black with dissolve
    "You take a look in the alleyways."

    if(timeOfDay=='evening' and shameless_exhib_counter==1):
        play music m_calm_2
        show cut shameless_exhib_01 with dissolve
        pt "Yeah, she's still here."
        show cut shameless_exhib_02 with dissolve
        shameless_u "Need anything, cutie?"
        p "Oh, no no."
        p "I'm just passing by."
        shameless_u "Hmmmmm..."
        scene black with dissolve
        "You end up coming back towards town."
        pt "She looks really suspicious.."
        "You leave the alleyway."
        jump main_map
    elif(timeOfDay=='evening' and shameless_exhib_counter>=1):
        play music m_calm_2
        show cut shameless_exhib_01 with dissolve
        pt "She's already here."
        show cut shameless_exhib_02 with dissolve
        shameless "Oh... hi cutie [heartEmoji]"
        shameless "You're a little early for the show."
        p "Will you expose yourself tonight as well?"
        shameless "I might..."
        shameless "So come back later if you wanna have some fun, okay?"
        p "Sure."
        scene black with dissolve
        "You leave the alleyway."
        jump main_map
    
    elif(timeOfDay=='night' and shameless_exhib_counter>=1):

        if(shameless_exhib_counter==1):
            "You notice a figure moving in the dark."
            pt "It's her!"
            play music m_sexy
            show cut shameless_exhib_03 with dissolve
            pt "Wait... She's not wearing her shirt!?"
            pt "Doesn't look like she's wearing a bra as well..."
            pt "Is she just that shameless!?"
            pt "But her body though... Even in the dark I can tell. She's really hot."
            "You can feel an erection starting to form."
            pt "Maybe I should leave, I don't wanna get found out-"
            play sound s_thud
            scene black with vpunch
            "You stumble into a piece of rubble on the floor."
            pt "Fuck! Did she hear that!?"
            shameless_u "Oh, it's the cutie from before."
            show cut shameless_exhib_04 with dissolve
            "As you turn around, you see her standing right beside you."
            shameless "You said no one comes here at night... were you lying to me?"
            p "Ah- Sorry, I just..."
            shameless "Fufu~ No need to apologize..."
            shameless "I had a feeling we would see each other again."
            shameless "And besides..."
            shameless "It's even hotter when there's an audience [heartEmoji]"
            show cut shameless_exhib_05 with dissolve
            "You can't avoid staring at her exposed breasts."
            pt "Fuck, they're even bigger than I though..."
            pt "Are those pasties?"
            pt "I can feel myself getting hard..."
            pt "But who wouldn't?"
            pt "With such a shameless girl right in front of me..."
            show cut shameless_exhib_06 with dissolve
            pt "I wonder... is she getting wet as well?"
            pt "Does she get pleasure from exposing herself like that?"
            pt "Because it doesn't look like she's surprised by me."
            shameless "Oh, is that a boner that I see?"
            show cut shameless_exhib_04 with dissolve
            p "It might be."
            shameless "Mmmmmm~"
            shameless "That's a good answer [heartEmoji]"
            shameless "I like you."
            "You begin to approach her..."
            show cut shameless_exhib_07 with vpunch
            shameless "But no touching~!"
            "She steps away."
            shameless "Just looking [heartEmoji]"
            p "I could stare all night."
            shameless "Fufu~ I'm sure you would."
            shameless "But that's enough for now! I still want to enjoy my walk!"
            shameless "You know... maybe if you came back later..."
            "She winks towards you, then turns back and walks towards the darkness."
            show cut shameless_exhib_03 with dissolve
            shameless "... maybe I'll have changed my mind [heartEmoji]"
            scene black with dissolve
            "She disappears into the alleyway."
            pt "Fuck!"
            pt "Did she just leave me hanging?"
            pt "She's shameless AND a tease!"
            $ shameless_exhib_counter += 1
            $ pass_time(1)
        elif shameless_exhib_counter>=2:
            play music m_sexy
            show cut shameless_exhib_03 with dissolve
            pt "She's here."
            show cut shameless_exhib_04 with dissolve
            shameless "Hey again, cutie."
            shameless "I knew you'd come back [heartEmoji]"
            pt "Damn... I forgot how how she was."
            show cut shameless_exhib_05 with dissolve
            pt "Those breasts..."
            pt "I just can't resist them."
            show cut shameless_exhib_07 with dissolve
            shameless "Fufu, is that a boner that I see?"
            pt "She looks very happy for some reason."

            if shameless_exhib_counter>=3:
                show cut shameless_exhib_04 with dissolve
                shameless "Why don't we... spice it up a little bit more?"
                menu:
                    "Have Sex":
                        $ pass_time(1)
                        jump r_shameless_exhib_sex
                    "Refuse":
                        p "Maybe not right now..."
                        shameless "Eh, really?"
                        shameless "Come back later if you change your mind."
            else:
                shameless "But like I said before- no touching!"
                shameless "Unless you wanna come back later..."
                pt "Such a tease..."


        
        "You decide to leave the alleyway."            
        jump main_map

    elif(timeOfDay=='midnight' and shameless_exhib_counter>=2):
        if(shameless_exhib_counter==2):
            $ shameless_exhib_counter += 1
            pt "I wonder if she's still here."
            pt "That time she just teased me and left..."
            pt "This time is gonna be different!"
            "After a bit of searching, you find her."
            play music m_sexy
            show cut shameless_exhib_09 with dissolve
            pt "There she is..."
            pt "Wait- Is the naked!?"
            pt "I didn't think she'd go that far!"
            pt "Fuck... she is so goddamn hot!"
            show cut r_shameless_exhib_sex_prep with dissolve
            shameless "Oh, hi again cutie [heartEmoji]"
            shameless "You know... Uhf-"
            shameless "I'm very glad you came back..."
            pt "Something is different this time."
            pt "Her face is bright red, and her breathing is heavy."
        else:
            play music m_sexy
            show cut shameless_exhib_09 with dissolve
            pt "There she is..."
            pt "Fuck... she is so goddamn hot!"
            show cut r_shameless_exhib_sex_prep with dissolve
            shameless "Oh, hi again cutie [heartEmoji]"
            shameless "You know... Uhf-"
            shameless "I'm very glad you came back..."
            pt "Just like last time, she's already horny as fuck."
        
        show cut shameless_exhib_08 with dissolve
        "She turns towards you."
        shameless "You know... I ended up getting pretty horny..."
        shameless "I may need a good dick right about now..."
        pt "Fuck, she's so lewd!"
        pt "She's using pasties even down there..."
        pt "But I can tell, she's horny as fuck."
        shameless "So... what do you say, cutie?"

        
        menu:
            "Have Sex":
                "You approach her, unzipping your pants."
                shameless "That's what I'm talking about [heartEmoji]"
                jump r_shameless_exhib_sex
            "Refuse":
                p "Maybe not right now..."  
                shameless "Oh, really?"
                show cut r_shameless_exhib_sex_prep with dissolve
                shameless "Didn't think you would resist it..."
                shameless "I guess I'll have to try harder next time [heartEmoji]"


        
        scene black with dissolve
        pt "It's already this late..."
        pt "I should go home and get some sleep."
        jump go_to_sleep

    else:
        pt "Hmm..."
        pt "No one's here."
        pt "Well, it was worth a look."
        "You decide to leave the alleyway."

        jump main_map
            
label r_rachel_public_talk:
    stop music fadeout 4.0
    scene black with dissolve
    "On the way to your apartment, you notice someone."
    show cut rachel_park_01 with dissolve
    pt "Oh, that's [rachel.name]!"
    pt "I wonder what she's doing here."
    menu:
        "Go talk to her":
            pass
        "Keep walking":
            pt "Maybe I shouldn't bother her."
            pt "Time to go home."
            scene black with dissolve
            jump my_room

    scene black with dissolve
    "You approach her."
    p "Hey, [rachel.name]!"
    play music m_calm_2
    show cut rachel_park_02 with dissolve
    rachel "Oh-"
    rachel "H-Hi [p.name]!"
    rachel "What are you doing here?"
    p "I was going home, and just happened to see you here."
    p "Mind if I sit down?"
    rachel "N-No, of course not! Fell free."
    scene black with dissolve
    "You sit down beside [rachel.name]."
    show cut rachel_park_03 with dissolve
    p "So... what are {i}you{/i} doing here?"
    p "Could it be that you're locked outside your apartment again?"
    show cut rachel_park_03_annoyed with dissolve
    rachel "Well..."
    rachel "..."
    pt "Her silence is telling."
    p "... you really did, huh?"
    show cut rachel_park_03_blush with dissolve
    rachel "S-sorry..."
    p "What are you apologizing for?"
    p "Don't worry, I'll keep you company!"
    rachel "Ah- A-are you sure?"
    rachel "I don't want to bother you..."
    p "It's not like I have much else to do at home."

    scene black with dissolve

    "You spend some time talking to [rachel.name]."
    "She talks about her work, her friends, and how things aren't really great for her."

    show cut rachel_park_03_annoyed with dissolve
    p "Yeah... that sucks."
    p "Hope everything works out in the end."
    show cut rachel_park_03_smile with dissolve
    rachel "Thank you."
    pt "Hm..."
    pt "There's not a lot of people here at this time."
    pt "It's basically just the two of us."
    show cut rachel_park_03_horny with dissolve
    play music m_sexy
    pt "[rachel.name] seems to have noticed it too."
    rachel "Hmm... [p.name]..."
    p "Hm?"
    rachel "The park... it's pretty much deserted right now."
    rachel "And it's been a while since I-..."
    rachel "... you know."
    pt "I see where this is going."
    rachel "I-If you want it..."
    p "Well, we can go to my place and-"
    rachel "I-I was thinking-"
    "She interrupts you mid-sentence."
    rachel "I was thinking of doing it here."
    pt "Oh?"
    rachel "There's a spot right there where no one would see us."
    pt "Public sex with [rachel.name]..."
    pt "That's interesting."
    pt "What should I do?"


    menu:
        "Have sex with her":
            jump r_rachel_public_sex
        "Refuse":
            p "I mean... that's a bit too risky, don't you think?"
            show cut rachel_park_03_blush with dissolve
            rachel "Ah- Y-Yes- Y-You're right!"
            rachel "W-What was I thinking..."
            scene black with dissolve
            "You keep [rachel.name] company until her roommate arrives."
            p "Well... Back to my place then."
            $ pass_time(1)
            jump my_room

#RANDOM SEX


label R_TEMPLATE_SEX:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)

    ##STUFF 
    
    $ renpy.end_replay()
    $ unlock_scene("r_chika_sex")

    #OTHER STUFF

label r_isabelle_field_sex:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)

    scene black with dissolve
    "You follow her to a remote part of the Training Center."
    show cut r_isabelle_field_sex_prep_4 with dissolve
    isa "I think we can do it here again..."
    scene black with dissolve
    "You get closer to [isa.name], and lay her against the bench."
    "She slides her bloomers to the side, allowing your penis in."

    image cut r_isabelle_field_sex_1 = Movie(play="cut r_isabelle_field_sex_1.webm")
    image cut r_isabelle_field_sex_2 = Movie(play="cut r_isabelle_field_sex_2.webm")
    image cut r_isabelle_field_sex_3 = Movie(play="cut r_isabelle_field_sex_3.webm")
    image cut r_isabelle_field_sex_4 = Movie(play="cut r_isabelle_field_sex_4.webm")

    show cut r_isabelle_field_sex_1 with dissolve
    isa "Oooh-"
    isa "Mmmhmm...!"
    isa "I-It's so big!"
    "Your cock slides with no resistance."
    pt "Damn, she's really wet!"
    pt "And her pussy feels amazing!"
    isa "T-that-"
    isa "That feels good!"
    show cut r_isabelle_field_sex_2 with dissolve
    "You keep thrusting."
    isa "S-sex... Mmhm-"
    isa "S-sex is really good!"
    "She says that, in between moans."
    pt "Who would guess she'd be this horny?"
    pt "Her body is amazing though..."
    isa "L-let..."
    isa "Let me take my shorts off..."
    scene black with dissolve
    "She takes off her shorts, and shifts her top up."
    show cut r_isabelle_field_sex_3 with dissolve
    "You go back in, even faster now."
    isa "Oh- Y-Yeees!"
    isa "T-that..."
    isa "T-that feels even better!"
    isa "It's going in so deep..."
    isa "This feels amazing!"
    pt "Damn... her breasts bounce with each of my thrusts!"
    pt "Her body really is something else..."
    show cut r_isabelle_field_sex_4 with dissolve
    isa "Oooh... Mmmhm-!"
    isa "Y-yes... T-that's it!"
    isa "Ah- Mmmhm... Aaah!"
    pt "She's moaning a lot more..."
    pt "Could she be...?"
    isa "T-this..."
    isa "I'm- Mhm!"
    isa "I'm almost there!"
    p "Me too."
    isa "We-"
    isa "L-Let's go together!"

    menu:
        "Cum Inside":
            show cut r_isabelle_field_sex_5_in with cum1
            show cut r_isabelle_field_sex_5_in with cum2
            show cut r_isabelle_field_sex_5_in with cum3
            isa "Oh- Yeeeeeeees!"
            isa "Mmmh... T-that feels so good!"
            isa "It's all-"
            isa "It's all inside me..."

        "Cum Outside":
            show cut r_isabelle_field_sex_5_out with cum1
            show cut r_isabelle_field_sex_5_out with cum2
            show cut r_isabelle_field_sex_6_out with cum3
            isa "Oh- Yeeeeeeees!"
            isa "Mmmh... T-that feels so good!"
            isa "It's all-"
            isa "It's all over me..."
            
    scene black with dissolve
    "You clean yourselves up and return to the Running Field."
    show cut r_isabelle_field_sex_after with dissolve
    isa "T-that..."
    isa "That was something else."
    isa "If you, you know..."
    isa "Wanna do this again..."
    isa "You know where to find me, okay?"
    p "Of course!"
    isa "Now I need to go..."
    isa "See you later then!"
        
    scene black with dissolve
    "She goes away."
    "Eventually you also leave the Running Field."    
    
    $ renpy.end_replay()
    $ unlock_scene("r_isabelle_field_sex")
    $ unlock_achievement("a_isa_running_sex")
    

    $ pass_time(1)
    jump sports_center

    #OTHER STUFF

label r_serenity_sex:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)

    scene black with dissolve
    "You two get out of the nightclub, and find the love hotel."
    "You get a special room for the two of you."
    play music m_sexy
    scene bg love_hotel with dissolve
    p "Oh, they really do have some stuff."
    serenity "Yes, I'm impressed."
    show cut serenity_toys with dissolve
    serenity "So, handsome..."
    serenity "I wanna try out the mask and the cuffs."
    serenity "What do you think?"
    menu:
        "Use toys":
            p "We can try that out."
            serenity "That's great..."
            scene black with dissolve
            "You put the mask and the cuffs on [serenity.name]."
            serenity "I really can't see anything..."
            serenity "And my arms..."
            serenity "This is so exciting!"
            "You lay her over the bed."
            serenity "You can do anything you want with me..."
            
            image cut serenity_sex_01_toys = Movie(play="cut serenity_sex_01_toys.webm")
            image cut serenity_sex_02_toys = Movie(play="cut serenity_sex_02_toys.webm")
            image cut serenity_sex_03_toys = Movie(play="cut serenity_sex_03_toys.webm")
            image cut serenity_sex_04_toys = Movie(play="cut serenity_sex_04_toys.webm")

            show cut serenity_sex_01_toys with dissolve
            "Sliding out her underwear, you insert your cock into her."
            serenity "Oooh- I-Is that your cock!?"
            serenity "It's so {i}biiiiiiiig!"
            pt "Fuck, she's already soaking wet!"
            serenity "Oooh, it feels so good!"
            "You hold her legs up, and keep thrusting."
            pt "Her pussy feels real good..."
            show cut serenity_sex_02_toys with dissolve
            "Her juices leak out every time you pull back."
            pt "She's so wet... is this because of the toys?"
            serenity "Mmmhmm... Y-your cock..."
            serenity "That's so good..."
            serenity "I want more!"
            serenity "I wanna feel all your cock!"
            pt "Fuck, how can I control myself if she says stuff like that!?"
            show cut serenity_sex_03_toys with dissolve
            "You raise her, and start thrusting as hard as you can."
            serenity "Oooh~ Y-Yeeess!"
            serenity "Fuck me hard!"
            serenity "Fuck me strong!"
            "Her breasts jiggle violently with your movements."
            serenity "Oh~ Y-yeees! That's it- that's it!"
            serenity "I can't see anyting but-"
            serenity "Keep doing what you're doing!"
            show cut serenity_sex_04_toys with dissolve
            serenity "Mmmhm~ Aaah!"
            serenity "Mmmmhmmmmmm-!"
            "She starts moaning uncontrollably."
            pt "Fuck-"
            pt "Somehow- fucking her like this..."
            pt "With her arms bound, and her face covered..."
            pt "D-damn!"
            serenity "Oh- You're going fast!"
            serenity "Y-You're about to cum?"
            serenity "Let's cum together!!!"
            show cut serenity_sex_05_toys with cum1
            show cut serenity_sex_05_toys with cum2
            show cut serenity_sex_05_toys with cum3
            serenity "Oooh~~ Yeeeeeeeeees!"
            serenity "Mmmhm~ Aaaahh!"
            serenity "That..."
            serenity "That was amazing!!!"
            scene black with dissolve
            "After resting for a little bit, you clean yourselves up."                    
            show cut serenity_toys with dissolve
            serenity "Wow, [p.name]..."
            serenity "You really were amazing."
            serenity "Let's do this again some other time."
            
        "Don't use toys":
            p "I'd rather not."
            serenity "Oh... The old-fashioned way, then?"
            serenity "I like that too..."

            scene black with dissolve
            play sound s_clothes
            "You two start undressing."
            "You press [serenity.name] into the bed."

            image cut serenity_sex_01 = Movie(play="cut serenity_sex_01.webm")
            image cut serenity_sex_02 = Movie(play="cut serenity_sex_02.webm")
            image cut serenity_sex_03 = Movie(play="cut serenity_sex_03.webm")
            image cut serenity_sex_04 = Movie(play="cut serenity_sex_04.webm")

            show cut serenity_sex_01 with dissolve
            "Sliding out her underwear, you insert your cock into her."
            serenity "Oooh- Y-your cock!"
            serenity "It's so big!"
            "Your cock slides in with no resistance."
            pt "She's already wet..."
            serenity "Oooh, this feels so good!"
            "You hold her legs up, and keep thrusting."
            pt "Her pussy feels real good..."
            show cut serenity_sex_02 with dissolve
            "You hear lewd splashes every time you thrust."
            pt "She's so wet..."
            serenity "Mmmhmm... Y-your cock..."
            serenity "That's so good..."
            serenity "I want more!"
            serenity "I wanna feel all your cock!"
            pt "Fuck, how can I control myself if she says stuff like that!?"
            show cut serenity_sex_03 with dissolve
            "You raise her, and start thrusting as hard as you can."
            serenity "Oooh~ Y-Yeeess!"
            serenity "Fuck me hard!"
            serenity "Fuck me strong!"
            "Her breasts jiggle violently with your movements."
            serenity "Oh~ Y-yeees! That's it- that's it!"
            "She says that, with a lewd, spaced-out face."
            serenity "Keep doing what you're doing!"
            show cut serenity_sex_04 with dissolve
            serenity "Mmmhm~ Aaah!"
            serenity "Mmmmhmmmmmm-!"
            "She starts moaning incontrolably."
            pt "Fuck-"
            serenity "Oh- You're going fast!"
            serenity "Y-You're about to cum?"
            serenity "I'm almost there too-!"
            serenity "Let's cum together!!!"
            show cut serenity_sex_05 with cum1
            show cut serenity_sex_05 with cum2
            show cut serenity_sex_05 with cum3
            serenity "Oooh~~ Yeeeeeeeeees!"
            serenity "Mmmhm~ Aaaahh!"
            serenity "That..."
            serenity "That was amazing!!!"
            scene black with dissolve
            "After resting for a little bit, you clean yourselves up."                    
            show cut serenity_toys with dissolve
            serenity "Wow, [p.name]..."
            serenity "You really were amazing."
            serenity "Let's do this again some other time."
    
    scene black with dissolve
    "You and [serenity.name] go your separate ways."
    "Eventually you go back to town."
    
    $ renpy.end_replay()
    $ unlock_scene("r_serenity_sex")
    $ unlock_achievement("a_r_serenity_sex")

    if(timeOfDay=="night"):
        $ pass_time(1)
        jump main_map
    
    if(timeOfDay=="midnight"):
        "You get back to your apartment and go to sleep."
        jump go_to_sleep

label r_chika_sex:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)

    scene black with dissolve
    p "Where are we going, by the way?"
    chika "Oh, they have a writers room here."
    chika "It's usually empty this time though."
    p "I see..."

    "You follow [chika.name] up a flight of stairs."
    "She opens the door."
    play sound s_sliding_door
    show bg bookstore_writers_room with dissolve

    p "Oh, so it really is a private room of sorts."
    chika "Yes, but hardly anyone knows about it."
    chika "They let us bring the books up here and stuff."
    p "That's convenient."
    chika "It really is."
    stop music
    play sound s_lock
    pause 1
    pt "... wait."
    pt "Did she just lock the door?"
    
    image cut r_chika_sex_01 = Movie(play="cut r_chika_sex_01.webm")
    image cut r_chika_sex_02 = Movie(play="cut r_chika_sex_02.webm")
    image cut r_chika_sex_03 = Movie(play="cut r_chika_sex_03.webm")
    image cut r_chika_sex_04 = Movie(play="cut r_chika_sex_04.webm")
    image cut r_chika_sex_05 = Movie(play="cut r_chika_sex_05.webm")
    image cut r_chika_sex_06 = Movie(play="cut r_chika_sex_06.webm")
    image cut r_chika_sex_07 = Movie(play="cut r_chika_sex_07.webm")
    image cut r_chika_sex_07_fast = Movie(play="cut r_chika_sex_07_fast.webm")
    image cut r_chika_sex_08 = Movie(play="cut r_chika_sex_08.webm")
    image cut r_chika_sex_09 = Movie(play="cut r_chika_sex_09.webm")
    
    image cut r_chika_sex_11 = Movie(play="cut r_chika_sex_11.webm")


    play music m_sexy
    show cut r_chika_prep with dissolve
    chika "Okay, now no one will bother us."
    p "O-Ok..."
    chika "So, about the scene..."
    chika "The main character is on the receiving end of a footjob."
    chika "And I want to make it as real as possible, you see."
    p "I see where this is going."
    chika "That's good!"
    chika "So... We can start by taking these off..."
    play sound s_clothes
    scene black with dissolve
    "She removes your pants."
    chika "That's such a nice cock!"
    chika "I think we can start by sitting down here..."
    show cut r_chika_sex_01 with dissolve
    "You both sit down, and she starts massaging your cock with her feet."
    chika "Fufu..."
    chika "That looks good."
    chika "Does it feel good too?"
    p "Y-Yeah."
    pt "Damn- It's so soft..."
    pt "I can feel the softness of her feet through her thigh-highs..."
    show cut r_chika_sex_02 with dissolve
    chika "Your cock is so hard..."
    chika "I can feel it twitching!"
    chika "You must be pretty excited, huh?"
    chika "That's good- I think I can use that in my story."
    pt "Fuck, that feels good."
    pt "I can also see a bit of her panties..."
    pt "White underwear, huh?"
    chika "Ummm..."
    chika "Let's try a bit harder now..."
    show cut r_chika_sex_03 with dissolve
    "She picks up the speed, sandwiching your cock between her feet."
    pt "F-Fuck-!"
    chika "This motion should be more stimulating, right?"
    pt "The way she's sliding my cock between her soles-"
    pt "Fuck, that feels really good!"
    chika "This is interesting-"
    chika "The cock looks really good from this angle too..."
    chika "That's gonna be useful."
    show cut r_chika_sex_04 with dissolve
    "She keeps stimulating your penis with her feet."
    pt "She really knows what she's doing-"
    pt "I don't know if I can hold this much longer..."
    chika "Oh-!"
    chika "That's precum already?"
    chika "Hihi, that's so fun!"
    p "[chika.name]- If we keep this up-"
    chika "Oh, okay."
    show cut r_chika_sex_01 with dissolve
    "She starts slowing down."
    chika "I think I have enough for the footjob scene already..."
    chika "But I still wanna try an anal scene, what do you think?"
    p "Oh-"
    p "S-Sure!"
    pt "She says that while casually stroking your cock."
    pt "Fuck- She's good."
    chika "Great!"
    chika "Let me get my lube-"
    scene black with dissolve
    "She gets up and shuffles through her stuff until she finds some lube."
    p "You really came prepared, huh?"
    chika "Well, yeah."
    chika "You never know when something like this might happen."
    "She takes off her clothes and applies some lube to her butt."
    show cut r_chika_sex_05 with dissolve
    "She lays against one of the desks."
    chika "Okay, I'm ready."
    chika "You can put it in whenever you're ready."
    pt "Damn, she's got a really nice ass!"
    show cut r_chika_sex_06 with dissolve
    pt "Such a cute, lubed up asshole..."
    pt "It looks so erotic."
    pt "I can't wait to put it in."
    show cut r_chika_sex_05 with dissolve
    p "I'll slide it inside now."
    chika "Okay~"
    scene black with dissolve
    "Your cock goes inside without any resistance."
    show cut r_chika_sex_07 with dissolve
    "You start moving instinctively."
    chika "Oooh-! That's gooooood~"
    chika "Mmmhmm... Your cock feels great!"
    p "Fuck-"
    pt "Her ass is really tight!"
    pt "Her sphincter keeps steady pressure on my dick-"
    pt "It feels amazing!"
    chika "Ooh.. Mmhhmm!"
    chika "A-Anal..."
    chika "... is so good!"
    show cut r_chika_sex_08 with dissolve
    "You keep thrusting in her butt, to the sound of her moans."
    chika "Y-Yes-! R-Right there!"
    chika "Mmhm...! I-I can feel it all inside me..."
    chika "Y-Your cock is something else, [p.name]!"
    pt "It feels so erotic doing anal is a public place like this one..."
    show cut r_chika_sex_09 with dissolve
    chika "Mmhm- AaaAAahh- Mmmhmm!"
    pt "She's moaning a lot..."
    pt "Thank god she locked the room!"
    chika "Mmh- [p.name]-"
    chika "I'm almost there..."
    chika "Just-"
    chika "C-Can you go faster?"
    pt "Oh, faster?"
    p "Sure!"
    show cut r_chika_sex_07_fast with dissolve
    "You start thrusting as fast as you can."
    chika "OoooOoooh- Y-Yeeeess~"
    chika "T-That's it!"
    chika "F-Fuck!"
    chika "I'm cumming!"
    p "M-Me too!"
    show cut r_chika_sex_10 with cum1
    show cut r_chika_sex_10 with cum2
    show cut r_chika_sex_10 with cum3
    chika "OooooOOOOoooohhhhh~"
    chika "Mmmhmm- Mmhm- Uhhf..."
    chika "It's all-"
    chika "... inside me."
    chika "So much cum..."
    pt "Fuck, that was amazing."
    show cut r_chika_sex_11 with dissolve
    "Some cum starts to spill out as you remove your cock."
    chika "Oh- Mmmh..."
    chika "I'm dripping your cum..."
    chika "A-Anal is so good..."
    chika "Nothing beats cumming from my ass..."
    $ unlock_achievement("a_r_chika_sex")
    scene black with dissolve
    chika "J-Just give me a second..."
    "You two clean yourselves up, and after some time leave the room."
    "You go back downstairs."            
    show cut r_chika_lewd with dissolve
    chika "Thats was really good..."
    chika "I think I can finish my scene now."
    chika "But if you want to help me out again..."
    chika "You know where to find me, okay?"
    p "Sure!"
    scene black with dissolve
    pt "Wow, such a lewd girl."
    pt "That's kinda expected from a hentai artist, huh?"
    pt "Anyway..."
    scene black with dissolve
    "You return to town."

    
    $ renpy.end_replay()
    $ unlock_scene("r_chika_sex")

    $ pass_time (1)
    jump main_map

label r_rachel_sex:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)

    scene black with dissolve
    play sound s_clothes
    "You two quickly take off your clothes."
    show cut r_rachel_sex_prep with dissolve
    rachel "I-It's still a little bit embarrassing though..."
    pt "Wow- [rachel.name]'s got an amazing body!"
    pt "And her choice of underwear too..."
    pt "Her soft white skin contrasted by her black lingerie..."
    pt "Damn, she's so hot!"

    scene black with dissolve
    "You two quickly get in bed."
    pt "S-She's already so wet!"

    image cut r_rachel_sex_1 = Movie(play="cut r_rachel_sex_1.webm")
    image cut r_rachel_sex_2 = Movie(play="cut r_rachel_sex_2.webm")
    image cut r_rachel_sex_3 = Movie(play="cut r_rachel_sex_3.webm")
    image cut r_rachel_sex_4 = Movie(play="cut r_rachel_sex_4.webm")
    image cut r_rachel_sex_5 = Movie(play="cut r_rachel_sex_5.webm")
    image cut r_rachel_sex_6 = Movie(play="cut r_rachel_sex_6.webm")

    show cut r_rachel_sex_1 with dissolve
    "You start by gently thrusting into her."
    rachel "Hhhmm... Y-Yess..."
    rachel "T-that's good..."
    pt "[rachel.name]'s pussy feels great!"
    pt "It tightens around my cock every time I move."
    if(rachel_had_sex==False):          
        pt "Also..."
        pt "I didn't realize she had pierced nipples."
    else:
        pt "[rachel.name]'s pierced nipples..."
    show cut r_rachel_sex_2 with dissolve
    pt "They softly bounce up and down every time I thrust."
    pt "The piercings somehow fit her very well."
    pt "They make her even hotter!"
    rachel "Mmmh... Y-Yes... Aaaah..."
    "Her soft moans echo through the room."
    pt "Damn- that makes me want go even harder."
    p "Come here- Let's try this..."
    rachel "Y-Yeeesss..."
    scene black with dissolve
    "You put her on all fours, and start fucking her doggystyle."
    show cut r_rachel_sex_3 with dissolve
    rachel "Oooh- YES!"
    rachel "T-That feels so good!"
    "You pull her arms back everytime you thrust..."
    rachel "Being bound like this-"
    rachel "It's so hot!"
    show cut r_rachel_sex_4 with dissolve
    rachel "Oooh- Mmmhm- Y-Yess!"
    rachel "Th- This feels so good!"
    rachel "Oh- Mmmhm..."
    rachel "I can feel your cock..."
    rachel "Hitting me all the way-"
    rachel "Mmmhmm...!"
    "Juices start dripping from her pussy and going down her legs."
    pt "Fuck, she's really enjoying this!"
    pt "I can't take it anymore."
    show cut r_rachel_sex_5 with dissolve
    "You start fucking her even harder."
    rachel "Oooh- W-Wai- H-Harder!?"
    rachel "Mmmh- Th-That..."
    rachel "Fuck, that feels amazing!"
    show cut r_rachel_sex_6 with dissolve
    "Her pussy starts contracting more and more."
    rachel "Mmh- A- K-Keep..."
    rachel "Keep going!"
    "You can tell how much pleasure she's having by how wet she is."
    rachel "T-that..."
    rachel "Y-Your cock is the best, [p.name]!"
    rachel "It-"
    rachel "It just feels so right!"
    show cut r_rachel_sex_5 with dissolve
    rachel "I'm-"
    rachel "I'm almost-"
    p "I'm close too."
    rachel "Y-yeah- Mmhm.."
    rachel "Let's do it..."
    rachel "Let's cum together!"

    menu:
        "Cum inside":
            show cut r_rachel_sex_7_in with cum1
            show cut r_rachel_sex_7_in with cum2
            show cut r_rachel_sex_7_in with cum3
            rachel "Oooh- Mmmmh- Yeeeeaaaassss-!"
            rachel "Uhf.. Mmmhm.. aaAaah..."
            rachel "T-that- Mm..."
            rachel "That was amazing!"
        "Cum outside":
            show cut r_rachel_sex_7_out with cum1
            show cut r_rachel_sex_7_out with cum2
            show cut r_rachel_sex_8_out with cum3                            
            rachel "Oooh- Mmmmh- Yeeeeaaaassss-!"
            rachel "Uhf.. Mmmhm.. aaAaah..."
            rachel "T-that- Mm..."
            rachel "That was amazing!"

    scene black with dissolve
    "After some time, you two get cleaned and dressed again."

    
    
    
    $ renpy.end_replay()
    
    $ unlock_scene("r_rachel_sex")
    $ unlock_achievement("a_r_rachel_sex")


    show cut r_rachel_room_2 with dissolve
    rachel "That-"
    rachel "That was something else..."
    p "I'm glad you enjoyed it."
    show cut r_rachel_room_1 with dissolve
    rachel "I did."
    play sound s_phone_vibration
    show cut r_rachel_room_4 with dissolve
    rachel "Oh- That's my phone!"
    scene black with dissolve
    "She gets a text from her friend, saying she's arrived."
    show cut r_rachel_room_1 with dissolve
    rachel "Seems like she arrived already..."
    p "Hey, that's good!"
    rachel "Yeah..."
    rachel "I'll get going then."
    rachel "Thanks for the company, [p.name]!"
    show cut r_rachel_room_2 with dissolve
    rachel "And, well... something else too."
    p "Don't mention it!"
    p "Also, if you need anything- you know where to find me."
    show cut r_rachel_room_1 with dissolve
    rachel "Hehe, okay. Same to you."
    p "See you around!"
    rachel "See ya!"
    scene black with dissolve
    "She goes back to her place."
    if(rachel_had_sex==False):
        pt "Wow, that was a good shot, wasn't it?"
        pt "I didn't realize I had such hot neighbours..."
        pt "And [rachel.name]..."
        pt "She seems really nice!"
        pt "And {i}really{/i} hot!"
        pt "Anyways..."
        pt "Back to what I was doing..."
        $ rachel_had_sex = True

    $ pass_time (1)
    jump my_room


label r_rachel_public_sex:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)

    scene black with dissolve
    rachel "It should be right there..."
    "You and [rachel.name] find a small alleyway between two buildings."
    p "Hmmm, yeah, I don't think anyone would..."
    "As you turn to face [rachel.name]..."

    image cut r_rachel_public_sex_01 = Movie(play="cut r_rachel_public_sex_01.webm")
    image cut r_rachel_public_sex_02 = Movie(play="cut r_rachel_public_sex_02.webm")
    image cut r_rachel_public_sex_03 = Movie(play="cut r_rachel_public_sex_03.webm")
    image cut r_rachel_public_sex_04 = Movie(play="cut r_rachel_public_sex_04.webm")
    image cut r_rachel_public_sex_05 = Movie(play="cut r_rachel_public_sex_05.webm")
    image cut r_rachel_public_sex_06 = Movie(play="cut r_rachel_public_sex_06.webm")


    show cut r_rachel_public_sex_prep1 with dissolve
    rachel "W-We have to be quick..."
    pt "Oh wow!"
    pt "[rachel.name]... Was she that horny last time?"
    pt "She's already blushing pretty hard."
    show cut r_rachel_public_sex_prep2 with dissolve
    pt "And those panties...!"
    pt "She must be so horny right now."
    "You realize that you already have a full erection."
    pt "I guess I can't complain..."
    show cut r_rachel_public_sex_prep1 with dissolve
    rachel "W-What are you waiting for?"
    pt "Fuck- I can't hold back!"

    scene black with dissolve

    play sound s_clothes
    "You reach for [rachel.name], pulling her panties down."
    rachel "Wait- W-What are you doing!?"

    show cut r_rachel_public_sex_02 with dissolve
    "You reach for her pussy with your mouth, and start eating her pussy."
    rachel "Ah- Mmmhmm-!"
    "[rachel.name] starts moaning instantly."
    rachel "T-This feels so- AaAah-!"
    rachel "I-I can't- I can't be this loud...!"
    "You can tell she's holding her moans back..."
    show cut r_rachel_public_sex_01 with dissolve
    pt "The taste of [rachel.name]'s pussy on my mouth..."
    pt "The more I lick her, the wetter she gets."
    "You caress her clit with the tip of your tongue."
    rachel "Mmmhmm-!"
    pt "Fuck... this is just too hot!"
    show cut r_rachel_public_sex_03 with dissolve
    rachel "Aaah- Mmhmm-!"
    rachel "[p.name]... R-Right there~"
    rachel "T-this feels so good~!"
    rachel "D-doing this... I-In public..."
    "You can feel her body reacting to the stimulation."
    pt "She's already soaking..."
    scene black with dissolve
    "You get up, taking off your pants."
    rachel "[p.name]'s cock... so big!"
    rachel "I-I can't wait anymore!"
    play sound s_thud
    show cut r_rachel_public_sex_04 with vpunch
    "You push [rachel.name] against the wall, fucking her from behind!"
    rachel "A-Ah-! T-that's it! Mmmhmm!"
    "Just as you start fucking her, her moans get louder."
    rachel "Aahhh- M-My pussy!"
    rachel "Mmmhmm-! T-this feels so good~!"
    p "[rachel.name], people will find us!"
    rachel "AAah-"
    "She manages to control her moaning."
    rachel "Mmhmm... S-soryy..."
    show cut r_rachel_public_sex_05 with dissolve
    "Even with the risk of getting caught, your hips don't stop for a second."
    pt "Fuck- [rachel.name]'s pussy feels amazing!"
    pt "Her body... is just so damn hot!"
    pt "From her pierced nipples, to her round ass!"
    pt "She's amazing!"
    "You notice yourself getting even harder than before."
    pt "Is it because we're doing it outside?"
    show cut r_rachel_public_sex_06 with dissolve
    rachel "Mmmhmm... T-this is-..."
    rachel "Mmmhmmm-!"
    pt "Her legs are already starting to shake..."
    pt "She must be close."
    rachel "Mmh- AAaaAah-"
    rachel "S-sorry- Mmhmm!"
    "She's having a hard time containing her moans..."
    p "[rachel.name], I'm close."
    rachel "M-Me too~!"
    rachel "L-Let's do it- T-together!"
    "With one final thrust, you bring yourselves to an orgasm."
    show cut r_rachel_public_sex_07 with cum1
    show cut r_rachel_public_sex_07 with cum2
    show cut r_rachel_public_sex_07 with cum3
    rachel "Ah- mmMMhhhhhmmmmmmm~!"
    rachel "Aaahh... Uhf..."
    "She lets out one final, loud moan."
    show cut r_rachel_public_sex_08 with dissolve
    "Her pussy overflows with your cum."
    rachel "Aaah... Y-You came inside..."
    rachel "I can feel it..."
    rachel "So..."
    rachel "... hot [heartEmoji]"

    scene black with dissolve

    "You both get dressed as fast as you can."
    rachel "D-Do you think anyone noticed us!?"
    p "I don't think so..."

    "By the time you're finished, [rachel.name]'s roommate had already arrived."
    "You take [rachel.name] to her apartment, then go back to yours."

    
    
    
    $ renpy.end_replay()
    
    $ unlock_scene("r_rachel_public_sex")
    $ pass_time (1)
    jump my_room



label r_skinnydipping_sex:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)

    scene black with dissolve
    "You approach her."
    skinnydipgirl "B-Be gentle..."
    p "Don't worry."
    p "Come here..."
    p "You hold her while still underwater."
    
    image cut r_skinnydipping_sex_1 = Movie(play="cut r_skinnydipping_sex_1.webm")
    image cut r_skinnydipping_sex_2 = Movie(play="cut r_skinnydipping_sex_2.webm")
    image cut r_skinnydipping_sex_3 = Movie(play="cut r_skinnydipping_sex_3.webm")
    image cut r_skinnydipping_sex_4 = Movie(play="cut r_skinnydipping_sex_4.webm")

    show cut r_skinnydipping_sex_1 with dissolve
    "Your cock slides inside her."
    skinnydipgirl "Mmmh-!"
    skinnydipgirl "I-It's inside!"
    "You start moving gently."
    skinnydipgirl "Mhhmm..."
    skinnydipgirl "It feels good..."
    "The water slows your movements somewhat, but you keep at an steady pace."
    pt "Her pussy is really tight!"
    pt "It feels really good."
    show cut r_skinnydipping_sex_2 with dissolve
    "You take a glance at her body through the water surface."
    pt "She's got an amazing body though."
    pt "And such a beautiful, shaved pussy."
    pt "Was she expecting something like this?"
    show cut r_skinnydipping_sex_1 with dissolve
    skinnydipgirl "Mmhmm... AaaAAahh..."
    skinnydipgirl "Your penis..."
    skinnydipgirl "It feels really good..."
    skinnydipgirl "I- I think-"
    skinnydipgirl "I think I can handle it a little bit faster..."
    p "Okay-"
    show cut r_skinnydipping_sex_3 with dissolve
    "You start thrusting faster than before."
    skinnydipgirl "Oh- Y-yes...!"
    skinnydipgirl "That- Mmh!"
    skinnydipgirl "That feels great!"
    pt "Her pussy keeps getting wetter by the second!"
    pt "I can feel it contracting as I thrust..."
    pt "Fuck, this feels so good!"
    show cut r_skinnydipping_sex_4 with dissolve
    pt "Fucking like that... while swimming at the beach..."
    pt "It's so erotic!"
    pt "Her breasts also bounce softly with the water..."
    skinnydipgirl "M-Mister..."
    skinnydipgirl "I-I think I'll cum!"
    p "Damn-"
    p "Me too!"
    show cut r_skinnydipping_sex_5 with cum1
    show cut r_skinnydipping_sex_5 with cum2
    show cut r_skinnydipping_sex_5 with cum3
    skinnydipgirl "Oooh- MmmhHHhhhmmm!"
    skinnydipgirl "Aaa- Mmmh- AaaAaahh..."
    skinnydipgirl "That..."
    skinnydipgirl "That was amazing!"
    scene black with dissolve
    "You two let the tide wash your bodies."
    
    
    $ renpy.end_replay()
    $ unlock_scene("r_skinnydipping_sex")
    $ unlock_achievement("a_r_skinnydipping_sex")

    
    show cut beach_night_swimming_6 with dissolve
    skinnydipgirl "T-That was really good..."
    skinnydipgirl "Let's do this again some other night, okay?"
    scene black with dissolve
    if(timeOfDay=="night"):
        "Eventually you return to town."
        $pass_time(1)
        jump main_map
    
    if(timeOfDay=="midnight"):
        "You get back to your apartment and go to sleep."
        jump go_to_sleep

label r_exhib:

    $ has_seen = has_seen_scene("r_exhib")
    
    $ start_replay()

    show cut r_exhib_04 with dissolve
    pt "Now she's sitting on the bench..."
    if(has_seen==False):
        pt "I don't think this is the appropriate time to be relaxing in the park."
        pt "It's cold too, how can she handle this?"
    else:
        pt "Is she gonna do that again?"

    show cut r_exhib_05 with dissolve
    pt "She's looking around, like's she's surveying something."
    pt "She's also messing with her coat."
    if(has_seen==False):
        pt "Could she be-"
    play sound s_clothes
    play music m_sexy
    show cut r_exhib_06 with dissolve
    if(has_seen==False):
        pt "Fuck, she's naked!"
        pt "She's an exhibitionist!"
        pt "That's why she's acting all that suspicious!"
    else:
        pt "Fuck, she'd doing it again!"
    pt "But holy hell, she's got quite a body."
    show cut r_exhib_07 with dissolve
    if(has_seen==False):
        pt "Wait, is she masturbating!?"
        pt "She's crazy!"
    else:
        pt "She's masturbating..."
        pt "That looks dangerous!"
    pt "What if someone comes around!?"
    show cut r_exhib_08 with dissolve
    exhibgirl "{size=14}...mmhm... aAaah...{/size}"
    pt "I can her her moaning from here."
    pt "It's quiet, but I can hear it."
    pt "This is so hot!"
    show cut r_exhib_09 with dissolve
    exhibgirl "{size=14}Mmhm! Ah...!{/size}"
    pt "She's going faster and faster."
    pt "I can hear faint wet sounds."
    pt "She must be so wet!"
    if(has_pic("pic other_exhibi_girl") == False and _in_replay is None):
        pt "If I'm fast I can take a picture with my phone..."
        pt "Should I take a picture?"
        menu:
            "Yes":
                $unlock_pic("pic other_exhibi_girl")
                play sound s_pic
                scene black
                show pic other_exhibi_girl with pic_flash
                pause
                pt "Yes!"
                pt "I've got a photo of her!"
                pt "Now, let's keep watching..."
                scene black with dissolve
            "No":
                pt "Better not risk it."
    show cut r_exhib_10 with dissolve
    exhibgirl "{size=14}Ah! Hhmm! A-Ah!{/size}"
    exhibgirl "{size=14}T-this feels so g-good!{/size}"
    exhibgirl "{size=14}I-I'm... coming!{/size}"
    exhibgirl "{size=14}Aaaaaaahhh-{/size}"
    show cut r_exhib_11 with dissolve
    pause 3.65
    show cut r_exhib_12  with dissolve
    exhibgirl "{size=14}AaaaAAAAaaahhh...{/size}"
    exhibgirl "{size=14}Uhf... Ah...{/size}"
    exhibgirl "{size=14}I love this...{/size}"
    pt "Fuck, that was so hot."
    pt "Seems like this is my cue to leave."
    pt "I don't want her noticing me right now..."
    pt "I should go back home already."
    scene black with dissolve
    "You get back home and go to sleep."   

    
    $ renpy.end_replay()
    $ unlock_scene("r_exhib")
    jump go_to_sleep

label r_exhib_dildo:

    "You walk into the park."
    pt "It's pretty silent at this time..."
    pt "Wait- is that-?"
    

    image cut r_exhib_dildo_03 = Movie(play="cut r_exhib_dildo_03.webm")
    image cut r_exhib_dildo_04 = Movie(play="cut r_exhib_dildo_04.webm")
    image cut r_exhib_dildo_05 = Movie(play="cut r_exhib_dildo_05.webm")
    image cut r_exhib_dildo_06 = Movie(play="cut r_exhib_dildo_06.webm")
    image cut r_exhib_dildo_07 = Movie(play="cut r_exhib_dildo_07.webm")

    $ start_replay()
    $ playIfNotPlaying(m_sexy)

    show cut r_exhib_dildo_01 with dissolve
    "You notice someone in the park bench."
    pt "Oh, it's that girl from before!"
    pt "I wonder what she's up to tonight."
    pt "Looks like she didn't notice me yet..."
    pt "I'll keep an eye on her."
    play sound s_clothes
    scene black with dissolve
    "You hide in between the park's bushes."
    show cut r_exhib_dildo_02 with dissolve
    pt "There she is."
    pt "She seems... hornier than usual?"
    pt "She's breathing heavily already..."
    pt "I wonder what-"
    show cut r_exhib_dildo_03 with dissolve
    exhibgirl "[whisper]hmm... aah..."
    pt "Wait- She's moving?"
    pt "She's slowly moving her ass back and forth..."
    pt "Wait- is she grinding on something!?"
    pt "Her face is so red..."
    exhibgirl "[whisper]mmhm- aahh..."
    pt "And she's moaning!"
    pt "What is she doing!?"
    pt "Thinking about it..."
    pt "Should I approach her?"
    menu:
        "Walk up to her" if _in_replay is None:
            if((has_seen_scene("r_exhib") or has_seen_scene("r_exhib_dildo")) and p.cha>=5):
                pt "She's already so horny..."
                pt "I guess talking won't do anything."
                pt "Maybe I should be more straightforward."                
                scene black with dissolve
                "You approach her."
                show cut r_exhib_dildo_interrup_01 with vpunch
                exhibgirl "Ah...!"
                play sound s_clothes
                "You unzip your pants and bring out your penis."
                p "You want this?"
                show cut exhib_invite_sit with dissolve
                exhibgirl "C-cock...!"
                "She opens her coat, revealing herself to you."
                exhibgirl "I-I want cock!"
                $ exhib_previous_scene = "dildo"
                jump r_exhib_sex
            else:
                pt "I'll try my luck at approaching her..."
                scene black with dissolve
                p "Oh- Hey there!"
                show cut r_exhib_dildo_interrup_01 with vpunch
                exhibgirl "...!"
                exhibgirl "W-wha- N-n-n-"
                show cut r_exhib_dildo_interrup_02 with vpunch
                exhibgirl "N-n-n-noooooo~!"
                "She runs away screaming."
                p "W-wait!"
                pt "Damn it, I should've stayed hidden."
                scene black with dissolve
                pt "I hope I didn't scare her off too bad-"
                pt "Wait-"
                "You look at the bench."
                show cut r_exhib_dildo_interrup_03 with dissolve
                pt "SHE WAS SITTING ON A DILDO?"
                pt "Fuck! She's crazy!"
                pt "Now I'm mad that I stopped her..."
                pt "..."
                pt "The dildo is still covered in her juices..."
                pt "I'll just leave it here..."
                scene black with dissolve
                pt "Fuck, now I've got a boner."
                "You end up returning home."
                "You go to sleep."

                $ renpy.end_replay()
                jump go_to_sleep

        "Stay hidden":
            pt "I better stay hidden..."

    exhibgirl "[whisper]Hmm- aah..."
    exhibgirl "[whisper]T-This is so good- Mhm!"
    exhibgirl "[whisper]I-I can't s-stop!"
    scene black with dissolve
    "She reaches out for her coat."
    pt "Wait- what is she doing-?"
    play sound s_clothes
    show cut r_exhib_dildo_04 with vpunch
    exhibgirl "[whisper]Oooh- Y-Yes-!"
    pt "She's riding on a dildo!"
    pt "In the middle of the park!"
    pt "Fuck, that's hot!"
    show cut r_exhib_dildo_05 with dissolve    
    exhibgirl "[whisper]Mhmm-! Aaaah... Mhhhm!"
    "*splat* *splat*"
    pt "She's so wet I can hear her from here!"
    pt "She must be so wet..."
    pt "And her body..."
    pt "Fuck, her body is amazing!"
    show cut r_exhib_dildo_06 with dissolve
    exhibgirl "Hhhmmm- Y-yes-!"
    exhibgirl "T-This feel so gooooood~"
    exhibgirl "Oooh- Mmmhmm-!"
    exhibgirl "Mmmhmm-! AaaAAAhhh~"
    show cut r_exhib_dildo_07 with dissolve
    pt "She's moaning louder and louder..."
    "*splat* *splat* *splat*"
    pt "This is so hot!"
    pt "For her to be doing this out in the open, for anyone to see..."
    pt "She must be so horny!"
    exhibgirl "Mmh- Aa- I'm almost-"
    exhibgirl "I'm almost-"
    show cut r_exhib_dildo_08 with cum1
    show cut r_exhib_dildo_08 with cum2
    show cut r_exhib_dildo_08 with cum3
    exhibgirl "AaaaAAAAaaaahhhh-!"
    exhibgirl "Mmmhmmm... aAah... Mmm..."
    exhibgirl "T-that was intense..."
    scene black with dissolve
    show cut r_exhib_dildo_09 with dissolve
    exhibgirl "Yess... This feel so good..."
    exhibgirl "Hehe, this is fun..."
    exhibgirl "I love this!"
    scene black with dissolve
    "She covers herself up and leaves the park."
    pt "That was hot as fuck."
    pt "I wish I could be that dildo..."
    "You approach the park bench."    
    show cut r_exhib_dildo_10 with dissolve
    pt "Fuck, the bench is covered with her juices!"
    pt "She's so horny..."
    pt "I should go back home already."
    pt "... and take care of this boner."
    scene black with dissolve
    "You get back home and go to sleep."   

    
    $ renpy.end_replay()
    $ unlock_scene("r_exhib_dildo")
    $ unlock_achievement("a_exhib_girl_dildo")
    jump go_to_sleep


label r_exhib_sex:

    if(_in_replay is not None):
        $ exhib_previous_scene = renpy.display_menu([("Standing alone","stand"),("Riding on dildo","dildo")])

        
    $ start_replay()
    $ playIfNotPlaying(m_sexy)

    scene black with dissolve
    

    image cut exhib_sex_01 = Movie(play="cut exhib_sex_01.webm")
    image cut exhib_sex_02 = Movie(play="cut exhib_sex_02.webm")
    image cut exhib_sex_03 = Movie(play="cut exhib_sex_03.webm")
    image cut exhib_sex_04 = Movie(play="cut exhib_sex_04.webm")
    image cut exhib_sex_05 = Movie(play="cut exhib_sex_05.webm")
    image cut exhib_sex_06 = Movie(play="cut exhib_sex_06.webm")
    image cut exhib_sex_07 = Movie(play="cut exhib_sex_07.webm")
    image cut exhib_sex_08 = Movie(play="cut exhib_sex_08.webm")
    image cut exhib_sex_09 = Movie(play="cut exhib_sex_09.webm")

    if(exhib_previous_scene=="stand"):
        "She turns around and supports herself on the bench."
        show cut exhib_sex_01 with dissolve
        "You take her on a doggystyle position."
        exhibgirl "Mmmh- Y-yes!"
        exhibgirl "I'm doing it! I'm having sex- Mmhmm!"
        "You thrust deep inside her."
        pt "Fuck- Her pussy feels amazing!"
        pt "Doing this kind of stuff in public like this..."
        pt "I can see why she's into this!"
        show cut exhib_sex_02 with dissolve
        exhibgirl "Mmhmm- AaaAaah~"
        "Her breasts bounce around with your every move."
        pt "She's so wet..."
        exhibgirl "Aaah- Mmhm- Ohhh~!"
        pt "... and moaning so hard!"
        pt "Fuck- We're gonna get caught if this keeps up!"
        pt "But at the same time..."
        pt "There's something hot in the danger!"
        show cut exhib_sex_03 with dissolve
        exhibgirl "Mmhmmm~ I-It's so big...!"
        exhibgirl "It's going so deep... I can't- Mmhmm!"
        "Her juices drip from her crotch to her legs."
        exhibgirl "Mmh- T-T-This is so good~!"
        exhibgirl "I-I... I love this!"
        scene black with dissolve
    elif(exhib_previous_scene=="dildo"):
        "With her toy still inside her, she gestures you to come closer."    
        "She opens her mouth, inviting your dick."
        show cut exhib_sex_04 with dissolve
        "As soon as you get close, she swallows your cock."
        "She keeps giving you a blowjob, still riding her dildo."
        exhibgirl "Hmmm- *slrp* *slpr*"
        pt "Fuck- She's taking it all the way!"
        pt "She's sucking so hard-!"
        exhibgirl "*slrp* Shhoo ghood~"
        show cut exhib_sex_05 with dissolve
        "She synchronizes her movements, sucking you in the same rhythm she fucks her dildo."
        exhibgirl "*slrp* *gulp* Hmmm~"
        pt "Fuck- This is so hot!"
        pt "I can tell she's soaking wet!"
        "Both the sounds of her mouth and her pussy echo through the empty park."
        pt "If someone finds us out-"
        show cut exhib_sex_06 with dissolve
        pt "... how would I even explain this?"
        exhibgirl "Mhm- *slrp* *slrp*"
        exhibgirl "Youhr cock- *slrp*"
        exhibgirl "It thastes sho ghood~!"
        exhibgirl "C-cock..."
        exhibgirl "Your cock... I want it inside me!"
        scene black with dissolve
        "She stops her blowjob-"
        pt "I can't resist any longer...!"
    
    "You switch positions, letting her ride you."
    show cut exhib_sex_07 with dissolve
    exhibgirl "MMmmhmm- Y-Yees~"
    "She shamelessly rides on top of you, legs spread for anyone to see."
    exhibgirl "Mhhh-Your dick is so- Mhhmm!"
    exhibgirl "Ahh- I-It's-"
    exhibgirl "...way better than my dildo!"
    show cut exhib_sex_08 with dissolve
    "You keep fucking her under the moonlight."
    pt "Her pussy- So wet!"
    pt "My hips are moving on my own!"
    pt "Fucking like this... out in the open!"
    pt "I can't believe it!"
    exhibgirl "Mmmh- Aaaaah-!"
    show cut exhib_sex_09 with dissolve
    exhibgirl "Mmh- M-Mister-!"
    exhibgirl "I-I can't! T-This feels so good~"
    exhibgirl "I'm about to-"
    exhibgirl "I'm gonna cum having sex with a stranger!"
    exhibgirl "T-This..."
    exhibgirl "THIS IS AMAZING!!!"
    pt "Fuck- I'm also about to-"
    show cut exhib_sex_10 with cum1
    show cut exhib_sex_10 with cum2
    show cut exhib_sex_10 with cum3
    exhibgirl "MHHH- AAAAAAHHHHHHHH~!"
    "She lets out a loud scream."
    "Her legs squirm as she orgasms."
    p "F-fuck!"
    exhibgirl "Aaah... Uhhff..."
    exhibgirl "Your cum... inside me..."
    exhibgirl "A stranger's cum..."
    play sound s_clothes
    "You hear some noise coming from the park's entrance."
    show cut exhib_sex_11 with vpunch
    "She suddenly gets up, cum still dripping from her pussy."
    exhibgirl "Oh no! S-someone's coming!"
    exhibgirl "Quick-! Run!"
    p "F-fuck-!"
    scene black with dissolve
    "You and the girl run in opposite directions."
    "Luckly you're able to leave the park without anyone noticing you."
    pt "Hope she got out safely too..." 
    "You decide to go home and sleep."
    
    $ renpy.end_replay()
    $ unlock_scene("r_exhib_sex")
    jump go_to_sleep



label r_aryn_park_sex:
    
    $ start_replay()
    image cut r_aryn_park_ass = Movie(play="cut r_aryn_park_ass.webm")
    show cut r_aryn_park_close with dissolve
    p "Hey, it's me."
    show cut r_aryn_park_face with dissolve
    ar "Oh, [p.name]!"
    ar "I'm stuuuuu~ck!"
    ar "Please help me~!"
    p "... sure..."
    show cut r_aryn_park_ass with dissolve
    ar "I'm so glad you've arrived..."
    ar "Who knows what would happen if I got found like this..."
    ar "With my {i}beautiful{/i}, {i}juicy{/i} ass sticking out like that..."
    ar "I'm in {i}danger{/i}, don't you see??"
    "She says that while gently wiggling her ass."
    pt "She can't be serious."
    show cut r_aryn_park_face with dissolve
    ar "What would I do if someone would {i}fuck{/i} me like this?"
    ar "Fuck me with their {i}big, girthy{/i} cock..."
    ar "How {i}horrible{/i} would that be~"
    ar "Would you do that to me, [p.name]?"
    ar "Would you be such a {i}terrible{/i} person and {i}fuck me hard{/i} where I am?"
    show cut r_aryn_park_ass with dissolve
    pt "..."
    pt "I-I think I got her message."
    pt "What should I do?"

    menu:
        "Fuck her":
            play music m_sexy
            pt "..."
            pt "You know what? Who cares!"
            pt "Let's play her game."
            p "Oh, I'll help you out, for sure."
            play sound s_clothes
            scene black with dissolve
            "You get close and strip her clothes."
            ar "Oooh~ What did you do to my clooo~thes...!"
            ar "You're such a {i}terrible{/i} person!"
            p "You haven't seen anything yet!"

            image cut r_aryn_park_sex_1 = Movie(play="cut r_aryn_park_sex_1.webm")
            image cut r_aryn_park_sex_2 = Movie(play="cut r_aryn_park_sex_2.webm")
            image cut r_aryn_park_sex_3 = Movie(play="cut r_aryn_park_sex_3.webm")
            image cut r_aryn_park_sex_4 = Movie(play="cut r_aryn_park_sex_4.webm")

            image cut r_aryn_park_sex_6 = Movie(play="cut r_aryn_park_sex_6.webm")

            show cut r_aryn_park_sex_1 with dissolve
            "You whip out your dick and start thrusting."
            ar "Oooohh~ What a nic-"
            ar "I-I mean, {i}baaaad{/i} cock you have...!"
            pt "She actually has got a pretty nice ass."
            pt "And her pussy... it feels great!"
            ar "Ooohh~ Mmmhm!"
            ar "Your cock- It's really biiiiig~!"
            ar "I can feel it filling my insides!"
            show cut r_aryn_park_sex_2 with dissolve
            ar "This feel really {i}goooood~{/i}!"
            pt "She's getting wetter by the second!"
            pt "This is really her kink, huh?"
            ar "What would I do if you went {i}even faster{/i}?"
            ar "I'm so {i}defenseless..."
            pt "Well..."
            pt "She's asking for it!"
            show cut r_aryn_park_sex_4 with dissolve
            "You start thrusting even faster."
            ar "Oooh, y-yeees~!"
            ar "That's really it!"
            pt "Her pussy feels amazing!"
            pt "And such a nice, round ass..."
            pt "She's incredible!"
            pt "Her pussy is sucking me in!"
            show cut r_aryn_park_sex_3 with dissolve                    
            ar "This feels so {i}goooood~!"
            ar "K-keep going! T-this is {i}iiiit~!"
            ar "I-I can feel it!"
            ar "I-It's coming!"
            ar "I'm gonna cum~!"
            pt "Damn- I'm gonna cum too!"
            show cut r_aryn_park_sex_5 with cum1
            show cut r_aryn_park_sex_5 with cum2
            show cut r_aryn_park_sex_5 with cum3
            ar "Mmmhmm... Aaaaahh~!"
            ar "All this cuuumm~ Inside meeee~"
            ar "I'm so {i}defenseless..."
            show cut r_aryn_park_sex_6 with dissolve
            "You take out your cock."
            ar "Your cum..."
            ar "It's all over my insides!"
            ar "You're such a {i}bad guy{/i}!"
            scene black with dissolve
            "After that, you help her out of the fence."
            pt "It was surprisingly easy to get her out."
            pt "I guess she wasn't really stuck, after all."
        "Just help her" if (_in_replay is None):
            pt "I don't think I should do anything with her..."
            p "Hey, I'll just help you out."
            p "Come here."
            scene black with dissolve
            "You help her out of the fence."
            pt "It was surprisingly easy to get her out of there."
            pt "I guess she wasn't really stuck."
            "After some time, you leave the park."            
            $ pass_time(1)
            jump main_map
            


    
    $ renpy.end_replay()
    $ unlock_scene("r_aryn_park_sex")
    
    if(timeOfDay=="morning"):
        scene bg park_day with dissolve
    elif(timeOfDay=="noon"):
        scene bg park_day with dissolve
    elif(timeOfDay=="evening"):
        scene bg park_evening with dissolve
        
    show bg at blurTransform
    show r aryn_2 with dissolve 
    ar "Thanks for the {i}help~{/i}!"
    p "Don't mention it."
    ar "Maybe I'll need your {i}help{/i} another time..."     
    scene black with dissolve
    $ pass_time(1)
    jump main_map

label r_aryn_pool_sex:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)
    scene black with dissolve
    "You check to see if you're really alone in the polls."
    pt "There really doesn't seem to be anyone here..."
    pt "I can try something riskier-"

    image cut r_aryn_pool_sex_1 = Movie(play="cut r_aryn_pool_sex_1.webm")
    image cut r_aryn_pool_sex_2 = Movie(play="cut r_aryn_pool_sex_2.webm")
    image cut r_aryn_pool_sex_3 = Movie(play="cut r_aryn_pool_sex_3.webm")
    image cut r_aryn_pool_sex_4 = Movie(play="cut r_aryn_pool_sex_4.webm")


    show cut r_aryn_pool_sex_1 with dissolve
    "You slide [ar.name]'s swimsuit to the side, and penetrates her right then and there."
    ar "Oooh~ Mmmmhmm-!"
    ar "We're doing it- So in the open!"
    ar "I {i}looooooooove{/i} that [heartEmoji]"
    "She's already wet by the time your slide it in."
    pt "Fuck, that's what she was planning all along, isn't it?"
    pt "... can't say it isn't hot though..."
    ar "Mmmmhm.... aaaAAaaaahhh..."
    pt "Her pussy feels so good!"
    show cut r_aryn_pool_sex_2 with dissolve
    pt "It squeezes my cock in all the right places!"
    ar "Mmhm... Y-yes.... Your cock..."
    ar "It's the best!"
    "The lewd sounds echo through the swimming pool."
    "Her moans gradually become stronger."
    ar "Mmmh- AaaAaaah!"
    ar "It feels so good!"
    scene black with dissolve
    pt "Well- since we're already this deep-"
    p "Come here."
    play sound s_clothes
    "You bend her over, and remove her swimsuit."
    ar "Ooohh- Yes! Naughty! I like that ~"
    show cut r_aryn_pool_sex_3 with dissolve
    "You start pounding her from behind."
    ar "Mmmh- Y-Yesss...!"
    ar "H-Harder!"
    pt "Fuck, this feels too good!"
    pt "[ar.name]'s got such a lewd body..."
    pt "Her wet, dark skin..."
    pt "It's something else!"
    show cut r_aryn_pool_sex_4 with dissolve
    pt "Her ass looks so good from this angle..."
    pt "I can't believe we're doing it so out in the open like this!"
    ar "[p.name]'s cock..."
    ar "It feels so goooooood~"
    ar "I {i}loooooove{/i} when you go this hard- Mmmhm!"
    ar "F-Fuck me hard! Fuck me harder!"
    pt "D-Damn!!"
    pt "If she keeps this up-"
    p "[ar.name]-! If you keep this up I might-"
    ar "Y-Yeeess~!"
    ar "C-Cum with me!"
    ar "I wanna feel your cum all inside me~!"
    pt "F-fuck-"
    show cut r_aryn_pool_sex_5 with cum1
    show cut r_aryn_pool_sex_5 with cum2
    show cut r_aryn_pool_sex_5 with cum3
    ar "OoooOOOOOooohhh~!"
    ar "Mmmhmm... Aaah... Aaahh..."
    ar "Ooooh, yeees~"
    ar "T-that's the stuff..."
    ar "It's the best thing ever!"
    
    scene black with dissolve
    pt "Okay- now we need to clean this up before anyone arrives."
    ar "Mmmh... Y-yes..."
    "Eventually you both clean yourselves up."
    "You help [ar.name] get to the shower room."
    "She comes back in a few minutes."
    scene bg swimming_pool at blurTransform
    show r aryn_2
    with dissolve
    ar "Fufu... That was really good, [p.name]."
    pt "Oh- She changed back into her clothes."
    ar "I can't wait to be saved by you again [heartEmoji]"
    pt "..."
    pt "She's a lost cause..."
    hide r with dissolve
    "With a lewd face, she leaves the pools."
    scene black with dissolve
    "Eventually you too return to town."

    
    $ renpy.end_replay()
    $ unlock_scene("r_aryn_pool_sex")
    $ pass_time(1)
    jump sports_center

label r_aryn_beach:
    $ start_replay()
    show cut r_aryn_beach_prep_1 with dissolve
    "You see someone squirming at the edge of the shore."
    pt "Isn't that [ar.name]?"
    play music m_funky
    ar "D-Dont t-touch there-!"
    pt "What has she gotten into this time!?"
    "You get closer to inspect the situation."
    show cut r_aryn_beach_prep_2 with vpunch
    ar "Oh- It's spreading its tentacles everywhere-!"
    ar "N-Not under my bikini!"
    pt "..."
    pt "Seriously, an octopus?"
    pt "How does one even get into a situation like this?"
    p "Hey- [ar.name]!"
    p "I'm here."
    ar "Oh- It's [p.name]!"
    ar "Please- Mhm- Saaaaaaaaaveee me from this monsteeeeer~!"
    p "S-Sure..."
    show cut r_aryn_beach_prep_3 with dissolve
    ar "Please be quiiick~!"
    ar "I-It's gonna take off my swimsuit!"
    ar "It's even-"
    ar "N-Not inside-!"
    p "S-Sure..."
    pt "Damn, it really is clinging to her."
    p "Okay, this might hurt a little bit..."
    scene black with dissolve
    "You grab the octopus' tentacles and untangle them one by one from [ar.name]'s body."
    ar "O-Ouch, it hurts!"
    p "It's clinging really hard with its suction cups..."
    p "Hang on just a bit more."
    ar "Mhhhm-! N-Not there~"
    "With a bit of effort you're able to free her from the octopus."
    "It sloshes away toward the sea, as if nothing happened."
    show cut r_aryn_beach_prep_4 with dissolve
    if(_in_replay is None):
        $ unlock_achievement("a_r_aryn_beach")
    p "Done."
    ar "Oh, thank you, my {i}heeerooo{/i}~"
    p "H-hero? Isn't that a bit much?"
    p "Also- what happened to your panties!?"
    ar "That {i}vile{/i} octopus must have taken them away!"
    show cut r_aryn_beach_prep_5 with dissolve
    ar "Leaving me, just like that, {i}defenseless{/i}..."
    pt "[ar.name]'s pussy..."
    pt "Damn, she really is hot."
    pt "Seems like the suction cups left some markings on her skin..."
    pt "Damn- That's erotic in its own way."
    show cut r_aryn_beach_prep_4 with dissolve
    p "E-Either way- We gotta get you some clothes."
    ar "Hmmm... I was thinking of something else..."
    p "What do you mean?"
    ar "Well... since you saved me..."
    play music m_sexy
    ar "You deserve a {i}reward{/i}, don't you?"
    pt "I see where this is going..."
    pt "What should I do?"    
    menu:
        "Accept":
            p "I guess that's fair."
            ar "Of course!"
            ar "Here~ Let's go to this part of the beach..."

        "Decline" if (_in_replay is None):
            p "Maybe another time."
            ar "That's a {i}shaaaame~"
            scene black with dissolve
            "You help [ar.name] get to the changing room, then leave the beach."
            $pass_time(1)
            jump main_map
            


    

    
    scene black with dissolve
    "You and [ar.name] go to a further part of the beach."
    ar "Okay~ Here's you {i}reward{/i}~"
    "She gets on top of you."

    image cut r_aryn_beach_1 = Movie(play="cut r_aryn_beach_1.webm")
    image cut r_aryn_beach_2 = Movie(play="cut r_aryn_beach_2.webm")
    image cut r_aryn_beach_3 = Movie(play="cut r_aryn_beach_3.webm")
    image cut r_aryn_beach_4 = Movie(play="cut r_aryn_beach_4.webm")

    show cut r_aryn_beach_1 with dissolve
    ar "Oooh~ Yeeeess~"
    pt "Fuck, [ar.name]'s pussy is something else!"
    pt "And her ass..."
    pt "I can see the markings where the tentacles were grabbing her."
    pt "The way it twirls around  her ass..."
    ar "Ohh~ Y-Your cock..."
    ar "Is so good!"
    show cut r_aryn_beach_2 with dissolve
    "She keeps moving up and down."
    pt "[ar.name]'s pussy is so wet!"
    pt "She must be really horny right now..."
    pt "The way it pushes and squeezes my cock..."
    pt "It feels amazing!"
    ar "Mmmh- Aaaahh~"
    show cut r_aryn_beach_3 with dissolve
    "[ar.name] starts moving faster."
    p "D-Damn-!"
    pt "Fuck, I wasn't expecting that!"
    pt "Every time my cock slides inside her I get a rush of pleasure."
    ar "Oh, yeeeess~"
    ar "T-That's the stuff!"
    ar "Mmhm- It's-"
    ar "It's going all the way inside!"
    show cut r_aryn_beach_4 with dissolve
    ar "[p.name]... your cock..."
    ar "It's addicting!"
    ar "It feels so goooooood~"
    pt "Fuck-"
    pt "Her pussy feels amazing as well!"
    pt "If she keeps this up-"
    p "[ar.name]-! If you keep this up I might-"
    ar "G-Go ahead!"
    ar "I wanna feel your cuuuuumm~!"
    show cut r_aryn_beach_5 with cum1
    show cut r_aryn_beach_5 with cum2
    show cut r_aryn_beach_5 with cum3
    ar "OoooOOOOOooohhh~!"
    ar "Mmmhmm... Aaah... Aaahh..."
    ar "I can feel all your cum inside me..."
    ar "Oh, I can't get enough of this!"
    
    scene black with dissolve
    "Eventually you both clean yourselves up."
    "You help [ar.name] get to the changing room."
    "After she changes her clothes..."
    scene bg beach_evening at blurTransform
    show r aryn_2
    with dissolve
    ar "That was really good, [p.name]."
    ar "I can't wait to be saved by you again."
    hide r with dissolve
    "With a giggle, she leaves the beach."
    pt "[ar.name]... how does she even get in situations like this?"
    scene black with dissolve
    "Eventually you return to town."
    
    $ renpy.end_replay()
    $ unlock_scene("r_aryn_beach")
    $ pass_time(1)
    jump main_map

label r_tennis_sex:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)

    scene black with dissolve
                        
    "You two go to a bench in a deserted corner of the Sports Center."
    "She shifts around her panties and get on top of you."

    image cut r_tennis_sex_1 = Movie(play="cut r_tennis_sex_1.webm")
    image cut r_tennis_sex_2 = Movie(play="cut r_tennis_sex_2.webm")
    image cut r_tennis_sex_3 = Movie(play="cut r_tennis_sex_3.webm")

    show cut r_tennis_sex_2 with dissolve
    "Your cock slides in with no resistance."
    tennisgirl "Oh- Mhhhmm...!"
    tennisgirl "I-It's so big...!"
    pt "Fuck!"
    pt "Her pussy feels so good!"
    tennisgirl "Umm- Aaah!"
    show cut r_tennis_sex_1 with dissolve
    pt "She has a really tight ass..."
    pt "It bounces around as she moves!"
    pt "Fuck, this is so hot!"
    tennisgirl "Mhm... Aah- Mmmhmmm!!"
    show cut r_tennis_sex_3 with dissolve
    tennisgirl "Mmh- Aaaahh-"

    pt "She's getting even more wet!"
    pt "F-fuck, this way I won't last long..."
    pt "S-she's tightening up-"
    pt "I- I'm cumming!"                           
    
    show cut r_tennis_sex_4 with cum1
    show cut r_tennis_sex_4 with cum2
    show cut r_tennis_sex_4 with cum3
    
    tennisgirl "Aa- Aaaaaahhh!!!"
    tennisgirl "It feels so goooooood!"
    "She spams in her orgasm."
    tennisgirl "Y-your cock..."
    tennisgirl "I-Is really good..."
    scene black with dissolve
    "You clean yourselves up, and leave the area."
    
    $ renpy.end_replay()
    $ unlock_scene("r_tennis_sex")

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
    
    
    show bg at blurTransform
    show r tennis_girl_talk with dissolve

    tennisgirl "That was- like, really really good."
    tennisgirl "I-If you want do do this again... You know where to find me, okay?"
    $ unlock_achievement("a_tennis_sex")

    hide r with dissolve

    "She leaves, going back to the others."
    pt "That felt great!"

    "Eventually you go back to town."
    $ pass_time(1)
    jump main_map
    
label r_store_sex:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)
    scene black with dissolve
    "You follow her to the fitting room."
    show cut r_store_clerk_5 with dissolve 
    storegirl "I'm not really allowed to do this, so let's keep this a secret, ok?"
    storegirl "I don't want to get fired over this."
    p "Sure, don't worry about it."
    storegirl "Great."
    "She quickly starts undressing"
    scene black with dissolve
    show cut r_store_clerk_6 with dissolve
    p "Wow, you look amazing!"
    storegirl "Fufu, thanks."
    storegirl "What are you waiting for, whip out your cock already!"
    pt "With pleasure!"
    scene black with dissolve
    "You take out your dick and press her into the wall."
    image cut r_store_sex_1 = Movie(play="cut r_store_sex_1.webm")
    image cut r_store_sex_2 = Movie(play="cut r_store_sex_2.webm")

    show cut r_store_sex_1 with dissolve 
    storegirl "Oooohh, yes!"
    storegirl "Your cock is filling me up!"
    pt "She look so sexy from this angle!"
    pt "And her pussy is so tight!"
    show cut r_store_sex_2 with dissolve 
    storegirl "Oh mister! Your cock feels so good!"
    storegirl "This feels amazing!"
    storegirl "Please go faster! Fasteeer!"
    p "If I go, I might-"
    storegirl "Me too! Let's cum together!"
    storegirl "I'm-"
    show cut r_store_sex_3 with cum1 
    show cut r_store_sex_3 with cum2 
    show cut r_store_sex_3 with cum3 
    storegirl "AaaAAAAAAAAAaaahhhh!"
    storegirl "I- uhf... I came too..."
    storegirl "This feels too good mister..."
    scene black with dissolve
    "You clean yourselves up and get out of the fitting room."
    $ renpy.end_replay()
    $ unlock_scene("r_store_sex")

    show cut r_store_clerk_4 with dissolve 
    storegirl "That sure was something! Thank you mister."
    storegirl "You know where to find me if you want to do this again."
    $ unlock_achievement("a_store_sex")
    scene black with dissolve
    pt "That was a very good surprise."
    pt "This Charisma thing is really paying off."
    pt "Well... time to get home then."
    $ pass_time(1)
    jump main_map   
    
label r_gym_sex:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)
    scene black with dissolve
    "You follow her into the back room."
    gymgirl "Let me just get the lube..."
    "She takes of her pants, put some lube in her butt, and points it to you."
    gymgirl "Come."
    
    image cut r_gym_sex_1 = Movie(play="cut r_gym_sex_1.webm")
    image cut r_gym_sex_2 = Movie(play="cut r_gym_sex_2.webm")
    image cut r_gym_sex_3 = Movie(play="cut r_gym_sex_3.webm")
    image cut r_gym_sex_5 = Movie(play="cut r_gym_sex_5.webm")

    show cut r_gym_sex_1 with dissolve
    gymgirl "Oooohh... AHhhh!"
    "You insert your dick in her tight, lubed up asshole."
    gymgirl "Ooooh it's too big! It's stretching me up!"
    gymgirl "Aah... Ouch..."
    p "Should I stop?"
    gymgirl "No, no! It hurts a bit but... Oohh... It also feels good..."
    show cut r_gym_sex_2 with dissolve
    "You feel her ass tightening as you move."
    pt "Fuck, this feels amazing!"
    gymgirl "Aahhm... Mhmm..."
    "She starts to moan louder."
    gymgirl "Now it feels... Hhmmmh..."
    gymgirl "Your cock... In my butt..."
    gymgirl "It feels so good!"
    show cut r_gym_sex_3 with dissolve
    "You grab her by her waist and keep thrusting."
    gymgirl "I can't believe... Mmhmm..."
    gymgirl "My butt feels so good!"
    "You feel her ass getting tighter and tighter."
    gymgirl "If you keep this up... Aaah..."
    gymgirl "I'll cum from my butt!"
    gymgirl "I'm..."
    p "I'm cumming!"
    show cut r_gym_sex_4 with cum1
    show cut r_gym_sex_4 with cum2
    show cut r_gym_sex_4 with cum3
    gymgirl "OooOOooOooohhh...."
    "Her legs start shaking as you cum deep inside her ass."
    gymgirl "I came... from my butt..."
    show cut r_gym_sex_5 with dissolve
    "Semen overflows from her asshole as you pull out your dick."
    gymgirl "This..."
    gymgirl "Anal sex is amazing..."    
    scene black with dissolve
    "You help her clean it up."    
    pt "That was a very good surprise."
    
    $ renpy.end_replay()
    $ unlock_scene("r_gym_sex")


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
    show bg at blurTransform

    show r gym_girl_talk with dissolve
    gymgirl "That was really something..."
    gymgirl "Let me know when you can practice together again."
    $ unlock_achievement("a_gym_sex")
    hide r with dissolve
    pt "Feels good to have high Charisma."
    pt "Time to get going."

    $ pass_time(1)
    jump main_map

label r_bar_sex:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)
    scene black with dissolve
    "You follow her to the bathrooms."
    
    image cut r_bar_sex_1 = Movie(play="cut r_bar_sex_1.webm")
    image cut r_bar_sex_2 = Movie(play="cut r_bar_sex_2.webm")
    "You go into an empty stall."
    bargirl "People might come, we've gotta do this quick."
    "You both undress and start fucking."
    show cut r_bar_sex_1 with dissolve
    bargirl "Ooooh... yes!"
    bargirl "Mmhmm, this feels good!"
    pt "Her pussy is tight!"
    pt "And the way she moves her hips..."
    pt "This feels amazing!"
    bargirl "Mhmm.... Ahh..."
    "You can tell she's holding back on her moaning."
    pt "You know what?"
    show cut r_bar_sex_2 with dissolve
    "You start moving faster and harder."
    bargirl "Oooohhh!! This... Mhhhmmm..."
    bargirl "I can't hold back like this..."
    bargirl "This feels too good!"
    bargirl "Your cock feels too good!"
    bargirl "Uhhmmm... Aaah..."
    bargirl "Y-yes, like this! Don't stop!"
    bargirl "I'm-"
    bargirl "I'm gonna cum!"
    show cut r_bar_sex_3 with cum1
    show cut r_bar_sex_3 with cum2
    show cut r_bar_sex_3 with cum3
    bargirl "Aaaaaaaahhhh!"
    bargirl "Y-you... you came too..."
    bargirl "T-this... was amazing..."
    bargirl "Thank you mister."
    scene black with dissolve
    "You help her to clean up and get dressed."
    show cut r_bargirl_win with dissolve
    bargirl "Hey, that was awesome!"
    bargirl "If you're in the mood again, you know where to find me!"
    bargirl "See you later, cool guy!"
    scene black with dissolve
    "After that you decide to go back to town."

    
    $ renpy.end_replay()
    $ unlock_scene("r_store_sex")
    
    $ unlock_achievement("a_bar_sex")
    if(timeOfDay=="night"):
        $ pass_time(1)
        jump main_map
    elif(timeOfDay=="midnight"):
        jump go_to_sleep

label r_shower_sex:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)

    
    image cut r_shower_sex_1 = Movie(play="cut r_shower_sex_1.webm")
    image cut r_shower_sex_2 = Movie(play="cut r_shower_sex_2.webm")

    scene black with dissolve
    show cut r_shower_sex_1 with dissolve
    showergirl "Hhhmmm... your cock feels so gooood!"                    
    showergirl "Ahhh... Mhmm...!"
    showergirl "I love that! Pound me harder!"
    showergirl "Ohhh... Ahhh...!"
    showergirl "This feels amazing!"
    show cut r_shower_sex_2 with dissolve
    pt "The way her tits move around when I thrust..."
    pt "It's so erotic!"
    showergirl "Ahhh... this feels so good..."
    showergirl "I might... I'm close to..."
    p "I'm close as well!"
    showergirl "So cum inside me! Let's cum together!!"
    showergirl "AAAAAHHHHHH!"
    show cut r_shower_sex_3 with cum1
    show cut r_shower_sex_3 with cum2
    show cut r_shower_sex_3 with cum3
    showergirl "You came all inside of me... this feels amazing..."
    showergirl "Oof... I'll need to take another shower..."
    scene black with dissolve
    "You clean yourselves up quickly"
    show cut r_shower_creep_3 with dissolve
    showergirl "I'm always here by the evening..."
    showergirl "So you know where to find me for the next round, handsome."
    scene black with dissolve
    pt "That was amazing!"    
    "You get out of the showers without anyone noticing."
    
    $ renpy.end_replay()
    $ unlock_scene("r_shower_sex")

    $ pass_time(1)
    jump sports_center

label r_pool_tj:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)

    scene black with dissolve
    "You go to the showers, making sure no one else follows you."
    "She takes off your clothes and gets on top of you."
    image cut r_pool_tj_1 = Movie(play="cut r_pool_tj_1.webm")
    image cut r_pool_tj_2 = Movie(play="cut r_pool_tj_2.webm")

    show cut r_pool_tj_1 with dissolve
    poolgirl "How do you like that ♥?"
    p "That feels really good!"
    poolgirl "Hihi, I'm sure it does!"
    poolgirl "With this big cock in between my legs..."
    poolgirl "Mhhmm, I get so wet!"
    show cut r_pool_tj_2 with dissolve                            
    poolgirl "How do you like this ♥?"
    p "This feels amazing!"
    p "I might cum any second now!"
    poolgirl "Go ahead, cum whenever you like!"
    poolgirl "I'll squeeze your dick until you cuuuuuum!"

    show cut r_pool_tj_3 with cum1
    show cut r_pool_tj_3 with cum2
    show cut r_pool_tj_4 with cum3
    
    poolgirl "Hihi, you came a lot!"
    poolgirl "And all over my swimsuit..."
    poolgirl "Lucky we're already in the shower!"

    scene black with dissolve

    "You clean yourselves up, and leave the showers."

    scene bg swimming_pool with dissolve
    
    show r pool_girl_talk with dissolve

    poolgirl "That was really fun ♥!"
    poolgirl "See, I'm here whenever you need to do this again."
    $ renpy.end_replay()
    $ unlock_scene("r_pool_tj")
    $ unlock_achievement("a_pool_sex")

    hide r with dissolve

    "She leaves, going back to the others."
    pt "That felt great!"
    scene black with dissolve
    "Eventually you leave the pool."       
    $ pass_time(1)
    jump sports_center    

label r_pool_sex:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)    

    scene black with dissolve
                            
    "You go to the showers, making sure no one else follows you."
    "She takes off your clothes and gets on top of you."

    image cut r_pool_sex_1 = Movie(play="cut r_pool_sex_1.webm")
    image cut r_pool_sex_2 = Movie(play="cut r_pool_sex_2.webm")

    show cut r_pool_sex_1 with dissolve                            
    poolgirl "Ooh, yeeeeesss!"
    poolgirl "Your cock feels goooooooood!"
    poolgirl "It's in really deeeeep!"
    p "You're so tight and wet!"
    poolgirl "Mhhhmm, this feels so good!"
    poolgirl "Harder! Harder!"
    poolgirl "Your cock feels too gooooood!"

    show cut r_pool_sex_2 with dissolve
    "Her ass jiggles around while you're fucking her."
    p "Your body is so hot!"
    poolgirl "Oh... I'm about to cum!"
    p "Me too!"
    poolgirl "Let's cum together!"
    poolgirl "Cum inside me! Please!"
    poolgirl "Let me feel you cummiiiiiiiiing!!!!"
    
    show cut r_pool_sex_3 with cum1
    show cut r_pool_sex_3 with cum2
    show cut r_pool_sex_3 with cum3
    
    poolgirl "Mhhhhhmmm..."
    poolgirl "This was amazing..."
    poolgirl "Ooof, I'm light headed..."
    
    scene black with dissolve

    "You clean yourselves up, and leave the showers."

    scene bg swimming_pool with dissolve
    show bg at blurTransform
    
    show r pool_girl_talk with dissolve

    poolgirl "That was reeeeeally good!"
    poolgirl "See, I'm here whenever you need to do this again."
    
    $ renpy.end_replay()
    $ unlock_scene("r_pool_sex")    
    $ unlock_achievement("a_pool_sex")

    hide r with dissolve

    "She leaves, going back to the others."
    pt "That felt great!"
    
    "Eventually you leave the pool."       
    $ pass_time(1)
    jump sports_center

label r_park_blow:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)

    scene black with dissolve
                            
    "You two go somewhere in between the bushes."
    "She gets to her knees and pulls down your pants."

    image cut r_park_blow_1 = Movie(play="cut r_park_blow_1.webm")
    image cut r_park_blow_2 = Movie(play="cut r_park_blow_2.webm")

    show cut r_park_blow_1 with dissolve
    "She instantly start deepthroating your cock."
    pt "Fuck! I wasn't expecting that!"
    pt "She's going all the way down!"
    parkgirl "Mmmh- *slrp* Uuhm...-"
    pt "Fuck, this feels too good!"
    pt "I can feel every part of her throat!"
    show cut r_park_blow_2 with dissolve
    parkgirl "Mhm... Aah- *slrp* *slurp*"
    pt "The sounds she's making... are so erotic!"
    parkgirl "Mmh- mhhhm-"
    pt "Hear moans are sending vibrations down my cock!"
    pt "I- I'm cumming!"
    
    show cut r_park_blow_3 with cum1
    show cut r_park_blow_3 with cum2
    show cut r_park_blow_3 with cum3
    
    parkgirl "Mmmmhhmmm!!!"
    parkgirl "T-this thastes sho ghood!"
    parkgirl "*gulp* *gulp*"
    "She's having trouble swallowing all your cum."                            
    scene black with dissolve
    "You clean yourselves up, and leave the area."

    
    $ renpy.end_replay()
    $ unlock_scene("r_park_blow")
    $ unlock_achievement("a_park_blow")

    if(timeOfDay=="morning"):
        scene bg park_day with dissolve
    elif(timeOfDay=="noon"):
        scene bg park_day with dissolve
    elif(timeOfDay=="evening"):
        scene bg park_evening with dissolve
    elif(timeOfDay=="night"):
        scene bg park_night with dissolve
    
    show bg at blurTransform
    show r park_girl_talk with dissolve

    parkgirl "That was tastier than I expected."
    parkgirl "Why don't you let me help you out next time too?"

    hide r with dissolve

    "She leaves, going back to the others."
    pt "That felt great!"

    "Eventually you go back to town."

    $ pass_time(1)
    jump main_map

label r_beach_tj:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)

    scene black with dissolve
    "You go to a tent further away from the beach."
    "She unzips your pants and puts it in between her huge tits."
    image cut r_beach_tj_1 = Movie(play="cut r_beach_tj_1.webm")
    image cut r_beach_tj_2 = Movie(play="cut r_beach_tj_2.webm")

    show cut r_beach_tj_1 with dissolve
    p "Wow, you boobs feel really good!"
    beachgirl "I'm glad you think that, handsome."
    beachgirl "I'm not really used to this..."
    beachgirl "But your cock makes me so wet!"
    show cut r_beach_tj_2 with dissolve                            
    beachgirl "How do you like this?"
    p "You're really great!"
    p "I might cum any second now!"
    beachgirl "Please do! Cum in my tits!"
    beachgirl "Cum all over me! Let me taste your cuuuuummmm!"

    show cut r_beach_tj_3 with cum1
    show cut r_beach_tj_3 with cum2
    show cut r_beach_tj_4 with cum3
    
    beachgirl "Wow, you came so much!"
    beachgirl "Your cock is really good, handsome."

    scene black with dissolve

    "You clean yourselves up, and leave the tent."
    
    $ renpy.end_replay()

    if(timeOfDay=="morning"):
        scene bg beach_day with dissolve
    elif(timeOfDay=="noon"):
        scene bg beach_day with dissolve
    elif(timeOfDay=="evening"):
        scene bg beach_evening with dissolve
    show bg at blurTransform

    show r beach_girl_talk with dissolve

    beachgirl "Thanks for the fun times, handsome."
    beachgirl "You know where to find me for another round."
    $ unlock_scene("r_beach_tj")
    $ unlock_achievement("a_beach_sex")

    hide r with dissolve

    "She leaves, going back to her friends."
    pt "Wow, who would guess that she would be this horny."
    
    "Eventually you go back to town."

    $ pass_time(1)
    jump main_map
    
label r_beach_sex:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)

    scene black with dissolve
                            
    "You go to a tent further away from the beach."
    "She takes off her bikini and bends over the table."

    image cut r_beach_sex_1 = Movie(play="cut r_beach_sex_1.webm")
    image cut r_beach_sex_2 = Movie(play="cut r_beach_sex_2.webm")

    show cut r_beach_sex_1 with dissolve                            
    beachgirl "Ooh, YES!"
    beachgirl "Right there, right there!"
    beachgirl "Mmmmnmm!"
    p "You like that?"
    beachgirl "YEEEESS!"
    beachgirl "Fuck me hard! Fuck me hard!"
    beachgirl "Oh god, I'm so wet!"

    show cut r_beach_sex_2 with dissolve
    "Her tits jiggle around with your movement."
    p "Your tits are amazing!"
    p "And your pussy is so tight!"
    beachgirl "Hmm... Your cock is so good!"
    p "If we keep this up I'll cum at any moment!"
    beachgirl "Me too!"
    beachgirl "Cum with me! Cum inside me!"
    beachgirl "Fill me with your cuuuuummmmm!!!"
    
    show cut r_beach_sex_3 with cum1
    show cut r_beach_sex_3 with cum2
    show cut r_beach_sex_3 with cum3
    
    beachgirl "Uhf.. uhf..."
    beachgirl "This was too good..."
    beachgirl "You're really great, handsome..."
    
    scene black with dissolve

    "You clean yourselves up, and leave the tent."
    
    $ renpy.end_replay()
    $ unlock_scene("r_beach_sex")
    $ unlock_achievement("a_beach_sex")

    if(timeOfDay=="morning"):
        scene bg beach_day with dissolve
    elif(timeOfDay=="noon"):
        scene bg beach_day with dissolve
    elif(timeOfDay=="evening"):
        scene bg beach_evening with dissolve
    
    show bg at blurTransform
    show r beach_girl_talk with dissolve

    beachgirl "Thanks for the fun times, handsome."
    beachgirl "You know where to find me for another round."
    

    hide r with dissolve

    "She leaves, going back to her friends."
    pt "Wow, who would guess that she would be this horny."
    "Eventually you go back to town."

    $ pass_time(1)
    jump main_map

label r_basket_sex:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)

    scene black with dissolve
                            
    "You two go to the storage room."
    "You get down and she sits on top of you."

    image cut r_basket_sex_1 = Movie(play="cut r_basket_sex_1.webm")
    image cut r_basket_sex_2 = Movie(play="cut r_basket_sex_2.webm")

    show cut r_basket_sex_1 with dissolve
    basketgirl "Oooohh... Your dick... Is filling me up!"
    basketgirl "Mhhhmmm..."
    pt "Her pussy feels amazing!"
    pt "And her ass looks so good from this angle!"
    show cut r_basket_sex_2 with dissolve
    basketgirl "Mhm... I can't stop moving my hips!"
    basketgirl "Your cock..."
    basketgirl "It feels to good!"
    basketgirl "I'm about to cum! Cum with me!"
    p "I'm cumming!"
    
    show cut r_basket_sex_3 with cum1
    show cut r_basket_sex_3 with cum2
    show cut r_basket_sex_3 with cum3
    
    basketgirl "Oooohhhhh..."
    basketgirl "This was... so much fun..."
    basketgirl "You are the best mister..."
    
    scene black with dissolve

    "You clean yourselves up, and leave the storage room."
    $ renpy.end_replay()
    $ unlock_scene("r_basket_sex")
    $ unlock_achievement("a_basket_sex")

    if(timeOfDay=="morning"):
        scene bg gym_day with dissolve
    elif(timeOfDay=="noon"):
        scene bg gym_day with dissolve
    elif(timeOfDay=="evening"):
        scene bg gym_evening with dissolve
    elif(timeOfDay=="night"):
        scene bg gym_night with dissolve
    
    show bg at blurTransform

    show r basket_girl_talk with dissolve

    basketgirl "That was really really fun!"
    basketgirl "Let's do this again some time!"

    hide r with dissolve

    "She leaves, going back to the others."
    pt "That felt great!"
    

    "Eventually you go back to town."
    $ pass_time(1)
    jump main_map

label r_mikan_hj:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)
    
    scene black with dissolve
    "[mikan.name] pulls out your dick."

    image cut r_mikan_hj_01 = Movie(play="cut r_mikan_hj_01.webm")
    image cut r_mikan_hj_02 = Movie(play="cut r_mikan_hj_02.webm")
    image cut r_mikan_hj_03 = Movie(play="cut r_mikan_hj_03.webm")
    image cut r_mikan_hj_04 = Movie(play="cut r_mikan_hj_04.webm")

    show cut r_mikan_hj_01 with dissolve
    mikan "Wow, yours is pretty big!"
    "She immediately starts stroking it."
    pt "Damn- She's good at this!"
    pt "Her soft hands sliding along my shaft..."
    pt "That feels good!"
    show cut r_mikan_hj_02 with dissolve
    mikan "Hehe, I can tell that you're getting harder!"
    mikan "Does my handjob feel good?"
    p "Yeah, it feels great!"
    mikan "I'm glad!"
    mikan "Hey, wanna see something cool?"
    p "Sure?"
    play sound s_clothes
    show cut r_mikan_hj_04 with dissolve
    "She slides up her top."
    mikan "Do you like my bra?"
    pt "Fuck- her breasts!"
    pt "They're small, but they look so good behind that fancy bra..."
    pt "I wanna touch them!"
    show cut r_mikan_hj_03 with dissolve
    mikan "Oh- You're getting more and more excited, right?"
    mikan "I can tell by how your cock reacts, hihi."
    "She picks up the pace."
    pt "Damn it- I'm almost about to cum!"
    mikan "You can shoot whenever you want to, y'know."
    mikan "I'll gladly receive it."
    p "Fuck- I'm gonna-"
    show cut r_mikan_hj_05 with cum1
    show cut r_mikan_hj_05 with cum2
    show cut r_mikan_hj_06 with cum3
    "Cum sprays over [mikan.name]'s face."
    mikan "Oh, I can feel it!"
    mikan "So warm..."
    show cut r_mikan_hj_07 with dissolve
    mikan "Hehe- that was nice, wasn't it?"
    mikan "I see you're still hard..."
    mikan "Can you go for another round?"
    p "Yeah, I can!"
    mikan "Hihi, I'm glad!"
    mikan "This time I'm gonna use my boobs!"
    "As she moves closer to you..."
    stop music
    play sound s_thud
    show cut r_mikan_hj_08 with vpunch
    mikan "Oh no! Someone's coming!"
    scene black with dissolve
    "[mikan.name] quickly wipes her face, fixes her clothes, and runs away."
    mikan "I'm sorry, let's continue another time!"
    pt "D-damn it- She left me here with my dick hanging!"
    pt "I don't wanna get found out too!"
    play sound s_clothes
    "You quickly fix your clothes, and manage not to be seen."
    pt "Damn it, this was crazy!"
    "After that, you leave the Shopping Mall."    
    $ renpy.end_replay()
    $ unlock_scene("r_mikan_hj")
    $ pass_time(1)
    jump main_map

label r_mikan_tj:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)
    scene black with dissolve
    "[mikan.name] pulls out your dick."


    image cut r_mikan_tj_01 = Movie(play="cut r_mikan_tj_01.webm")
    image cut r_mikan_tj_02 = Movie(play="cut r_mikan_tj_02.webm")
    image cut r_mikan_tj_03 = Movie(play="cut r_mikan_tj_03.webm")
    image cut r_mikan_tj_04 = Movie(play="cut r_mikan_tj_04.webm")
    image cut r_mikan_tj_05 = Movie(play="cut r_mikan_tj_05.webm")
    image cut r_mikan_tj_06 = Movie(play="cut r_mikan_tj_06.webm")

    show cut r_mikan_tj_01 with dissolve
    "She squeezes your cock between her petite breasts."
    mikan "Hmm... Maybe like this?"
    "You feel the softness of her breasts hugging your cock."
    pt "D-damn it, she's a bit clumsy but this is so hot!"
    mikan "I-I think I got it!"
    show cut r_mikan_tj_02 with dissolve
    "She brings her breasts together, sliding your cock through them."
    mikan "How about this?"
    mikan "Does that feel good?"
    p "Yeah, it does. You can move more though."
    mikan "Eh? More?"
    mikan "Hhmm... This is harder than I expected..."
    show cut r_mikan_tj_03 with dissolve
    "She starts massaging your cock in a different pattern."
    mikan "L-Like this?"
    p "Yeah- This feels good!"
    mikan "Hhhmm... this is hard to do..."
    mikan "[whisper]This would be easier if they were bigger..."
    p "What did you say?"
    show cut r_mikan_tj_04 with dissolve
    mikan "N-Nothing!"
    mikan "Are you about to cum already!?"
    p "Well- Not yet..."
    mikan "It doesn't feel good?"
    p "It does- I just need a little bit more..."
    p "...movement? I guess?"
    mikan "Hhhhmmm..."
    mikan "You know what?"
    p "What-?"
    show cut r_mikan_tj_05 with vpunch
    pt "F-Fuck!"
    "She immediately switches to a blowjob."
    p "Wait- T-that was too sudden!"
    pt "Damn it- Her blowjob feels amazing!"
    pt "I-if she continues moving like that-!"
    show cut r_mikan_tj_06 with dissolve
    pt "D-damn it, the way her breasts bounce as she moves..."
    pt "It's driving me over the edge!"
    pt "I can feel her working her tongue around my head-"
    pt "Fuck- Her blowjob is amazing!"
    mikan "*slrp* mHhhm! *slrp*"
    pt "D-Damn- the way she's moving-"
    pt "I'm gonna-!"
    show cut r_mikan_tj_07 with cum1
    show cut r_mikan_tj_07 with cum2
    show cut r_mikan_tj_07 with cum3
    mikan "Mhhhm-!"
    mikan "*slrp* *slrp*"
    pt "F-fuck- she's sucking everything in!"
    scene black with dissolve
    mikan "*gulp*"
    show cut r_mikan_tj_08 with dissolve
    mikan "Hehe, you came so much!"
    mikan "I like it [heartEmoji]"
    mikan "You're still hard right?"
    p "As you can see."
    mikan "Hehe... I guess we're ready for the real deal..."
    stop music
    play sound s_thud
    show cut r_mikan_tj_09 with vpunch
    "You hear someone coming."
    mikan "Oh no! Not again!"
    scene black with dissolve    
    play sound s_clothes
    "[mikan.name] quickly fixes her clothes, and runs away."
    mikan "Sooorrryyyyy~"
    "She runs away again."
    p "D-damnt it [mikan.name], don't leave me here!"
    play sound s_clothes
    "You quickly fix your clothes, and manage not to be seen."
    "After that, you leave the Shopping Mall."        
    $ renpy.end_replay()    
    $ unlock_scene("r_mikan_tj")
    $ pass_time(1)
    jump main_map

label r_mikan_sex:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)

    scene black with dissolve
    play sound s_clothes
    "[mikan.name] takes off some of her clothes, and leans against the wall."

    image cut r_mikan_sex_01 = Movie(play="cut r_mikan_sex_01.webm")
    image cut r_mikan_sex_02 = Movie(play="cut r_mikan_sex_02.webm")
    image cut r_mikan_sex_03 = Movie(play="cut r_mikan_sex_03.webm")
    image cut r_mikan_sex_04 = Movie(play="cut r_mikan_sex_04.webm")
    image cut r_mikan_sex_05 = Movie(play="cut r_mikan_sex_05.webm")

    show cut r_mikan_sex_prep with dissolve
    mikan "You're ready, right?"
    pt "Fuck it- She's so hot!"
    pt "I'm already hard..."
    p "Of course!"
    mikan "Then, come..."
    scene black with dissolve
    "You whip out your dick and insert inside [mikan.name]."
    show cut r_mikan_sex_01 with dissolve
    mikan "Mhm! Yes!"
    mikan "Mmmh- Just like that!"
    "Your cock slides inside [mikan.name]."
    pt "She's already soaking wet!"
    pt "Was she waiting for this this whole time?"
    mikan "Mmhm.. AaaAaah-!"
    mikan "Your cock feels so good, [p.name]-!"
    show cut r_mikan_sex_02 with dissolve
    "You keep thrusting."
    pt "This feels really good..."
    pt "And [mikan.name]'s body- she's so hot!"
    pt "Her small breasts jiggling with my every move..."
    pt "Fuck- this feels good!"
    mikan "Mmh- aaAaah..."
    mikan "G-go faster, [p.name]!"
    pt "How could I not!?"
    show cut r_mikan_sex_03 with dissolve
    "You pick up the pace."
    mikan "Oooh- Y-yes!"
    mikan "Mmhmmm~!"
    pt "Her pussy feels amazing!"
    pt "I can't stop moving!"
    mikan "Ooooh- Mmhm! T-This feels so good!"
    mikan "[p.name]'s cock-"
    mikan "Mmmhmm-!"
    show cut r_mikan_sex_04 with dissolve
    pt "Her ass from this angle looks amazing as well..."
    pt "Damn- She's so hot!"
    "You keep thrusting as hard as you can."
    "*splat* *splat* *splat*"
    show cut r_mikan_sex_05 with dissolve
    pt "She's soaking wet!"
    "Wet noises echo through the hallway."
    mikan "Mmh- AaaAaah- T-This is so good!"
    mikan "I-I can't hold on-"
    mikan "I'm almost-"
    p "I'm almost there too-"
    mikan "Mhhm-! D-Do it inside!"
    mikan "I want it inside!"
    show cut r_mikan_sex_06 with cum1
    show cut r_mikan_sex_06 with cum2
    show cut r_mikan_sex_06 with cum3
    mikan "Aaah- Mmmmhmmmm-!"
    mikan "O-Oh- T-that's so gooood~!"
    show cut r_mikan_sex_07 with dissolve
    mikan "Uhf- Mhhm..."
    mikan "I can feel it inside me..."
    mikan "That was amazing [heartEmoji]"
    scene black with dissolve
    "After a short rest, you and [mikan.name] get back on your clothes."
    show cut r_mikan_hall_2 with dissolve
    mikan "That was way better than what I was expecting~"
    mikan "If you wanna do this again..."
    mikan "You know where to find me, 'kay?"    
    scene black with dissolve
    "After leaving the hallways, you go your separate ways."
    "You leave the Shopping Mall."
    
    $ renpy.end_replay()
    $ unlock_scene("r_mikan_sex")
    $ unlock_achievement("a_r_mikan_sex")
    $ pass_time(1)
    jump main_map


label r_mikan_beach:
    stop music fadeout 4.0
    scene black with dissolve
    "As you walk on the beach, you hear a voice calling your name."
    mikan_u "[p.name]!"
    pt "That voice..."
    play music m_calm_2
    show cut beach_mikan_01 with dissolve
    mikan "Hi theree~!"
    pt "It's [mikan.name]!"
    p "Oh- Hey [mikan.name]!"
    scene black with dissolve
    "She walks towards you."
    show cut beach_mikan_02 with dissolve
    mikan "I wasn't expecting to see you here~"
    "She says in a cheerful tone."
    p "Well, same."
    mikan "Hehe, now today's gonna be even more fun!"
    pt "She's so upbeat."
    pt "I guess she's really having fun."
    p "So, do you come to the beach often, [mikan.name]?"
    mikan "Yes!"
    mikan "I love the beach!"
    mikan "Swimming on the ocean is so fun~!"
    mikan "I usually have some time off on fridays, so..."
    "As [mikan.name] talks, you take a closer look at her."    
    show cut beach_mikan_04 with dissolve
    pt "Her clothes are still wet... Was she swimming just now?"
    pt "Her wet shirt clinging to her skin like that..."
    pt "Why is that sexier than if she had no shirt?"    
    show cut beach_mikan_03 with dissolve
    pt "... it's not like it's covering much, anyway."
    pt "Her body is just..."
    "You start remembering your encounter in the Shopping Mall."
    pt "Fuck, I can't risk getting an erection right now-"
    play music m_sexy
    show cut beach_mikan_05 with dissolve
    mikan "[p.name]... Where are you looking at?"
    pt "Of couse she would notice."
    mikan "Could it be that you're thinking about naughty stuff?"
    "She says it in a suspicious tone."
    mikan "Because you know... There's this place that's hidden behind the rocks."
    mikan "If we go there, no one would notice [heartEmoji]"
    pt "She picked it up instantly."
    pt "She doesn't miss a beat, does she?"
    pt "What should I do?"
    
    menu:
        "Go with [mikan.name]":
            mikan "Hehe, we're gonna have so much {i}fun{/i}~"
            jump r_mikan_beach_sex
        "Refuse":
            p "Well, maybe not today..."
            p "Sorry."
            show cut beach_mikan_02 with dissolve
            mikan "Oh, that's okay~!"
            mikan "I'll go back to swimming then..."
            show cut beach_mikan_01 with dissolve
            mikan "See you any other dayyy~!"
            "She waves you goodbye and goes back into the water."
            scene black with dissolve
            pt "I guess there's not much else to do here."
            "You decide to go back to town."
            $ pass_time(1)
            jump main_map




label r_mikan_beach_sex:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)

    scene black with dissolve

    "You and [mikan.name] walk along the shore, until you find a secluded place between some rocks."

    
    image cut r_mikan_beach_sex_05 = Movie(play="cut r_mikan_beach_sex_05.webm")
    image cut r_mikan_beach_sex_06 = Movie(play="cut r_mikan_beach_sex_06.webm")
    image cut r_mikan_beach_sex_07 = Movie(play="cut r_mikan_beach_sex_07.webm")
    image cut r_mikan_beach_sex_08 = Movie(play="cut r_mikan_beach_sex_08.webm")
    image cut r_mikan_beach_sex_09 = Movie(play="cut r_mikan_beach_sex_09.webm")
    image cut r_mikan_beach_sex_10 = Movie(play="cut r_mikan_beach_sex_10.webm")
    image cut r_mikan_beach_sex_11 = Movie(play="cut r_mikan_beach_sex_11.webm")

    show cut r_mikan_beach_sex_01 with dissolve
    mikan "There, nobody will find us here!"
    p "That's what you said back there on the Shopping Mall."
    mikan "And it worked out just fine!"
    mikan "Come on, take your clothes off~"
    play sound s_clothes
    show cut r_mikan_beach_sex_02 with dissolve
    "[mikan.name] starts taking off her clothes."
    "Her wet shirt clings on her skin as she slides it off."
    pt "This is so sexy..."
    show cut r_mikan_beach_sex_03 with dissolve
    mikan "There."
    mikan "Why do you still have your pants on?"
    mikan "Take it out, I wanna do something~"
    mikan "Or are you just smitten by me?"
    "She teases you."
    pt "Come to think of it, she always took the lead back there..."
    pt "Time to show her what I've got."
    play sound s_thud
    show cut r_mikan_beach_sex_04 with vpunch
    "You lunge towards her."
    mikan "Oh- W-wait, what are you-"
    scene black with dissolve
    "You close in on [mikan.name], shifting her top up."
    show cut r_mikan_beach_sex_05 with dissolve
    mikan "Ummm... M-My breasts-!"
    mikan "W-what are you doing!?"
    p "I'm paying you back from that time in the mall."
    p "Just relax and enjoy."
    mikan "Mmhm-! O-Ok..."
    "You caress [mikan.name]'s breasts."
    pt "They're small, but soft..."
    pt "I can feel her nipples hardering under my hands."
    mikan "Mmmhmmm... T-this feels good..."
    show cut r_mikan_beach_sex_06 with dissolve
    "You remove your left hand, and focus on a single breast."
    pt "Her breasts look so hot from this angle..."
    "Her skin is still wet, making your hand slide more easily."
    mikan "Aah.. Mmhm-!"
    "[mikan.name] moans every time you reach for her nipple."
    p "Ohh, are you sensitive there?"
    mikan "Mmhmm- A-A little bit..."
    p "If you say that..."
    scene black with dissolve
    mikan "Ah- W-Wait-!"
    play sound s_thud
    show cut r_mikan_beach_sex_07 with vpunch
    "You reach with your moth towards her exposed nipple."
    mikan "Aaaaahhhh~!"
    "You feel a shiver going through her body."
    "You begin sucking hard on her right nipple."
    pt "It's still salty from the sea..."
    mikan "Aaah- Mmhmm-!"
    mikan "T-this... Mhmmmm~"
    mikan "I-I've never- AaaAAahh-!"
    "You can tell she's enjoying it."
    show cut r_mikan_beach_sex_08 with dissolve
    mikan "Aaah... [p.name]..."    
    "She begins to move her waist invonluntarely."
    mikan "I-I can't wait anymore-!"
    mikan "G-give it to me~!"
    
    scene black with dissolve
    "You slide her panties off, and press her against the rock wall."
    mikan "C-come... quick-!"
    show cut r_mikan_beach_sex_10 with dissolve
    "You slide your dick inside her and begin to fuck her hard."
    mikan "Mmmmmmhmm~ T-that's it~!"
    pt "She's so wet down there... and not just from swimming."
    pt "Juding by how easily I slid into her..."
    pt "She must be so fucking horny!"
    mikan "Aaahh- [p.name]..!"
    show cut r_mikan_beach_sex_09 with dissolve    
    mikan "Y-Your cock-!"
    mikan "Ah- I-It feels so good~!"
    mikan "Mmmhmmmm~!"
    "You can feel her pussy tightnening around your cock."
    p "She must be close..."
    show cut r_mikan_beach_sex_11 with dissolve
    "You pick up the pace once more, thrusting deeper and harder."
    mikan "Aaah-! T-that's...!"
    mikan "Mmmhmm-!"
    "She begins to moan louder, and you can feel liquid dripping from her pussy."
    pt "Her pussy feels so fucking good!"
    pt "I'm almost at my limit!"
    mikan "Aah- Mhhh-!"
    mikan "[p.name]- I'm almost- I'm-!"
    pt "I'm cumming too!"

    menu:
        "Cum Inside":
            
            "You finish with a hard, deep thrust"
            show cut r_mikan_beach_sex_12_in with cum1
            show cut r_mikan_beach_sex_12_in with cum2
            show cut r_mikan_beach_sex_12_in with cum3
            mikan "AaaaaAAAAAaaahhh~~!"
            "She screams her pleasure out."
            pt "F-fuck, that felt good!"
            show cut r_mikan_beach_sex_13 with dissolve
            mikan "Aah... Ahh~"
            mikan "Y-Your cummmm..."
            mikan "I-It's- aah..."
            mikan "... so hot..."
        
        "Cum Outside":    
            "Just a second before cumming, you pull out."        
            show cut r_mikan_beach_sex_12_out1 with cum1
            show cut r_mikan_beach_sex_12_out2 with cum2
            show cut r_mikan_beach_sex_12_out2 with cum3            
            mikan "AaaaaAAAAAaaahhh~~!"
            "She came just as you slid it out."
            "You spread your cum all over her tummy."
            show cut r_mikan_beach_sex_13 with dissolve
            mikan "Aah... Ahh~"
            mikan "Y-Your cummmm..."
            mikan "I-It's- aah..."
            mikan "... all over me..."
    


    scene black with dissolve
    p "Do you think anyone heard us?"
    p "Because you screamed pretty hard when you came."
    mikan "It just felt too good~!"
    p "We gotta leave this place, quick."

    $ renpy.end_replay()

    play sound s_clothes
    "You get back into your clothes, and return to the beach."
    show cut beach_mikan_05 with dissolve
    mikan "N-Next time you come to the beach..."
    mikan "Let's do this again, okay?"
    scene black with dissolve
    "After a while, you decide to return back to town."


    
    $ unlock_scene("r_mikan_beach_sex")
    $ pass_time(1)
    jump main_map

label r_shameless_exhib_sex:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)

    scene black with dissolve
    "You rip off the pasties covering her pussy."
    shameless "Ah- O-Ouch!" with vpunch
    shameless "Mmmhmm... That felt good..."
    "It came right out, wet from her juices."
    pt "She's such a pervert-"

    
    image cut r_shameless_exhib_sex_01 = Movie(play="cut r_shameless_exhib_sex_01.webm")
    image cut r_shameless_exhib_sex_02 = Movie(play="cut r_shameless_exhib_sex_02.webm")
    image cut r_shameless_exhib_sex_03 = Movie(play="cut r_shameless_exhib_sex_03.webm")
    image cut r_shameless_exhib_sex_04 = Movie(play="cut r_shameless_exhib_sex_04.webm")
    image cut r_shameless_exhib_sex_05 = Movie(play="cut r_shameless_exhib_sex_05.webm")
    image cut r_shameless_exhib_sex_06 = Movie(play="cut r_shameless_exhib_sex_06.webm")

    play sound s_thud
    show cut r_shameless_exhib_sex_03 with vpunch
    "You grab her from behind, and immediately begin fucking her."
    shameless "OOooohhh- YYeeeesss~~"
    shameless "It feels so goooooood~!"
    pt "Fuck, her pussy is dripping wet!"
    pt "I can feel its warmth embracing my cock!"
    show cut r_shameless_exhib_sex_01 with dissolve
    shameless "Ummmmm y-yeess, that what I was missing!"
    shameless "A good dick! Mmmhmmm-!"
    shameless "You're so big, cutie~ Aaahh-!"
    shameless "It's so gooooooddd~!"
    show cut r_shameless_exhib_sex_02 with dissolve
    "She moves her waist back and forth, in sync with your own thrusting."
    pt "She is so damn hot!"
    pt "And having sex like this, in the middle of the street..."
    pt "It's so erotic!"
    pt "I can't resist it anymore!"
    "You reach around her with your hands, towards her nipples."
    shameless "What are you-"
    show cut r_shameless_exhib_sex_04 with vpunch
    "You tear the remaining pasties from her nipples."
    shameless "aaaAaaaaahh-! Mmmhmm~!"
    shameless "F-fuck, I almost came [heartEmoji]"
    shameless "My nipples... I can feel the cold air brushing past them-!"
    shameless "Mmmhmmmm~ This is the best!"
    show cut r_shameless_exhib_sex_06 with dissolve    
    "You fuck her harder and deeper than before."
    "Her breasts bounce wildly around as you thrust."
    pt "Such an erotic pair of breasts..."
    pt "Her pink nipples look so damn sexy."
    pt "Fuck, I can't control myself anymore!"
    show cut r_shameless_exhib_sex_05 with dissolve
    "With every thrust, her pussy begins leaking more and more juices."
    shameless "Aaah- T-that-!"
    shameless "T-that's it! Mhmmmm-!"
    shameless "Your cock-! I-it's hitting-"
    shameless "It's hitting the best spot~ [heartEmoji]"
    shameless "Ooohhhh I'm gonna cum!"
    shameless "I'm gonna cum in the middle of the street-!"
    show cut r_shameless_exhib_sex_07 with cum1
    show cut r_shameless_exhib_sex_07 with cum2
    show cut r_shameless_exhib_sex_07 with cum3
    shameless "AaaAaAAAaaaahhhhhh~"
    "You can feel her legs shaking just as you shoot deep inside her."
    show cut r_shameless_exhib_sex_08 with dissolve
    shameless "Aaah... uuhff..."
    shameless "So good~"
    shameless "Y-You came inside..."
    shameless "That's even better [heartEmoji]"

    scene black with dissolve
    "You both clean yourselves up."

    
    show cut r_shameless_exhib_sex_prep with dissolve
    p "Do you think anyone noticed us?"
    shameless "Mhhhmmm... It would be so hot if they did [heartEmoji]"
    pt "She truly has no shame..."
    shameless "Let's do this again, okay?"
    shameless "You already know where to find me."

    scene black with dissolve


    "You two go your separate ways."
    p "It's already late..."
    p "Time to go home and get some sleep."
    
    $ renpy.end_replay()
    $ unlock_scene("r_shameless_exhib_sex")
    $ pass_time(1)
    jump go_to_sleep



label r_sex_shop_ona_hj:
    $ has_seen = has_seen_scene("r_sex_shop_ona_hj")
    $ start_replay()
    $ playIfNotPlaying(m_sexy)
    scene black with dissolve
    sexshopclerk "Come over here..."
    "You go behind the shop's counter."
    play sound s_clothes
    "She unzips your pants..."
    if(has_seen==False):
        sexshopclerk "Oh- WOW!"
        sexshopclerk "It really {i}is{/i} this big!"        
    else:
        sexshopclerk "There it is- your huge cock..."
    "After staring for a couple of seconds, she gets the onahole ready."
    
    image cut sex_shop_ona_hj_01 = Movie(play="cut sex_shop_ona_hj_01.webm")
    image cut sex_shop_ona_hj_02 = Movie(play="cut sex_shop_ona_hj_02.webm")
    image cut sex_shop_ona_hj_03 = Movie(play="cut sex_shop_ona_hj_03.webm")
    image cut sex_shop_ona_hj_04 = Movie(play="cut sex_shop_ona_hj_04.webm")
    image cut sex_shop_ona_hj_05 = Movie(play="cut sex_shop_ona_hj_05.webm")
    image cut sex_shop_ona_hj_06 = Movie(play="cut sex_shop_ona_hj_06.webm")
    
    show cut sex_shop_ona_hj_01 with dissolve
    sexshopclerk "There- How does it feel?"
    pt "Fuck- it feels good!"
    pt "The way she slides the onahole up and down my shaft..."
    p "It's... soft..."
    sexshopclerk "It is, right?"
    sexshopclerk "You gotta remember to lube it up properly, tho."
    p "Y-yes..."
    show cut sex_shop_ona_hj_02 with dissolve
    "She keeps staring at your cock."
    sexshopclerk "You're very lucky, you know that?"
    sexshopclerk "Such an amazing cock..."
    "*splat* *splat*"
    pt "D-damn it, it feels too good!"
    pt "And the way she moves..."
    pt "She knows what she's doing!"
    show cut sex_shop_ona_hj_03 with dissolve
    "You look to the side."
    pt "She's pretty hot though..."
    pt "I wonder how those breasts would feel like..."
    sexshopclerk "Oh, you're getting a reaction?"
    show cut sex_shop_ona_hj_02 with dissolve
    sexshopclerk "Could it be that you're staring at my boobs?"
    sexshopclerk "Fufu, that's cute."
    sexshopclerk "There..."
    play sound s_clothes
    show cut sex_shop_ona_hj_04 with dissolve
    sexshopclerk "D'you like them?"
    pt "Fuck- They're amazing!"
    pt "The way her nipples poke through the fishnet..."
    pt "I can't help to get even harder!"
    sexshopclerk "Oh- I can see you like them fufu."
    sexshopclerk "Let's pick up the speed, shall we?"
    show cut sex_shop_ona_hj_05 with dissolve
    "She starts moving harder and faster."
    pt "D-damn- That feels even better!"
    pt "The way she applies pressure with the onahole-"
    pt "Fuck- it feels almost like the real thing!"
    sexshopclerk "Ohh yes, that's it."
    sexshopclerk "I can feel your cock twitch through the toy."
    sexshopclerk "You must be getting there, right?"
    p "Y-yeah-"    
    show cut sex_shop_ona_hj_06 with dissolve
    sexshopclerk "Let's finish this then!"
    "She picks up the pace once more."
    sexshopclerk "Come on- I can tell you're on the edge!"
    sexshopclerk "Let's see this huge cock cum!"
    pt "Fuck- I can't help it!"
    p "I-I'm-"
    sexshopclerk "Go ahead and cum!"
    show cut sex_shop_ona_hj_07 with cum1
    show cut sex_shop_ona_hj_07 with cum2
    show cut sex_shop_ona_hj_07 with cum3
    pt "F-fuck, I came!"
    pt "Such intense orgasm..."
    sexshopclerk "Oh, you came a lot [heartEmoji]"
    sexshopclerk "How does the toy feel? Good?"
    p "Y-yeah- it felt amazing..."
    if(has_seen==False):
        sexshopclerk "Hmmm, now this one is dirty..."
        sexshopclerk "I think I'll keep this one to myself and give you another one."
    else:
        sexshopclerk "You can come back any time you want me to help you, 'kay?"

    p "O-Ok..."
    scene black with dissolve

    $ renpy.end_replay()
    $ unlock_scene("r_sex_shop_ona_hj")
    #$ unlock_achievement("a_r_sex_shop_ona_hj")