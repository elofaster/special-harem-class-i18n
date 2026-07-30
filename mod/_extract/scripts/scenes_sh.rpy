
label shy_beach_bj:

    $ start_replay()


    play music m_sexy
    scene black with dissolve

    "You and [sh.name] get out of the water, and find a quiet place between some old buildings."
        
    image cut shy_beach_bj_1 = Movie(play="cut shy_beach_bj_1.webm")
    image cut shy_beach_bj_2 = Movie(play="cut shy_beach_bj_2.webm")
    image cut shy_beach_bj_3 = Movie(play="cut shy_beach_bj_3.webm")
    image cut shy_beach_bj_4 = Movie(play="cut shy_beach_bj_4.webm")
    image cut shy_beach_bj_5 = Movie(play="cut shy_beach_bj_5.webm")
    image cut shy_beach_bj_7 = Movie(play="cut shy_beach_bj_7.webm")


    sh "Let's take your shorts out..."
    play sound s_clothes
    window hide
    show cut shy_beach_bj_1 with dissolve
    sh "You can't keep walking around with a boner like this!"
    sh "Everyone can see it!"
    p "S-sorry?"
    sh "T-that's not bad, actually..."
    show cut shy_beach_bj_2 with dissolve
    "She gently sucks the tip of your penis."
    sh "It's salty..."
    pt "Fuck! Her mouth is so warm..."
    pt "She's being gentle, but that's somehow making it feel better!"
    show cut shy_beach_bj_3 with dissolve
    sh "Mmhm!"
    pt "Fuck, she's starting to suck harder!"
    sh "Mh- *shllp* Thwat's- gwood?"
    sh "*shllp* *shllp*"
    "She's making lewd sounds!"
    show cut shy_beach_bj_4 with dissolve
    sh "Mh- *shllp* Ah- *shllp* *shllp*"
    pt "Fuck! S-she's going too fast!"
    p "[sh.name]... If you keep this up-"
    p "I'm gonna cum!"
    sh "*shllp* Dwo it!"
    show cut shy_beach_bj_5 with dissolve
    sh "Aaah!"
    sh "Do it!"
    sh "Cum all over me!"
    sh "I want to feel your cum!"

    show cut shy_beach_bj_6 with cum1
    show cut shy_beach_bj_6 with cum2
    show cut shy_beach_bj_7 with cum3
    
    sh "Mmmmmmhhhmmmm!"
    sh "That's good, isn't it?"
    p "Y-yeah, that was amazing!"
    sh "Hihi, I'm glad you liked it."
    sh "I'm glad I brought a towel too..."
    $add_desire("sh",15)

    scene black with dissolve
    "You clean yourselves up and return to the beach."
    "You, [sh.name] and [sp.name] spend the rest of the afternoon together."

    window hide
    $ renpy.end_replay()
    $ unlock_achievement( "a_sh_beach_bj")
    $ unlock_scene("shy_beach_bj")
    $ pass_time(1)
    jump main_map

label sh_library:
    $sceneAffection = 0
    play music m_calm_2
    p "Hey [sh.name]."
    show bg library with dissolve
    show bg at blurTransform
    show sh uniform f surprised with dissolve
    sh "Oh, h-hi [p.name]!"
    if(sh.affection==sceneAffection):
        p "Still studying?"
        show sh sad with dissolve
        sh "Yeah..."
        show sh neutral with dissolve
        sh "I can't really afford to get bad grades."
        p "I see..."
        p "Mind if I sit here?"
        show sh surprised with dissolve
        sh "O-Oh, not at all!"
        "You sit beside her."
        show sh c neutral with dissolve
        sh "You're here to study too?"
        menu:
            "Yes":
                p "Yes, there's some stuff that I need to review."
                show sh happy with dissolve
                sh "Then maybe we can study together!"
            "Not actually...":
                p "I should, but I'm actually just killing some time."
                show sh serious with dissolve
                sh "Studying is important! You shouldn't brush it off like that..."
                p "Maybe you're right..."
        p "So, what you're studying?"
        show sh sad with dissolve
        sh "Physics..."
        show sh serious with dissolve
        sh "I just can't get it right!"
        show sh sad with dissolve
        sh "And if I get bad grades Mom will get mad at me again..."
        pt "She's actually mentioned her mom before..."
        pt "Does she have a complex or something?"
        p "Parents can be a pain the ass sometimes..."
        play music m_tense_2
        show sh angry with dissolve
        sh "Tell me about it!"
        show sh serious with dissolve
        sh "She acts so high and mighty, but in the end she's just an old hag!"
        show sh angry with dissolve
        sh "And everyone think she's a saint, but I know everything that happens in that house!"  
        play sound s_thud      
        show sh angry with vpunch
        sh "AND IF SHE THINKS SHE CAN JUST CONTROL MY LIFE LIKE THAT-!"     
        stop music   
        show sh surprised with dissolve
        sh "Oh..."
        show sh blush with dissolve
        sh "..."        
        play music m_calm_2
        show sh sad with dissolve
        sh "Sorry... That wasn't supposed to come out like that..."
        pt "Looks like her relationship with her mother is really complicated."
        p "Hey, don't worry, we all gotta blow off some steam from time to time."
        p "No harm done."
        show sh neutral with dissolve
        sh "I think you're right..."
        show sh sad with dissolve
        sh "I'm just a bit tired, that's all."
        show sh neutral with dissolve
        sh "Maybe I should go home already..."

        pt "It's dark already, maybe she'd like company."
        menu:
            "Offer to walk her home":
                p "Well, if you're going now I can accompany you home."
                p "It's already dark, after all."
        show sh blush with dissolve
        sh "O-oh! Thanks!"
        show sh neutral with dissolve
        sh "But my home is actually really close to school."
        show sh blush with dissolve
        sh "Y-you don't need to worry about it."
        p "Well, if you say so..."

        scene black with dissolve
        "She packs her stuff and walks with you to the front gate."
        scene bg school_midnight with dissolve
        show bg at blurTransform
        show sh uniform f neutral with dissolve
        sh "I'll be going then!"
        show sh happy with dissolve
        sh "Thanks for the company!"
        show sh neutral with dissolve
        sh "See you tomorrow!"
        hide sh with dissolve
        $increase_affection("sh",1)
        "You and [sh.name] got closer!"
        pt "[sh.name] is such a cute girl."
        pt "But looks like she snaps when talking about her mother."
        pt "Gotta keep that in mind."
        pt "Well... time to go back home too."
        $pass_time(1)
        jump main_map
    elif(sh.affection>sceneAffection):
        jump sh_choice_library
    else:
        "You weren't really supposed to get here"
    
    jump hallway

label sh_running:
    scene cut sh_track_far with dissolve
    pt "Oh, someone's there!"
    pt "It's [sh.name]!"
    pt "What should I do?"
    menu:
        "Take a closer look":
            scene cut sh_track_closer with dissolve
            pt "[sh.name] seems really focused."
            pt "I can tell she's giving her all during training."
            pt "[sh.name]'s petite body looks really good with this uniform!"
            scene cut sh_track_ass with dissolve
            pt "Especially her cute small ass!"
            pt "Gotta thank whoever made those uniforms so short!"
            if(has_pic("pic sh_running") == False):
                pt "If I'm fast I can take a picture with my phone..."
                pt "Should I take a picture?"
                menu:
                    "Yes":
                        $unlock_pic("pic sh_running")
                        play sound s_pic                        
                        hide black
                        show black
                        show pic sh_running with pic_flash
                        pause
                        pt "Yes!"
                        pt "Looks like she didn't notice it."
                        pt "Now I need to act natural."
                    "No":
                        pt "Better not risk it."
            scene cut sh_track_far with dissolve
            if(sh.affection>=1):
                pt "Let's go talk to her."
                jump sh_running_talk
            else:
                pt "We don't actually know each other that well."
                pt "I probably shouldn't interrupt her."
                $pass_time(1)
                jump sports_center
        "Just talk to her" if sh.affection>=4:
            pt "Let's go talk to her."
            jump sh_running_talk
            
        "Go back":
            pt "I think I'm fine, actually."
            pt "I don't want her to notice me."
            jump sports_center

label sh_running_talk:
    $sceneAffection = 1
    scene bg track_day with dissolve
    p "Hey, [sh.name]!"
    show bg at blurTransform
    show sh running f surprised with dissolve
    sh "Oh, it's [p.name]!"
    if(sh.affection==sceneAffection):
        play music m_funky
        show sh blush with dissolve
        sh "W-what are you doing h-here?"
        p "I was just passing by, and remembered that [sp.name] said you do track here."
        show sh c blush with dissolve
        sh "O-oh... I see..."
        show sh neutral with dissolve
        sh "[sp.name] should be on the gymnasium if you're looking for her..."
        pt "She thinks I'm looking for [sp.name]?"
        p "But I was looking for you."
        show sh surprised with dissolve
        sh "Eeeh? Really?"
        p "Yeah, really."
        p "Is that a problem...?"
        show sh blush with dissolve
        sh "No, no, not at all!"
        show sh neutral with dissolve
        sh "It's just because..."
        show sh happy with dissolve
        sh "Well, no matter!"
        show sh neutral with dissolve
        sh "I was actually just about to take a break."
        scene black with dissolve
        play music m_calm_1
        "You two find a place to sit down."
        show bg track_day with dissolve
        p "You and [sp.name] seem like good friends."
        show bg at blurTransform
        show sh running c neutral with dissolve
        sh "Yes! We've known each other ever since we were little."
        show sh happy with dissolve
        sh "We were always together back then!"
        show sh serious with dissolve
        sh "She always dragged me into whatever she was up to!"
        show sh neutral with dissolve
        sh "I guess some of that enthusiasm ended rubbing on me eventually..."
        show sh happy with dissolve
        sh "Like with sports! I wouldn't be doing track if it wasn't for her."
        pt "So she does sports because of [sp.name] huh?"
        pt "It doesn't surprise me, I always see them doing stuff together."
        p "You still seem to be always together until now."
        show sh blush with dissolve
        sh "Well, I guess that hasn't changed that much..."
        show sh serious with dissolve
        sh "But now it's harder to keep up with her!"
        show sh sad with dissolve
        sh "She got so tall and beautiful, and I stayed like this..."
        pt "As I imagined, she seems self-conscious about her body."
        pt "Maybe I can cheer her up."
        menu:
            "Compliment her":
                p "Well, I think you're beautiful too."
                p "If that counts, anyway."
        show sh blush with dissolve
        sh "...!"
        play music m_happy
        show sh happy with dissolve
        sh "T-thanks!"
        pt "[sh.name] seems like a very sweet person, even if a bit insecure."
        pt "I'm really starting to like her..."
        scene black with dissolve
        "You spend the rest of the morning with [sh.name]"
        scene bg track_day with dissolve
        show bg at blurTransform
        show sh running c surprised with dissolve
        sh "Oh, it's almost time already!"
        p "Uh... seems I messed up your training..."
        show sh happy with dissolve
        sh "Don't worry! I'm actually very happy I got to spend some time with you."
        show sh serious with dissolve
        sh "But now I kinda need to change and get ready for class..."
        show sh f happy with dissolve
        sh "I'll be going then! See you later in class!"
        p "See ya!"
        hide sh with dissolve
        pt "Well, time for me to get ready too."
        scene black with dissolve
        "You go back to town."



        $increase_affection("sh",1)
        "You and [sh.name] got closer!"
        $pass_time(1)
        jump main_map
    elif(sh.affection>sceneAffection):
        jump sh_choice_running
    else:
        "You weren't really supposed to get here"
    
    jump sports_center

label sh_fastfood_talk:
    $sceneAffection = 2
    if(sh.affection==sceneAffection):
        stop music
        pt "Who's that person that's with her?"
        pt "Could [sh.name] have a sister?"
        show cut sh_mom_fastfood_2 with dissolve
        p "Hm, hi [sh.name]!"
        play music m_tense_2 
        show cut sh_mom_fastfood_3 with dissolve
        sh "[p.name]!"
        sh_mom_u "...?"
        show cut sh_mom_fastfood_4 with dissolve
        pt "Whoever she is, she's really hot!"
        pt "Look at the size of those boobs!"
        show cut sh_mom_fastfood_5 with dissolve
        pt "And the rest of her body follows suit."
        show cut sh_mom_fastfood_3 with dissolve
        sh_mom_u "So this is that classmate you were talking about, honey?"
        show cut sh_mom_fastfood_6 with dissolve
        sh_mom_u "He is very handsome indeed."
        show cut sh_mom_fastfood_6 with vpunch
        sh "MOM!!!"
        pt "Wait... 'Mom'?"
        p "That's your mother!?"
        sh_mom_u "I see you've got my eye for men."
        sh_mom_u "You should invite him to our house one of these days, I'm sure we'll-"
        play sound s_thud
        scene black with vpunch
        "Suddenly, [sh.name] grabs your hand and pulls you outside."
        
        play sound s_thud
        stop music  
        scene bg town_day
        show bg at blurTransform
        show sh casual c angry with vpunch
        sh "DON'T LISTEN TO A SINGLE WORD SHE SAYS!"
        p "Uuhh... ok?"
        p "I'm sorry, but I'm a bit confused here."
        play music m_tense_2
        show sh serious with dissolve
        sh "Well... that person is my mom."
        show sh angry with dissolve
        sh "And you shouldn't take anything she says seriously! She's an old hag!"
        pt "The last thing I would call her is an old hag..."
        p "I see... I remember you telling me you have problems with her..."
        p "But did we really need to get out of there running?"
        show sh serious with dissolve
        sh "Absolutely!"
        show sh angry with dissolve
        sh "If we stay there either she's gonna dislike you and prevent me from seeing you..."
        show sh sad with dissolve
        sh "Or she's gonna like you and take you away from me..."
        show sh serious with dissolve
        sh "And sincerely, I don't know which is worst!"
        p "Ok, I understand."
        show sh blush with dissolve
        stop music fadeout 4.0
        sh "..."
        sh "... sorry about that."
        p "Hey, no need to apologize. Everyone has their problems."
        p "And I can always just stay away from her, right?"
        pt "Even though I wouldn't mind getting close to that milf..."
        show sh serious with dissolve
        sh "Well... there's that but..."
        play music m_calm_1
        show sh blush with dissolve
        sh "I might have overreacted a little bit."
        show sh neutral with dissolve
        sh "I just don't wanna lose you to her..."
        p "Hey, you've got nothing to worry about."
        p "I'm here for you."
        show sh blush with dissolve
        sh "T-thanks! That really means a lot..."
        p "So why don't we go on a date next time?"
        show sh surprised with dissolve
        sh "...!"
        show sh blush with dissolve
        sh "Do you really mean that?"
        p "Of course!"
        p "We can pick somewhere where we won't bump into your mom."
        p "Does that work for you?"
        show sh happy with dissolve
        p "Yes! That's perfect!"
        pt "She's really got a really cute smile."
        p "It's decided then! I'll text you later once I figure somewhere we can go."
        sh "Ok!"
        scene black with dissolve
        "You spend the rest of the morning with [sh.name]."
        scene bg town_day with dissolve
        show bg at blurTransform
        show sh casual c neutral with dissolve
        sh "I have to get going then..."
        show sh f happy with dissolve
        sh "See you later [p.name]! I'm looking forward to our date!"
        scene black with dissolve
        pt "[sh.name] is really sweet."
        pt "She has the thing with her mother, but we can work around this."
        pt "Gotta find somewhere good for a date though..."
        $increase_affection("sh",1)
        "You and [sh.name] got closer!"
        $pass_time(1)
        jump main_map
    elif(sh.affection>sceneAffection):
        show cut sh_mom_fastfood_2 with dissolve
        p "Hi [sh.name]!"
        jump sh_choice_fastfood
    else:
        "You weren't really supposed to get here"
    
    jump shopping_district

label sh_send_nude_1:
    $start_replay()
    stop music
    scene black with dissolve
    "Before you fall asleep, your phone rings."
    pt "What could even be at this time?"
    pt "Seems like it's a message from [sh.name]..."
    pt "I wonder what it could be..."
    show cut sh_nude_1 with dissolve
    play music m_sexy
    pause
    pt "Oh, WOW!"    
    "Below the picture there's this message:"
    sh "Since we're going on a date soon..."
    sh "I figured you'd like to see something like this..."
    pt "She's right about that!"
    pt "I didn't think she would be this bold though..."
    pt "Her petite body is really hot!"
    pt "That pervert teacher will like to know about this."
    pt "But that's something for tomorrow."
    scene black with dissolve
    "You go back to sleep, now thinking about [sh.name]."
    pause 1
    $ renpy.end_replay()
    $ unlock_scene("sh_send_nude_1")
    $ unlock_achievement("a_sh_nude_1")
    $ unlock_pic("cut sh_nude_1")
    $ increase_affection("sh",1)
    
    jump awake_from_sleep

label sh_send_nude_2:
    $start_replay()
    stop music
    scene black with dissolve
    "Before you fall asleep, your phone rings."
    pt "What could even be at this time?"
    pt "Seems like it's a message from [sh.name]..."
    pt "I wonder what it could be..."
    show cut sh_nude_2 with dissolve
    play music m_sexy
    pause
    pt "Oh, WOW!"    
    "Below the picture there's this message:"
    sh "I took this one when I was training..."
    sh "I wasn't sure if I should've sent it back there..."
    sh "So here it is!"
    sh "I-I hope you like it!"
    pt "Of fucking course I like it!"
    pt "[sh.name]..."
    pt "She is definitely hornier than she looks!"
    scene black with dissolve
    "You go back to sleep, now thinking about [sh.name]."
    pause 1
    $ renpy.end_replay()
    $ unlock_scene("sh_send_nude_2")
    $ unlock_pic("cut sh_nude_2")
    $ increase_affection("sh",1)
    
    jump awake_from_sleep

label sh_send_nude_3:

    $start_replay()

    stop music
    scene black with dissolve
    "Before you fall asleep, your phone rings."
    pt "What could even be at this time?"
    pt "Seems like it's a message from [sh.name]..."
    pt "It is a video this time..."
    pt "I wonder what it could be."
    play music m_sexy
    image cut sh_nude_3 = Movie(play="cut sh_nude_3.webm")
    show cut sh_nude_3 with dissolve
    pause
    pt "Oh, WOW!"
    pt "She's masturbating!"
    "Below the video there's this message:"
    sh "I can't stop thinking about us!"
    sh "I really wanna do it next time!"
    sh "I can't control myself anymore"
    pt "Fuck!"
    pt "I guess there's no going back now."
    pt "Next time we'll go all the way!"    
    pt "Now to take care of this boner..."
    scene black with dissolve
    "You go back to sleep, now thinking about [sh.name]."
    pause 1
    $ renpy.end_replay()
    $ unlock_scene("sh_send_nude_3")
    $increase_affection("sh",1)    
    jump awake_from_sleep

label sh_send_nude_4:

    $start_replay()

    stop music
    scene black with dissolve
    "Before you fall asleep, your phone rings."
    pt "What could even be at this time?"
    pt "Seems like it's a message from [sh.name]..."
    pt "It is a video this time..."
    pt "I wonder what it could be."
    play music m_sexy
    image cut sh_nude_4 = Movie(play="cut sh_nude_4.webm")
    show cut sh_nude_4 with dissolve
    sh "I-I can't- Mmmhhmm!"
    sh "I-I can't stop myself!"
    sh "[p.name]... I want it so bad!"
    sh "I can't take it anymore!"
    sh "[p.name]... [p.name]'s cock..."
    sh "I-I want it now!"
    $add_desire("sh",-20)
    pt "Fuck! It's a video of her masturbating!"
    pt "And she's going hard at it!"
    pt "Fuck, [sh.name] is really into it."
    pt "Look at how fast she's going!"
    pt "[sh.name]..."
    pt "I gotta find time to fuck her one of these days."
    pt "In the meantime..."
    pt "Let's take care of this boner."
    scene black with dissolve
    "You go back to sleep, now thinking about [sh.name]."
    pause 1
    $ renpy.end_replay()
    $ unlock_scene("sh_send_nude_4")
    
    jump awake_from_sleep

label sh_swimming:
    $ has_seen = has_seen_scene("shy_beach_bj")

    show cut sh_swimming_1 with dissolve
    sh "I'm glad you stayed with me!"
    show cut sh_swimming_2 with dissolve
    sh "I swear, sometimes she forgets that I'm not as tall or as fit as she is."
    show cut sh_swimming_1 with dissolve
    sh "I can't really keep up with everything she sets her mind into."
    p "Well, but you were right, going that far is not exactly the safest thing to do."    
    show cut sh_swimming_2 with dissolve
    sh "I'm sure she can manage, this is not the craziest thing she's done, not by a long shot."
    p "You two really are good friends."
    show cut sh_swimming_1 with dissolve
    sh "Yeah, I don't know what I-"
    show cut sh_swimming_3 with dissolve
    sh "Wait... here comes a big one!"
    p "Big what-"
    scene black with vpunch
    stop music
    "*swoooooooshhh*"
    "A big wave suddenly crashed down over you two."
    show cut sh_swimming_4 with dissolve
    p "*glub* *glub* *glub*"
    scene bg beach_in_water with dissolve
    p "Uhhff!"
    p "That was a big one!"
    p "Wait... [sh.name]!!!"
    sh "...i'm ok *glub* I'm ok!"
    play music m_funky
    show cut sh_swimming_5 with dissolve
    sh "I'm here, I'm ok!"
    p "Oh, I'm glad...!"
    pt "Her bikini!"
    pt "The wave shifted her top!"
    show cut sh_swimming_6 with dissolve
    sh "Are you ok? Were you hurt?"
    p "Umm, no..."
    sh "Why are you suddenly blushing?"
    p "Umm, [sh.name]..."
    p "Your bikini."
    show cut sh_swimming_7 with dissolve
    sh "My..."
    stop music
    sh "..."
    play music m_funky
    if(has_seen == False):
        show cut sh_swimming_8 with vpunch
        sh "AAAAAAAAHHHHHHH!!!"
        sh "I was- and you were- you saw-"
        p "Well, I-"
        show cut sh_swimming_9 with dissolve
        sh "I'm sorry!"
        sh "Oh, this is so embarrassing..."
        p "No need to say sorry-"
    else:
        sh "Oohh- T-That's..."
        sh "That's a bit embarrassing..."
        show cut sh_swimming_9 with dissolve
        sh "F-Fixed it."
        pt "Oh-"
        pt "She's so cute!"


    if(sh.affection>=9):
        "[sh.name] looks at your crotch."
        pt "Crap, I have a boner."
        pt "She definitely noticed it."
        sh "Y-you've got a boner, right?"
        p "Y-yeah..."
        sh "There's not a lot of people around..."
        sh "D-do you want some help with that?"
        pt "Oh, she's into it!"
        pt "What should I say?"
        menu:
            "Sure!":
                p "Sure!"
                sh "Let's go somewhere more private..."
                jump shy_beach_bj

            "It's too risky":
                p "I don't know, it's too risky."
                sh "I-I think you're right."
                sh "Let's just pretend nothing happened, ok?"
                scene black with dissolve
                "Shortly after that, [sp.name] returned."
    else:
        sh "Let's pretend nothing happened, ok?"
        p "Well, if you say so..."
        sh "Ok! Nothing happened! Nothing embarrassing happened at all!"
        scene black with dissolve
        "Shortly after that, [sp.name] returned."
        pt "I think I've used up all my self-control to prevent that boner from happening..."
    scene bg beach_day
    show bg at blurTransform
    show sp bikini f neutral at leftish
    show sh bikini f blush at rightish
    with dissolve
    "You spend the rest of the day with [sp.name] and [sh.name] on the beach."
    scene black with dissolve
    "Eventually you go back to town."
    $pass_time(1)
    jump main_map

label sh_date:
    "Hm, going on a date will probably take the whole day..."
    "Where to go?"

    $ date_3_interrupt_note = ""
    if(has_seen_scene("sh_sp_interrupt_sex")):
        $ date_3_interrupt_note = "{color=#fa0}{b}(+ Amy)"
    elif(sh.affection>=9 and sp.affection>=9):
        $ date_3_interrupt_note = "{color=#fa0}{b}(!)"

    menu:
        "Picnic with [sh.name]" if(sh.affection>=4):
            jump sh_date_1
        "To the Aquarium with [sh.name]" if(sh.affection>=6):
            jump sh_date_2
        "To the Lighthouse with [sh.name] [date_3_interrupt_note]" if(sh.affection>=8):
            jump sh_date_3        
        "Call [sh.name] over" if(sh.affection>=9):
            $pass_time(3)
            jump sh_date_sex
        "Nevermind":
            jump my_room

label sh_date_1:
    $ went_date_sh = True
    $ sceneAffection = 4
    $ pass_time(3)
    stop music fadeout 4.0
    scene black with dissolve

    ##INITALIZE THE DATE TO CHECK FOR STEPS
    $ init_date_step("sh","1")


    $ set_date_step(0)
    if(has_seen_date_step()==False):
        $ see_date_step()
        pt "Maybe a picnic would be cool."
    else:
        pt "Maybe we could go for a picnic again."
    
    pt "Let's see what [sh.name] thinks about that."
    "You text [sh.name] suggesting a picnic in the Park."
    sh "That would be perfect!"
    sh "Let me see..."
    sh "I think I have everything for a picnic already!"
    sh "Should we meet at the park?"
    p "Okay, sure!"
    pt "I think she liked the idea."
    pt "Now, let's get ready..."
    "You get ready and head out."

    if(seen_date_tutorial==False):
        show bg date tutorial with dissolve
        pause
        $seen_date_tutorial = True
    
    $ start_date(25,50,80,"sh")
    play music m_calm_1
    scene bg town_day with dissolve

    pt "Hm, [sh.name] said she already has everything for the picnic."
    pt "But I feel bad not bringing anything myself."
    pt "I asked her on a date, but she ends up doing all the work?"
    pt "That doesn't sound right."
    pt "There's a grocery store nearby."
    pt "Should I go and buy something?"
    $ sh_date_buy_what = "nothing"
    menu:
        "Drinks [date_hint_5]":
            pt "Maybe I should buy some drinks."
            pt "I'm not sure what [sh.name] would like to eat anyway..."
            pt "Drinks are easier."
            scene black with dissolve
            "You buy some drinks at the grocery store."
            $sh_date_buy_what =  "drinks"
        "Snacks [date_hint_5]":
            pt "Maybe I should get some snacks."
            pt "It's always handy to have some in a picnic."
            scene black with dissolve
            "You buy some snacks at the grocery store."
            $sh_date_buy_what =  "snacks"
        "Nothing [date_hint_0]":
            pt "Well..."
            pt "She said she's already got everything..."
            pt "I don't know how she would feel if I showed up with more stuff."
            pt "Maybe it's better if I don't get anything." 
            scene black with dissolve
        
    play music m_street
    scene bg park_day with dissolve
    "You arrive at the park."
    "There's more people than I was expecting here."
    pt "I wonder if [sh.name] arrived already..."
    sh "[p.name]!"
    play music m_calm_2
    show bg at blurTransform
    show sh date f surprised with dissolve
    sh "Over here!"
    pt "There she is!"
    pt "Wow, she's really beautiful dressed like that."
    $ set_date_step(1)
    if(has_seen_date_step()==False):
        $ see_date_step()
        pt "I wasn't expecting this style!"
    p "Oh, hey [sh.name]!"
    p "I was wandering if you've already arrived."
    show sh c neutral with dissolve
    sh "I've just got here, actually."
    show sh serious with dissolve
    sh "I've been trying to find us a spot but it's so busy here today."
    p "I've noticed that too."
    p "I'm sure we'll find a good spot!"
    if(sh_date_buy_what!="nothing"):
        p "By the way, I brought some [sh_date_buy_what] too."
        show sh surprised with dissolve
        sh "Oh-"
        $ add_date_score(5)   
        show sh happy with dissolve
        sh "That's great!"
        show sh neutral with dissolve
        sh "Thanks for getting them."
        sh "I'm sure we'll make good use of it!"
    play music m_street
    scene black with dissolve
    "You and [sh.name] try to find a good spot, but the park is too crowded."
    scene bg park_crowded
    show sh date c serious
    with dissolve
    sh "That's no good..."
    show sh angry with dissolve
    sh "All the good spots are taken already!"
    p "I guess you're right..."
    pt "And there's nothing we can do about it."
    $ set_date_step(2)
    if(has_seen_date_step()==False):
        $ see_date_step()
        pt "Why did all these people came here today of all days?"
        p "That's a bummer..."
        p "And there's nowhere else we could go?"
        show sh neutral with dissolve
        sh "Well..."
        show sh serious with dissolve
        sh "I've heard that the back side of the park is a 'cool place'."
        show sh angry with dissolve
        sh "But that's coming from [sp.name], so you know how it is."
        show sh serious with dissolve
        sh "Maybe it's worth a shot?"
        p "We have nothing to lose, right?"
        p "Let's check it out."
        show sh neutral with dissolve
        sh "Ok!"
        scene black with dissolve
        "You walk a bit more until you reach the other side of the park."
        play music m_calm_2
        scene bg park_back with dissolve
        p "I guess this is the place."
        pt "It's way more wild than I expected."
        pt "Are we really allowed to be back here?"
        show bg at blurTransform
        show sh date c surprised at rightish with dissolve
        sh "Oh, so that's the spot!"
    else:
        p "It's just like last time..."
        show sh neutral with dissolve
        sh "Well..."
        sh "We could go to that place we went last time."
        p "The back of the park, right?"
        p "Yeah, that would be better."
        scene black with dissolve
        "You walk a bit more until you reach the other side of the park."
        play music m_calm_2
        scene bg park_back with dissolve
        p "That was the place, right?"
        pt "I still don't know if we're allowed to be here..."
        show bg at blurTransform
        show sh date c surprised at rightish with dissolve
        sh "Oh, there it is!"

    
    show sh neutral with dissolve
    sh "What do you think, [p.name]?"
    p "This spot..."
    menu:
        "Is beautiful [date_hint_5]":
            p "... is beautiful!"
            $add_date_score(5)
            show sh happy with dissolve
            sh "It is, isn't it?"
            show sh neutral with dissolve
            sh "I guess [sp.name] {i}does{/i} know what she's talking about."

        "Is perfect [date_hint_15]":
            p "... is perfect!"
            p "The quiet, the nature..."
            p "It's a perfect place for a picnic!"
            $add_date_score(15) 
            show sh happy with dissolve
            sh "So you think that too!"  
            show sh surprised with dissolve 
            sh "I was afraid that you'd not like it."
        "Will do [date_hint_minus_5]":
            p "... will have to do."
            p "It's better than the alternative, at least."
            $add_date_score(-5)   
            show sh sad with dissolve
            sh "Oh, I see..."
            sh "I guess you're right..."
            pt "Wait, what's that?"
            pt "Could it be that she liked this place?"
            pt "Fuck, if that's the case then I sounded like an ass."

    show sh happy with dissolve
    sh "Anyway, let's unpack everything!"
    scene black with dissolve
    "You help [sh.name] to set up the picnic."
    play music m_happy
    show cut sh_picnic_1 with dissolve
    pt "When [sh.name] said she's got everything, she really meant it."
    pt "She brought a little bit of everything."
    sh "I'm so happy we found a good place."
    $ set_date_step(3)
    if(has_seen_date_step()==False):
        $ see_date_step()
        sh "It's been ages since I've gone on a picnic!"
    else:
        sh "I've been wanting to come back here since last time."
    "She says that with a big smile on her face."
    pt "[sh.name] is so cute."
    pt "I guess the picnic wasn't such a bad idea after all, huh?"
    "You can faintly hear some of the noise from the main picnic area."
    p "It {i}is{/i} really quiet here."
    show cut sh_picnic_talk_surprised with dissolve
    sh "Hm? What do you mean?"
    p "Well..."
    menu:
        "Are we even allowed here? [date_hint_minus_5]":
            p "I wonder if we're even allowed here."
            sh "We should, right?"
            sh "There weren't any signs saying we {i}couldn't{/i} be here..."
            $add_date_score(-5)    
            show cut sh_picnic_talk_sad with dissolve
            sh "Or do you think we should go back?"
            p "Oh- No, that's not what I meant."
            pt "I guess she misunderstood me."
            p "I'm just a bit paranoid, that's all."
            p "The place is great! And I'm having a lot of fun."
            show cut sh_picnic_talk_surprised with dissolve
            sh "Hm, o-ok!"

        "It's nice that it's quiet [date_hint_10]":
            p "It's nice to be in a quieter place."
            p "It's relaxing."
            $add_date_score(10)
            show cut sh_picnic_talk_happy with dissolve
            sh "It is, isn't it?"
            show cut sh_picnic_talk_neutral with dissolve
            sh "To be fair, I thought the park would be more empty today."
            show cut sh_picnic_talk_happy with dissolve
            sh "I really like that it's just us two here!"
            p "Me too!"

 
    scene black with dissolve
    "You spend some time with [sh.name], talking and enjoying the picnic."
    show cut sh_picnic_talk_happy with dissolve
    pt "Maybe it's time to ask some questions."
    pt "What should we talk about?"
    menu:
        "School [date_hint_5]":
            p "So, how are you dealing with the whole course thing?"
            show  cut sh_picnic_talk_surprised with dissolve
            sh "The course?"
            $add_date_score(5)
            show cut sh_picnic_talk_neutral with dissolve
            sh "I think it's going all right."
            show cut sh_picnic_talk_sad with dissolve
            sh "I don't like having to study at night, but it is what it is."
            show cut sh_picnic_talk_neutral with dissolve
            sh "But it's still fun to hang out with [sp.name] and the other girls."
            show cut sh_picnic_talk_happy with dissolve
            sh "So I can't complain."            
            p "That reminds me."
            p "You usually stay until night studying in the library."
            p "But you said your home is near the school..."
            p "So why don't you borrow some books and study home?"
            show cut sh_picnic_talk_angry with dissolve
            sh "And have to deal with Mom in the evening? No thanks."
            p "Oh, so that's why."
            sh "Yeah."
            sh "At least in the library I can study in peace."
            show cut sh_picnic_talk_happy with dissolve
            sh "It's also really nice when you show up!"
            show cut sh_picnic_talk_neutral with dissolve
            sh "And that wouldn't happen if I went home, would it?"
            pt "Aww."
            pt "I should find her in the library more often then."
            pt "It also seems like she does it to avoid her mom."
            pt "[sh.name] {i}really{/i} has a problem with her mom."
        "Her mom [date_hint_minus_10]":
            p "So, how are things between you and your mother?"
            $add_date_score(-10)
            show cut sh_picnic_talk_angry with dissolve
            sh "Like they've always been."
            sh "She's still a hag that tries to control my life."
            sh "If I had told her about our date I'm sure she'd find a way of ruining it."
            sh "Why are you asking?"
            sh "What's so interesting about her?"
            pt "Ouch."
            pt "I should not have gone there."
            pt "I don't want to make her mad."
            p "W-well, you're always complaining about her."
            p "So I got kinda worried, you see..."
            show cut sh_picnic_talk_sad with dissolve
            sh "Hmm..."
            sh "I really don't wanna talk about it."
            p "S-sorry for asking!"
            show cut sh_picnic_talk_embarrassed with dissolve
            sh "I-It's ok."
        "Amy [date_hint_5]":
            p "So, how are things between you and [sp.name]?"
            $add_date_score(5)  
            show cut sh_picnic_talk_happy with dissolve
            sh "We're doing great!"
            show cut sh_picnic_talk_neutral with dissolve
            sh "I like that now we have an excuse to spend more time together."
            show cut sh_picnic_talk_sad with dissolve
            sh "We do meet in the Sports Center almost every day, but we barely spend time together there."
            show cut sh_picnic_talk_neutral with dissolve
            sh "But now with the course we're closer than even."
            show cut sh_picnic_talk_happy with dissolve
            sh "It almost feels like we're kids again."
            p "That's good to hear!"
        "About her [date_hint_10]":
            p "So, how are you doing?"
            p "What have you been up to?"
            show cut sh_picnic_talk_embarrassed with dissolve
            sh "M-me?"
            sh "Well..."
            show cut sh_picnic_talk_neutral with dissolve
            sh "I think I'm doing alright in school..."
            sh "I've been helping more often in the restaurant..."
            sh "And I've been hanging out with [sp.name] a lot too-"
            p "Yeah, but what about {i}you{/i}?"
            p "Like, have you done something fun lately? Something just for you?"
            show cut sh_picnic_talk_embarrassed with dissolve
            sh "Ooh..."
            sh "Well..."
            $add_date_score(10)
            show cut sh_picnic_talk_happy with dissolve
            sh "I went shopping this other day!"
            show cut sh_picnic_talk_neutral with dissolve
            sh "I've finally found a good excuse to buy this jacket."
            sh "I've been keeping an eye on it for quite some time now."
            show cut sh_picnic_talk_happy with dissolve
            sh "And I really needed an outfit for our date, so it was a good excuse!"
            pt "Come to think of it, [sh.name] really has a good sense of style."
            pt "Since we use uniforms in school I don't really notice it."
            pt "But she does look really good in those clothes!"
            p "It looks good on you!"
            sh "T-thanks!"

            
    scene black with dissolve
    "You spend some more time talking and munching on some snacks."
    pt "All seems to be going well!"
    show cut sh_picnic_talk_embarrassed with dissolve

    $ set_date_step(4)
    if(has_seen_date_step()==False):
        $ see_date_step()
        sh "So... There's something I wanted to ask you."
        show cut sh_picnic_talk_surprised with dissolve
        sh "W-what do you think of [sp.name]?"
        pt "Oh, I wasn't expecting that."
        pt "Though these two {i}are{/i} really close."
        pt "Either way."
    else:
        sh "I-I know we talked about this last time, but-"
        show cut sh_picnic_talk_surprised with dissolve
        sh "W-what do you think of [sp.name]?"
        sh "I mean-"
        sh "Did something change since last time?"
    
    pt "What I think about [sp.name]..."
    menu:
        "She's fun [date_hint_5]":
            p "Well, she's fun."
            p "She's very extroverted and energetic, so it's always fun to hang out with her."
            $add_date_score(5)   
            show cut sh_picnic_talk_happy with dissolve
            sh "She really is."
            show cut sh_picnic_talk_neutral with dissolve
            sh "She's very important to me."
            show cut sh_picnic_talk_happy with dissolve
            sh "So I'm glad you two get along!"
        "She's awesome [date_hint_minus_5]":
            p "She's awesome!"
            p "I can see why you're always close to her."
            p "She's so fun to hang out!"
            p "I really like her."
            p "We should hang out us three more often!"            
            $add_date_score(-5)
            show cut sh_picnic_talk_sad with dissolve
            sh "Oh... "
            sh "I see..."
            pt "Wait, what's with this reaction?"
            pt "Did I say something wrong?"
        "She's hot [date_hint_minus_10]":
            p "Well, she's hot!"
            stop music
            pause 2
            $add_date_score(-10)
            show cut sh_picnic_talk_sad with dissolve
            sh "So that's what you think..."
            pt "Fuck."
            pt "What was I thinking!?"
            p "I-I mean, what I wanted to say is-"
            show cut sh_picnic_talk_angry with dissolve
            sh "Let's just forget about it."


    scene black with dissolve
    "There's a moment of weird silence between you two."
    play music m_calm_2
    show cut sh_picnic_talk_embarrassed with dissolve
    sh "Do you mind if I ask you another weird question?"
    p "Sure. Ask away."
    $ set_date_step(5)
    if(has_seen_date_step()==False):
        $ see_date_step()
        sh "I-I know I'm repeating myself, but..."
    
    sh "What..."
    sh "What do you think about me?"
    pt "Wow, she's being quite straightforward here."
    pt "What do I think about her..."
    pt "That could mean a lot of different things."
    pt "Let's see..."
    menu:
        "You're beautiful [date_hint_10]":
            p "I think you're beautiful."
            $add_date_score(10)
            show cut sh_picnic_talk_blush with dissolve
            sh "O-oh!"
            sh "T-thanks!"
            show cut sh_picnic_talk_embarrassed with dissolve
            sh "I-I wasn't expecting you to be so bold."
            p "Well, the question was bold."
            p "And it's no secret that you're beautiful."
            p "I've told you that before."
            show cut sh_picnic_talk_blush with dissolve
            sh "Yeah, but now it's a bit different..."
            show cut sh_picnic_talk_happy with dissolve
            sh "Thanks!"
            show cut sh_picnic_talk_neutral with dissolve
            sh "Let's enjoy the rest of this picnic!"

        "You're hot [date_hint_15]":
            p "I think you're hot."
            show cut sh_picnic_talk_angry with dissolve
            sh "Come on, don't make fun of me."
            sh "I'm asking a serious question."
            p "But I wasn't joking."
            show cut sh_picnic_talk_surprised with dissolve
            sh "W-wait..."            
            $ add_date_score(15)
            show cut sh_picnic_talk_blush with vpunch
            sh "D-do you really think so!?"
            p "Yeah."
            p "What's so surprising about it?"
            show cut sh_picnic_talk_embarrassed with dissolve
            sh "It's just that..."
            sh "Well... people don't usually..."
            p "You do remember you've already sent a sexy pic to me, right?"
            show cut sh_picnic_talk_blush with dissolve
            sh "Y-yeah, but I didn't know what you thought of it!"
            show cut sh_picnic_talk_embarrassed with dissolve
            sh "I mean... I don't even know if you liked it..."
            p "I did."
            show cut sh_picnic_talk_blush with vpunch
            sh "...!"
            show cut sh_picnic_talk_embarrassed with dissolve
            sh "I-"
            sh "I'm glad."
            sh "W-why don't we just enjoy the rest of this picnic?"

        "You're cute [date_hint_minus_5]":
            p "I think you're cute."            
            $add_date_score(-5)
            show cut sh_picnic_talk_sad with dissolve
            sh "Cute, you say..."
            sh "Is that all?"
            p "I-"
            pt "What's with her expression?"
            pt "She didn't like that I called her cute?"
            sh "It's ok."
            sh "Forget about it."
            p "Y-you sure?"
            sh "Y-yes."
            sh "Let's just... enjoy the rest of our date."

    scene black with dissolve
    "You spend the rest of the afternoon together."
    "After some time, you pack your stuff and head out."
    scene bg park_evening with dissolve
    show bg at blurTransform
    show sh date c happy with dissolve
    sh "I had a lot of fun today!"
    show sh date c neutral with dissolve
    sh "I'm really glad I was able to go on a date with you, [p.name]."
    show sh date c blush with dissolve
    sh "W-what did you think of it?"
    menu:
        "I liked it [date_hint_10]":
            p "I liked it very much!"
            p "I've had a lot of fun too."
            $add_date_score(10)
            show sh date c happy with dissolve
            sh "That's great!"
            sh "I'm happy that you liked it too!"

        "It was amazing [date_hint_15]":
            p "It was amazing!"
            p "It's always good to spend time with you."
            p "And today was really really good."
            $ add_date_score(15) 
            show sh date c surprised with dissolve
            sh "D-do you really think so!?"
            sh "I-m..."
            show sh date c happy with dissolve
            sh "I'm glad!"
    
    $ end_date()


    if(date_score>=date_next):
        if(sh.affection<=sceneAffection):
            $increase_affection("sh", 1)
            
        p "So..."
        p "Should we go on another one?"
        show sh date c surprised with dissolve
        sh "W-what do you mean?"
        p "Another date, of course!"
        p "What else could it be?"
        show sh date c surprised with dissolve
        sh "Oh!"
        show sh date c happy with dissolve
        sh "Sure! I'd love to!"
        show sh date c neutral with dissolve
        sh "If it's with you, I'm sure it will be great!"
    else:
        p "So..."
        p "Where should our next date be?"
        show sh date c sad with dissolve
        sh "Hm..."
        show sh date c neutral with dissolve
        sh "Maybe we should come back here again?"
        show sh date c sad with dissolve
        sh "I don't know if I'm really ready to go somewhere..."
        pt "Damn. Seems like she didn't like our date."
        pt "Maybe we should try again next weekend."

        

    if(date_score>=date_sex):
        p "Also..."
        p "Were you thinking of going somewhere else today?"        
        show sh date c surprised with dissolve
        sh "I don't think so."  
        show sh date c neutral with dissolve
        sh "Why?"
        menu:
            "Invite her to your place":  
                p "Do you wanna go back to my place?"
                play music m_sexy
                show sh date c blush with dissolve
                sh "Y-your p-place?"
                sh "D-do you mean-"
                p "Yeah."
                show sh date c surprised with dissolve
                sh "S-sure!"
                show sh date c blush with dissolve
                sh "I-"
                show sh date c surprised with dissolve
                sh "I want it!"
                pt "Wow, she's really honest."
                p "That's great!"
                p "Let's get going then!"


                jump sh_date_sex
            "Nevermind":
                p "Actually, I just remembered that I have stuff to do today."
                p "Sorry."
                show sh surprised with dissolve
                sh "Oh, okay!"
    
    scene black with dissolve
    "You and [sh.name] go your separate ways."
    "You come back to your apartment."

    jump my_room

label sh_date_2:
    $ went_date_sh = True
    $ sceneAffection = 6
    $ pass_time(3)
    stop music fadeout 4.0
    scene black with dissolve

    ##INITALIZE THE DATE TO CHECK FOR STEPS
    $ init_date_step("sh","2")


    "You text [sh.name] asking if she wants to go to the Aquarium."
    sh "Oh, the Aquarium!"
    $ set_date_step(0)
    if(has_seen_date_step()==False):
        $ see_date_step()
        sh "I don't go there ever since I was a kid!"
        sh "I'd love to go with you!"
    else:
        sh "I'd love to go there again!"
    "You get yourself ready and head out."
    
    $ start_date(15,60,80,"sh")

    play music m_street
    scene bg aquarium_day with dissolve
    $ set_date_step(1)
    if(has_seen_date_step()==False):
        $ see_date_step()
        pt "So that's the Aquarium, huh?"
        pt "They have some funny mascots."
    else:
        pt "There's the Aquarium."
    pt "I wonder if [sh.name] is already here."
    sh "[p.name]!"
    pt "Oh, there she is."
    play music m_calm_2
    show bg at blurTransform
    show sh date f happy with dissolve
    sh "Hey, [p.name]!"
    p "Hey there!"
    pt "[sh.name] is all dressed up, like last time."
    pt "Should I say something?"
    menu:
        "You're pretty [date_hint_10]":
            p "Wow, you're so pretty today!"
            p "Even more than last time."
            $add_date_score(10)
            show sh c happy with dissolve
            sh "Thanks!"
            sh "I tried my best today."
            sh "I'm happy you noticed!"
        "You're hot [date_hint_15]":
            p "WOW."
            p "You're quite hot today."
            $add_date_score(15) 
            show sh c blush with dissolve
            sh "Y-you shouldn't go saying that in public y-you know?"
            sh "I mean... thanks."
            show sh happy with dissolve
            sh "I'm glad you think so."

        "Say nothing [date_hint_minus_5]":
            "You don't say anything."
            show sh c neutral with dissolve
            sh "Hmmm..."
            $add_date_score(-5)
            show sh c serious with dissolve
            sh "No reaction?"
            p "What do you mean?"
            show sh c surprised with dissolve
            sh "N-Nothing, just thinking out loud."

    p "So, the Aquarium."
    p "You said you went here as a child?"
    show sh happy with dissolve
    sh "Yes!"
    show sh neutral with dissolve
    sh "Though it seems they changed some stuff since I was younger."
    show sh happy with dissolve
    sh "Their mascot used to be a dolphin!"
    show sh neutral with dissolve
    sh "I'm surprised you suggested this place."
    show sh surprised with dissolve
    sh "I didn't think you'd like places like this."
    pt "Well..."
    pt "It {i}is{/i} a bit awkward as a date."
    "You notice some families and younger teens around the place."
    "There are couples too, but not a lot."
    pt "To be fair, this is one of the places that Claire suggested."
    pt "It's a bit weird being surrounded by families and such."
    pt "But it's still a wholesome date though."
    show sh neutral with dissolve
    sh "[p.name]?"
    p "Oh!"
    p "Well..."
    menu:

        "A friend suggested it to me [date_hint_0]":
            p "Actually, it's a friend of mine who suggested it."
            p "I don't know why, but I had the feeling that you'd like it."
            show sh surprised with dissolve
            sh "I see."
            show sh neutral with dissolve
            sh "So it was a suggestion from a friend."
            show sh happy with dissolve
            sh "But I'm sure you'll like it!"
            sh "The aquarium is so pretty!"

        "Aquariums are interesting [date_hint_15]":
            p "I actually think aquariums are pretty interesting."
            p "It's fun to see all those different types of fish and other weird sea creatures."
            $add_date_score(15)    
            show sh happy with dissolve
            sh "I think the same!"
            show sh neutral with dissolve
            sh "When I was a kid I only thought it was pretty, but now that I'm older I find it very interesting too."
            show sh happy with dissolve
            sh "Though there's still a part of me that just wants to see the pretty fishies!"

        "Not the best place for a date, but... [date_hint_minus_5]":
            p "Well, I know it's not the {i}best{/i} place for a date..."
            p "But a friend of mine told me about this place, and I thought it was interesting enough."
            $add_date_score(-5)
            show sh serious with dissolve
            sh "Well, I think it {i}is{/i} a good place for a date."
            show sh neutral with dissolve
            sh "You'll like it, I'm sure!"

    show sh surprised with dissolve
    sh "So, should we get inside?"
    p "Sure!"
    scene black with dissolve
    "You two go inside the building."
    show bg aquarium_inside with dissolve
    pt "Oh yeah, we need to get tickets."
    pt "Thankfully there's no line."
    show bg at blurTransform
    show sh date c happy at rightish with dissolve
    sh "Let's get our tickets!"
    pt "Hm... Since this is a date, maybe I should pay for hers?"
    menu:
        "Pay for her [date_hint_minus_5]":
            p "Hey, let me pay for yours."
            $add_date_score(-5) 
            show sh serious with dissolve
            sh "No."
            pause
            show sh surprised with dissolve
            sh "I can pay for myself, don't worry."            
            show sh neutral with dissolve 
            sh "It's only fair if we pay for our parts, right?"
            pt "She's right."
            pt "I guess she doesn't really like the idea of me paying for her."
            pt "Gotta keep this in mind."
        "Don't pay for her [date_hint_0]":
            pt "Let's just leave it at that."
            pt "I don't think [sh.name] is the type of girl that would like me paying for her stuff."

    scene black with dissolve
    "You both buy your tickets."

    scene bg aquarium with dissolve
    show bg at blurTransform
    show sh date c happy with dissolve
    sh "Let's get inside!"
    scene black with dissolve
    "You and [sh.name] enter the exhibition room."
    show cut sh_aquarium_1_happy with dissolve
    sh "Oh, I've always loved this exhibit!"
    show cut sh_aquarium_1_smile with dissolve
    sh "I used to love how colorful the coral and the algae were."
    sh "I'm glad it hasn't changed."
    show cut sh_aquarium_1 with dissolve
    "[sh.name] takes a moment to admire the tank."
    scene bg aquarium_tank with dissolve
    pt "It is indeed a beautiful exhibit."
    pt "There are a bunch of different types of fish swimming about."
    pt "I can see why kid [sh.name] would like this one."
    show cut sh_aquarium_1 with dissolve
    "[sh.name] stays silent for a moment."
    pt "Seems like she's entranced."
    pt "Should I say something?"
    menu:
        "Wait a bit more [date_hint_10]":
            pt "I feel like this is important."
            pt "Maybe I should wait a bit more."
            scene black with dissolve
            show cut sh_aquarium_1 with dissolve
            pt "..."
            scene black with dissolve
            show cut sh_aquarium_1 with dissolve
            pt "...."
            scene black with dissolve
            show cut sh_aquarium_1 with dissolve
            pt "....."
            pt "She's really taking her time, huh?"
            $add_date_score(10)
            show cut sh_aquarium_1_smile with dissolve
            "She turns back to you with a smile."
            sh "Sorry, I lost myself there for a bit."

        "Call her name [date_hint_minus_5]":
            p "[sh.name]?"
            show cut sh_aquarium_1_surprised with dissolve
            $add_date_score(-5)  
            sh "Oh!"
            sh "Sorry! I guess I lost myself there."

    p "Hey, it's ok."
    p "I mean, the exhibit is really beautiful."
    show cut sh_aquarium_1_happy with dissolve
    sh "It really is."
    show cut sh_aquarium_1_smile with dissolve
    sh "It reminds me a lot of how things were back in the day."
   
    $ set_date_step(2)
    if(has_seen_date_step()==False):
        $ see_date_step()
        stop music
        show cut sh_aquarium_1_happy with dissolve
        sh "Come to think of it, I think it was one of the last times we went out as a family."
        pt "Wait, last time?"
        pt "D-did something happen?"
        pt "Come to think of it, she always talks about her mother, but she never mentions her father."
        pt "D-did he die!?"
        pt "And how can she say this with a smile like that?"
        p "Wait..."
        p "What do you mean?"
        show cut sh_aquarium_1_surprised with dissolve
        sh "Oh!"
        sh "I guess I never told you that."
        sh "My parents are divorced."
        play music m_calm_1
        pt "Okay, that's way less tragic than I thought."
        p "Hm, no, you didn't tell me."
        p "The way you said made me imagine something else."
        p "I should have realized it wasn't anything tragic by the way you said it."
        show cut sh_aquarium_1_smile with dissolve
        sh "Haha, I guess I scared you for a second."
        show cut sh_aquarium_1_surprised with dissolve
        sh "Mom and Dad divorced when I was still really young."
        sh "I stayed with Mom here, but Dad went to work overseas."
        show cut sh_aquarium_1_smile with dissolve
        sh "We don't see each other that often, but I guess I'm used to it."
        pt "Well, that answers some questions."
        pt "I'm still really surprised how easily she can talk about that."
        pt "This is a heavy subject for a lot of people, and she explains it all with a smile."
        pt "That's actually pretty badass of her, in a certain way."
        pt "That got me curious though."
    else:
        stop music fadeout 4.0
        p "You mean when you parents were together?"
        sh "Yeah."
        sh "That was before they divorced, and before Dad went to work overseas."        
        play music m_calm_1
        show cut sh_aquarium_1_surprised with dissolve
        sh "Oh! S-sorry to bring that up again."
        p "Hey, don't worry about it."
        p "We can talk about that if you want."
        pt "It's good to know about her family."



    pt "Should I ask about it?"
    menu:
        "Ask about her mother [date_hint_minus_5]":
            p "Is this why you don't like your mother?"
            $ add_date_score(-5)  
            show cut sh_aquarium_1_angry with dissolve
            sh "Do we really need to talk about her?"
            sh "And no, that's not why I dislike her."
            sh "I mean, when I was younger I didn't really understand what a divorce meant, so I never really blamed her."
            sh "And today I can see it was the best for them."
            sh "I may not {i}approve{/i} of her..."
            sh "But I can't deny she's happier as she is today."
        "Ask about her father [date_hint_5]":
            p "Here's something I don't understand."
            p "You always mention you mother, but you never say anything about your father."
            show cut sh_aquarium_1_surprised with dissolve
            sh "Well, there isn't too much to say, really."
            sh "It's very rare that we see each other, so we aren't really close."
            $ add_date_score(5)
            show cut sh_aquarium_1_smile with dissolve
            sh "I missed him more when I was younger, but I guess I've grown out of it."
            sh "He still sends me gifts on my birthday though, and I think it's cute."
            p "Well, that's good, I guess?"
        "Ask about herself [date_hint_15]":
            p "But how do you feel about it?"
            p "I mean, this is some heavy stuff for a lot of people."
            p "Seeing you say all that with a smile kinda got me worried for you."
            show cut sh_aquarium_1_surprised with dissolve
            sh "Oh!"
            $ add_date_score(15)
            show cut sh_aquarium_1_smile with dissolve
            sh "I really am ok!"
            sh "It's kinda funny seeing you all worried like that."
            p "I mean- really?"
            show cut sh_aquarium_1_happy with dissolve
            sh "Yeah, I mean it."
            show cut sh_aquarium_1_surprised with dissolve
            sh "I don't really miss Dad."
            show cut sh_aquarium_1_angry with dissolve
            sh "And Mom is... well, Mom."
            sh "I don't think their marriage would last much more, anyway."
            show cut sh_aquarium_1_surprised with dissolve
            sh "I used to feel a bit bad about it when I was younger, but I think I just grew out of it."
            show cut sh_aquarium_1_happy with dissolve
            sh "I mean, they're both quite happy today."
            sh "So I have no reason to be bummed out."

    p "I thought you'd be mad at your father for leaving you guys here."
    show cut sh_aquarium_1_surprised with dissolve
    sh "I guess I just don't see it that way."
    sh "I mean, Mom also went to live her own life, so it's only fair if he did too, right?"
    sh "It just happened that his job took him overseas."
    sh "And it's not like he just disappeared. We still talk on the phone, and we see each other when he's in the country."
    p "That's very mature of you."
    show cut sh_aquarium_1_smile with dissolve
    sh "I don't know if it really {i}is{/i} mature though, haha."
    sh "For me it's just how things are."
    stop music
    show cut sh_aquarium_1_surprised with dissolve
    sh "Actually, now that I think about it."
    sh "There {i}is{/i} one thing that I blame him for."
    p "What is it then?"
    play music m_funky
    play sound s_thud
    show cut sh_aquarium_1_angry with vpunch
    sh "HE SHOULD HAVE BEEN TALLER!"
    play sound s_thud
    show cut sh_aquarium_1_angry with vpunch
    sh "I'M ONLY SO SHORT BECAUSE OF HIM!"
    play sound s_thud
    show cut sh_aquarium_1_angry with vpunch
    sh "IF HE WEREN'T SUCH A SHORT STACK I WOULDN'T END UP LIKE THIS!"
    p "Pffffttt...!"
    "You burst out laughing." with vpunch
    sh "What's so funny about it?"
    p "Sorry, sorry-"
    p "It's just that I wasn't expecting that!"
    sh "Hmpf."
    pt "I guess this answers all my worries."
    pt "She looks really cute when she's angry though."
    pt "But I don't think I should bring that up right now."
    scene black with dissolve
    play music m_calm_2
    show cut sh_aquarium_2 with dissolve
    "You and [sh.name] spend the rest of the day in the Aquarium."
    scene black with dissolve
    "[sh.name] enters the gift shop as you were leaving."
    show bg aquarium_gift with dissolve
    show sh date c happy at leftish with dissolve
    sh "Just a second, I want to get something from the gift shop."
    hide sh with dissolve
    "She spends some time looking at all the little trinkets they sell here."
    "After some time, she comes back to you."
    show sh date f surprised with dissolve
    sh "[p.name]! What do you think?"
    show sh c with dissolve
    sh "I'm torn between those two."
    play music m_funky
    scene bg aquarium_penguins with dissolve
    "She points you to two penguin toys."
    sh "Which one do you prefer?"
    pt "Those two are pretty funny."
    pt "Now, let's see.."
    pt "Which one should I suggest?"
    menu:
        "The green one [date_hint_5]":
            $sh_date_penguin = "cool"
            p "I like the green one."
            p "He's cool."
            $add_date_score(10)
        "The pink one [date_hint_10]":
            $sh_date_penguin = "cute"
            p "I like the pink one."
            p "She's cute."
            $add_date_score(10)   
    
    scene bg aquarium_gift
    show sh date c happy at leftish
    with dissolve
    sh "Okay then, I'll take this one!" 
    sh "Now I'll have something to remind me of today!"
    play music m_calm_1
    scene black with dissolve
    "With her souvenir in hand, you both leave the Aquarium."
    scene bg aquarium_evening with dissolve
    show bg at blurTransform
    show sh date c surprised with dissolve
    sh "Oh, it's already this late!"
    show sh sad with dissolve
    sh "I guess our date is coming to an end..."
    p "Hey, we can always go on another date later."
    show sh happy with dissolve
    sh "I guess you're right."
    show sh neutral with dissolve
    sh "I'm just a bit sad that it ended already."
    show sh blush with dissolve
    "[sh.name] shuffles around, close to you."
    sh "..."
    show sh surprised with dissolve
    sh "...!"
    show sh blush with dissolve
    sh "..."
    pt "Seems like she's expecting something."
    pt "S-should I go for a kiss?"
    menu:
        "Yes [date_hint_15]":
            "You approach [sh.name], looking into her eyes."            
            show sh surprised with dissolve
            sh "O-oh!"
            sh "O-ok!"
            $add_date_score(15) 
            show sh kiss with dissolve
            "She also goes in a for a kiss."
            scene black with dissolve
            "You share a quick, gentle kiss."
            pt "[sh.name]'s lips are so soft..."
            scene bg aquarium_evening
            show sh date c kiss 
            with dissolve
            show sh blush with dissolve
            sh "T-thanks for everything!"

        "No [date_hint_minus_5]":
            pt "I don't think I should do it."
            $add_date_score(-5)
            show sh sad with dissolve
            "[sh.name] seems bothered by it."
    
    show sh neutral with dissolve
    sh "Today was really great."
    show sh happy with dissolve
    sh "I'm really happy to have spent the day with you here."
    $ end_date()

    if(date_score>=date_next):
        if(sh.affection<=sceneAffection):
            $increase_affection("sh", 1)
            
        p "So..."
        p "Should we go on another one?"
        show sh date c surprised with dissolve
        sh "W-what do you mean?"
        p "Another date, of course!"
        p "What else could it be?"
        show sh date c surprised with dissolve
        sh "Oh!"
        show sh date c happy with dissolve
        sh "Sure! I'd love to!"
        show sh date c neutral with dissolve
        sh "If it's with you, I'm sure it will be great!"
    else:
        p "So..."
        p "Where should our next date be?"
        show sh date c sad with dissolve
        sh "Hm..."
        show sh date c neutral with dissolve
        sh "Maybe we should come back here again?"
        show sh date c sad with dissolve
        sh "I don't know if I'm really ready to go somewhere..."
        pt "Damn. Seems like she didn't like our date."
        pt "Maybe we should try again next weekend."

        

    if(date_score>=date_sex):
        p "Also..."
        p "Were you thinking of going somewhere else today?"        
        show sh date c surprised with dissolve
        sh "I don't think so."  
        show sh date c neutral with dissolve
        sh "Why?"
        menu:
            "Invite her to your place":  
                p "Do you wanna go back to my place?"
                play music m_sexy
                show sh date c blush with dissolve
                sh "Y-your p-place?"
                sh "D-do you mean-"
                p "Yeah."
                show sh date c surprised with dissolve
                sh "S-sure!"
                show sh date c blush with dissolve
                sh "I-"
                show sh date c surprised with dissolve
                sh "I want it!"
                pt "Wow, she's really honest."
                p "That's great!"
                p "Let's get going then!"


                jump sh_date_sex
            "Nevermind":
                p "Actually, I just remembered that I have stuff to do today."
                p "Sorry."
                show sh surprised with dissolve
                sh "Oh, okay!"
    
    scene black with dissolve
    "You and [sh.name] go your separate ways."
    "You come back to your apartment."

    jump my_room

label sh_date_3:
    $ went_date_sh = True
    $ sceneAffection = 8

    $ pass_time(3)

    ##INITALIZE THE DATE TO CHECK FOR STEPS
    $ init_date_step("sh","3")

    stop music fadeout 4.0
    scene black with dissolve
    "You invite [sh.name] to hang out by the lighthouse."
    sh "Oh, I'd love that!"
    sh "There's just one thing..."
    $ set_date_step(0)
    if(has_seen_date_step()==False):
        $ see_date_step()
        sh "Today I'm helping out in the restaurant..."
    else:
        sh "I'm helping at the restaurant again..."
    sh "Maybe you can meet me here a bit later?"
    sh "Then we can go to the Lighthouse together!"
    p "Ok! I'll meet you there!"

    $ start_date(20,80,80,"sh")

    "You wait until it's time and head to the Shopping District."
    play music m_calm_1
    scene bg town_day with dissolve
    pt "Almost there..."
    pt "It's a shame [sh.name] had to work today."
    pt "Well, there's still time for a date, so I can't really complain."
    scene bg fastfood_day_empty with dissolve
    "You arrive at the Fast Food Restaurant."
    pt "It's surprisingly empty today."
    pt "Now to find [sh.name]..."
    show bg at blurTransform
    show sh date f neutral with dissolve
    sh "[p.name]!"
    pt "Oh, there she is!"
    pt "Should I say something?"
    menu:
        "Looking good [date_hint_10]":
            p "Hey [sh.name]!"
            p "Looking good as always, I see."
            $add_date_score(10)
            show sh happy with dissolve
            sh "Thanks!"
        "Looking hot [date_hint_15]":
            p "Hey [sh.name]!"
            p "Looking hot as always, I see."
            $add_date_score(15) 
            show sh blush with dissolve
            sh "H-hey, w-we're still in public."
            sh "... but thanks."
        "Say nothing [date_hint_0]":
            sh "..."
            pt "Looks like she was expecting something."
            sh "Either way..."
    
    show sh c neutral with dissolve
    sh "Sorry to keep you waiting."
    show sh sad with dissolve
    sh "Mom ended up asking me to stay a bit longer..."
    show sh surprised with dissolve
    $ set_date_step(1)
    if(has_seen_date_step()==False):
        $ see_date_step()
        sh "Let's head out already, I don't want to bump into her."
        sh_mom_u "Oh, so there you are."
        show sh serious with dissolve
        sh "Great."
        play music m_tense_2
        show cut sh_date_3_1 with dissolve
        "[sh.name]'s mom is at the door, as if she just arrived."
        sh_mom_u "So that's why you were all dressed up when you left the house."
        sh_mom_u "You should've told me you had a date, honey."
        sh_mom_u "I could've helped you to choose an outfit."    
        show cut sh_date_3_2 with dissolve
        "[sh.name]'s mom gets in, and stands closer to [sh.name]."
        sh "First, I don't need your help with that."
        sh "Second, I don't have to tell you whenever I go on a date."
        sh_mom_u "I know, I know."
        sh_mom_u "I just want to be more involved, this could be a fun mother-daughter moment."
        sh_mom_u "And I could always give you some tips for when you two end up-"
        sh "MOM, WE'RE IN PUBLIC!!!" with vpunch
        sh_mom_u "Come on honey, there's hardly anyone in here."
        pt "And they're talking to each other."
        pt "Their dynamic is strange."
        pt "Either way."
        pt "Should I at least introduce myself?"
        pt "She is her mother after all..."
        pt "Or should I just stay silent?"
        menu:
            "Be polite [date_hint_0]":
                p "Um... hey there."
                p "I'm [p.name]."
            "Be friendly [date_hint_minus_5]":
                p "Hey there!"
                p "I'm [p.name], nice to meet you!"
                $ add_date_score(-5) 
                "[sh.name] glances at you, looking a bit angry."
                pt "I guess she didn't like that.."

            "Stay silent [date_hint_5]":
                p "..."
                "You stay silent."
                $ add_date_score(5)
                "[sh.name] glances at you, looking a bit relieved."
                pt "I guess she doesn't want me talking to her mom."
                sh_mom_u "So, what's his name?"
                sh "His name is [p.name]."
                sh "And why are you asking me that!?"
        
        show cut sh_date_3_3 with dissolve
        sh_mom_u "Oh, how rude of me."
        sh_mom_u "Hi [p.name]."
        sh_mom_u "So you two are dating, right?"
        sh_mom_u "I had a feeling you two had something going on."
        sh_mom_u "It's not everyday a handsome man like you shows up, after all."
        sh "M-mom!"
        sh_mom_u "Hush honey, I'm just introducing myself."
        sh_mom_u "Besides, as your mother I should be friendly to your boyfriend, right?"
        "She gets closer..."    
        stop music
        play sound s_clothes
        show cut sh_date_3_4 with vpunch
        "... and puts her hand on your thigh."
        play music m_sexy
        pt "W-wait, WHAT!?"
        sh_mom_u "I just wanna give him a warm, strong, relaxing welcom-"
        play sound s_thud
        scene bg fastfood_day_empty
        show bg at blurTransform
        show sh date c angry at rightish
        with vpunch
        stop music
        sh "THAT'S ENOUGH!!!"
        "She pushes you two apart."
        play music m_tense_2
        show sm casual f neutral at leftish with dissolve
        sh_mom_u "Fufu, no need to act so jealous."
        sh_mom_u "You will scare him away if you keep doing that."
        show sh serious with dissolve
        sh "That's it! We're heading off!"
    else:
        sh "Let's head out already, I don't want to bump into her again..."
        sh_mom_u "Oh, [p.name], nice to see you again."
        if(met_sm):
            pt "That voice... It's [sm.name]!"
            show sh serious with dissolve
            sh "Great."
            show cut sh_date_3_1 with dissolve
            sm "[sh.name], dear, you should have told me that [p.name] would come."
            show cut sh_date_3_3 with dissolve
            sm "You know I like him very much."
            "She says that with a devious smile on her face."
            pt "[sm.name]... This is not the best time..."
            sh "We're leaving!"
            p "Yeah, we're already going."
            $ add_date_score(5)
            show sh neutral at rightish
            hide cut
            with dissolve
            "[sh.name] seems pleased with what you said."
            show sm casual c horny at leftish with dissolve
            sm "Come on... I think you should stay a bit more."
            "She gets closer..."    
            stop music
            play sound s_clothes
            show cut sh_date_3_4 with vpunch
            "... and puts her hand on your thigh."
            play music m_sexy
            pt "W-wait, WHAT!?"
            sm "I just wanna give him a warm, strong, relaxing welcom-"
            play sound s_thud
            scene bg fastfood_day_empty
            show bg at blurTransform
            show sh date c angry at rightish
            with vpunch
            stop music
            sh "THAT'S ENOUGH!!!"
            "She pushes you two apart."
            play music m_tense_2
            show sm casual f neutral at leftish with dissolve
            sm "Fufu, no need to act so jealous."
            sm "You will scare him away if you keep doing that."
            show sh serious with dissolve
            sh "That's it! We're heading off!"
        else:
            pt "That voice... It's [sh.name]'s mom!"
            show sh serious with dissolve
            sh "Great."
            show cut sh_date_3_1 with dissolve
            sh_mom_u "[sh.name], dear, you should have told me that [p.name] would come."
            show cut sh_date_3_3 with dissolve
            sh_mom_u "You know I like him very much."
            "She says that with a devious smile on her face."
            pt "She's here again..."
            sh "We're leaving!"
            p "Yeah, we're already going."
            $ add_date_score(5)
            show sh neutral at rightish
            hide cut
            with dissolve
            "[sh.name] seems pleased with what you said."
            show sm casual c horny  at leftish with dissolve
            sh_mom_u "Come on... I think you should stay a bit more."
            "She gets closer..."    
            stop music
            play sound s_clothes
            show cut sh_date_3_4 with vpunch
            "... and puts her hand on your thigh."
            play music m_sexy
            pt "W-wait, WHAT!?"
            sh_mom_u "I just wanna give him a warm, strong, relaxing welcom-"
            play sound s_thud
            scene bg fastfood_day_empty
            show bg at blurTransform
            show sh date c angry at rightish
            with vpunch
            stop music
            sh "THAT'S ENOUGH!!!"
            "She pushes you two apart."
            play music m_tense_2
            show sm casual f neutral at leftish with dissolve
            sh_mom_u "Fufu, no need to act so jealous."
            sh_mom_u "You will scare him away if you keep doing that."
            show sh serious with dissolve
            sh_mom_u "That's it! We're heading off!"







    scene black with dissolve
    "You and [sh.name] get out of the restaurant."
    scene bg town_day with dissolve
    show bg at blurTransform
    show sh date c angry with dissolve
    $ set_date_step(2)
    if(has_seen_date_step()==False):
        $ see_date_step()
        sh "I can't believe it! That old hag is gonna pay for this!"
    else:
        sh "I can't believe it! She's done it again, right in front of me!"
    show sh surprised with dissolve
    sh "A-are you okay?"
    show sh sad with dissolve
    sh "I didn't mean for that to happen..."
    p "It's ok, that was..."
    menu:
        "Weird [date_hint_10]":
            p "... weird."
            p "I totally didn't see that coming."
            $ add_date_score(10)
            show sh surprised with dissolve
            sh "I know, right!?"
            show sh serious with dissolve
            sh "Mom... can be unpredictable like that sometimes."
            sh "Especially with men."
        "Hot [date_hint_minus_10]":
            p "... hot."
            stop music
            show sh neutral with dissolve
            pause 2.0
            play music m_tense_2
            $ add_date_score(-10) 
            show sh angry with vpunch
            sh "Could you NOT!?"
            show sh serious with dissolve
            sh "I mean- I know you're a guy, and there's stuff you can't control..."
            show sh angry with dissolve
            sh "But could you at least be more subtle about it?"
            p "S-sorry..."
            show sh serious with dissolve
            sh "Humpf."

    
    show sh angry with dissolve
    sh "But that old hag! I hate when she does this!"
    $ set_date_step(3)
    if(has_seen_date_step()==False):
        $ see_date_step()
        p "I-is this common?"
        show sh serious with dissolve
        sh "Well, not {i}exactly{/i}..."
        show sh angry with dissolve
        sh "I wasn't exactly expecting her to attack you like that."
        show sh serious with dissolve
        sh "But, like... Mom is weird with men."
        sh "I've seriously lost count how many boyfriends she's had since her and Dad got divorced."
        show sh angry with dissolve
        sh "I swear, sometimes it was a different one every week."
        show sh sad with dissolve
        sh "And she's always... {i}touchy{/i} like that."
        sh "{size=18}... and loud ...{/size}"
        sh "{size=14}... I have to sleep with earplugs ...{/size}"
    else:
        p "I don't think she'd do something like that again..."
        show sh angry with dissolve
        sh "I wasn't exactly expecting her to attack you like that."
        show sh serious with dissolve
        sh "But, like... Mom is weird with men."
        sh "I've seriously lost count how many boyfriends she's had since her and Dad got divorced."
        show sh angry with dissolve
        sh "I swear, sometimes it was a different one every week."
        show sh serious with dissolve
        sh "She has calmed down recently, but..."
        show sh sad with dissolve
        sh "I guess I can't leave you alone with her still..."

    play sound s_thud
    show sh angry with vpunch
    sh "But either way!"
    play sound s_thud
    show sh angry with vpunch
    sh "She's a hag!"
    play sound s_thud
    show sh angry with vpunch
    sh "A witch!"
    pt "... a succubu-"
    pt "I-I mean...!"
    menu:
        "Is that really a problem? [date_hint_minus_5]":
            p "I get it, but is that really a problem?"
            p "I mean, she {i}is{/i} single."
            p "It's not like she's doing anything {i}wrong{/i} per se..."
            $ add_date_score(-5) 
            show sh serious with dissolve
            sh "It is when we live in the same house!"
            show sh angry with dissolve
            sh "It's not fun to sleep with my mom banging in the other room!"
            show sh serious with dissolve
            sh "It's also really uncomfortable having so many different man in the house."
            
        "What a bitch! [date_hint_5]":
            p "What a bitch!"
            show sh serious with dissolve
            sh "She's still my mom."
            sh "So, language."
            p "O-oh, I'm sorry."
            $ add_date_score(5) 
            show sh sad with dissolve
            sh "But you're not wrong."
            sh "I don't really like the way she is with men..."
            show sh serious with dissolve

        "That must be hard [date_hint_10]":
            p "That must be hard on you."
            $ add_date_score(10) 
            show sh sad with dissolve
            sh "It is."
            sh "I mean, that's why I avoid the house."
            show sh angry with dissolve
            sh "And I'm not deaf either! I can hear all sorts of stuff!"
            sh "Can you imagine how weird it is hearing your own mom moaning!?"
            show sh serious with dissolve
            sh "Anyway..."

    sh "I know she's not {i}wrong{/i}."
    sh "She is single, she's an adult. She can do whatever she wants."
    sh "But it's still really annoying!"
    show sh sad with dissolve
    sh "If she could just settle down, at least for a bit..."
    pt "I guess that's enough about her mother."
    pt "[sh.name] is... surprisingly ok with all that stuff."
    pt "She's more annoyed than angry."
    pt "Either way, let's see if we can turn around this date."
    p "Totally unrelated, but..."
    p "Should we go? To the Lighthouse, I mean."
    show sh surprised with dissolve
    sh "Oh, of course!"
    show sh sad with dissolve
    sh "Sorry to bother you with all this talk about Mom..."
    p "It's ok. Let's get going then?"
    show sh happy with dissolve
    sh "Okay!"
    stop music fadeout 4.0


    scene black with dissolve
    "You and [sh.name] head to the Lighthouse."
    scene bg lighthouse_day with dissolve
    play music m_calm_2
    show sh date c happy at rightish with dissolve
    sh "Wow, the view is so pretty!"
    sh "And the breeze is so refreshing!"
    pt "I'm glad [sh.name] is enjoying herself."



    p "There should be some benches around here..."
    show sh surprised with dissolve
    sh "Oh, there they are."
    p "You can go and sit down, I'll get us some drinks."
    show sh happy with dissolve
    sh "Okay!"
    hide sh with dissolve
    "[sh.name] finds herself a bench."
    p "I swear I saw a vending machine around here..."
    scene black with dissolve

    ##INTERRUPTED BY AMY

    if(sp.affection>=9):
        call sh_date_3_interrupt from _call_sh_date_3_interrupt





    show cut sh_date_3_6  with dissolve
    pt "There it is!"
    pt "So... what should I get her?"
    menu:
        "Coffee [date_hint_minus_5]":
            $sh_date_buy_what = "coffee"
            "You buy her some coffee."
        "Soda [date_hint_10]":
            $sh_date_buy_what = "soda"
            "You buy her a soda."
        "Juice [date_hint_5]":
            $sh_date_buy_what = "juice"
            "You buy her some juice."
    
    scene black with dissolve

    
    

    "You head to the bench with [sh.name]."
    show cut sh_date_3_5  with dissolve
    p "There we go."
    if(sh_date_buy_what == "coffee"):
        p "I've got you some coffee."
        $add_date_score(-5) 
        show cut sh_date_3_5_polite with dissolve
        sh "Oh, t-thanks!"
        pt "That didn't sound very honest."
        p "Is that alright? I can get you something else if you want-"
        sh "No, no, it's fine!"
        sh "It's ok!"
        scene black with dissolve
        "She drinks her coffee one small sip at a time."
    elif(sh_date_buy_what == "soda"):
        p "I've got you a soda."
        $add_date_score(10) 
        show cut sh_date_3_5_happy with dissolve
        sh "Thanks!"
        sh "Oh, this one is my favorite!"
        scene black with dissolve
        "[sh.name] happily enjoys her drink."

    if(sh_date_buy_what == "juice"):
        p "I've got you some juice."
        $add_date_score(5) 
        show cut sh_date_3_5_smile with dissolve
        sh "Oh, thanks!"        
        scene black with dissolve
        "You and [sh.name] enjoy your drinks."
            
    show cut sh_date_3_5_view with dissolve
    "[sh.name] seems to be enjoying the view."
    pt "It is funny how easily she gets lost in her thoughts."
    pt "First at the aquarium, and now here."
    pt "Should I say something about the view?"
    menu:
        "Say nothing [date_hint_0]":
            pt "Let her have her moment."
            "..."
            "...."
            "....."
            show cut sh_date_3_5_polite with dissolve
            sh "Oh, I think I lost myself for a bit."
            sh "It's so calming around here..."
            sh "I can't help but feel somewhat lighter."
        "Calming [date_hint_10]":
            p "It's quite calming, isn't it?"
            $add_date_score(10) 
            show cut sh_date_3_5_smile with dissolve
            sh "It sure is!"
            sh "I think that's exactly what I needed after today..."
            show cut sh_date_3_5_happy with dissolve
            sh "Thanks for bringing me here!"
        "Romantic [date_hint_15]":
            p "Romantic, isn't it?"
            p "The view, that is."
            $add_date_score(15) 
            show cut sh_date_3_5_happy with dissolve
            sh "For sure!"
            sh "And I'm really happy to enjoy this with you."
            show cut sh_date_3_5_smile with dissolve
            sh "Y-you know, I really love being around you."
            p "Hey, same."
    scene black with dissolve
    "You and [sh.name] enjoy each other's company until the afternoon."
    scene bg lighthouse_evening with dissolve
    p "I guess it's time to start thinking about getting home."
    show bg at blurTransform
    show sh date c sad with dissolve
    sh "Time went by so fast..."
    sh "It's a shame I had to work today, I wish we had spent more time together."
    p "Hey, it's not like we're running out of time or anything."
    p "We have all the time in the world!"
    show sh happy with dissolve
    sh "I guess you're right..."
    show sh neutral with dissolve
    sh "So..."
    "[sh.name] shuffles around."
    pt "I bet she wants a kiss."
    menu:
        "Kiss her [date_hint_5]":
            "You go in for a kiss."
            show sh kiss with dissolve
            "Your lips touch."
            show black with dissolve
            "You can feel the warmth of [sh.name]'s lips."
            pt "Her kiss is sweet..."
            hide black with dissolve
            show sh happy with dissolve
            $ add_date_score(5) 
            "[sh.name] happily smiles."
        "French kiss her [date_hint_15]":
            "You pull [sh.name] closer."
            show sh surprised with dissolve
            sh "Oh...!"
            show sh kiss with dissolve
            "You press your lips together."
            show black with dissolve
            "You both immediately start using your tongues."
            "They dance together."
            sh "mmHmmm..."
            "Your kiss starts making lewd sounds."
            pt "[sh.name]'s breath... is getting hotter."
            "You cling to each other."
            "The world disappears, all that remains is you and [sh.name]."
            "After some time, you break the kiss."
            hide black with dissolve
            show sh blush with dissolve
            sh "That was..."
            $ add_date_score(15) 
            sh "... really really good."
            show sh surprised with dissolve
            sh "Was it that good for you too?"
            p "Of course!"
            show sh happy with dissolve
            "[sh.name] happily smiles."

    pt "She seems so happy."
    pt "I'm glad I was able to make her smile like that."    
    scene black with dissolve
    $ end_date()
    stop music fadeout 4.00
    scene bg lighthouse_evening with dissolve
    "It seems like it's time to go."

    if(date_score>=date_next):
        pt "Seems like [sh.name] is into it."
        if(sh.affection<=sceneAffection):
            $increase_affection("sh", 1)
        p "Do you have any plans for later today?"
        show bg at blurTransform
        show sh date c blush with dissolve
        sh "No, I don't have anything else to do today..."
        show sh date c surprised with dissolve
        sh "I-m free!"
        pt "Seems like she knows where this is going."
        pt "Should I invite her to my place?"
        menu:            
            "Go to my place":
                p "So... [sh.name]."
                p "Do you wanna come to my place?"
                show sh blush with dissolve
                sh "Y-Yes!"
                pt "I knew it."
                pt "I can tell this is going to turn out great."
                p "Let's go then."
                scene black with dissolve
                jump sh_date_sex
            "Nevermind":
                pt "But maybe it's better not to call her over."
    else:
        pt "We've had a good time, but it doesn't seem like [sh.name] is in the mood."
        pt "I should try again another day."
        show bg at blurTransform
        show sh date c happy with dissolve
        sh "We should do this again!"
        p "Sure! I'll text you again next time!"
    
    
    scene black with dissolve
    "You and [sh.name] go your separate ways."
    "You come back to your apartment."
    jump my_room

label sh_date_sex:

    $ start_replay()
    $ has_seen = has_seen_scene("sh_date_sex")

    stop music
    scene black with dissolve
    "You and [sh.name] get to your apartment."
    play music m_sexy
    scene bg room_night with dissolve
    p "Here we are." 
    play sound s_switch
    scene bg room_night_lights
    "You turn on the lights."
    if(has_seen==False):
        show sh date c blush with dissolve
        sh "So this is..."
        show sh date c surprised with dissolve
        sh "I-"
        sh "I'm ready!"
        pt "She's really cute."
        pt "But I can tell she's a bit nervous."
        p "Hey, it's ok."
        p "We can stop whenever you want."
        p "Ok?"
        show sh date c blush with dissolve
        sh "O-ok..."
        p "Let's start with this..."
    else:
        show sh date c blush with dissolve
        sh "I've been looking forward for this..."
        sh "L-Let-"
        sh "Let's do this!"
        pt "She's more straightforward than last time!"
        pt "I guess that's what happens when it's not the first time anymore..."
    "You come close to [sh.name]."
    show sh date c kiss with dissolve
    "She prepares herself for a kiss."
    scene black with dissolve
    "Your lips touch hers."
    pt "Her lips are so soft."
    pt "She's so small..."
    "Your lips melt into each other."
    sh "Mhmm..."
    "She lets out a soft moan, before reaching with her tongue."
    pt "S-she's really into it!"
    "You can feel her breath get hotter and hotter."
    "Your kiss starts making lewd sounds."
    scene bg room_night_lights
    show sh date c kiss 
    with dissolve
    show sh date c blush with dissolve
    sh "H-how does it feel?"
    p "Amazing."
    p "Can we go further?"
    show sh date c surprised with dissolve
    sh "Y-yes!"
    scene black with dissolve
    "You hold [sh.name] and drop her on your bed."
    

        
    image cut sh_sex_01 = Movie(play="cut sh_sex_01.webm")
    image cut sh_sex_02 = Movie(play="cut sh_sex_02.webm")
    image cut sh_sex_03 = Movie(play="cut sh_sex_03.webm")
    image cut sh_sex_04 = Movie(play="cut sh_sex_04.webm")
    image cut sh_sex_05 = Movie(play="cut sh_sex_05.webm")

    play sound s_thud
    show cut sh_sex_01 with vpunch
    "You stay on top of her."
    pt "[sh.name] is really hot."
    pt "And she seems to be really into it."
    "She notices you looking at her breasts."
    if(has_seen==False):
        sh "Um..."
        sh "You can lift it up if you want..."
        sh "My shirt, that is."
    else:
        sh "You can lift my shirt already..."
    play sound s_clothes    
    show cut sh_sex_02 with dissolve
    "You lift up her shirt, revealing a fancy black bra."
    p "Your body is amazing [sh.name]."
    if(has_seen==False):
        sh "Y-you really think so!?"
        p "Yeah."
    else:
        sh "You always say that..."
    p "Your breasts look so soft..."
    sh "Touch them!"
    if(has_seen==False):
        sh "W-wait... I-mean..."
        sh "You can touch them if you want..."
        pt "What was that!?"
        pt "Is she really that horny?"
    else:
        pt "She must be really horny..."
        p "Sure!"
    show cut sh_sex_03 with dissolve
    sh "Mmmhhm!"
    pt "Her breasts are so soft..."
    pt "They fit perfectly in my hand."
    sh "Aaah... Mmmh..."
    "[sh.name] moans softly every time you move your hand."
    pt "I can feel her nipples getting hard through her bra..."
    if(has_seen==False):
        sh "Mmhmm... w-wait..."
    sh "D-do it..."
    sh "Do it like this..."
    play sound s_clothes    
    show cut sh_sex_04 with dissolve
    "[sh.name] lifts her bra and exposes her bare breasts."
    pt "Her boobs!"
    pt "Her nipples are so cute and pink!"
    pt "Fuck, I can barely control myself!"
    sh "T-touch them like this."
    sh "I-I want to feel your hand touching them directly!"
    show cut sh_sex_05 with dissolve
    sh "Mmmhhmmmm!"
    "You immediately touch her naked breasts."
    sh "A-aah... Mmhm..."
    sh "Hmh..."
    "She starts moaning more and more..."
    sh "W-when you pinch my nipples like that- Mmh!"
    sh "It feels so good!"
    sh "Mmmhm... Aaaah..."
    sh "T-this is- Aahh!"
    sh "T-this is amazing!"
    $add_desire("sh",15)
    show cut sh_sex_04 with dissolve
    "You stop touching her breasts."
    

    if(_in_replay is None):
        if(sh.affection<=6):
            p "Should we move on?"
            sh "I-"
            sh "I want to..."
            sh "B-but..."
            sh "I don't think I'm ready yet."
            p "Hey, it's ok."
            pt "It's a shame really, she was really into it."
            pt "But I don't wanna force her into it."
            p "We can continue another day."
            p "Right?"
            sh "Y-yes!"
            play sound s_clothes
            scene black with dissolve
            "She gets dressed again and you two get up."
            scene bg room_night_lights with dissolve
            show bg at blurTransform
            show sh date c surprised with dissolve
            sh "N-next time!"
            sh "N-next time I promise I'll go further!"
            scene black with dissolve
            "You wait outside with [sh.name] until she finds a cab back home."
            scene bg room_night with dissolve
            pt "Well, that was good nonetheless."            
            pt "Now, to take care of this boner..."
            scene black with dissolve
            $pass_time(1)
            jump my_room
        else:
            menu:
                "Continue":
                    p "Should we keep going?"
                    sh "Y-yes!"
                "Stop here":
                    scene black with dissolve
                    "You decide to stop here."
                    "You wait outside with [sh.name] until she finds a cab back home."
                    $pass_time(1)
                    jump my_room

    sh "Let me..."
    sh "Take those off..."
    image cut sh_sex_10 = Movie(play="cut sh_sex_10.webm")
    image cut sh_sex_11 = Movie(play="cut sh_sex_11.webm")
    image cut sh_sex_12 = Movie(play="cut sh_sex_12.webm")
    image cut sh_sex_13 = Movie(play="cut sh_sex_13.webm")
    image cut sh_sex_15 = Movie(play="cut sh_sex_15.webm")

    show cut sh_sex_06 with dissolve
    "[sh.name] sits on the side of the bed and starts removing her clothes."
    play sound s_clothes
    show cut sh_sex_07 with dissolve
    pt "I get she's insecure about her body, but to be honest she's really hot."
    play sound s_clothes
    show cut sh_sex_08 with dissolve
    pt "I mean, she's petite, yeah, but it has its charm."
    pt "And look at that cute butt!"
    show cut sh_sex_09 with dissolve
    sh "H-hey, don't stare like that!"
    p "Sorry, I couldn't look away!"
    p "You're gorgeous!"
    sh "...!"
    sh "T-thanks."
    sh "But why are you still dressed?"
    sh "Take off your pants, I wanna do something!"
    pt "Oh wow, she's really determined."
    p "O-ok!"

    scene black with dissolve
    "You take off your clothes and lay down on the bed."
    "[sh.name] sits in between your legs."
    show cut sh_sex_10 with dissolve
    if(has_seen==False):
        sh "So that's how it feels like..."
        sh "It's bigger than I thought!"
        p "I-is that a problem?"
        sh "Oh, no, no!"
        sh "I just-"
        sh "I'm just impressed, that's all."
    else:
        sh "It feels bigger than last time..."
        sh "Y-Your cock..."
        sh "Is so nice..."
        
    sh "I'll start moving, okay?"
    show cut sh_sex_11 with dissolve
    "She starts carefully stroking your cock."
    pt "Her hands are so soft..."
    pt "And the way she gently moves her hands..."
    sh "Does it feel good?"
    p "Y-yes!"    
    if(has_seen==False):
        sh "T-tell me if I do something wrong, okay?"
        sh "I-I'm not sure of what I'm doing."
        p "It's ok, you're doing great!"
    else:
        sh "This..."
        sh "Is really hot-!"
    show cut sh_sex_12 with dissolve
    "She starts moving faster."
    sh "I can feel it twitching in my hands..."
    sh "That means it's feeling good, right?"
    p "Y-yeah, it feels amazing."
    pt "The way she's moving..."
    pt "With her face so close to my cock..."
    pt "It's so erotic!"
    p "[sh.name]..."
    p "You can move faster."
    sh "Okay."
    show cut sh_sex_13 with dissolve
    "She starts stroking faster and faster."
    pt "Fuck, this feels too good!"
    sh "The tip is starting to get wet..."
    if(has_seen==False):
        sh "This is pre cum, right?"
        sh "This means you're close to cumming, right?"
    else:
        sh "You must be close to cumming, right?"
    pt "Fuck."
    pt "I don't think I can last much longer..."
    p "Y-yeah..."
    p "I'm- I'm almost there."
    sh "It's okay, you can cum!"
    sh "I wanna see you cumming!"
    "That puts you over the edge."
    show cut sh_sex_14 with cum1
    show cut sh_sex_14 with cum2
    show cut sh_sex_15 with cum3
    p "Fuck... I came..."
    sh "Ooh..."
    
    if(has_seen==False):
        sh "So that's how cum feels like..."
    else:
        sh "[p.name]'s cum..."
    $add_desire("sh",15)
    p "Your handjob was amazing."
    sh "T-thanks!"

    if(_in_replay is None):
        if(sh.affection<=8):
            p "Let's go further..."
            sh "Um..."
            sh "Y-you wouldn't mind if we stopped here?"
            sh "I-I don't think I'm ready yet."
            pt "She says that with her face covered in my cum."
            pt "Fuck. I guess there's nothing I can do."
            pt "At least the handjob was really good."
            p "It's ok, we can continue another day."
            scene black with dissolve
            "You help [sh.name] clean herself and find her clothes."
            scene bg room_night_lights with dissolve
            show bg at blurTransform
            show sh date c surprised with dissolve
            sh "N-next time!"
            sh "N-next time I promise I'll go further!"
            sh "I really promise!"
            p "Hey, it's ok."
            p "We have plenty of time."
            p "And what we did today felt amazing, too."
            p "Don't worry about it."
            show sh date c neutral with dissolve
            sh "O-ok!"
            scene black with dissolve
            "You wait outside with [sh.name] until she finds a cab back home."
            scene bg room_night with dissolve
            pt "Well, that was good nonetheless."

            scene black with dissolve
            $pass_time(1)
            jump my_room
        else:
            menu:
                "Continue":
                    sh "So... can you keep going?"
                    p "Of course!"
                    sh "But first..."
                    sh "Do you have a tissue?"

                "Stop here":
                    scene black with dissolve
                    "You decide to stop here."
                    "You wait outside with [sh.name] until she finds a cab back home."
                    $pass_time(1)
                    jump my_room

    scene black with dissolve
    "[sh.name] cleans off her face and lies on the bed."

    image cut sh_sex_16 = Movie(play="cut sh_sex_16.webm")
    image cut sh_sex_17 = Movie(play="cut sh_sex_17.webm")
    image cut sh_sex_18 = Movie(play="cut sh_sex_18.webm")
    image cut sh_sex_19 = Movie(play="cut sh_sex_19.webm")
    image cut sh_sex_20 = Movie(play="cut sh_sex_20.webm")
    image cut sh_sex_21 = Movie(play="cut sh_sex_21.webm")
    image cut sh_sex_22 = Movie(play="cut sh_sex_22.webm")
    image cut sh_sex_23 = Movie(play="cut sh_sex_23.webm")
    image cut sh_sex_24 = Movie(play="cut sh_sex_24.webm")

    image cut sh_sex_26_out = Movie(play="cut sh_sex_26_out.webm")

    show cut sh_sex_16 with dissolve
    
    if(has_seen==False):
        sh "B-be gentle, okay?"    
        sh "I'm not... really used to this."
    else:
        sh "I want-"
        sh "I want you to do it, okay!?"
    pt "[sh.name]'s body is amazing."
    pt "Her pussy is in plain view!"
    pt "Fuck, I can't take this any more."
    p "I'm gonna put it in, ok?"
    sh "O-ok!"
    show cut sh_sex_17 with dissolve
    pause 0.9
    show cut sh_sex_18 with dissolve
    sh "aaaAAaahh!"
    sh "I-It's in!"
    pt "Fuck, her pussy is so tight!"
    pt "She's really wet too."
    p "How does it feel?"
    sh "It feels amazing!"
    sh "Y-your cock... deep inside me...!"
    p "I'm gonna start moving, okay?"
    sh "Yeah!"
    show cut sh_sex_19 with dissolve
    "You start moving, slowly at first."
    "With each thrust you can hear wet lewd sounds."
    sh "Umm... Aaah..."
    sh "T-this... Mhm... This is it!"
    sh "I-it feels so good!"
    show cut sh_sex_20 with dissolve
    pt "[sh.name]'s tight pussy feels amazing!"
    pt "Every time I pull out, it's like it's sucking me back in!"
    sh "Mh-aaah!"
    pt "And every time I move she moans harder and harder..."
    show cut sh_sex_21 with dissolve
    "You start thrusting harder."
    sh "Mmmhm!"
    sh "M-my! You're hitting-"
    sh "It f-feels so good- Mhhmm!"
    sh "Aaah- Uhm!"
    sh "D-don't stop!"
    show cut sh_sex_22 with dissolve
    pt "Fuck, I don't know how long I can keep this up!"
    pt "[sh.name] is so hot! And her pussy feels so good!"
    pt "My hips are moving on their own!"
    p "[sh.name]..."
    p "If we keep this up... I'll cum real soon!"
    sh "D-do it! Aaah-"
    sh "I want you to c-cum!"
    show cut sh_sex_23 with dissolve
    pt "Fuck! I can't control myself!"
    sh "Aaaah- T-that's f-fast!"
    sh "I- I-"
    sh "I love this! Mh- Ah-"
    sh "Yes, just like that!"
    show cut sh_sex_24 with dissolve
    sh "If you keep this up..."
    sh "I'm gonna cum too!"
    sh "I'm-"
    sh "Let's- Mhhmm!"
    sh "Let's cum together!"
    menu:
        "Cum inside":
            show cut sh_sex_25_in with cum1
            show cut sh_sex_25_in with cum2
            show cut sh_sex_25_in with cum3
            sh "Mmmm- aaaAAAAaaahhh!"
            sh "I can feel it inside!"
            sh "I-It's filling me up!"
            sh "T-that's amazing!"        
        "Cum outside":
            show cut sh_sex_25_out with cum1
            show cut sh_sex_25_out with cum2
            show cut sh_sex_26_out with cum3
            sh "Mmmm- aaaAAAAaaahhh!"
            sh "It's... All over me!"
            sh "I'm covered with you cum..."
            sh "I- I love it!"

    $add_desire("sh",-50)

    scene black with dissolve
    "You two stay together in bed a bit longer."
    "After a while, you get up and clean yourselves up."
    "[sh.name] gets dressed and ready to go back home."
    "You wait outside with her until she finds a cab."
    scene bg room_night with dissolve 
    pt "That was straight up amazing!"
    pt "Now I feel like me and [sh.name] can really start getting to the lewd stuff."
    pt "Who'd guess she'd be such a horny girl?"
    scene black with dissolve


    window hide
    $ renpy.end_replay()
    $ unlock_scene("sh_date_sex")
    $ pass_time(1)
    jump my_room

label sh_locker_sex_prep:
    $ sceneAffection = 10
    
    $ has_seen = has_seen_scene("sh_locker_sex")

    stop music fadeout 4.0
    pt "Okay, time to change..."
    pt "Wait..."
    play music m_funky
    show sh uniform f neutral with dissolve
    show bg at blurTransform
    pt "[sh.name]!?"
    if(has_seen==False):
        pt "What is she doing here!?"
        show sh c blush with dissolve
        sh "Umm... hey [p.name]."
        p "[sh.name]? What are you doing here?"
        p "I mean- In the boys locker room..."
        sh "It's just..."
    else:
        show sh c neutral with dissolve
        sh "Hey [p.name]..."
    show sh sad with dissolve
    sh "It's been too long since last time we..."
    show sh blush with dissolve
    sh "Y-You know... had sex."
    sh "And I was thinking..."
    sh "Since there's nobody else here..."
    
    if(will_jd_cockblock()==True):
        if(has_seen==True):
            $ who_cockblock = "sh"
            jump jd_cockblock_locker

    $ playIfNotPlaying(m_sexy)
    show cut sh_locker_sex_prep with dissolve
    sh "D-Do you wanna do that now?"

    
    if(sh.affection<sceneAffection):
        $ increase_affection("sh", 1)

    
    pt "Wait..."
    pt "She's not wearing anything under the pantyhose!"
    pt "T-thats... so erotic!"
    pt "She must be really horny to come here like this..."
    pt "But we're still in school..."
    pt "What should I do?"


    menu:
        "Have sex":
            if timeOfDay=="morning":
                $ pass_time(1)
            p "How could I say no?"
            p "Let's do this!"
            jump sh_locker_sex

        "Ask for something else" if (has_seen_scene("sh_locker_sex")):
            p "I'm actually thinking of something else..."
            scene black with dissolve
            if(unlock_desire and sh.affection>=9):
                show screen DesireUI("sh")            
            show bg locker_boy at blurTransform
            show sh uniform c neutral
            with dissolve
            sh "What is it?"
            jump sh_locker_call_menu
        
        "It's too risky":
            p "Hmm... how to even say that..."
            p "I think it's too risky to do it in school."
            p "I'm sure you'll understand..."
            play music m_funky
            scene bg locker_boy at blurTransform
            show sh uniform c sad
            with vpunch
            sh "Oh... Is that so..."
            p "I-I mean, it doesn't mean we won't do it anymore...!"
            p "It's just that it seems inappropriate to do it in school..."
            p "I'm sure you understand?"
            sh "Hm... I see..."
            show sh blush with dissolve
            sh "I guess you're right..."
            scene bg locker_boy with dissolve
            "She gets out of the lockers, seeming defeated."
            pt "Looks like she really didn't like this..."
            scene black with dissolve
            scene bg locker_boy  with dissolve
            jump locker_choice_menu

label sh_locker_sex:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)

    scene black with dissolve
    "[sh.name] strips out her clothes, and you two get on the ground."
    "She sits on top of you, your cock sliding easily in her wet pussy."
    
    image cut sh_locker_sex_01 = Movie(play="cut sh_locker_sex_01.webm")
    image cut sh_locker_sex_02 = Movie(play="cut sh_locker_sex_02.webm")
    image cut sh_locker_sex_03 = Movie(play="cut sh_locker_sex_03.webm")
    image cut sh_locker_sex_04 = Movie(play="cut sh_locker_sex_04.webm")

    show cut sh_locker_sex_01 with dissolve
    sh "Mmhm... I missed this so bad..."
    "She says that while slowly moving up and down."
    pt "Fuck, she's so wet!"
    pt "My cock moves with no resistance!"
    sh "Ooh- I-It's going really deep..."
    sh "Y-Your cock is amazing [p.name]...!"
    pt "[sh.name]... she's really horny!"
    pt "Her pussy feels so good..."
    show cut sh_locker_sex_02 with dissolve
    sh "Uuhmm... Mh-Aaah..."
    "She keeps moaning as she moves her body."
    pt "[sh.name]'s petite body..."
    pt "She's amazing!"
    pt "The way she moves up and down..."
    pt "Feel so good!"
    sh "Mmmhm..."
    show cut sh_locker_sex_03 with dissolve
    sh "Mm- Aaah...!"
    "She starts moving faster!"
    pt "Fuck, this feels so good!"
    sh "Mmh- Ooh- Mh- Aaah!"
    sh "T-that's the spot!"
    sh "I-I can feel it going so deeeeep!"
    sh "T-This feels so goooood!"
    show cut sh_locker_sex_04 with dissolve
    "She keeps moving, as if she's out of control."
    sh "Mmhm... [p.name]..."
    sh "Y-Your cock... is p-perfect!"
    sh "I-I love it!"
    sh "I-I want do this all the tim- Aaah!"
    sh "If this-"
    sh "If we keep this up I'm-"
    sh "I'm gonna cum!"
    p "I'm close too!"
    sh "L-Let's cum together...!"
    menu:
        "Cum inside":
            show cut sh_locker_sex_05_in with cum1
            show cut sh_locker_sex_05_in with cum2
            show cut sh_locker_sex_05_in with cum3
            sh "Mmh- AaaaAAAAaaaahhhh...!"
            sh "Mhmm..."
            sh "I-It feels so good..."
            sh "... all inside me..."
        "Cum outside":
            show cut sh_locker_sex_05_out with cum1
            show cut sh_locker_sex_05_out with cum2
            show cut sh_locker_sex_06_out with cum3
            sh "Mmh- AaaaAAAAaaaahhhh...!"
            sh "Mhmm..."
            sh "I-It feels so good..."
            sh "... all over me..."

    
    scene black with dissolve
    "After some time, you clean yourselves up."

    $ renpy.end_replay()
    $ add_desire("sh",-50)
    $ unlock_scene("sh_locker_sex")   

    scene bg locker_boy at blurTransform
    show sh uniform c blush
    with dissolve
    sh "T-that..."
    sh "That felt really good..."
    show sh neutral with dissolve
    sh "L-Let's do more of this..."
    sh "More often..."

    
    scene black with dissolve
    if(got_changed==False):
        "Eventually, you got changed and went to class."
        $ got_changed =True

    jump class

label sh_sit_behind:
    show cut sit_sh with dissolve
    pt "Okay, here I am."
    
    if(sh.affection<4):
        pt "[sh.name] has such a petite body."
        pt "Is she so shy because she's self conscious about it?"
        pt "Well, it works for me though."
        pt "Such a cute body."

    $ isCommando = sh.desire>=90

    $ skirtUp = WeightedChoice([
                                ("yes", 0.3),
                                ("no", 0.7)
                                ])

    $ isCommando = sh.desire>=90

    if(isCommando==False):
        if(fakeLuck==True or sh.desire>=70):
                $skirtUp = "yes"

        if(skirtUp=="no"):
            show cut sit_sh_skirt with dissolve
            pt "She's got a fine ass, though."
            pt "I can't start having lewd thoughts right now."
            pt "Class is gonna be hard..."
        
        else:
            show cut sit_sh_panties with dissolve
            pt "HER PANTIES!"
            pt "Her skirt folded over when she sat down!"
            pt "Did she notice?"
            pt "This is a great opportunity."

            menu:
                "Drop an eraser":
                    pt "I gotta be subtle about this..."
                    "You drop your eraser, but nobody seems to notice it."
                    pt "Now to retrieve it..."
                    show cut sit_sh_close with dissolve
                    pt "She's... right there..."
                    pt "Such a cute ass!"
                    pt "I gotta resist the urge!"
                    if(has_pic("pic sh_class_panties") == False):
                        pt "If I'm fast I can take a picture with my phone..."
                        pt "Should I take a picture?"
                        menu:
                            "Yes":
                                $unlock_pic("pic sh_class_panties")
                                play sound s_pic                        
                                hide black
                                show black
                                show pic sh_class_panties with pic_flash
                                pause
                                pt "Yes!"
                                pt "Looks like she didn't notice it."
                                pt "Now I need to act natural."
                            "No":
                                pt "Better not risk it."
                
                    scene cut sit_sh with dissolve
                    "You retrieve your eraser and sit down."
                    pt "Great, now I have a boner..."
                "Do nothing":
                    pt "I should leave it. She's gonna notice sooner or later."
    
    if(isCommando==True):
        stop music fadeout 4.0
        show cut sit_sh_commando_1 with dissolve
        pt "Wait..."
        pt "If I look closely..."
        play music m_sexy
        pt "She's not wearing panties!?"
        pt "W-What is she thinking!?"        
        $ unlock_achievement("a_sit_no_panties")
        pt "I mean... she's wearing the pantyhose, but still!"
        pt "..."
        pt "What should I do?"
        menu:
            "Drop an eraser":
                pt "I gotta be subtle about this..."
                "You drop your eraser, but nobody seems to notice it."
                pt "Now to retrieve it..."
                show cut sit_sh_commando_2 with dissolve
                pt "Fuck!"
                pt "She's not anything behind the pantyhose!"
                pt "... is this on purpose?"
                pt "Or did she just forget them, somehow?"
                pt "..."
                pt "[sh.name]'s ass is just..."
                pt "Damn, I wanna mess with her so bad."
                pt "But it's to risky to do anything in class."                
                show cut sit_sh_commando_1 with dissolve
                "You get back to your seat."
                pt "Well..."
                pt "At least I have a nice view for the class."
                show cut sit_sh_commando_3 with dissolve
                pt "...!"
                pt "Wait..."
                pt "Did she notice me!?"
                pt "She's smiling..."            
                $ add_desire("sh",5)
                pt "So it was on purpose!?"    
                scene black with dissolve
                show cut sit_sh with dissolve
                "She gets back to her original position."
                pt "[sh.name]..."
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

label sh_locker_changing:
    pt "I can see someone!"
    
    play music m_sexy

    if(sh.desire<95):
        show cut shy_changing with dissolve
        pt "It's [sh.name]!"
        pt "She's still undressed!"
        sh "Hm... What if she calls me out for being late?"
        sh "I don't like that, I don't like that at all..."
        pt "Fuck, look at her petite body!"
        pt "[sh.name] is so hot..."

        if(has_pic("pic sh_changing") == False):
            pt "If I'm fast I can take a picture with my phone..."
            pt "Should I take a picture?"
            menu:
                "Yes":
                    $unlock_pic("pic sh_changing")
                    play sound s_pic
                    scene black
                    show pic sh_changing with pic_flash
                    pause
                    pt "Yes!"
                    pt "I've got a photo of [sh.name]'s body!"
                    pt "It's a shame my angle is so limited..."
                "No":
                    pt "Better not risk it."
            
            scene black with dissolve
            scene bg locker_boy  with dissolve

            pt "Wow, that was great!"
            pt "I need to thank that pervert teacher one of those days."
            pt "I'll just change real quick!"
    else:        
        image cut sh_locker_mast_1 = Movie(play="cut sh_locker_mast_1.webm")
        show cut sh_locker_mast_1 with dissolve
        pt "Wait..."
        pt "She's masturbating!?" with vpunch
        pt "Fuck!"
        pt "She must be so horny to start masturbating right there in the lockers!"
        sh "Hhm- Hhm- Aaah!"
        sh "Mmmhm- F-faster!"
        pt "She's moaning a lot!"
        sh "[p.name]... [p.name]'s cock...!"
        sh "I-I want it! I want it now!"
        pt "She's calling my name!"
        pt "And she's going even faster!"
        pt "Damn, she must be so horny!"
        sh "Hmm... Aaah-"
        sh "I-If I do it like this-"
        sh "Oooh...! T-That's it!"
        sh "Just like that! I'm gonna-"
        sh "Mmmmmh-...!"
        sh "I'm cumming...!"
        show cut sh_locker_mast_2 with cum1
        show cut sh_locker_mast_2 with cum2
        show cut sh_locker_mast_2 with cum3
        sh "Mmmhm- AaaAAAaahh!"
        sh "T-that..."
        sh "That was good..."
        sh "I need-"
        sh "I need more..."
        $ add_desire("sh",-20)

        scene black with dissolve
        $ unlock_achievement("a_locker_masturbation")
        scene bg locker_boy  with dissolve

        pt "[sh.name] is so horny right now..."
        pt "We need to find time to fuck!"
        pt "Now to take care of this boner and change into my uniform..."
    
    jump hallway

label sh_running_sex:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)

    scene black with dissolve
    "You follow her into the equipment storage room."
    
    image cut sh_running_sex_1 = Movie(play="cut sh_running_sex_1.webm")
    image cut sh_running_sex_2 = Movie(play="cut sh_running_sex_2.webm")
    image cut sh_running_sex_3 = Movie(play="cut sh_running_sex_3.webm")
    image cut sh_running_sex_4 = Movie(play="cut sh_running_sex_4.webm")


    show cut sh_running_sex_prep with dissolve
    sh "I think nobody will notice us here..."
    sh "We just need to be quick."
    p "What a shame then..."
    sh "I mean-"
    sh "It's you that wanted to do it here."
    sh "We could do it in your place too, you know?"
    p "Yeah, but this is still hot, isn't it?"
    sh "I-I can't argue with that..."
    p "Come on, get over here..."

    scene black with dissolve
    "You two get on the ground." 
    show cut sh_running_sex_1 with dissolve
    "You get [sh.name] on the floor, and insert it through her bloomers."
    "You start by moving slowly."
    sh "Mmhm- Doing it like that..."
    sh "It feels so good!" 
    sh "Oooh- I-It's..."
    sh "It's going so deep!"
    "[sh.name]'s pussy subtly tightens every time you thrust."
    "Wet sounds echo through the room."
    show cut sh_running_sex_2 with dissolve
    sh "Mmhmm... A-Aaah..."
    "[sh.name] keeps moaning."
    pt "Fucking like that, while she's still in her uniform..."
    pt "That's something else!"
    pt "[sh.name]'s body might be petite, but it's so hot!"
    sh "Oh- T-this is risky..."
    sh "B-But it feels so good!"
    pt "Fuck it...!"
    show cut sh_running_sex_4 with dissolve
    "You start going faster."
    sh "Oh- AaaAaah!"
    sh "T-that's...!"
    sh "T-that's fast- Mmhmm!"
    "You keep thrusting while holding her arms back."
    "She also moves in sync with you, enhancing all your movements."
    sh "Mh- Aa- Mmhm-"
    sh "Hear moans overlap with one another."
    sh "T-this..."
    sh "This feel so good!" 
    show cut sh_running_sex_3 with dissolve
    sh "S-Sex with you..."
    sh "I-It's so amazing!"
    sh "K-Keep going...!"
    sh "Keep- Mmhmm!"
    sh "Keep f-fucking me like t-that!"
    sh "It feels so gooooooood!"
    p "[sh.name]..."
    p "I'm almost there!"
    sh "C-Cum!"
    sh "I'm almost there too... C-Cum with me!"
    sh "Let's cum together~!" 
    menu:
        "Cum inside":
            show cut sh_running_sex_5_in with cum1
            show cut sh_running_sex_5_in with cum2
            show cut sh_running_sex_5_in with cum3
            sh "MMmmmh- Y-Yeeeessss...!"
            sh "Mmmmhhhmmmmmm...!"
            sh "That..."
            sh "That was incredible..."
            sh "I can feel it all inside me..."
        "Cum outside":
            show cut sh_running_sex_5_out with cum1
            show cut sh_running_sex_5_out with cum2
            show cut sh_running_sex_6_out with cum3
            sh "MMmmmh- Y-Yeeeessss...!"
            sh "Mmmmhhhmmmmmm...!"
            sh "That..."
            sh "That was incredible..."
            sh "I can feel it all over me..."

    
    $ add_desire("sh",-50)

    scene black with dissolve

    "You manage to clean yourselves and get out of the room without anyone noticing."

    scene bg track_day at blurTransform
    show sh running c neutral
    with dissolve
    sh "T-that..."
    sh "That was risky but-"
    show sh blush with dissolve
    sh "That felt really good too..."
    p "I'm glad you think that."
    show sh serious with dissolve
    sh "We just need to be careful, okay!?"
    p "Noted!"

    scene black with dissolve

    "You spend the rest of the morning with [sh.name]."
    "Eventually you go back to town."


    $ renpy.end_replay()
    $ unlock_scene("sh_running_sex")
    $ unlock_achievement("a_sh_running_sex")


    
    $ pass_time(1)
    jump main_map

label sh_library_sex:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)

    scene black with dissolve
    "You and [sh.name] get in between the bookshelves."
    "She bends over a chair."
    sh "Quick- put it inside!"
    
    image cut sh_library_sex_1 = Movie(play="cut sh_library_sex_1.webm")
    image cut sh_library_sex_2 = Movie(play="cut sh_library_sex_2.webm")
    image cut sh_library_sex_3 = Movie(play="cut sh_library_sex_3.webm")
    image cut sh_library_sex_4 = Movie(play="cut sh_library_sex_4.webm")

    show cut sh_library_sex_1 with dissolve
    "You slide your cock inside her wet pussy."
    sh "Mmh- Y-yes!"
    pt "S-She's tight!"
    pt "Her pussy is squeezing my dick..."
    sh "Ooh- It's-"
    sh "Mhhm- It's going really deep!"
    pt "[sh.name]'s got such a cute ass."
    pt "Her asshole contracts every time I thrust!"
    show cut sh_library_sex_2 with dissolve
    sh "Mmhmm... A-Aaah..."
    sh "T-this..."
    sh "Y-your cock... it's feeling me up!"
    sh "Mmhm- It's-"
    sh "It's so good!"
    "You can feel her pussy getting even more wet."
    pt "Doing it in school like this..."
    pt "Is so hot!"
    sh "MMhm... [p.name]..."
    sh "L-Let's do it like this..."
    scene black with dissolve
    "[sh.name] turns around in the chair, spreading her legs."
    sh "D-Don't hold back!"
    show cut sh_library_sex_3 with dissolve
    "You start thrusting even harder."
    sh "Oh- Y-yeaaaah!"
    sh "T-that's it!"
    sh "It- Y-Your cock..."
    sh "I-I love this!"
    pt "[sh.name]'s tight pussy... her petite breasts..."
    pt "Fuck, she's so hot!"
    show cut sh_library_sex_4 with dissolve
    "Her pussy makes lewd, wet sounds every time you thrust."
    sh "I-I'm so wet..."
    sh "W-We're making a mess in the library-"
    p "Don't worry about that..."
    pt "Fuck- Her body is just so hot."
    pt "The way her breasts bounce with my movement..."
    pt "Fuck- I can't take it anymore!"
    show cut sh_library_sex_3 with dissolve
    sh "MMmhh- [p.name]-!"
    sh "I'm-"
    sh "I'm almost there!"
    sh "L-Let's cum together!"
    menu:
        "Cum inside":
            show cut sh_library_sex_5_in with cum1
            show cut sh_library_sex_5_in with cum2
            show cut sh_library_sex_5_in with cum3
            sh "MMmmmh- Y-Yeeeessss...!"
            sh "Mmmmhhhmmmmmm...!"
            sh "That..."
            sh "That was ..."
            sh "So hot!"
            sh "Your cum... all inside me..."
            sh "W-We need to clean this up..."
        "Cum outside":
            show cut sh_library_sex_5_out with cum1
            show cut sh_library_sex_5_out with cum2
            show cut sh_library_sex_6_out with cum3
            sh "MMmmmh- Y-Yeeeessss...!"
            sh "Mmmmhhhmmmmmm...!"
            sh "That..."
            sh "That was ..."
            sh "So hot!"
            sh "Your cum... all over me..."
            sh "W-We need to clean this up..."

    
    $ add_desire("sh",-50)

    scene black with dissolve

    "You manage to clean yourselves and fix the mess in the library."

    scene bg library at blurTransform
    show sh uniform c serious
    with dissolve
    sh "That was really risky!"
    sh "What if [t.name] came here?"
    p "She wouldn't, she's always locked in her office at this time."
    pt "And even then I don't think that would be a problem..."
    show sh blush with dissolve
    sh "I-If you say so..."
    sh "It was really hot."
    sh "Doing it here... is something else."
    p "Yeah, I guess it does."
    show sh sad with dissolve
    sh "We need to be careful next time though..."

    scene black with dissolve

    "You spend the rest of the night with [sh.name]."
    "Eventually you two leave the building."


    $ renpy.end_replay()
    $ unlock_scene("sh_library_sex")
    $ unlock_achievement("a_sh_library_sex")


    
    $ pass_time(1)
    jump main_map

label sh_other_girls:
    play music m_calm_2    
    p "I've been meaning to ask..."
    p "How do you feel about the other girls?"
    show sh c surprised with dissolve
    sh "Oh, the other girls?"
    show sh neutral with dissolve
    sh "I like them a lot."    
    show sh happy with dissolve
    sh "I think we all have become friends already."
    show sh neutral with dissolve
    sh "I mean- with [sp.name] around that's kinda easy..."
    sh "She's so easygoing, she became friend with everyone really fast!"
    show sh happy with dissolve
    sh "And I ended up being dragged into it."
    show sh neutral with dissolve
    sh "I usually talk more to [ot.name]..."
    sh "But I like the other ones too."
    show sh happy with dissolve
    sh "[pr.name] helps me study from time to time."
    show sh neutral with dissolve
    sh "And [oj.name] and I have gone shopping too."
    sh "She's got a good sense for fashion."
    show sh happy with dissolve
    sh "So I end up picking something here and there."
    show sh neutral with dissolve
    sh "So I think you could say we're doing really well."
    p "That's good to know."
    if(pr.affection>=5 or ot.affection>=5 or sp.affection>=5 or oj.affection>=5):
        $ talk_other_girls_sh = True
        show sh blush with dissolve
        sh "Ummm... since you've mentioned it..."
        p "Hm?"
        stop music
        show sh surprised with dissolve
        sh "Have you been going out with them too?"
        pt "Oh, so she noticed."
        play music m_sexy        
        p "Y-yes..."
        show sh blush with dissolve
        sh "S-So [sp.name] was right..."
        sh "I-I thought she was just messing with me."
        p "Is that a problem?"
        show sh neutral with dissolve
        sh "Hmmm... not really..."
        sh "I don't mind it myself, but..."
        show sh sad with dissolve
        sh "You're not gonna forget about me now that you're dating them too... right?"
        p "Of course not!"
        p "I could never do that."
        show sh serious with dissolve
        sh "Promise?"
        p "Promise."
        show sh happy with dissolve
        sh "T-that's good to hear."
        show sh neutral with dissolve
        sh "Yes... that means a lot."
        sh "..."
        show sh blush with dissolve
        sh "..."
        p "Is something wrong?"
        show sh surprised with dissolve
        sh "N-No- N-Not at all!" with vpunch
        show sh blush with dissolve
        sh "I-I just... thought about something..."
        sh "D-Don't worry about it..."
        pt "[sh.name] is a bit insecure, but she really seems okay with it."
        pt "I wonder what she was thinking just now..."
        pt "Hmm... knowing the hornier side of her..."
        pt "Could it be?"
    p "Well..."
    p "See you back in class, then!"
    show sh happy with dissolve
    sh "Okay!"
    scene black with dissolve
    "After talking with her, you go back the the hallway."
    jump hallway

label sh_see_movie:
    scene black with dissolve
    p "Hey, [sh.name], wanna go and see a movie?"
    sh "Oh, a movie? Right now?"
    p "Yeah."
    sh "Okay!"
    sh "Let me just get ready..."
    "You wait a little bit by the mall."
    play music m_calm_2
    scene bg movie_snack with dissolve
    "She should be here any second now."
    show bg at blurTransform
    show sh date f neutral with dissolve
    sh "Hi, [p.name]!"
    p "Oh, hey [sh.name]!"
    show sh c serious with dissolve
    sh "Next time ask me a bit earlier, okay?"
    sh "I had to get ready in a hurry..."
    p "Oh, sorry!"
    show sh happy with dissolve
    sh "Hehe, don't worry, it's not that big a deal."
    sh "So, what we're gonna see?"
    p "Let's find out.."

    scene black with dissolve
    "You and [sh.name] end up getting tickets for a drama movie."
    "You two quickly get to your seats."
    show cut sh_movie with dissolve
    sh "Hmmm, this one seems interesting..."
    sh "I quite like drama movies."
    sh "Oh, it's about to start!"
    scene cut sh_movie_screen with dissolve
    "The movie begins."
    "It's a historical drama about a girl who's parents died when she was just about to married."
    "The time period seems to be around the 1800's."
    "Now she needs to take control of the family business, with no time to think about marriage anymore."

    scene black with dissolve

    if(sh.desire>=80):
        stop music fadeout 4.0
        show cut sh_movie_horny with dissolve
        sh "Hmm... [p.name]..."
        sh "I-I've just had an idea..."
        p "What do you mean?"
        sh "Well..."
        sh "Since there's no one else around us..."
        sh "We could... you know..."
        play music m_sexy
        sh "Do something lewd."
        pt "Oh, so that's what it was."
        pt "Doing stuff in public... [sh.name] seems to be into that."
        sh "Just... stay still, okay?"
        scene black with dissolve
        "[sh.name] gets on her knees in front of your seat."
        sh "Mmhmm..."
        play sound s_clothes
        "She unzips your zipper."
        sh "Oooh~ I-I love this cock..."
        image cut sh_movie_hj_1 = Movie(play="cut sh_movie_hj_1.webm")

        show cut sh_movie_hj_1 with dissolve
        "She pulls out your dick, and starts stroking it."
        pt "Fuck- That's good!"
        pt "Doing something like this... in the middle of a movie..."
        pt "T-That's hot!"
        sh "[whisper] Oooh, you're so hard already..."
        sh "[whisper] Y-yes, this feels right..."
        sh "[whisper] It feels good for you too, right?"
        p "[whisper] Yeah, it feels amazing!"
        sh "[whisper] G-Good..."
        sh "[whisper] Mmmh... [p.name]'s cock..."
        sh "[whisper] I love it [heartEmoji]"
        sh "[whisper] Tell me when you're gonna cum, okay?"
        sh "[whisper] I can s-swallow... it..."
        pt "[sh.name]'s horny side never ceases to amaze me."
        p "[whisper][sh.name]- I'm about to-"
        pt "[whisper]Oh- O-Okay!"
        show cut sh_movie_hj_2 with cum1
        show cut sh_movie_hj_2 with cum2
        show cut sh_movie_hj_2 with cum3
        "As you're about to cum, she starts sucking."
        sh "[whisper]Mmmhm... Mmmmhmmm!"
        sh "[whisper]*slrp* *slrp* *slrp*"
        show cut sh_movie_hj_3 with dissolve
        sh "[whisper]Aaaah... So good..."
        sh "[whisper][p.name]..."
        sh "[whisper]Your cock tastes so good..."
        $ add_desire("sh",15)
        scene black with dissolve
        "After making sure she's clean, [sh.name] quietly goes back to her seat."
        show cut sh_movie_horny with dissolve
        sh "T-that..."
        sh "We need to watch out..."
        sh "I can't afford getting addicted to this..."
        scene black with dissolve
        "You two try to go back to watching the movie, but by now it's almost ending."
        $ unlock_achievement("a_movie_hj")
    else:
        "The movie ends with the main character turning her life around. She built a successful clothing shop in town, but only got married in her 40's."
        scene bg mall at blurTransform
        show sh date c neutral
        with dissolve
        sh "Oooh, that was a good one."
        show sh sad with dissolve
        sh "I'm almost cried when she found out her parents had died."
        show sh neutral with dissolve
        sh "But I'm glad she was able to make a name for herself."
        show sh sad with dissolve
        sh "Even if she had to get married later in life..."
        show sh surprised with dissolve
        sh "Oh, but it was a good movie!"
        show sh happy with dissolve
        sh "It's a drama after all, these kinds of things are to be expected."
        $ add_desire("sh",5)
        pt "Seems like [sh.name] enjoyed the movie, even if the ending is a tad depressing."
        pt "That's good."


    scene black with dissolve
    "You hang out a bit more in the mall, but eventually it's time to leave."
    "You go back to town."
    $ pass_time(1)
    jump main_map

label sh_invite_home:
    play music m_calm_2
    show bg at blurTransform
    show sh uniform c surprised 
    with dissolve
    sh "Oh... [p.name]!"
    p "Oh, hey [sh.name]!"
    show sh angry with dissolve
    sh "Is [jd.name] with you?"
    p "No, I haven't seen her since class ended."
    show sh neutral with dissolve
    sh "Good!"
    sh "I actually need to talk with you..."
    p "Oh, sure!"
    p "What do you wanna talk about?"
    sh "Well..."
    show sh blush with dissolve
    sh "I-I'm still pretty horny..."
    sh "So if you wanna do it later..."
    sh "Maybe we could go to my place?"
    pt "Oh, she's inviting me to her home!"
    pt "She really gets a lot bolder when she's horny."
    p "Well, sure!"
    p "But what about [sm.name]?"
    show sh serious with dissolve
    sh "I think I can sneak you in without Mom noticing."
    p "Yeah, that would be a problem."
    show sh neutral with dissolve
    sh "Just text me when you get there, I'll find a way of bringing you in."
    show sh happy with dissolve
    sh "You can come anytime, okay?"
    show sh neutral with dissolve
    sh "Just text me first."
    p "Okay!"
    p "Umm... and the address?"
    show sh surprised with dissolve
    sh "Oh, I'll text you!"
    p "Okay then!"
    show sh neutral with dissolve
    if(timeOfDay=="night"):
        sh "I'll be in the library studying for a little bit..."
    if(timeOfDay=="evening"):
        sh "Now I have to go, me and [sp.name] will go shopping later today."
    sh "See you later then?"
    p "Sure!"
    $ unlock_sh_home = True
    hide sh with dissolve
    if(timeOfDay=="evening"):
        scene bg hallway_evening with dissolve
    if(timeOfDay=="night"):
        scene bg hallway_night with dissolve
    "[sh.name] leaves the hallway."
    $ renpy.notify("You can now visit "+sh.name+"'s home!")
    return

label sh_invite_home_alt:
    play music m_calm_2
    show bg at blurTransform
    show sh uniform c surprised 
    with dissolve
    sh "Oh... [p.name]!"
    p "Oh, hey [sh.name]!"
    show sh blush with dissolve
    sh "I-I've been pretty horny these days..."
    sh "So if you wanna do it later..."
    sh "Maybe we could go to my place?"
    pt "Oh, she's inviting me to her home!"
    pt "She really gets a lot bolder when she's horny."
    p "Well, sure!"
    p "But what about [sm.name]?"
    show sh serious with dissolve
    sh "I think I can sneak you in without Mom noticing."
    p "Yeah, that would be a problem."
    show sh neutral with dissolve
    sh "Just text me when you get there, I'll find a way of bringing you in."
    show sh happy with dissolve
    sh "You can come anytime, okay?"
    show sh neutral with dissolve
    sh "Just text me first."
    p "Okay!"
    p "Umm... and the address?"
    show sh surprised with dissolve
    sh "Oh, I'll text you!"
    p "Okay then!"
    show sh neutral with dissolve
    if(timeOfDay=="night"):
        sh "I'll be in the library studying for a little bit..."
    if(timeOfDay=="evening"):
        sh "Now I have to go, me and [sp.name] will go shopping later today."
    sh "See you later then?"
    p "Sure!"
    $ unlock_sh_home = True
    hide sh with dissolve
    if(timeOfDay=="evening"):
        scene bg hallway_evening with dissolve
    if(timeOfDay=="night"):
        scene bg hallway_night with dissolve
    "[sh.name] leaves the hallway."
    $ renpy.notify("You can now visit "+sh.name+"'s home!")
    return

label sh_room:
    $ playIfNotPlaying(m_calm_2)
    scene black with dissolve

    "[sh.name] lets you in."
    if(timeOfDay=='night' or timeOfDay=='midnight'): 
        $ sh_current_outfit = "pajama"               
        show sh pajama f surprised with dissolve
        sh "Quick, before Mom notices!"
        pt "Oh, she's wearing her pajamas!"
        p "O-Okay!"
    else:    
        $ sh_current_outfit = "casual"          
        show sh casual f surprised with dissolve
        sh "Quick, before Mom notices!"
        p "O-Okay!"

    scene black with dissolve

    "She quickly brings you to her room."
    
    if(timeOfDay=="morning"):
        scene bg sh_room_day with dissolve
    elif(timeOfDay=="noon"):
        scene bg sh_room_day with dissolve
    elif(timeOfDay=="evening"):
        scene bg sh_room_evening with dissolve
    elif(timeOfDay=="night"):
        scene bg sh_room_night with dissolve
    elif(timeOfDay=="midnight"):
        scene bg sh_room_night with dissolve

    if(timeOfDay=='night' or timeOfDay=='midnight'):        
        show sh pajama f neutral
        show bg at blurTransform
        with dissolve
    else:    
        show sh casual f neutral
        show bg at blurTransform
        with dissolve
    
    sh "Okay, I don't think she noticed us."



    jump sh_choice_room

label sh_home_sleep:
    play music m_calm_2
    
    scene black with dissolve
    sh "*yawn*"
    sh "I'm sleepy already..."
    sh "I'm... *yawn*"
    sh "I-I'm going to sleep..."
    scene cut sh_sleeping with dissolve
    "[sh.name] curls up on her side of the bed."
    pt "She's sleeping with a smile..."
    pt "She looks so cute!"
    pt "This..."
    pt "Actually feels really nice..."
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
    scene bg sh_room_day at blurTransform
    show sh casual c happy
    with dissolve
    sh "[p.name], wake up."
    show sh neutral with dissolve
    sh "Mom already left- so it's safe to go out now."
    show sh happy with dissolve
    sh "I'm about to get ready for the day too, let's do it together!"
    scene black with dissolve
    "You and [sh.name] get ready for the day."
    "Eventually you two go out."
    jump main_map

label sh_home_pajama:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)

    scene black with dissolve
    "[sh.name] gets up."
    
    image cut sh_home_pajama_01 = Movie(play="cut sh_home_pajama_01.webm")
    image cut sh_home_pajama_02 = Movie(play="cut sh_home_pajama_02.webm")
    image cut sh_home_pajama_03 = Movie(play="cut sh_home_pajama_03.webm")
    image cut sh_home_pajama_04 = Movie(play="cut sh_home_pajama_04.webm")
    image cut sh_home_pajama_05 = Movie(play="cut sh_home_pajama_05.webm")
    image cut sh_home_pajama_06 = Movie(play="cut sh_home_pajama_06.webm")


    show cut sh_home_pajama_prep with dissolve
    pt "Fuck, she somehow looks really hot with those pajamas."
    sh "Hehe~ Like my pajamas?"
    sh "I've picked them for you [heartEmoji]"
    p "Yeah- You look really hot."
    sh "Hehe~"
    scene black with dissolve
    "You lay [sh.name] on her bed."
    sh "Just remember- We can't make noise because of Mom!"
    p "I'll do my best."
    "Removing her shorts, you thrust inside her."
    show cut sh_home_pajama_01 with dissolve
    sh "Hmm~ Y-Yes~"
    sh "[p.name]'s cock~"
    pt "[sh.name] is so wet already..."
    pt "I guess it's kinda hot having to do it kinda hidden like this, right?"
    pt "The risk of [sm.name] finding out..."
    pt "That's hot!"
    show cut sh_home_pajama_02 with dissolve
    sh "Mmhm- Aaaah~"
    sh "I-I've... I've been needing this-!"
    sh "I love your cock so much [p.name]!"
    pt "I love how she starts acting horny during sex."
    pt "Her petite breasts... They look so good from this angle!"
    show cut sh_home_pajama_03 with dissolve
    sh "Mmhm- Y-yes~"
    pt "[sh.name]'s pussy feels so good!"
    pt "The way it sucks me in every time I pull back-"
    pt "And being able to see [sh.name]'s whole body like this..."
    pt "I can't keep it down like this!"
    show cut sh_home_pajama_04 with vpunch
    sh "Mmmh-! [p.name]!"
    sh "That- Mmmhm-!"
    sh "Oh~ T-that feels good!"
    sh "MmmmHHhm!"
    "Her moans start getting louder."
    sh "We can't- Mmhm-!"
    sh "I-I can't make this much noise!"
    show cut sh_home_pajama_05 with dissolve
    "You hear wet splashes every time you thrust."
    pt "Fuck- She's even more wet than before!"
    pt "This must be really hot for her as well..."
    sh "Mmhm- I-I..."
    sh "I-It feels so good!"
    show cut sh_home_pajama_06 with dissolve
    "You keep going hard."
    sh "Mmh- aAaaah~"
    sh "D-Doing this... Mhmm-! With you, here-"
    sh "I-It feels so good!"
    sh "I-I..."
    sh "I can't keep it down anymore!"
    sh "I'm almost-"
    p "I'm almost there too!"
    sh "So~ mmhmm~ T-Together!"
    show cut sh_home_pajama_07_in with cum1
    show cut sh_home_pajama_07_in with cum2
    show cut sh_home_pajama_07_in with cum3
    sh "Mmhm- AaaaAAAAAAaaAAaahhhh-!"
    $ add_desire("sh",-50)
    pt "A loud orgasm."
    sh "Mmhm... Aaaah..."
    sh "I-I couldn't keep it down..."
    sh "[p.name]'s cum... Feels so good..."
    scene black with dissolve
    p "Do you think [sm.name] heard that?"
    sh "I-I hope not!"
    "You and [sh.name] rest a little bit."

    $ renpy.end_replay()
    $ unlock_scene("sh_home_pajama")
    jump sh_home_sleep

label sh_home_bikini:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)
    
    $ ask_time_of_day([("Day", "morning"), ("Evening", "evening"), ("Night", "night")])
    scene black with dissolve
    
    $ tint_to_show = day_tint
    if timeOfDay=="evening":        
        $ tint_to_show = evening_tint
    if timeOfDay=="night" or timeOfDay=="midnight":        
        $ tint_to_show = night_tint

    image cut sh_home_bikini_01 = Movie(play="cut sh_home_bikini_01.webm")
    image cut sh_home_bikini_02 = Movie(play="cut sh_home_bikini_02.webm")
    image cut sh_home_bikini_03 = Movie(play="cut sh_home_bikini_03.webm")
    image cut sh_home_bikini_04 = Movie(play="cut sh_home_bikini_04.webm")
    image cut sh_home_bikini_05 = Movie(play="cut sh_home_bikini_05.webm")
    image cut sh_home_bikini_06 = Movie(play="cut sh_home_bikini_06.webm")

    show cut sh_home_bikini_prep at tint_to_show with dissolve
    "You stare at [sh.name]."
    sh "Hihi, do you like it that much?"
    p "Y-Yeah!"
    pt "I know [sh.name]'s libido is really high, but I didn't expect such a naughty outfit!"
    p "You look really hot!"
    sh "Hihi, thanks~"
    p "In fact..."
    scene black with dissolve
    p "Come here-"
    sh "Wha- What are you doing?"
    play sound s_thud
    show cut sh_home_bikini_01 at tint_to_show with vpunch 
    "You grab [sh.name] from behind and thrust inside her."
    sh "Aaah- [p.name]! T-that's too sudden~ Mmhm!"
    pt "My cock slid right in!"
    pt "She's already that wet-"
    sh "Mmhmm- aAaaah~"
    pt "And she's already moaning this much..."
    pt "Could she be that she was already planning this?"
    show cut sh_home_bikini_02 with dissolve
    "[sh.name]'s petite breasts bounce as you thrust."
    sh "Aaaah~ [p.name]~"
    sh "I-It's-"
    sh "It feels so good~! Mmmhmm~!"
    "Her breath gets heavier and heavier."
    pt "She's enjoying this too much-"
    show cut sh_home_bikini_03 with dissolve
    "You hear the sounds of her wet pussy as you thrust."
    pt "F-fuck, the way it feels from this position-"
    pt "Her pussy feels so good!"
    pt "And it's all the more erotic with this red bikini..."
    pt "Fuck- I can't wait anymore!"
    scene black with dissolve
    play sound s_thud
    "You throw [sh.name] onto her bed."
    sh "Mmhmmm~!"
    show cut sh_home_bikini_04 at tint_to_show  with dissolve
    "You start fucking her hard."
    sh "Aaah- Mmhmm-!"
    sh "Y-Yeeeas~!"
    "Her moans get louder."
    sh "Aaaah- Mmhmm-! T-that-"
    sh "T-that's it! Mmmhmmm!"
    show cut sh_home_bikini_05 with dissolve
    pt "I can barely control myself anymore!"
    pt "Her body... even though it's petite..."
    pt "It's somehow hotter than usual!"
    pt "Everything feels so erotic!"
    show cut sh_home_bikini_06 with dissolve
    "You can feel [sh.name]'s pussy contracting around your cock."
    sh "Mmhmm- Aaah~ Mmmhm-!"
    pt "She feels even tighter now!"
    pt "I bet she's already close to the edge!"
    pt "D-damn, her pussy just feels that good!"
    pt "I don't think I can hold on anymore-"
    show cut sh_home_bikini_04 with dissolve
    sh "Aaah- [p.name]!"
    sh "T-together- Mmhmmm-!"
    p "Y-yeah!"
    show cut sh_home_bikini_07 with cum1
    show cut sh_home_bikini_07 with cum2
    show cut sh_home_bikini_07 with cum3   
    sh "aaaaAaaAAAAAAaaAaAAahhh-!"
    $ add_desire("sh",-50)
    sh "Ahh... Uhf..."
    sh "Wow... T-today you-"
    sh "Uhf... So good [heartEmoji]"
    scene black with dissolve
    "You and [sh.name] rest a little bit."

    $ renpy.end_replay()
    $ unlock_scene("sh_home_bikini")
    jump sh_home_sleep


label sh_pentup_visit:
    $ has_seen =  has_seen_scene("sh_visit_sex")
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
    sh "Oh-! Hi [p.name], it's [sh.name]!"    
    play music m_calm_2
    pt "Oh, [sh.name]!"
    if(has_seen==False):
        pt "But this late at night?"
        pt "That's unexpected."
    else:
        pt "I wonder what it is this time..."
        pt "... though I do have an idea of what it could be."
    "You open the door for her."
    play sound s_sliding_door
    show cut sh_visit_sex_prep with dissolve
    sh "Sorry for coming here so late."
    p "Hey [sh.name]!"
    p "And no worries, it's okay."
    if(has_seen==False):
        p "I just didn't expect to see you here."
        p "And this late at night..."
        p "Did something happen?"
        sh "Well... you could say that."
        sh "It's something I need to tell you."
        sh "B-But I think I should do it inside..."
        p "Oh- Then come in!"
        p "Make yourself at home."
        sh "T-thanks."
    else:
        p "Come in!"
        p "Let's talk inside."
        sh "Okay..."
    
    scene black with dissolve
    "You welcome [sh.name] into your place."
    scene bg room_night_lights at blurTransform
    show sh casual c sad
    with dissolve
    sh "..."
    if(has_seen==False):        
        p "So... what happened?"
        sh "Well..."
        stop music
        show sh serious with dissolve
        sh "W-We haven't done it!"
        sh "For like, {i}forever{/i}!"
        play music m_sexy
        pt "Oooh, so it's a sex thing."
        pt "Come to think of it, it's been a while since me and [sh.name] had proper sex."
        show sh angry with dissolve
        sh "Like- I'm getting wet all the damn time!"
        sh "And it won't just go away! It's troublesome!"
        show sh serious with dissolve
        sh "And you... you know."
        sh "... it's your responsibility too."
        p "Ah... S-Sorry."
        p "I guess I didn't realize it has been that long."
        show sh blush with dissolve
        sh "[sh_days_pent_up] days..."
        p "Wait... were you counting?"
        show sh angry with dissolve
        sh "M-Maybe!"
        show sh serious with dissolve
        sh "..."
        show sh horny with dissolve
        sh "So we're gonna have to do it right now..."
        pt "Oh, those eyes."
        pt "That face alone is starting to make my dick hard."
        p "I guess we have to."
        "You say in a playful tone."
        p "Come here."
        sh "Hehe~"
        scene black with dissolve
    else:
        p "So..."
        p "Just like last time?"
        play music m_sexy
        show sh angry with vpunch
        sh "So you noticed it too!"
        show sh blush with dissolve
        sh "I'm so pent-up..."
        sh "That bothers me {i}so{/i} much!"
        p "You know you can, like, masturbate?"
        show sh angry with vpunch
        sh "That's not the same thing!"
        show sh blush with dissolve
        sh "And I've tried, but it doesn't work..."        
        show sh horny with dissolve
        sh "It has to be the real thing."
        "She looks at you, not so subtly glancing at your cock."
        pt "She has such high libido..."
        pt "She really starts looking like her mother when she's horny like that."
        p "Come here."
        scene black with dissolve
    jump sh_visit_sex

label sh_visit_sex:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)
    
    scene black with dissolve

    play sound s_clothes
    "[sh.name] takes off your pants."
    sh "Sorry- I just..."
    sh "I want this so bad [heartEmoji]"


    image cut sh_visit_sex_01 = Movie(play="cut sh_visit_sex_01.webm")
    image cut sh_visit_sex_02 = Movie(play="cut sh_visit_sex_02.webm")
    image cut sh_visit_sex_03 = Movie(play="cut sh_visit_sex_03.webm")
    image cut sh_visit_sex_04 = Movie(play="cut sh_visit_sex_04.webm")
    image cut sh_visit_sex_05 = Movie(play="cut sh_visit_sex_05.webm")
    image cut sh_visit_sex_06 = Movie(play="cut sh_visit_sex_06.webm")

    show cut sh_visit_sex_01 with dissolve
    "[sh.name] starts by giving you a blowjob."
    pt "Oh- Fuck!"
    pt "She's not wasting any time, huh?"
    "She caresses your shaft while playing with your tip."
    sh "Hmmm~ [p.name]'s-"
    sh "*slrp* *slrup*"
    pt "She's being gentle, but-"
    pt "Why does it feel so good!?"
    show cut sh_visit_sex_02 with dissolve
    pt "[sh.name]..."
    pt "Her petite body looks so sexy from this angle."
    pt "Seeing her in her underwear like this, sucking me off..."
    pt "It's so damn erotic!"
    sh "*slrp* *slrp*"
    pt "And her blowjob feels so good..."
    show cut sh_visit_sex_03 with dissolve
    "Her small breasts squeeze themselves between her arms."
    pt "Fuck- that makes me even harder!"
    pt "I'm about to lose control..."
    pt "I want her so damn bad!"

    scene black with dissolve
    "You suddenly get up, and lean towards [sh.name]."
    sh "Hehe~ You're so hard..."
    sh "I want it inside me~"
    "Without saying a word, you carry [sh.name] and press her against your wardrobe."
    play sound s_thud
    show cut sh_visit_sex_04 with vpunch
    sh "O-Ooooh! T-This...!"
    sh "[p.name]... Y-yes~!"
    "You thrust hard inside [sh.name]."
    pt "Her entire weight in my arms..."
    pt "I can feel it with every thrust."
    pt "Going hard at it like this..."
    pt "Feels so fucking good!"
    show cut sh_visit_sex_06 with dissolve
    "You can feel her pussy juices overflowing."
    sh "Mmhm- Aa-AAaahh~!"
    sh "T-this is it-!"
    sh "S-So deep~ [heartEmoji]"
    "You can feel your cock reaching deep inside her."
    pt "This position... I can feel it all!"
    show cut sh_visit_sex_05 with dissolve
    sh "[p.name]~! S-so good~!"
    sh "I-I..."
    sh "I love this [heartEmoji]"
    sh "Aaah- Mmhmm-!"
    sh "I-I'm gonna-"
    p "M-Me too!"
    sh "I-Inside! mHhhm-!"
    sh "I want it inside!"
    "Those words put you over the edge."
    show cut sh_visit_sex_08 with cum1
    show cut sh_visit_sex_08 with cum2
    show cut sh_visit_sex_08 with cum3
    sh "Mmh- Y-Yes- AaaaAAAAAAaaaAaaahhhh~!"
    $ add_desire("sh",-50)
    sh "Aahh.. Mmmmm~"
    sh "So good~"
    show cut sh_visit_sex_07 with dissolve
    sh "I can feel it..."
    sh "[p.name]'s hot cum [heartEmoji]"
    sh "All the way inside me..."
    sh "... so good..."

    scene black with dissolve

    sh "[p.name]."
    p "Hm?"
    sh "This time... It felt {i}really{/i} good."
    sh "But..."
    sh "D-don't make me wait so much, okay!?"
    sh "I..."
    sh "I'm getting a little bit addicted..."

    $ renpy.end_replay()
    $ unlock_scene("sh_visit_sex")
    jump sh_sleep_together

label sh_sleep_together:
    
    scene black with dissolve
    "You and [sh.name] sleep together."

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
    show sh casual c happy
    with dissolve
    sh "Good morning!"
    p "Good morning..."
    pt "Huh, she's in a good mood."
    pt "I'm feeling a bit proud."
    show sh neutral with dissolve
    sh "But I still need to go."
    show sh happy with dissolve
    sh "There's still a lot to do today!"
    "She says with a bright smile."
    scene black with dissolve
    "You see [sh.name] off, and start preparing for the day as well."
    jump main_map




# INTERRUPTS

label sh_date_3_interrupt:
    scene black with dissolve
    "As you search for the vending machine, you notice something."
    scene cut sh_date_3_interrupt_01 with dissolve
    pt "Wait..."
    pt "Is that [sp.name]?"
    pt "And she seems to be alone too."
    pt "I bet [sh.name] would be happy to see her, but that would mean the end of our date."
    pt "What should I do?"
    menu:
        "Ignore her":
            pt "I better just ignore her for now..."
            scene black with dissolve
            return

        "Go talk to her (ends the date)":
            $ end_date()
            $ renpy.notify("The date has been interrupted!")
            pt "I should go and talk to her."
            show cut sh_date_3_interrupt_02 with dissolve
            sp "Wooooow, that building is huuuuge!"
            sp "And the breeze!"
            sp "It's so cooooll~"
            pt "She's basically shouting."
            pt "Honestly, I wonder how we didn't notice her sooner."
            p "Yo, [sp.name]!"
            show cut sh_date_3_interrupt_03 with dissolve
            sp "Who?"
            "[sp.name] turns around, with a surprised look on her face."
            sp "Ooooh~!"
            scene bg lighthouse_day at blurTransform
            show sp date c happy
            with vpunch
            sp "Yo [p.name]!"
            sp "How's'it going?"
            sp "You almost scared me hahaha."
            p "Hehe, I doubt it."
            p "So, what are you doing here all by yourself?"
            show sp neutral with dissolve
            sp "Oh, I was just walking around."
            sp "It's been a while since I've been here, so I came."
            sp "How about you?"
            p "I'm actually on a date with [sh.name] right now."
            show sp surprised with dissolve
            sp "Oh! So that's why she didn't answer my texts!"
            show sp neutral with dissolve
            sp "So, where's she?"
            p "She's right over there, let's go get her."
            show sp happy with dissolve
            sp "Okay!"
            scene black with dissolve
            "You bring [sp.name] to meet [sh.name]."
            scene bg lighthouse_day at blurTransform
            show sp date c surprised at leftish
            show sh date c neutral at rightish
            with dissolve
            sp "Hellooo~"
            show sh surprised with dissolve
            sh "Oh- [sp.name]!"
            show sp happy with dissolve
            sp "How's it going?"
            sp "[p.name] said you're on a date, hope I'm not bothering ya."
            show sh neutral with dissolve
            sh "No, no, of course not!"
            show sh happy with dissolve
            sh "It's rare for us three to hang out together."
            sh "I like it."
            pt "I'm glad she does."
            show sp surprised with dissolve
            sp "Oh yeah- Did you guys know..."
            scene black with dissolve
            "[sp.name] and [sh.name] start chatting."
            show cut sh_date_3_interrupt_04 with dissolve
            "You three spend some time near the lighthouse."
            pt "They both seem very happy."
            pt "I'm glad I can spend time with them."
            scene black with dissolve


            if(sh.affection>=10 and sp.affection>=10 and talk_other_girls_sh and talk_other_girls_sp):
                scene bg lighthouse_day at blurTransform
                show sp date c surprised at leftish
                show sh date c neutral at rightish
                with dissolve
                sp "Do you guys know about the back of the lighthouse?"
                show sh surprised with dissolve
                sh "What do you mean?"
                play music m_sexy
                show sp horny with dissolve
                sp "It's a place people go to make out."
                pt "Oh, I know where this is going."
                sp "We could go there..."
                sp "What do you guys think?"
                show sh blush with dissolve
                sh "Well... I don't know..."
                show sh horny with dissolve
                sh "But if [p.name] wants it..."
                pt "Yeah, I can tell both of them got horny."
                pt "So, what to do?"
                menu:
                    "Let's go":
                        p "Let's go."
                        show sp happy with dissolve
                        sp "Hehe~!"
                        jump sh_sp_interrupt_sex
                    "It's too risky":
                        p "I don't know, I think it's too risky."
                        show sh surprised with dissolve
                        sh "T-that's what I thought!"
                        show sp angry with dissolve
                        sp "Pft, you guys are too scared."
                        show sp horny with dissolve
                        sp "Guess we gotta do it another time then?"
                        show sh blush with dissolve
                        sh "Y-Yeah, another time..."
                        scene black with dissolve
            else:
                pt "Hm... I wonder if something could've happened if we three were closer."


            "You enjoy the Lighthouse until the evening."
            "When time comes, you three go your separate ways."
            "You come back to your apartment."
            $ pass_time(1)
            jump my_room





##CHOICES

label sh_choice_library:
    if(unlock_desire and sh.affection>=9):
        show screen DesireUI("sh")
    if(will_jd_cockblock()==True):
        pt "Maybe it's best to not do anything naughty while [jd.name] is out there."
    menu:
        "Spend time with [sh.name] [clockEmoji]":
            show sh happy with dissolve
            sh "I'm glad!"
            hide screen DesireUI
            scene black with dissolve
            "You spend the rest of the night with [sh.name]"
            scene bg school_midnight with dissolve
            show sh uniform f neutral with dissolve
            sh "I'll be going then!"
            show sh happy with dissolve
            sh "Thanks for the company!"
            show sh neutral with dissolve
            sh "See you tomorrow!"
            $add_desire("sh",5)
            hide sh with dissolve
            $pass_time(1)
            jump main_map
        "Have sex  [dStart]([sh.desire]/70)[dEnd] [clockEmoji]" if sh.affection>=9 and unlock_desire and sh.desire>=70 and will_jd_cockblock()==False:
            p "Hey [sh.name]..."
            show sh c neutral with dissolve
            sh "What is it?"
            p "Wanna do something lewd?"
            play music m_sexy
            $ has_seen = has_seen_scene("sh_library_sex")
            show sh blush with dissolve
            if(has_seen==False):
                sh "Wait... in school?"
                show sh surprised with dissolve
                sh "But it's way too risky!"
                sh "What if anyone comes in?"
                p "The other girls have left already, and [t.name] is working in her office."
                p "She's usually busy at this time."
                p "So it should be safe."
                show sh blush with dissolve
                sh "If you say so..."
                sh "I've been wanting to do it too..."
            else:
                sh "A-again!?"
                p "Yeah, why not?"
                sh "Hmmm..."
                sh "O-Okay."
                sh "I've kinda wanted to do it too..."
            hide screen DesireUI
            jump sh_library_sex
        "Have sex  [dStartDis]([sh.desire]/70)[dEnd] [clockEmoji] #dis" if sh.affection>=9 and unlock_desire and sh.desire<70 and will_jd_cockblock()==False:
            pass
        "Never mind":
            pt "Actually, I need to do something first."
            show sh neutral with dissolve
            sh "Oh, ok."
            hide screen DesireUI
            jump hallway

label sh_choice_running:
    if(unlock_desire and sh.affection>=9):
        show screen DesireUI("sh")
    menu:
        "Spend time with [sh.name] [clockEmoji]":
            show sh happy with dissolve
            sh "I'm glad!"
            scene black with dissolve
            "You spend the rest of the morning with [sh.name]"
            scene bg track_day with dissolve
            show bg at blurTransform
            show sh running c surprised with dissolve
            sh "Oh, it's almost time already!"
            show sh f happy with dissolve
            sh "I'll be going then! See you later in class!"
            $add_desire("sh",5)
            p "See ya!"
            hide sh with dissolve
            pt "Well, time for me to get ready too."
            scene black with dissolve
            "You go back to town."
            $pass_time(1)
            jump sports_center

        ## RUNNING SEX
        "Have sex  [dStart]([sh.desire]/70)[dEnd] [clockEmoji]" if sh.affection>=9 and unlock_desire and sh.desire>=70:
            p "Hey [sh.name]..."
            show sh c neutral with dissolve
            sh "What is it?"
            p "Wanna do something lewd?"
            play music m_sexy
            $ has_seen = has_seen_scene("sh_running_sex")
            show sh blush with dissolve
            if(has_seen==False):
                sh "Wait... in here?"
                show sh surprised with dissolve
                sh "But it's too risky!"
                sh "What if someone sees us!"
                p "So you don't want it?"
                show sh blush with dissolve
                sh "I-I didn't say that..."
                sh "Hhmm..."
                sh "There's the equipment storage room..."
                sh "We might be able to get there, I think..."
                p "That sounds like a good idea."
                sh "We'll see..."
            else:
                sh "Wait... again!?"
                p "Yeah, why not?"
                sh "Ummmm..."
                sh "I think that's fine..."
                sh "I've kinda wanted to do it too."
                sh "Let's try the storage room again."
                p "Okay!"
            hide screen DesireUI
            jump sh_running_sex
        "Have sex  [dStartDis]([sh.desire]/70)[dEnd] [clockEmoji] #dis" if sh.affection>=9 and unlock_desire and sh.desire<70:
            pass
        "Nevermind":
            pt "Actually, I need to do something first."
            hide screen DesireUI
            jump sports_center

label sh_choice_fastfood:
    if(unlock_desire and sh.affection>=9):
        show screen DesireUI("sh")
    show cut sh_mom_fastfood_3 with dissolve
    sh "[p.name]!"
    menu:            
        "Spend time with [sh.name] [clockEmoji]":
            scene black with dissolve
            "[sh.name] drags you away from her mother."
            scene bg town_day with dissolve
            show bg at blurTransform
            show sh casual c happy with dissolve
            "You spend the morning with [sh.name]"
            $add_desire("sh",5)
            scene black with dissolve
            $pass_time(1)
            jump shopping_district
        "Nevermind":
            pt "Actually, I need to do something first."
            hide screen DesireUI
            jump shopping_district

label sh_choices_locker_call:

    scene black with dissolve
    "You text [sh.name] and tell her to meet you in the locker room."

    if(unlock_desire and sh.affection>=9):
            show screen DesireUI("sh")
            
    show bg locker_boy at blurTransform
    show sh uniform c neutral
    with dissolve

    sh "I've got your message..."
    show sh blush with dissolve
    sh "W-What is it?"

    menu sh_locker_call_menu:
        ## LOCKER SEX

        "Ask about the other girls" if (sh.affection>=4 and talk_other_girls_sh==False):
            hide screen DesireUI
            jump sh_other_girls

        "Have Sex [dStart]([sh.desire]/80)[dEnd] [clockEmoji]" if sh.affection>=10 and unlock_desire and sh.desire>=80:
            p "Let's have sex."
            show sh surprised with dissolve
            sh "Oh, so that's-"
            play music m_sexy
            show cut sh_locker_sex_prep with dissolve
            sh "O-Okay..."
            hide screen DesireUI
            if(timeOfDay=="morning"):
                $ pass_time(1)
            jump sh_locker_sex
        "Have Sex [dStartDis]([sh.desire]/80)[dEnd] [clockEmoji] #dis" if sh.affection>=10 and unlock_desire and sh.desire<80:
            pass

        "Threesome [dStart]([sh.desire]/100)[dEnd] [clockEmoji]" if sh.affection>=10 and unlock_desire and sh.desire>=100 and talk_other_girls_sh==True:
                pt "With who?"

                menu:
                    #VIOLET
                    "[pr.name] [dStart]{size=19}[heartEmoji]{/size} [pr.desire]/100[dEnd]" if talk_other_girls_pr == True and pr.desire>=100:                    
                        $ has_seen = has_seen_scene("pr_sh_threesome")
                        p "So..."
                        p "What do you think of a threesome with [pr.name]?"
                        if(has_seen==False):
                            show sh surprised with vpunch
                            sh "A threesome with [pr.name]!?"
                            p "Yeah."
                            p "I think it would be pretty cool."
                            show sh neutral with dissolve
                            sh "Well... [pr.name] is very pretty."
                            p "She is, isn't it?"
                            show sh blush with dissolve
                            sh "So... yes."
                            sh "I think I'd like that."
                            p "Good. I'll call her right away."
                            scene black with dissolve
                        else:
                            show sh blush with dissolve
                            sh "..."
                            sh "I think I'd like that."
                            sh "Last time was really good, so..."
                            p "Great! I'll call her right away."                            
                            scene black with dissolve
                        hide screen DesireUI
                        if(timeOfDay=="morning"):
                            $ pass_time(1)
                        jump pr_sh_threesome

                    "[pr.name] [dStartDis]{size=19}[heartEmoji]{/size} [pr.desire]/100[dEnd] #dis" if talk_other_girls_pr == True and pr.desire<100:
                        pass

                    #MOLLY
                    "[ot.name] [dStart]{size=19}[heartEmoji]{/size} [ot.desire]/100[dEnd]" if talk_other_girls_ot == True and ot.desire>=100:                    
                        $ has_seen = has_seen_scene("ot_sh_threesome")
                        p "So..."
                        p "What do you think of a threesome with [ot.name]?"
                        if(has_seen==False):
                            show sh surprised with vpunch
                            sh "Oooh, with [ot.name]-!?"
                            p "Yeah, why not?"
                            show sh blush with vpunch
                            sh "W-Well- It's just-"
                            p "Just what?"
                            sh "I-I mean..."
                            show sh sad with dissolve
                            sh "[whisper]... her boobs are so-"
                            p "What was that?"
                            show sh surprised with vpunch
                            sh "N-Nothing!"
                            show sh neutral with dissolve
                            sh "I-I mean- Sure!"
                            p "You're sure?"
                            sh "Yeah! N-No problem!"
                            p "Hm. Okay."
                            p "I'll call her here."
                            scene black with dissolve
                        else:
                            show sh blush with dissolve
                            sh "A-again?"
                            p "Yeah, why not?"
                            p "Last time was awesome, don't you think?"
                            sh "Well, it was..."
                            p "Great, I'll call her here."
                            p "Is that okay?"
                            show sh neutral with dissolve
                            sh "Yes!"
                            scene black with dissolve
                        hide screen DesireUI
                        if(timeOfDay=="morning"):
                            $ pass_time(1)
                        jump ot_sh_threesome

                    "[ot.name] [dStartDis]{size=19}[heartEmoji]{/size} [ot.desire]/100[dEnd] #dis" if talk_other_girls_ot == True and ot.desire<100:
                        pass
                    
                    #AMY
                    "[sp.name] [dStart]{size=19}[heartEmoji]{/size} [sp.desire]/100[dEnd]" if talk_other_girls_sp == True and sp.desire>=100:                    
                        $ has_seen = has_seen_scene("sp_sh_threesome")
                        p "So..."
                        p "What do you think of a threesome with [sp.name]?"
                        if(has_seen==False):
                            show sh surprised with vpunch
                            sh "Eeeeehhh-!?"
                            show sh blush with vpunch
                            sh "A t-t-threesome with [sp.name]!?"
                            p "Yeah, why not?"
                            p "She seems like she'd be up for it."
                            show sh surprised with dissolve
                            sh "I-it's not t-that- b-b-but..."
                            show sh neutral with dissolve
                            sh "Are you sure?"
                            p "Yeah, I think it would be fun."
                            p "Don't you?"
                            sh "Well..."
                            sh "I think it would be {i}fun{/i} too..."
                            p "Great, I'll call her here."
                            scene black with dissolve
                        else:
                            show sh blush with dissolve
                            sh "A-again?"
                            p "Yeah, why not?"
                            p "Last time was fun."
                            sh "I-I can't disagree with that..."
                            p "Great, I'll call her here."
                            scene black with dissolve
                        hide screen DesireUI
                        if(timeOfDay=="morning"):
                            $ pass_time(1)
                        jump sp_sh_threesome

                    "[sp.name] [dStartDis]{size=19}[heartEmoji]{/size} [sp.desire]/100[dEnd] #dis" if talk_other_girls_sp == True and sp.desire<100:
                        pass

                    #ELIZABETH
                    "[oj.name] [dStart]{size=19}[heartEmoji]{/size} [oj.desire]/100[dEnd]" if talk_other_girls_oj == True and oj.desire>=100:                    
                        $ has_seen = has_seen_scene("sh_oj_threesome")
                        p "So..."
                        p "What do you think of a threesome with [oj.name]?"
                        if(has_seen==False):
                            show sh surprised with vpunch
                            sh "[oj.name]?"
                            show sh neutral with dissolve
                            sh "W-well..."
                            show sh sad with dissolve
                            sh "She's a bit... too much?"
                            sh "Besides, she's so beautiful, and I'm-"
                            sh "I don't think she would-"
                            p "I'm sure she'd want it too."
                            show sh surprised with dissolve
                            sh "A-are you sure?"
                            p "Yeah. [oj.name] isn't always as scary as it seems."
                            p "Trust me, it's gonna be alright."
                            show sh blush with dissolve
                            sh "W-Well, if you say so..."
                            scene black with dissolve
                        else:
                            show sh blush with dissolve
                            sh "A-again?"
                            p "Yeah!"
                            p "Last time it was pretty hot."
                            sh "It was..."
                            show sh neutral with dissolve
                            sh "Okay~ Let's call her!"
                            scene black with dissolve
                        hide screen DesireUI
                        if(timeOfDay=="morning"):
                            $ pass_time(1)
                        jump sh_oj_threesome

                    "[oj.name] [dStartDis]{size=19}[heartEmoji]{/size} [oj.desire]/100[dEnd] #dis" if talk_other_girls_oj == True and oj.desire<100:
                        pass

                    
                    "Never mind":
                        jump sh_locker_call_menu

        "Threesome [dStartDis]([sh.desire]/100)[dEnd] [clockEmoji] #dis" if sh.affection>=10 and unlock_desire and sh.desire<100 and talk_other_girls_sh==True:
            pass



        "Never mind":
            p "Actually, I need to do something first."
            show sh surprised with dissolve
            sh "... wait, that's it?"
            show sh serious with dissolve
            sh "And here I was thinking you had a reason to call me."
            hide screen DesireUI
            scene black with dissolve
            scene bg locker_boy with dissolve
            "[sh.name] leaves the locker."
            jump locker_choice_menu

label sh_choice_room:
    if(unlock_desire and sh.affection>=9):
        show screen DesireUI("sh")
    play music m_calm_2

    if(sh.desire>=90):
        show sh c horny with dissolve
        sh "So..."
        sh "What do you wanna do?"
    else:
        sh "So, what do you want to do?"

    menu sh_choice_room_menu:

        "Spend the rest of the day with [sh.name] [clockEmoji]" if (timeOfDay=='morning' or timeOfDay=='noon' or timeOfDay=='evening'):
            show sh happy with dissolve
            sh "I'm so happy you're here [heartEmoji]"

            while (timeOfDay != "midnight"):
                $ pass_time(1)
            scene black with dissolve
            "You spend the rest of the day with [sh.name]."
            "At some point, night falls."
            $ sh_current_outfit = "pajama"
            scene bg sh_room_night at blurTransform with dissolve
            show sh pajama c happy with dissolve
            sh "Today was so much fun!"
            $ add_desire("sh",10)
            jump sh_choice_room


        "Sleep with [sh.name] [clockEmoji]" if (timeOfDay=='midnight' or timeOfDay=='night'):

            if(sh.desire>=90):
                show sh surprised with dissolve
                sh "O-Oh! Just sleep?"
                show sh blush with dissolve
                sh "I-I thought you'd want to do..."
                sh "... you know?"
                show sh surprised with dissolve
                sh "B-But okay! I-I don't mind!"
            else:
                show sh happy with dissolve
                sh "It's so nice spending time with you."
            
            $ add_desire("sh",5)
            jump sh_home_sleep

        "Have Sex [dStart]([sh.desire]/70)[dEnd] [clockEmoji]" if sh.affection>=10 and unlock_desire and sh.desire>=70 and sh_current_outfit!='casual':
            hide screen DesireUI
            if(sh.desire>=90):
                sh "Hehe, I guess it's not just me then..."
            else:
                show sh surprised with dissolve
                sh "O-Ok! But we can't make noise, okay?"

            
            if(sh_current_outfit=="pajama"):
                jump sh_home_pajama
            elif(sh_current_outfit=="sexy_swimsuit"):
                jump sh_home_bikini
            else:
                show cut dv_tent_1 with dissolve
                dv "This outfit has no sex scene yet."
                dv "Check back on future updates."
                hide cut with dissolve
                jump sh_choice_room_menu
            
        "Have Sex [dStartDis]([sh.desire]/70)[dEnd] [clockEmoji] #dis" if sh.affection>=10 and unlock_desire and sh.desire<70 and sh_current_outfit!='casual':
            pass

        "Ask her to wear something else [clothesEmoji]":
            p "Hey [sh.name]."
            p "Could you wear something else?"
            show sh neutral with dissolve
            sh "What do you mean?"
            menu:
                "Casual Outfit" if sh_current_outfit!='casual':
                    p "Why don't you wear your usual clothes?"
                    sh "My regular clothes?"
                    sh "If you want to..."
                    $ sh_current_outfit = "casual"
                    hide sh with dissolve
                    "[sh.name] goes to change her clothes."
                    show sh f casual neutral with dissolve
                    sh "These ones, right?"
                    p "Yeah."
                    show sh c neutral with dissolve
                    sh "They're really comfortable."
                    jump sh_choice_room

                "Bikini" if sh_current_outfit!='sexy_swimsuit':
                    p "Why don't you wear your bikini?"
                    sh "Oh- My bikini?"
                    sh "If you want to..."
                    $ sh_current_outfit = "sexy_swimsuit"
                    hide sh with dissolve
                    "[sh.name] goes to change her clothes."
                    sh "[p.name]..."
                    "She calls you from the other room."
                    p "Huh?"
                    sh "There's this other bikini that I have..."
                    sh "It's a bit more revealing..."
                    sh "Is it okay if I wear it?"
                    p "Of course!"
                    sh "Okay..."
                    show sh f sexy_bikini horny with dissolve
                    sh "What do you think?"
                    pt "Oh wow!"
                    pt "A red micro bikini!"
                    pt "That is {i}way{/i} more naughty than I expected!"
                    show sh happy with dissolve
                    sh "Do you like it?"
                    p "Of course!"
                    show sh c horny with dissolve
                    sh "Hehe, I'm glad!"
                    jump sh_choice_room


                "Pajama" if sh_current_outfit!='pajama':
                    p "Could you wear your pajamas?"
                    if(timeOfDay=="night" or timeOfDay=="midnight"):                        
                        sh "Well... Since it's already night..."
                        sh "I think it's okay..."
                        $ sh_current_outfit = "pajama"
                        hide sh with dissolve
                        "[sh.name] goes to change her clothes."
                        show sh f pajama neutral with dissolve
                        sh "So..."
                        show sh c blush with dissolve
                        sh "What do you think?"
                        p "They're pretty hot, not gonna lie."
                        sh "T-they're supposed to be..."
                        jump sh_choice_room
                    else:
                        show sh serious with dissolve
                        sh "It's too early to be using pajamas!"
                        p "Oh- O-okay..."
                        jump sh_choice_room
                
                "Never mind":
                    jump sh_choice_room_menu


## TEMPLATES
    
label sh_empty_scene:
    $sceneAffection = 0

    if(sh.affection==sceneAffection):
        $increase_affection("sh",1)
        $pass_time(1)
        jump main_map
    elif(sh.affection>sceneAffection):
        if(unlock_desire and sh.affection>=9):
            show screen DesireUI("sh")
        menu:
            "Spend time with [sh.name] [clockEmoji]":
                $add_desire("sh",5)
                $pass_time(1)
            "Nevermind":
                pt "Actually, I need to do something first."
                hide screen DesireUI
    else:
        "You weren't really supposed to get here"
    
    jump main_map
