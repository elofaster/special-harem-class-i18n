
label oj_break_talk:
    if(oj.affection==-1 and getting_to_know_the_girls==True):
        stop music
        "You wait a little bit until she's done, but she pays no attention to you."
        pt "I'll at least get a bit closer."
        scene bg school_inside_evening with dissolve
        "As you come closer, [oj.name] closes her phone and looks at you."
        show bg at blurTransform
        show oj uniform f serious with dissolve
        play music m_tense_2
        oj "Need anything?"
        p "Oh, n-nothing actually... You were on the phone, so I figured I should wait..."
        p "I just wanted to say hi."
        show oj angry with dissolve
        oj "Hmpf. Is that all?"
        p "Well... I mean..."
        pt "As I imagined, she's hard to get along with."
        pt "Maybe I can get a reaction if I'm bolder."        
        stop music
        menu:
            "Tell her she's pretty":
                p "I just wanted to say you're pretty. That's all."
                show oj surprised with dissolve
                oj "!!!"
                p "I should be going then, see you later."
                show oj angry with dissolve
                oj "W-wait!"
                play music m_calm_2
                show oj blush with dissolve
                oj "T-thanks for the compliment."
        oj "It's [p.name], right?"
        p "Yeah, I'm glad you remember!"    
        oj "It's because there's only so many people in class."
        show oj angry with dissolve
        oj "Don't get the wrong idea just because I remembered your name."
        p "Hmm... ok?"
        menu:
            "Ask about the program":
                p "So, what do you think about the program?"
                show oj neutral with dissolve
                oj "Well, it's a good excuse to be outside, at least."
                show oj serious with dissolve
                oj "Can't say I'm thrilled about it, though."
                show oj angry with dissolve
                oj "I'd be happier to spend this time shopping, but it is what it is."
                show oj sad with dissolve
                oj "At least I have an excuse to get out of the house early..."
        pt "It seems even she has her troubles."
        pt "Does this have something to do with her being on the phone all the time?"
        menu:
            "Ask about the phone":
                p "So... who were you talking to on the phone?"
        stop music
        show oj angry with dissolve
        oj "It's none of your business."
        "..."
        "There's an awkward silence between you and [oj.name]."
        pt "That was definitely a step too far."
        pt "This might be my cue to get out."
        p "W-would you look at that, it's almost time for class again."
        p "I'll be going ahead then, see you in class!"
        show oj serious with dissolve
        oj "Ok."
        scene black with dissolve
        pt "That was... a start, at least?"
        pt "She was cold at first, but she started opening up rather fast."
        pt "The compliment really did wonders."
        pt "Either way... back to class!"
        $ increase_affection("oj",1,"Unlocked "+oj.name+"\'s status screen!")
        "You and [oj.name] got closer!"
    elif(oj.affection>=0 and getting_to_know_the_girls==True):
        "I still haven't talked with all the other girls, I should focus on them first."
        jump hallway
    else:
        scene bg school_inside_evening with dissolve
        show bg at blurTransform
        show oj uniform f neutral with dissolve
        oj "Oh, it's you."
        jump oj_choices_front_gate
        

    if(got_changed==False):
        "You got changed quickly and went to class"
        $got_changed =True
    jump class

label oj_tennis_fj:

    $ start_replay()
    $ has_seen = has_seen_scene("oj_tennis_fj")
    stop music fadeout 4.0

    
    image cut oj_tennis_fj_1 = Movie(play="cut oj_tennis_fj_1.webm")
    image cut oj_tennis_fj_2 = Movie(play="cut oj_tennis_fj_2.webm")
    image cut oj_tennis_fj_3 = Movie(play="cut oj_tennis_fj_3.webm")
    image cut oj_tennis_fj_4 = Movie(play="cut oj_tennis_fj_4.webm")
    image cut oj_tennis_fj_6 = Movie(play="cut oj_tennis_fj_6.webm")

    play sound s_sliding_door
    "You three get inside the room."
    "[oj.name] unzips your pants."
    p "You don't waste any time, huh?"
    oj "Yeah, now get on the floor."
    if(has_seen==False):
        p "Wait, the floor?"
        p "Why don't we-"
    else:
        p "Wait-"
    play music m_sexy
    play sound s_thud
    show cut oj_tennis_fj_1 with vpunch
    "[oj.name] pushes you onto the ground."
    if(has_seen==False):
        p "Wait, what's going on!?"
    else:
        p "Damn- Not again..."
    oj "Fufu..."
    oj "It's my time to make you feel good."
    p "But I can-"
    play sound s_thud
    show cut oj_tennis_fj_1 with vpunch
    oj "Nuh-uh."
    oj "This time you lay still."
    pt "Well... There's no arguing with that."
    pt "Besides... From this angle I can see her white panties..."
    oj "Fufu, do you like the view?"
    p "Y-Yeah..."
    oj "Maybe you'll like it better like this..."
    show cut oj_tennis_fj_2 with dissolve
    pt "Fuck, she started moving her feet!"
    pt "Her smooth stockings sliding through my shaft..."
    pt "This feels better than I expected!"
    oj "Fufu, are you feeling good already?"
    p "Y-yea..."
    oj "Do you want a better view?"
    p "Yes!"
    oj "You're so honest."
    oj "I like that."
    oj "You heard him, [md.name]."
    oj "Give him a better view."
    md "Yes, Miss [oj.name]."
    play sound s_clothes
    show cut oj_tennis_fj_3 with dissolve
    "[md.name] crouches down near you and starts removing her clothes."
    "At the same time, [oj.name] begins moving faster."
    pt "Damn, [md.name]'s got a great body too..."
    pt "Does she wear that behind her uniform all the time?"
    oj "I can feel you getting harder."
    oj "It that because of me or because of [md.name]?"
    pt "That's a tricky question."
    oj "Come on [md.name], give him a better show."
    play sound s_clothes
    show cut oj_tennis_fj_4 with dissolve
    "[md.name] finishes stripping."
    "[oj.name] goes even faster again."
    pt "Fuck, this feels so good!"
    md "Do you like my body, Master [p.name]?"
    p "Y-Yeah- O-Of course!"
    p "You're really hot [md.name]!"
    oj "Oh, is that right?"
    oj "See [md.name], he likes your body."
    oj "He got all hard just because of that."
    oj "Aren't you happy, [md.name]?"
    md "Yes Master, very much."
    oj "My stockings are getting wet..."
    oj "Could this be precum?"
    oj "Are you about to cum?"
    p "Fuck... Yeah- I'm almost..."
    show cut oj_tennis_fj_5 with cum1
    show cut oj_tennis_fj_5 with cum2
    show cut oj_tennis_fj_6 with cum3
    oj "Oh."
    "[md.name] quickly changed her position to receive your cum."
    md "Master [p.name]'s cum..."
    md "It just shot out..."
    oj "Oh, you were faster than I expected."
    p "Fuck- That's you guy's fault."
    p "You two are so hot."
    oj "Fufu, I'm happy to hear that."
    md "Me too..."
    scene black with dissolve


    "You quickly clean yourselves up and leave the room."
    scene bg tennis_day at blurTransform
    show oj tennis c neutral at leftish
    show md uniform c neutral at rightish
    with dissolve
    oj "That was really fun."
    $add_desire("oj",15)
    md "Indeed, Miss [oj.name]."
    p "I can't say I disagree."

    scene black with dissolve
    "After saying goodbye to [oj.name] and [md.name], you return to the main building."

    window hide
    $ renpy.end_replay()
    $ unlock_scene("oj_tennis_fj")
    $ unlock_achievement("a_oj_tennis_fj")
    $ pass_time(1)
    jump sports_center

label oj_tennis:
    scene cut oj_tennis_1 with dissolve
    pt "Oh, someone's there!"
    pt "It's [oj.name]!"
    if(md.affection>=1):
        pt "[md.name] is here too."
    pt "What should I do?"
    menu:
        "Take a closer look":
            scene cut oj_tennis_2 with dissolve
            pt "She's playing against someone."
            pt "Looks like shes winning."           
            scene cut oj_tennis_3 with dissolve
            pt "Her skirt is tiny!"
            pt "I can see her ass even from here!"
            pt "Those white panties make her ass look so good!"
            if(has_pic("pic oj_tennis") == False):
                pt "If I'm fast I can take a picture with my phone..."
                pt "Should I take a picture?"
                menu:
                    "Yes":
                        $unlock_pic("pic oj_tennis")
                        play sound s_pic                        
                        hide black
                        show black
                        show pic oj_tennis with pic_flash
                        pause
                        pt "Yes!"
                        pt "Looks like she didn't notice it."
                        pt "Now I need to act natural."
                    "No":
                        pt "Better not risk it."
            scene cut oj_tennis_1 with dissolve
            if(oj.affection>=9):
                pt "I should go and talk to her."
                
                scene bg tennis_day with dissolve

                p "Hey, [oj.name]!"
                show bg at blurTransform
                jump oj_choices_tennis
            else:
                pt "I don't think I should bother her."
                $pass_time(1)
                jump sports_center

        "Just talk to [oj.name]" if oj.affection>=4:
            pt "I should go and talk to her."                
            scene bg tennis_day with dissolve
            p "Hey, [oj.name]!"
            show bg at blurTransform
            jump oj_choices_tennis

        "Talk to [md.name] instead" if is_girl_in_location("md","tennis_court"):
            pt "Hm, since [oj.name] is training, let's talk to [md.name] instead."
            scene bg tennis_day with dissolve
            p "Hey, [md.name]!"
            show bg at blurTransform
            jump md_tennis_talk
        "Go back":
            pt "I don't think I should bother her."
            jump sports_center

label oj_beach:
    scene cut oj_beach_far with dissolve
    pt "Oh, [oj.name] and someone else are here!"
    pt "What should I do?"
    menu:
        "Take a closer look":
            scene cut oj_beach with dissolve
            pt "Laying there in a bikini like that..."
            pt "Can't say I'm surprised."
            pt "Poor maid, she has to use that uniform even in a beach like this."
            scene cut oj_beach_closer with dissolve
            pt "[oj.name]'s body..."
            pt "It's gorgeous!"
            pt "I guess she has at least one legitimate thing to brag about."
            if(has_pic("pic oj_beach") == False):
                pt "If I'm fast I can take a picture with my phone..."
                pt "Should I take a picture?"
                menu:
                    "Yes":
                        $unlock_pic("pic oj_beach")
                        play sound s_pic                        
                        hide black
                        show black
                        show pic oj_beach with pic_flash
                        pause
                        pt "Yes!"
                        pt "Looks like she didn't notice it."
                        pt "Now I need to act natural."
                    "No":
                        pt "Better not risk it."
            scene cut oj_beach_far with dissolve
            pt "Well, I can't just keep staring."
            if(oj.affection>=2):                
                pt "Let's go talk to her."
                jump oj_beach_talk
            else:
                pt "I don't think I should talk to her right now."
                pt "I'll leave before she notices me."
            $pass_time(1)
            jump main_map
        "Just talk to her" if oj.affection>=4:
            pt "Let's go talk to her."
            jump oj_beach_talk
        "Go back":
            pause
            $pass_time(1)
            jump main_map

label oj_library_talk:
    $sceneAffection = 0
    scene bg library with dissolve

    if(oj.affection==sceneAffection):
        stop music fadeout 4.0
        p "Hi [oj.name]!"
        show bg at blurTransform
        show oj casual f angry with dissolve
        oj "..."
        "She gives you a cold stare."
        pt "So it's gonna be like this, huh?"
        pt "I should push a bit more."
        p "Um, hello?"
        play music m_tense_2
        show oj serious with dissolve
        oj "Hello, I guess."
        show oj angry with dissolve
        oj "Can't you see I'm studying?"
        pt "She's as cold as last time."
        pt "Maybe I should drop a compliment and see how she reacts."
        p "Oh, sorry!"
        p "I saw you scrolling on your phone, so I assumed you weren't busy."
        p "Shame, there goes my plan of studying with a beautiful girl..."
        p "See you later then!"
        stop music
        show oj surprised with dissolve
        oj "Hey, wait!"
        play music m_funky
        show oj blush with dissolve
        oj "W-we can study together if you want..."
        pt "Bingo."
        pt "It's just like last time then."
        pt "Her mood changes instantly with a compliment."
        pt "Let's see how far I can take it."
        p "Oh, that's great!"
        p "Mind if I sit next to you?"
        show oj surprised with dissolve
        oj "W-what?"
        show oj blush with dissolve
        oj "I-I mean, do whatever you want."
        p "Ok then!"
        show oj c with dissolve
        "You sit on the chair right next to her."
        pt "Seems I'll be the one who starts the conversation for now."
        p "Man, this course thing is harder than I expected."
        p "I wasn't planning on having to come so early just to study."
        show oj serious with dissolve
        oj "Maybe you should pay more attention in class."
        p "Well, I try. I just get distracted easily."
        pt "Specially when there's such cute girls around."
        p "So, what you're studying?"
        show oj surprised with dissolve
        oj "Me?"
        show oj blush with dissolve
        oj "Nothing in particular, actually."
        show oj serious with dissolve
        oj "Unlike you I actually pay attention to the classes."
        p "Wait... If that's the case, why are you here so early?"
        show oj blush with dissolve
        oj "Well... To be honest, I might just be killing some time."
        show oj neutral with dissolve
        oj "The teacher said we could come early if we wanted to."
        show oj serious with dissolve
        oj "And it's not like I have anywhere else to go."
        show oj sad with dissolve
        oj "Well, not by myself, anyways."
        pt "That's odd, she suddenly looks sad."
        pt "Maybe there's a situation I'm not aware of."
        pt "It's best if I change the subject."
        p "I get it, I also get bored in the mornings."
        p "It was much better in high school, when classes started early."
        show oj happy with dissolve
        oj "So you think that too?"
        show oj neutral with dissolve
        oj "I've said that to [pr.name], but she didn't agree."
        show oj serious with dissolve
        oj "She said something about adult life, or whatever."
        pt "I can see [pr.name] saying that."
        p "So you're friends with [pr.name]?"
        show oj blush with dissolve
        oj "W-well, we're classmates, right?"
        show oj neutral with dissolve
        oj "This kind of stuff is expected of us, isn't it?"
        show oj serious with dissolve
        oj "I mean, here I am talking with you."
        p "Hm, I guess you're right."
        pt "I guess that one is on me. Just because she's usually alone it doesn't mean she hates everybody."
        pt "Even though, with that attitude, it kinda looks like it."
        scene black with dissolve
        "You keep trying to strike conversation with [oj.name] until it's time for class."
        scene bg library
        show bg at blurTransform
        show oj casual c neutral
        with dissolve
        oj "It's almost time already. I should go change."
        show oj f neutral with dissolve
        oj "See you in class."
        scene black with dissolve
        "[oj.name] leaves the library."
        pt "That was honestly better than I expected."
        pt "Looks like that cold demeanor is not all that sincere."
        pt "I should try to talk to her if I ever see her outside school."
        "You and [oj.name] got closer!"
        $increase_affection("oj",1)
        $pass_time(1)
        jump hallway
    elif(oj.affection>sceneAffection):
        p "Hi [oj.name]!"
        show bg at blurTransform
        show oj casual f neutral with dissolve
        jump oj_choices_library
    else:
        "You weren't really supposed to get here"
    
    jump hallway

label oj_clothing_store_talk:
    $sceneAffection = 1
    scene bg clothing_store with dissolve
    play music m_calm_2
    p "Hi [oj.name]!"
    if(oj.affection==sceneAffection):
        show bg at blurTransform
        show oj casual f surprised with dissolve
        oj "[p.name]!"
        show oj angry with dissolve
        oj "How did you knew I was here!?"
        p "W-well, I was just wandering around, and happened to find you here."
        p "Is that a problem?"
        show oj blush with dissolve
        oj "Hmpf. If that's the case, no, it shouldn't be a problem."
        p "Ok, that's good!"
        p "It's nice to bump into you like that."
        show oj serious with dissolve
        oj "Hm. It's interesting to see you too."
        pt "Hey, that's a positive sign! Even if she's being a bit cold."
        p "So, shopping for some clothes?"
        show oj neutral with dissolve
        oj "I would be, if I this store had anything pretty."
        show oj serious with dissolve
        oj "Honestly, it's getting harder and harder to find anything my style around here."
        play music m_tense_2
        md_u "Miss [oj.name]!"
        "You hear a polite voice calling [oj.name]."
        show oj sad with dissolve
        oj "She's already here?"
        hide oj
        show md uniform f neutral at leftish
        with dissolve
        md_u "So that's where you were, Miss [oj.name]."
        "A fancily dressed maid appears in the store."
        show oj casual f angry at rightish with dissolve
        oj "What are you doing here, [md.name]?"
        show oj serious with dissolve
        oj "Can't you see I'm busy shopping? Or are you just that stupid?"
        pt "Wow, she's really like that with everyone, huh?"
        pt "But they seem to know each other."
        md "I'm sorry Miss."
        md "But since it's late and you haven't returned, I've been sent to look for you."
        "The maid continues talking in a polite manner, but something seems off."
        pt "She barely moves when she's talking!"
        md "I tried calling you Miss [oj.name], but I couldn't get to you."
        show oj angry with dissolve
        oj "So what? My battery died."
        md "I see. I shall then inform your parents so they can buy you a more reliable phone."
        show oj blush with dissolve
        oj "No need, I just forgot to charge it. You don't need to bother them."
        md "Understood Miss [oj.name]."
        md "I see that you were shopping for clothes."
        md "If you wish to continue shopping I can help you find something you'd like."
        md "After that I'll accompany you back to your home."
        show oj angry with dissolve
        oj "As if I could get in the mood for shopping with your stupid face around."
        show oj serious with dissolve
        oj "I'm done here either way. Nothing worth of my time here."
        show oj angry with dissolve
        oj "Let's just go home already."
        md "As you wish Miss [oj.name]."
        md "I'll prepare the car."
        scene bg clothing_store with dissolve
        "The maid leaves the store."
        show bg at blurTransform
        show oj casual c blush with dissolve
        oj "See you later, [p.name]."
        scene bg clothing_store with dissolve
        "[oj.name] also leaves the store."
        pt "The hell was that!?"
        pt "I didn't know those old-fashioned maids were still around."
        pt "So she's indeed as rich as she looks like."
        pt "..."
        pt "But something doesn't seem right."
        pt "[oj.name] might be under a curfew or something?"
        pt "Either way, that's weird."
        pt "At least she said goodbye to me."
        pt "She was ice cold with her maid, but I didn't feel any hostility towards me."
        pt "Maybe I should find her another time."
        scene black with dissolve
        "You eventually leave the store."
        "You and [oj.name] got closer."
        $increase_affection("oj",1)
        $pass_time(1)
        jump shopping_district
    elif(oj.affection>sceneAffection):
        show bg at blurTransform
        show oj casual f neutral with dissolve
        jump oj_choices_clothing_store
        
    else:
        "You weren't really supposed to get here"
    
    jump shopping_district

label oj_beach_talk:
    $sceneAffection = 2
    p "Hey [oj.name]!"
    if(oj.affection==sceneAffection):
        scene black with dissolve
        "You approach her."
        show cut oj_beach_talk_1_happy with dissolve
        play music m_calm_2
        oj "If it isn't [p.name]!"
        show cut oj_beach_talk_1 with dissolve
        oj "I'm surprised to see you here."
        p "Well, I'm surprised to see you too."
        show cut oj_beach_talk_2 with dissolve
        pt "Wow, look at her body!"
        pt "Getting closer only makes her look hotter!"
        show cut oj_beach_talk_3 with dissolve
        pt "How can she wear a bikini like this like it's nothing?"
        pt "I guess she's just very confident in her body."
        pt "Might be worth it to throw a compliment her way."
        show cut oj_beach_talk_1 with dissolve
        p "You're looking amazing in this bikini!"
        play music m_happy
        show cut oj_beach_talk_1_happy with dissolve
        oj "Of course I am."
        pt "Yep, absolute confidence."
        pt "Not that I'm complaining."
        "You notice her maid watching you both from behind [oj.name]."
        p "Should I greet her, or-"
        show cut oj_beach_talk_1 with dissolve
        oj "Ignore her."
        "She answers swiftly."
        p "Well, I feel kinda bad-"
        show cut oj_beach_talk_1_angry with dissolve
        oj "Ignore her."
        pt "Ok, better not push it."
        p "So, enjoying the beach?"        
        show cut oj_beach_talk_1 with dissolve
        oj "A little bit, yes."
        oj "As much as I can enjoy it with a pair of eyes glued on me."
        stop music
        pt "Fuck, she noticed me staring!"
        p "Uh- I'm sorry! I didn't mean to, I-"       
        play music m_funky 
        show cut oj_beach_talk_1_angry with dissolve
        oj "What are making a fuss about!?"
        oj "I meant that it's hard to enjoy the beach with the maid keeping an eye on me."
        p "Oh, I see-"
        show cut oj_beach_talk_1_blush with dissolve
        oj "B-besides, I don't mind you looking."
        pt "Oh, so she did notice."
        pt "But if she's fine with it..."
        pt "This can only mean good things, right?"
        p "So, wanna get in the water?"
        show cut oj_beach_talk_1 with dissolve
        oj "Ha! I wish."
        show cut oj_beach_talk_1_angry with dissolve
        oj "I can't actually go in the water."
        play music m_tense_2
        show cut oj_beach_talk_1_blush with dissolve
        oj "Not with the maid here, anyways."
        p "I mean, why not?"
        p "We're on a beach after all."
        oj "Well, my parents are..."
        oj "... complicated."
        oj "They don't like me going out alone, or doing anything 'dangerous'."
        show cut oj_beach_talk_1_angry with dissolve
        oj "The only place where I can go alone is school."
        show cut oj_beach_talk_1_blush with dissolve
        oj "And if I don't come back in time, well... you saw what happens."
        pt "Oof, that must be hard."
        pt "But that explains a lot."
        pt "Maybe this is where I can offer a hand?"
        p "So, like, you can't even go on dates or stuff like that?"
        oj "Not without the maid, no."
        show cut oj_beach_talk_1_angry with dissolve
        oj "And it's not exactly easy to lose her."
        oj "She's always, like, {i}there{/i}."
        p "In that case... maybe I can help?"
        p "I mean, not now, but some other time?"
        play music m_calm_2
        show cut oj_beach_talk_1 with dissolve
        oj "Are you asking me on a date [p.name]?"
        pt "She's really sharp!"
        p "Well, only if you want to."
        show cut oj_beach_talk_1_happy with dissolve
        oj "That does sound interesting."
        show cut oj_beach_talk_1 with dissolve
        oj "It's not like I have anything to lose, anyway."
        p "That's good to hear!"
        p "I'll text you when I find a place we could lose her."
        oj "I don't think it's gonna work, but if you say so."
        pt "Great! Now I have a date with [oj.name]!"
        pt "Well... kinda. But good enough!"
        p "I'm just curious though."
        p "If you can't even get in the water, why did you came all the way to the beach?"
        show cut oj_beach_talk_1_happy with dissolve
        oj "Oh, I just want [md.name] to suffer."
        "You look behind and see the maid sweating under all those clothes."
        pt "She's still not even moving though. I guess maids are just built different."
        p "But isn't that a bit... cruel?"
        show cut oj_beach_talk_1_angry with dissolve
        oj "So what? She can still leave at any time, I'm not the one forcing her to be here."
        show cut oj_beach_talk_1 with dissolve
        oj "Either that or she could just drop out of those clothes."
        p "Wait, what what that second thing?"
        show cut oj_beach_talk_1_happy with dissolve
        oj "I was just joking."
        pt "That... didn't sound like a joke."
        scene black with dissolve
        "You pass the time chatting with [oj.name]."
        show cut oj_beach_talk_1_blush with dissolve
        oj "I guess it's already time for me to go back."
        show cut oj_beach_talk_1 with dissolve
        oj "Well, see you later then."
        scene black with dissolve
        "[oj.name] leaves the beach with her maid."
        pt "Well, that was fun!"
        pt "Hanging out with such a hot girl has its perks."
        pt "Specially with a bikini like that."
        pt "I feel kinda bad for the maid though."
        pt "Either way, I've got a date with [oj.name]."
        pt "I just need to find a place where we could lose the maid easily."
        pt "But that's something for later."
        pt "Now I should go too, it's getting late."
        $increase_affection("oj",1)
        $pass_time(1)
        jump main_map
    elif(oj.affection>sceneAffection):
        scene black with dissolve
        "You approach her."
        show cut oj_beach_talk_1_happy with dissolve
        play music m_calm_2
        jump oj_choices_beach

    else:
        "You weren't really supposed to get here"
    
    jump main_map

label oj_send_nude_1:

    $start_replay()
    stop music
    scene black with dissolve
    "Before you fall asleep, your phone rings."
    pt "What could even be at this time?"
    pt "Seems like it's a message from [oj.name]..."
    pt "I wonder what it could be..."
    show cut oj_nude_1 with dissolve
    play music m_sexy
    pause
    pt "Oh, WOW!"    
    "Below the picture there's this message:"
    oj "Hey, since you were so happy seeing me in my bikini."
    oj "I look hot, don't I?"
    pt "Yeah, she fucking does."
    pt "Just one of these days I thought she hated me."
    pt "And now she's sending me stuff like this."
    pt "She really changes quite fast, huh?"
    pt "That pervert teacher will like to know about this."
    pt "But that's something for tomorrow."
    scene black with dissolve
    "You go back to sleep, now thinking about [oj.name]."
    pause 1
    $ renpy.end_replay()
    $ unlock_scene("oj_send_nude_1")
    $ unlock_achievement("a_oj_nude_1")
    $ unlock_pic("cut oj_nude_1")
    $ increase_affection("oj",1)
    jump awake_from_sleep

label oj_send_nude_2:
    $start_replay()
    stop music
    scene black with dissolve
    "Before you fall asleep, your phone rings."
    pt "What could even be at this time?"
    pt "Seems like it's a message from [oj.name]..."
    pt "I wonder what it could be..."
    show cut oj_nude_2 with dissolve
    play music m_sexy
    pause
    pt "Oh, WOW!"    
    "Below the picture there's this message:"
    oj "I think you deserve a small gift."
    oj "What do you think?"
    oj "I've got an amazing body, don't I?"
    pt "Fuck, she really does!"
    pt "[oj.name]'s breasts, all wet like that..."
    pt "Fuck, she's so hot!"
    pt "Damn, now I've got another boner..."    
    scene black with dissolve
    "You go back to sleep, now thinking about [oj.name]."
    pause 1
    $ renpy.end_replay()
    $ unlock_scene("oj_send_nude_2")
    $ unlock_pic("cut oj_nude_2")
    $ increase_affection("oj",1)
    
    jump awake_from_sleep

label oj_send_nude_3:

    $start_replay()

    stop music
    scene black with dissolve
    "Before you fall asleep, your phone rings."
    pt "What could even be at this time?"
    pt "Seems like it's a message from [oj.name]..."
    pt "It is a video this time..."
    pt "I wonder what it could be."
    play music m_sexy
    image cut oj_nude_3 = Movie(play="cut oj_nude_3.webm")
    show cut oj_nude_3 with dissolve
    pause
    pt "Oh, WOW!"
    pt "She's fully naked!"
    pt "And playing with her breasts!"
    "Below the picture there's this message:"
    oj "This one is just for you..."
    oj "So you don't forget my amazing body."
    oj "Fufu, don't you wanna play with my boobs?"
    oj "Way bigger than [md.name]'s, right?"
    pt "I don't know what [md.name] has to do with it, but she's not wrong."
    pt "She's got an amazing body..."
    pt "Fuck, I can't wait to do more naughty stuff with her!"    
    scene black with dissolve
    "You go back to sleep, now thinking about [oj.name]."
    pause 1
    $ renpy.end_replay()
    $ unlock_scene("oj_send_nude_3")
    $increase_affection("oj",1)    
    jump awake_from_sleep

label oj_send_nude_4:

    $start_replay()

    stop music
    scene black with dissolve
    "Before you fall asleep, your phone rings."
    pt "What could even be at this time?"
    pt "Seems like it's a message from [oj.name]..."
    pt "It is a video this time..."
    pt "I wonder what it could be."
    play music m_sexy
    image cut oj_nude_4 = Movie(play="cut oj_nude_4.webm")
    show cut oj_nude_4 with dissolve
    oj "Aaa- Mmhmm..."
    oj "[p.name]..."
    oj "L-Look at what you're making me do..."
    oj "Mmhm-!"
    oj "Me... masturbating like this..."
    oj "Y-You need to take responsibility!"
    $add_desire("oj",-20)
    pt "Fuck! It's a video of her masturbating!"
    pt "She must be so horny to send this to me..."
    pt "[oj.name]'s body is really something though."
    pt "The way her breasts bounce as she touches herself..."
    pt "Damn, she looks so good!"
    pt "..."
    pt "And now I need to take care of this boner..."
    scene black with dissolve
    "You go back to sleep, now thinking about [oj.name]."
    pause 1
    $ renpy.end_replay()
    $ unlock_scene("oj_send_nude_4")
    
    jump awake_from_sleep

label oj_date:
    "Hm, going on a date will probably take the whole day..."
    "Where to go?"
    menu:
        "\"Shopping Center\" with [oj.name]" if(oj.affection>=4):
            jump oj_date_1
        "\"Concert\" with [oj.name]" if(oj.affection>=6):
            jump oj_date_2
        "\"Tennis Court\" with [oj.name]" if(oj.affection>=8):
            jump oj_date_3
        "Call [oj.name] over" if(oj.affection>=9):
            $pass_time(3)
            jump oj_date_sex
        "Nevermind":
            jump my_room

label oj_date_1:
    $ went_date_oj = True
    $ sceneAffection = 4
    $ pass_time(3)
    stop music fadeout 4.0
    scene black with dissolve

    
    ##INITALIZE THE DATE TO CHECK FOR STEPS
    $ init_date_step("oj","1")

    $ set_date_step(0)
    if(has_seen_date_step()==False):
        $ see_date_step()    
        pt "Hmm, I need to find a place where we could lose her maid easily."
        pt "I heard there's a sale in the shopping center today."
        pt "If it's crowded then we have a better chance to sneak out, right?"
    else:
        pt "There's that sale in the shopping again..."
        pt "I bet we could lose [md.name] again if we try."
    "You text [oj.name]."
    p "Hey [oj.name], why don't we go to the Shopping Center?"
    if(has_seen_date_step()==False):
        $ see_date_step()    
        p "We might be able to lose your maid there."
    else:
        p "We might be able to lose [md.name] there."
    oj "Shopping?"
    oj "Sure, if you say so."
    oj "I still don't think it's gonna work."
    p "We won't know until we try it, right?"
    oj "Sure. I'll meet you there."
    pt "She could sound a bit more interested..."
    "You get ready and head out."

    if(seen_date_tutorial==False):
        show bg date tutorial with dissolve
        pause
        $ seen_date_tutorial = True
    
    
    $ start_date(25,50,80,"oj")
    play music m_calm_2
    scene bg building with dissolve
    pt "Ok, here we are."
    "You see a sign:"
    "SUPER SALE: ALL STORES ON THE THIRD FLOOR!"
    pt "Bingo."
    pt "Now we need to wait for [oj.name]..."
    oj "[p.name]!"
    show bg at blurTransform
    show oj date f neutral with dissolve
    pt "Oh, there she is."
    pt "Wow, she looks good!"
    show oj c neutral zorder 1 with dissolve
    "[oj.name] gets closer."
    show md uniform f neutral at rightish with dissolve
    $ set_date_step(1)
    if(has_seen_date_step()==False):
        $ see_date_step()    
        pt "And there's her maid, following behind her."
    else:
        pt "And there's [md.name]."
    pt "What should I do?"
    menu:
        "Compliment [oj.name] [date_hint_15]":
            p "Wow."
            p "You're looking really good today."
            $add_date_score(15)
            show oj happy with dissolve
            oj "Fufu, thanks."
            show oj neutral with dissolve
            oj "It's a date, after all."
            oj "Might as well try a little bit."

        "Say nothing [date_hint_minus_10]":
            p "..."
            $add_date_score(-10)
            show oj angry with dissolve
            oj "What? Aren't you gonna say anything?"
            p "Hm- Well..."
            show oj blush with dissolve
            oj "Hm, never mind."
            show oj angry with dissolve
            oj "I thought you would be less dense than that."
            pt "I guess I should have complimented her."
            pt "It usually works well."


    $ set_date_step(2)
    if(has_seen_date_step()==False):
        $ see_date_step()    
        "You notice the maid watching you two."
        pt "Her name is [md.name], right?"
    else:
        "You notice [md.name] watching you two."
    
    pt "I feel kinda bad ignoring her."
    pt "Should I say something?"
    menu:
        "Greet Alice [date_hint_minus_5]":
            p "Um... hey there."
            "The maid politely nods back to you."
            $add_date_score(-5)
            show oj angry with dissolve
            oj "What are you doing?"
            show oj serious with dissolve
            oj "Just ignore her."
            oj "She really shouldn't be here anyway."
            pt "Yeah, she didn't really like that."

        "Ignore her [date_hint_5]":
            $add_date_score(5)
            pt "Hm, better not to."
            pt "[oj.name] doesn't really like her."

    show oj neutral with dissolve
    oj "Either way..."
    oj "Shall we go?"
    p "Sure!"

    scene black with dissolve
    "You enter the building."
    play music m_street
    scene bg shop_crowd_1 with dissolve
    pt "It really is quite crowded."
    pt "Perfect!"
    pt "With some many people it's gonna be easier to fool [md.name]!"
    pt "All we have to do in blend in with the crowd-"
    show bg at blurTransform
    play music m_calm_2
    show oj date c angry zorder 1 with dissolve
    oj "There's too many people here!"
    show oj serious with dissolve
    oj "Did you really need to choose here, of all places?"
    p "{size=14}Sssshhh, that's part of the plan!"
    p "{size=14}We just have to run away when [md.name] gets distracted!"
    show md uniform f neutral at rightish with dissolve
    "[md.name] is watching you both."
    p "{size=14}Just follow my lead..."
    show oj blush with dissolve
    oj "O-Ok..."
    p "See, it's that store right there!"
    p "Let's go!"
    scene black with dissolve
    "You and [oj.name] navigate through the crowd."
    

    scene bg shop_crowd_1 at blurTransform with dissolve
    play sound s_thud
    show oj date c angry at rightish with vpunch
    oj "Ow! Someone stepped on my foot!"
    p "Just wait a little bit more..."
    show md uniform f neutral at leftish with dissolve
    pt "[md.name] starts disappearing into the crowd."
    md "{size=14}Miss Elizabeth?"
    p "Ok, now!"
    show oj surprised with dissolve
    oj "N-now what!?"
    play music m_funky
    scene black with vpunch
    p "RUN!"
    oj "WHAAAAT!?"

    "You and [oj.name] start running through the crowd."

    scene bg shop_crowd_2 at blurTransform
    show oj date c surprised 
    with dissolve

    $ set_date_step(3)
    if(has_seen_date_step()==False):
        $ see_date_step()    
        oj "A-Are y-you crazy!!?" with vpunch
        "She screams while running."
        p "Come on, she's gonna catch us!"
        oj "T-this is r-ridiculous!" with vpunch
    else:
        oj "W-Why are we doing this again!!?" with vpunch
        "She screams while running."
        p "Come on, she's gonna catch us!"
        oj "T-this is r-ridiculous!" with vpunch


    show oj f with dissolve
    "[oj.name] is being left behind."
    pt "Damn, if she keeps up like that [md.name] will catch up with us!"
    pt "What should I do?"
    menu:
        "Tell her to run faster [date_hint_minus_5]":
            p "Come on, run faster!"
            p "She's gonna catch us!"
            $add_date_score(-5)
            show oj angry with dissolve
            oj "D- Do you think I'm not trying!?"
            oj "These shoes aren't made for running!"
            show oj c with dissolve
            "She catches up to you."
            oj "You should have told me we'd be running!"
            oj "Y- You idiot!"
            pt "Ouch."
            pt "Maybe I should have warned her first..."
        "Encourage her [date_hint_0]":
            p "Come on, we can do it!"
            p "Just a bit more!"
            show oj blush with dissolve
            oj "I-I'm trying my best!"
            show oj c with dissolve
            "She catches up to you."
            oj "T- These shoes aren't made for running, you know?"
            show oj angry with dissolve
            oj "You should have warned me first!"
            pt "Well, I guess she's right."
            p "Just a bit more, we're almost there!"
        "Grab her by the hand [date_hint_10]":
            show oj c with dissolve
            "You slow down and get close to her."
            show oj surprised with vpunch
            oj "W-wait, what are you doing!?" 
            "You grab her by the hand."
            p "Come on, let's go!"
            $add_date_score(10)
            show oj blush with dissolve
            oj "..."
            pt "Hm... [oj.name] is surprisingly quiet..."
            pt "Her hands are also very soft..."

    stop music fadeout 4.0
    scene black with dissolve
    "You and [oj.name] manage to escape from the Shopping Center."
    "You walk through neighboring streets."
    play music m_calm_1
    scene bg streets_out with dissolve
    p "Ok, I think here should be far enough."
    show bg at blurTransform
    show oj date c angry with dissolve
    oj "You {i}think{/i}!?"
    show oj sad with dissolve
    oj "I'm- Aaah... Uhf..."
    oj "{size=14} I-I can't take this..."
    play sound s_thud
    show oj angry with vpunch
    oj "Y-you should have warned me!"
    $ set_date_step(4)
    if(has_seen_date_step()==False):
        $ see_date_step()    
        p "I told you we were gonna run away!"
        show oj blush with dissolve
        oj "Y-Yeah, b-but I didn't think you meant it literally!"
        show oj serious with dissolve
        oj "So what now?"
        oj "We lost [md.name], what's your plan?"
        p "Um... I didn't really think this through..."
        p "There should be a small park ahead, we could hang out there."
    else:
        p "Come on, we've done this before."
        p "You should've been prepared."
        show oj blush with dissolve
        oj "T-That was still too sudden!"
        show oj serious with dissolve
        oj "So what now?"
        p "There's still that park from before. "
        p "We could hang out there."
        

    show oj blush with dissolve
    oj "Hmpf."
    pt "She looks cranky."
    pt "But it doesn't seems she's mad at me."
    pt "I'll take that as a good sign."

    stop music fadeout 4.0
    scene black with dissolve
    "You two arrive at the park."
    play music m_calm_2
    scene bg small_park with dissolve
    $ set_date_step(5)
    if(has_seen_date_step()==False):
        $ see_date_step()  
        p "I think that's the one."
        show bg at blurTransform
        show oj date c serious with dissolve
        oj "Hm, a small park with nothing to do."
        oj "You're really putting your best foot forward, aren't you?"
        pt "Seems she didn't like the park."
        pt "Either that or she's being sarcastic for no reason."
    else:
        p "That's the one."
        show bg at blurTransform
        show oj date c serious with dissolve
        oj "Hmpf. And now we're repeating dates?"
        pt "Seems she didn't like going to the park again."
        pt "Either that or she's being sarcastic as usual."

    pt "What should I do?"
    menu:
        "Let is slide [date_hint_5]":
            pt "I'll just let is slide."
            pt "She's probably cranky from having to run like that."
            pt "I guess that's just part of her personality."
            $add_date_score(5)
            show oj blush with dissolve
            oj "Hmpf."

        "Convince her otherwise [date_hint_10]":
            p "Come on, this is at least a start."
            p "We don't have to worry about [md.name] anymore, right?"
            p "Maybe we can just sit down and relax a little bit."
            p "Isn't this good as well?"
            $add_date_score(10)
            show oj blush with dissolve
            oj "Well, when you put it like that..."
            oj "I guess that isn't as bad as I thought..."
            pt "She changed her mind really fast."
            pt "I'm starting to think all that aggressiveness isn't all that sincere."

        "Talk back to her [date_hint_minus_5]":
            p "Come on, we've already done the hard part!"
            p "Can't you be satisfied just for a little bit?"
            $add_date_score(-5)
            show oj angry with dissolve
            oj "Oh yeah, you make me run like an idiot, then you bring me to the middle of nowhere?"
            oj "Great date!" with vpunch
            show oj blush with dissolve
            oj "I don't even know why I agreed to this."
            pt "Ouch."
            pt "Mental note: don't talk back to her."
            
    p "Either way, let's sit down at least."
    show oj blush with dissolve
    oj "Okay."
    scene bg small_park with dissolve
    "[oj.name] sits down."
    pt "What should I do?"
    menu:
        "Sit closer to her [date_hint_10]":
            scene black with dissolve
            "You sit down in the bench."
            $add_date_score(10)
            show cut oj_date_bench_talk_blush with dissolve
            oj "W-wait, why are you sitting so close!?"
            p "Um? What's wrong?"
            p "Should I move away?"
            oj "N-No, t-that's not what I meant!"
            oj "It's just..."
            oj "I mean..."
            show cut oj_date_bench_talk_angry with dissolve
            oj "I-It's nothing!"
            pt "Huh, I guess she wasn't expecting that."
            p "But this is a date after all, right?"
            p "No harm in getting close."
            show cut oj_date_bench_talk_blush with dissolve
            oj "I-I guess you're right..."

        "Sit away from her[date_hint_15]":
            pt "I shouldn't push her too hard."
            pt "I'll sit a bit far away."
            pt "Give her some space."
            scene black with dissolve
            "You sit down in the bench."
            $add_date_score(15)
            show cut oj_date_bench_talk_away with dissolve
            oj "H-Hey, why are you so far away!?"
            oj "I mean, you can come closer if you want..."
            pt "Oh, that's surprising."
            pt "I guess she's not a lost cause after all."
            show cut oj_date_bench_talk_blush with dissolve
            "You come closer."
            p "Is that better?"
            oj "Y-Yeah, it is..."
            

    scene black with dissolve
    "You and [oj.name] start chatting."    
    scene cut oj_date_bench_talk_smile with dissolve
    pt "Now that we're here, maybe I should ask a question."
    menu:
        "Ask about her parents [date_hint_10]":
            p "Your family seems very strict."
            show cut oj_date_bench_talk_sad with dissolve
            oj "Don't even mention it..."
            pt "[oj.name] looks really sad all of a sudden."
            p "What's wrong?"
            oj "I- I mean..."
            show cut oj_date_bench_talk_sad_smile with dissolve
            oj "I really do love my parents, but..."
            show cut oj_date_bench_talk_sad with dissolve
            oj "Sometimes I feel like they don't give me any space, you know?"
            oj "Specially now that they're overseas."
            p "Oh, they aren't in the country?"
            oj "No, they're spending the year overseas on business."
            show cut oj_date_bench_talk_angry with dissolve
            oj "That's why [md.name] has to follow me all the time."
            show cut oj_date_bench_talk_sad with dissolve
            oj "I know all they want is to protect me..."
            oj "But sometimes I feel like a bird in a cage."
            oj "And there's very little I can do about that."
            show cut oj_date_bench_talk_sad_smile with dissolve
            oj "And I can't complain, you know?"
            oj "I mean- We've got money."
            oj "So I can't say I'm not spoiled..."
            show cut oj_date_bench_talk_sad with dissolve
            oj "But still..."
            oj "I-I don't know, it's weird."
            p "Hey, I understand."
            p "No money in the world could buy you the freedom that you want."
            oj "Well- Kinda."
            oj "I feel like I don't really have-"
            show cut oj_date_bench_talk_sad_smile with dissolve
            oj "Like, {i}agency{/i}?"
            show cut oj_date_bench_talk_sad with dissolve
            oj "It's complicated."
            p "Hey, it's ok."
            p "We can always lose [md.name] again, like we did today."
            $add_date_score(10)
            show cut oj_date_bench_talk_big_smile with dissolve
            oj "Haha, I don't know if it's gonna be as easy next time."
            show cut oj_date_bench_talk_smile with dissolve
            oj "Sorry for rambling..."
            p "Again, it's ok."
            p "It's the kind of stuff you need to get off your chest."
            p "I'm here for that."
            show cut oj_date_bench_talk_big_smile with dissolve
            oj "Thanks [p.name]."
            pt "It's rare to see [oj.name] smiling like that."
            pt "Her situation with her parents seems complicated though."
            pt "I'll try to help whenever I can."

        "Ask about [md.name] [date_hint_minus_5]":
            p "So..."
            p "What's the deal with [md.name]?"
            $add_date_score(-5)
            show cut oj_date_bench_talk_angry with dissolve
            oj "Do we really need to bring her up?"
            p "Well... We've been running from her."
            p "Would be useful to know more details."
            show cut oj_date_bench_talk_blush with dissolve
            oj "Uhhh... Fine."
            show cut oj_date_bench_talk_angry with dissolve
            oj "She's just a maid."
            oj "My parents hired her some years ago to replace an old lady that we had as a maid."
            oj "Since I was growing up by then, they assigned her as my personal maid."
            show cut oj_date_bench_talk_blush with dissolve
            oj "I didn't really mind her at first, honestly."
            show cut oj_date_bench_talk_angry with dissolve
            oj "But when my parents moved overseas, they ordered her to be by my side all the time..."
            oj "And- I don't know."
            oj "She's very strict."
            oj "She will follow an order through, no matter what."
            show cut oj_date_bench_talk_blush with dissolve
            oj "And that gets annoying when the order is \"follow [oj.name] wherever\"."
            p "I can see that."
            oj "I know she's just following orders and all..."
            show cut oj_date_bench_talk_angry with dissolve
            oj "B-But I'm just tired of her face, you know!?"
            show cut oj_date_bench_talk_sad with dissolve
            oj "Uuuhff... It's complicated."
            p "I can tell."
            pt "So she doesn't hate [md.name] per se..."
            pt "Seems like she's just channeling her frustration into her."
            pt "Poor [md.name]."



    scene black with dissolve
    "You and [oj.name] hang out until the afternoon."
    scene bg small_park with dissolve
    show bg at blurTransform
    show oj date c neutral with dissolve
    oj "Well, I guess this is it then."
    oj "This might be enough for now."
    show oj sad with dissolve
    oj "I don't really wanna risk getting in more trouble."
    show oj neutral with dissolve
    oj "Either way, thanks for the date."
    pt "Oh, she already wants to go back?"
    pt "That's interesting."
    pt "Maybe I should ask something..."
    menu:
        "Did you like our date? [date_hint_10]":
            p "Did you like our date?"
            $add_date_score(10)
            show oj blush with dissolve
            oj "Hmm... I guess I did..."
            show oj angry with vpunch
            oj "But don't let that get to your head!"
            show oj blush with dissolve
            oj "It's just..."
            oj "Nice to be alone with someone else, you know?"
            oj "J-Just that!"
            pt "Well, if she says so..."
            pt "It's kinda cute she trying to hide that she had a good time."
            pt "It's kinda what I expected from her, honestly."

        "Are you worried about [md.name]? [date_hint_minus_5]":
            p "Are you worried about [md.name]?"
            show oj angry with dissolve
            oj "[md.name]?"
            $add_date_score(-5)
            oj "Pfft, of course not."
            oj "Who would anyone care about her?"
            oj "She's just a maid."
            pt "Wow. That's cold."
            pt "She acts really angry towards [md.name]."

    p "I see..."

    $ end_date()

    if(date_score>=date_next):
        if(oj.affection<=sceneAffection):
            $increase_affection("oj", 1)            
        p "So..."
        p "Should we go on another one?"
        show oj surprised with dissolve
        oj "A-another date?"
        show oj blush with dissolve
        oj "I-I mean, if you insist..."
        oj "B-but I don't think it will be so easy to get away from [md.name] next time..."
        p "I'll figure something out, you'll see!"
        show oj happy with dissolve
        oj "Fufu, we'll see."
        pt "She seems happy at least."

    else:
        p "So..."
        p "Should we go on another one?"
        show oj surprised with dissolve
        oj "A-another date?"
        show oj serious with dissolve
        oj "Hm... I don't think it would work out."
        show oj neutral with dissolve
        oj "Maybe we can try the same thing again?"
        pt "Damn. Seems like she didn't like our date."
        pt "Maybe I should try again next weekend."

        

    if(date_score>=date_sex):
        p "Also..."
        p "Were you thinking of going somewhere else today?"  
        show oj neutral with dissolve
        oj "Well, I guess not."
        oj "When [md.name] finds me I'll probably have to go back home."
        p "I see..."
        menu:
            "Invite her to your place":
                p "I mean..."
                p "Do you wanna go back to my place?"
                play music m_funky
                show oj surprised with vpunch
                oj "B-b-back to your place!?"
                oj "Y-you mean... to do-"
                p "Only if you want to."
                oj "W-well, I- I-" with vpunch
                show oj neutral with dissolve
                oj "Fufu, this might be a good opportunity."
                pt "Her expression changed completely."
                pt "Either way..."
                p "Let's go then, it's not far from here!"
                jump oj_date_sex
            "Nevermind":
                p "Actually, I just remembered that I have stuff to do today."
                p "Sorry."
                show oj serious with dissolve
                oj "Hm?"
    
    scene black with dissolve
    "You and [oj.name] go your separate ways."
    "You come back to your apartment."
    jump my_room

label oj_date_2:
    $ went_date_oj = True
    $ sceneAffection = 6
    $ pass_time(3)
    stop music fadeout 4.0
    scene black with dissolve

    ##INITALIZE THE DATE TO CHECK FOR STEPS
    $ init_date_step("oj","2")
    
    pt "Hm... still need to figure out where to go..."
    pt "Maybe [oj.name] has some ideas..."
    "You text [oj.name]."
    oj "Hmm... I see..."
    $ set_date_step(0)
    if(has_seen_date_step()==False):
        $ see_date_step()
        oj "Maybe if we went to the Concert Hall..."
        oj "There should be a piano recital tonight."
        p "Hm, the concert hall?"
        p "But aren't those things expensive?"
        oj "You don't need to worry about that."
        p "If you say so..."
    else:
        oj "There's a recital again tonight."
        oj "We could go there."
        p "If you say so..."


    "You and [oj.name] decide on a plan."
    
    $ start_date(15,60,80,"oj")

    play music m_calm_2
    scene bg theather_outside with dissolve
    "Eventually you reach the Concert Hall."
    pt "[oj.name] insisted on me using some fancy clothes..."
    pt "This better work out."
    pt "Now... where would she be..."
    show bg at blurTransform
    show md uniform f neutral at rightish
    show oj date f neutral 
    with dissolve
    pt "Oh, there they are."
    p "Hey [oj.name]!"
    show oj c happy with dissolve
    oj "Hi [p.name]."
    show oj neutral with dissolve
    oj "You're dressed well."
    p "Uhm- Thanks?"
    pt "Should I say something too?"
    menu:
        "Compliment [date_hint_10]":
            p "You look amazing too."
            $add_date_score(10)
            show oj happy with dissolve
            oj "Fufu, thanks."
            pt "She seems genuinely happy with the compliment."
            pt "She's surprisingly easy to please, if you think about it."

        "Don't compliment [date_hint_minus_10]":
            p "..."
            show oj blush with dissolve
            $add_date_score(-10)
            oj "What, aren't you gonna say anything?"
            show oj angry with dissolve
            oj "It takes effort to look like this, you know?"
            pt "Wow. She's angry."
            pt "I really should have said something..."

    show oj neutral with dissolve
    oj "Let's get inside then."
    $ set_date_step(1)
    if(has_seen_date_step()==False):
        $ see_date_step()
        p "But the tickets-"
        show oj happy with dissolve
        oj "I've got front row seats for us."
        p "Oh."
        pt "That was easy."
    else:
        p "And the tickets?"
        oj "I've got them for us."
        p "Thanks."
        oj "Don't mention it."
    scene black with dissolve
    "You two get inside."
    scene bg theather_inside with dissolve
    pt "Wow, she really got front row, huh?"
    show bg at blurTransform
    show oj date c neutral with dissolve
    oj "Come on, sit down."
    p "And [md.name]?"
    oj "She's two rows behind us."
    hide oj with dissolve
    show md uniform f neutral with dissolve
    "You see her sitting closely behind you."
    hide md with dissolve
    show oj date c neutral with dissolve
    p "I see."
    p "Now all we have to do is wait until they turn off the lights."
    oj "Yes. Then we try to get out unnoticed."
    oj "If we're careful we might be able to do it."
    $ set_date_step(2)
    if(has_seen_date_step()==False):
        $ see_date_step()
        p "Any reason why you chose a recital?"
        p "I mean, if all we needed was a dark place we could have gone to the movies."
        show oj happy with dissolve
        oj "Oh, it's because [md.name] hates classical music."
        show oj neutral with dissolve
        oj "I've caught her napping on some recitals already."
        p "Oh."
        p "That's clever."
        show oj happy with dissolve
        oj "Of course it is."
    else:
        pt "I feel bad for [md.name], she'll have to sit through a recital once again."
        pt "At least she's covering for us."
    scene black with dissolve
    "You two wait until the concert starts."
    show bg theather_inside_dark with dissolve
    pt "You know what? The music is actually quite beautiful."
    show bg at blurTransform with dissolve
    show oj date c serious with dissolve
    oj "{size=18}I think we're safe now."
    p "{size=18}Oh, okay."
    oj "{size=18}Now we've got to be very careful..."
    pt "Hm. How are we gonna do this?"
    menu:
        
        "You leave first [date_hint_minus_5]":
            p "{size=18}Maybe I should leave first."
            $add_date_score(-5)
            show oj angry with vpunch
            oj "{size=18}No way!"
            oj "{size=18}What if she notices you?"
            oj "{size=18}Then I'll be stuck here with her!"
            p "{size=18}Oh."
            p "{size=18}You're right."
            show oj serious with dissolve
            oj "{size=18}Of course I am!"
            show oj neutral with dissolve
            oj "{size=18}I'll go first."

        "[oj.name] leaves first [date_hint_10]":
            
            p "{size=18}Maybe you should leave first."
            p "{size=18}If she notices you, then you can say you're going to the restroom or something."
            $add_date_score(10)
            show oj happy with dissolve
            oj "{size=18}That's what I was thinking."
            oj "{size=18}Ok... I'll be going then..."

        "Leave together [date_hint_0]":
            p "{size=18}Maybe we could go together?"
            show oj blush with dissolve
            oj "{size=18}I don't know..."
            oj "{size=18}She might notice if it's the two of us..."
            p "{size=18}I guess you're right."
            show oj serious with dissolve
            oj "{size=18}Of course I am!"
            show oj neutral with dissolve
            oj "{size=18}I'll go first."

    scene bg theather_inside_dark with dissolve
    pt "And there she goes."
    pt "Hm..."
    pt "Doesn't seem like she got noticed."
    "You wait a few minutes."
    pt "Okay, my turn."

    $ set_date_step(3)
    if(has_seen_date_step()==False):
        $ see_date_step()
        pt "As soon as you get up..."
        play music m_tense_2
        show bg at blurTransform
        show md uniform f neutral with dissolve
        pt "W-wait, [md.name]!?"
        "She gets closer to you."
        show md c with dissolve
        md "{size=18}Let's move aside so we don't bother anyone."
        p "{size=18}O-Ok..."

        scene black with dissolve    
        "You two move aside."
        scene bg theather_inside_dark at blurTransform    
        show md uniform c neutral 
        with dissolve
        p "Hey, [md.name], actually-"
        md "Don't worry."
        md "I see what you two are doing."
        pt "Fuck, so she noticed!"
        md "Listen to me carefully."
        stop music
        md "I'll be leaving her in your care."
        p "What?"
        md "I said that I'll be leaving her in your-"
        p "I heard that. Just... why?"
        play music m_calm_2
        md "I think this will be healthy for Miss [oj.name]."
        md "And as far as I know you seem trustworthy."
        p "Umm... Thanks, I guess?"
        md "You're welcome."
        md "You may go."
        md "I just ask you to keep this a secret."
        md "Can you do that?"
        p "Of course!"
        md "I'm glad."
        md "Now go, Miss [oj.name] must be waiting for you."
        p "O-Ok!"
        stop music fadeout 4.0
        scene black with dissolve
        pt "Wait... so [md.name] herself doesn't mind, huh?"
        pt "She's really just doing her job."
        pt "Huh. I wish [oj.name] could know that."
        pt "But she asked me to keep a secret, so..."
        pt "Well. I'm sure things will work out eventually."
    else:
        show bg at blurTransform
        show md uniform f neutral with dissolve
        "[md.name] gets up as soon as you do."
        show md c with dissolve
        md "Escaping again?"
        p "Y-yes..."
        p "Thanks for covering for us."
        md "Don't mention it."
        play music m_funky
        show md sad with dissolve
        md "But why don't you try the movies next time?"
        md "Recitals are so boring..."
        p "S-Sorry..."
        p "H-Hang in there!"
        show md serious with dissolve
        md "I'll try..."
        scene black with dissolve

    "You leave the Concert Hall."   
    
    play music m_calm_1              
    scene bg theather_outside with dissolve
    show bg at blurTransform
    show oj date c neutral with dissolve
    oj "You've finally arrived."
    p "Well, yes."

    menu:
        "That was easy [date_hint_15]":
            p "That was surprisingly easy."
            $add_date_score(15)
            show oj date c happy with dissolve
            oj "Of course it was."
            show oj neutral with dissolve
            oj "This time it was my plan, after all."
            p "I guess you're right..."

        "That was risky [date_hint_0]":
            pt "Maybe I should play it carefully."
            p "That was risky."
            show oj date c angry with dissolve
            oj "What are you talking about?"
            show oj neutral with dissolve
            oj "Everything went according to my plan."
            pt "Well, you could say that..."


    p "So, where now?"
    $ set_date_step(4)
    if(has_seen_date_step()==False):
        $ see_date_step()
        p "I'm not too familiar with this part of town."
        show oj happy with dissolve
        oj "Oh, didn't I tell you?"
        oj "We'll go to the beach."
    else:
        show oj happy with dissolve
        oj "Let's go to the beach."
    
    pt "Wait, the beach!?"
    menu:
        "That would be great! [date_hint_15]":
            p "Oh, that would be great!"
            $add_date_score(15)
            show oj happy with dissolve
            oj "I knew you would like it."
            oj "You'll be able to see me in a bikini again."
            p "W-Well, that's true..."
            p "But I don't say that just because of it, you know?"
            show oj neutral with dissolve
            oj "Fufu, I'm just messing with you."

        "Are you sure? [date_hint_minus_5]":
            p "I mean, are you sure?"
            p "The beach seems... risky."
            $add_date_score(-5)
            show oj serious with dissolve
            oj "What's the matter with you?"
            show oj neutral with dissolve
            oj "Don't you wanna see me in a bikini again?"
            p "Well... You make a fair point..."
            
        
    $ set_date_step(5)
    if(has_seen_date_step()==False):
        $ see_date_step()
        p "But I didn't bring my swimming trunks though."
        show oj happy with dissolve
        oj "We can just buy you some when we get there."
        p "And your bikini?"
        show oj neutral with dissolve
        oj "I've managed to fit it inside my purse."
        pt "Oh..."
        pt "Well, it's indeed quite small..."
        scene black with dissolve
        "You two get a cab and go to the beach."
        "You also stop in the meantime to get you some swimming trunks."
    else:
        p "I didn't bring the trunks from last time..."
        show oj happy with dissolve
        oj "No worries, I can buy you a new pair."
        pt "... that feels like a waste of money."
        pt "But it's not like she minds it."
        scene black with dissolve
        "You two get a cab and go to the beach."
        "You also stop in the meantime to get you another pair of swimming trunks."




    scene bg beach_changing with dissolve
    p "I'm not really comfortable with you buying me stuff, you know?"
    show bg at blurTransform
    show oj date c serious with dissolve
    oj "Come on, it wasn't even expensive."
    p "Well, maybe not for you."
    show oj neutral with dissolve
    oj "Maybe."
    oj "Let's not waste any time and go chang-"
    play music m_ringtone
    "Her phone starts to ring." with vpunch
    show oj angry with dissolve
    $ set_date_step(6)
    if(has_seen_date_step()==False):
        $ see_date_step()
        oj "Crap, it's my parents!"
    else:
        oj "Crap, not again!"
    oj "If [md.name] told them about us..."
    show oj serious with dissolve
    oj "Give me a second."
    p "O-Ok..."
    stop music
    "She picks up the phone and walks away."
    show oj neutral with dissolve
    oj "Hey Mom!"
    show oj f neutral with dissolve
    oj "{size=14}How are you two doing?"
    scene bg beach_changing with dissolve
    oj "{size=8} Me? I was studying..."
    $ set_date_step(7)
    if(has_seen_date_step()==False):
        $ see_date_step()
        play music m_tense_2
        pt "Well, crap."
        pt "Did [md.name] end up telling about us to her parents?"
        pt "If they find out we might be trouble..."
        pt "But would [md.name] just lie like that?"
        pt "I don't know..."
        pt "Let's hope that's not the case."
    else:
        pt "I don't think [md.name] would tell anything to her parents..."
        pt "Maybe it's a random call, just like last time."

    scene black with dissolve
    "After some time, [oj.name] returns."

    play music m_calm_1
    show bg beach_changing at blurTransform
    show oj date c neutral 
    with dissolve
    oj "We're lucky."
    oj "[md.name] didn't tell them anything."
    show oj happy with dissolve
    oj "I bet she's still asleep in the recital."
    p "Y-Yeah, I-I bet."
    menu:
        "Ask about the phone call [date_hint_10]":
            p "So... what did they want?"
            $add_date_score(10)
            show oj neutral with dissolve
            oj "Oh, nothing much."
            oj "They call me all the time, it's nothing special."
            show oj sad with dissolve
            oj "As long as I pick up the phone, at least..."
            oj "If I don't they call [md.name] immediately."
            p "That would have spoiled our plan."
            show oj serious with dissolve
            oj "Yeah, glad they called now."
            oj "If they did while we were swimming it would be a problem..."
            pt "I guess we lucked out again, huh?"
            
        "Don't ask [date_hint_0]":
            pt "I don't think I should ask about the phone call."
            pt "All I need to know is that we're safe."
            pt "At least I hope so."
    
    show oj neutral with dissolve
    oj "With that out of the way, let's get changed."
    show oj happy with dissolve
    oj "I really want to go in the water this time."
    pt "She seems really happy, huh?"
    scene black with dissolve
    "You get changed into the swimming trunks [oj.name] bought for you."
    pt "Man, these are pretty tight..."
    pt "W-was that on purpose?"
    show bg beach_changing with dissolve
    pt "Okay, I'm done."
    pt "Now to wait for [oj.name]..."
    show bg at blurTransform
    show oj bikini f neutral with dissolve
    oj "[p.name], over here!"
    pt "Oh. She's already changed."
    pt "Damn, she looks good in a bikini."
    pt "Should I say something?"
    menu:
        "You look hot [date_hint_15]":
            p "Wow."
            p "You look hot in this bikini."
            $add_date_score(15)
            show oj c happy with dissolve
            oj "Fufu, I'm glad you like it."

        "You look beautiful [date_hint_5]":
            p "You look really beautiful in this bikini."
            $add_date_score(5)
            show oj c neutral with dissolve
            oj "Fufu, thanks."

        "Don't comment [date_hint_minus_10]":
            pt "Maybe I shouldn't say anything..."
            $add_date_score(-10)
            show oj c blush with dissolve
            oj "Aren't you supposed to say something?"
            p "Oh- Sorry!"
            p "Y-You look really-"
            show oj serious with dissolve
            oj "I know."
            pt "I really should have said something..."

            
    show oj c happy with dissolve
    oj "Let's get in the water."

    scene black with dissolve
    show cut oj_date_beach with dissolve
    "You spend the afternoon with [oj.name] on the beach."
    scene black with dissolve

    show bg beach_evening with dissolve
    "You get out of the water."
    p "Well, it's getting quite late."
    show bg at blurTransform
    show oj bikini c neutral with dissolve
    oj "You're right."
    show oj sad with dissolve
    oj "It's almost time to go back already..."
    show oj serious with dissolve
    oj "Though it's strange [md.name] didn't show up..."
    oj "I was sure she would find us as soon as the concert ended."
    pt "Well... she's kinda covering for us."
    pt "It's a shame I can't let [oj.name] know about that."
    p "Maybe we got lucky again."
    show oj neutral with dissolve
    oj "Maybe."
    pt "There's a moment of silence between you two."
    pt "Hm..."
    pt "Maybe I should go for a kiss?"

    menu:        
        "Go for a kiss [date_hint_0]":
            "You reach closer to [oj.name]..."
            show oj serious with vpunch
            "But she stops you."
            oj "We're not there yet."
            p "Oh-"
            p "I thought we were-"
            show oj neutral with dissolve
            oj "Yeah, but not yet."
            pt "Huh. Does she have something against kissing?"
            pt "I mean, she already sent me nudes."
            pt "Sometimes it's hard to understand [oj.name]."
        
        "Don't go for a kiss [date_hint_10]":
            pt "I don't think it's the right choice at the moment."
            $add_date_score(10)

    show oj neutral with dissolve
    oj "So, shall we get going?"

    
    stop music fadeout 4.0
    scene black with dissolve
    "Eventually you two get changed into your regular clothes."

    $ end_date()

    play music m_calm_2
    show bg beach_changing at blurTransform
    show oj date c neutral 
    with dissolve

    if(date_score>=date_next):
        if(oj.affection<=sceneAffection):
            $increase_affection("oj", 1)            
        p "So..."
        p "Should we go on another one?"
        show oj blush with dissolve
        oj "Another date?"
        show oj neutral with dissolve
        oj "Sure!"
        show oj serious with dissolve
        oj "B-but I don't think it will be so easy to get away from [md.name] again..."
        pt "Well... it might be easier than we thought."
        p "We'll have to figure out something else."
        show oj happy with dissolve
        oj "Fufu, we'll see."

    else:
        p "So..."
        p "Should we go on another one?"
        show oj surprised with dissolve
        oj "A-another date?"
        show oj serious with dissolve
        oj "Hm... I don't think it would work out."
        show oj neutral with dissolve
        oj "Maybe we can try the same thing again?"
        pt "Damn. Seems like she didn't like our date."
        pt "Maybe I should try again next weekend."

        

    if(date_score>=date_sex):
        p "Also..."
        p "Were you thinking of going somewhere else today?"  
        show oj neutral with dissolve
        oj "Well, I guess not."
        oj "When [md.name] finds me I'll probably have to go back home."
        p "I see..."
        menu:
            "Invite her to your place":
                p "I mean..."
                p "Do you wanna go back to my place?"
                play music m_funky
                show oj surprised with vpunch
                oj "B-b-back to your place!?"
                oj "Y-you mean... to do-"
                p "Only if you want to."
                oj "W-well, I- I-" with vpunch
                show oj neutral with dissolve
                oj "Fufu, this might be a good opportunity."
                pt "Her expression changed completely."
                pt "Either way..."
                p "Let's go then, it's not far from here!"
                jump oj_date_sex
            "Nevermind":
                p "Actually, I just remembered that I have stuff to do today."
                p "Sorry."
                show oj serious with dissolve
                oj "Hm?"
                
    
    scene black with dissolve
    "You and [oj.name] go your separate ways."
    "You come back to your apartment."

    jump my_room

label oj_date_3:
    $ went_date_oj = True
    $ sceneAffection = 8

    $ pass_time(3)

    ##INITALIZE THE DATE TO CHECK FOR STEPS
    $ init_date_step("oj","3")

    stop music fadeout 4.0
    scene black with dissolve
    
    "You text [oj.name]."
    $ set_date_step(0)
    if(has_seen_date_step()==False):
        $ see_date_step()
        p "Hey, I've got a plan this time."
        oj "What is it?"
        p "You normally go to the Tennis Court today, right?"
        oj "Yes, why?"
        p "Just pretend you're going today, I'll meet you there."
        oj "... and [md.name]?"
        p "Trust me on this one."
        oj "If you say so..."
    else:
        p "Hey, I think we can try the Tennis Court again."
        oj "The Tennis Court?"
        oj "If you say so..."

    "You get ready and head to the Tennis Court."

    $ start_date(10,80,80,"oj")

    play music m_calm_1
    scene bg tennis_day with dissolve
    pt "Ok, here I am."
    pt "I sure hope [md.name] is willing to help me out..."
    $ set_date_step(1)
    if(has_seen_date_step()==False):
        $ see_date_step()
        pt "If what she said last time is true, then she should let us alone pretty easily."
        pt "Either way, let's wait for them."
    else:
        pt "I should wait for them."
    scene black with dissolve
    "You spend some time waiting for [oj.name]."
    scene bg tennis_day with dissolve
    pt "They should arrive at any moment now..."
    oj "[p.name]!"
    pt "There they are."
    show bg at blurTransform
    show oj date f neutral zorder 2 with dissolve
    oj "Hey there."
    p "Hey!"
    p "I've been waiting for you."
    pt "She's even wearing her nicer clothes."
    pt "She's prepared for a date."
    show md uniform f neutral at rightish with dissolve
    pt "And [md.name] is following right behind her."
    show oj c serious with dissolve
    oj "{size=16}Hey..."
    "[oj.name] whispers to you."
    oj "{size=16}What's your plan?"
    oj "{size=16}How do we get rid of [md.name]?"
    menu:
        "I've got this [date_hint_15]":
            p "{size=16}Don't worry, I've got this."
            show oj blush with dissolve
            $add_date_score(15)
            oj "{size=16}When did you get so confident!?"
            p "{size=16}Is that a problem?"
            show oj surprised with dissolve
            oj "{size=16}N-No, of course not!"
            pt "It's cute when she acts out like that."


        "I have a feeling [date_hint_0]":
            p "{size=16}I have a feeling everything will work out."
            show oj serious with dissolve
            oj "{size=16}A feeling? Just that?"
            p "{size=16}Don't worry about it, it's gonna work out."
            show oj neutral with dissolve
            oj "Hmpf."

        "Maybe we'll get lucky [date_hint_minus_5]":
            p "{size=16}Maybe we'll just get lucky."
            $add_date_score(-5)
            show oj angry with dissolve
            oj "{size=16}Lucky!? You're just counting on luck!?"
            oj "{size=16}You're gonna risk it all on some lucky guess!?"
            pt "Oh, she didn't like that one."
            p "Calm down, it's ok."
            p "Trust me."
            oj "Hmpf."

    p "Anyway..."
    p "Today sure is a nice day to practice."
    play music m_funky
    show oj c serious with dissolve
    $ set_date_step(2)
    if(has_seen_date_step()==False):
        $ see_date_step()
        oj "{size=16}What are you talking about!?"
        p "{size=16}Follow me on this one."
    else:
        oj "{size=16}I don't think she'll fall for that again."
        p "{size=16}Come on, follow my lead."
    
    p "I've always wanted to try Tennis, but I've never got the chance."
    show oj c neutral with dissolve
    oj "Really? You don't seem to be the type that does sports."
    p "Well... It's never to late to try, right?"
    p "Maybe you could teach me?"    
    show oj c surprised with dissolve
    oj "Wait, you mean right now?"
    p "Yeah, why not?"
    show oj blush with dissolve
    oj "That's a bit sudden, isn't it?"
    oj "I mean, tennis is not something you can pick up in just one day."
    oj "Even so, you don't even have your gear..."
    p "I think you're right..."
    p "I wish I could just borrow some gear..."
    "You glance at [md.name]."
    pt "Hope she's willing to cooperate."
    "Your eyes meet."
    show md with dissolve
    "She subtly nods at you."
    md "Miss [oj.name], I believe there's still a set of old gear back in the house."
    md "I could drive back and get it for Master [p.name]."
    show oj surprised with vpunch
    oj "Ehh!? You're sure!?"
    show oj neutral with dissolve
    oj "I- I mean, s-sure!"
    oj "Go fetch my old gear back at the house."
    oj "We'll wait for you here."
    md "I'll be back shortly."
    hide md with dissolve
    "[md.name] leaves."
    $ set_date_step(3)
    if(has_seen_date_step()==False):
        $ see_date_step()
        show oj angry with vpunch
        oj "Ok, what the hell was that!?"
        show oj serious with dissolve
        oj "She never, {i}never{/i} just leaves me alone like that."
        oj "Why was that so {i}easy{/i}?"
        pt "I can't really tell her that [md.name] is on our side now..."
        pt "That would make it so much easier..."
        pt "But maybe she can figure that out on her own?"
        p "Maybe it's because of me?"
        show oj blush with dissolve
        oj "Hmpf, as if."
        oj "She's not allowed to leave me alone with anybody."
        oj "You're the more reason for her to stay."
        oj "But this time she just... left."
        p "Well, maybe there's a reason for it."
    else:
        show oj surprised with vpunch
        oj "Is she stupid!?"
        show oj surprised with vpunch
        oj "There's no way she keeps falling for that!"
        p "Like I told you, [md.name] might not be so bad."

    show oj angry with dissolve
    oj "Hmpf."
    p "Either way, now that she left..."
    menu:
        
        "RUN! [date_hint_minus_5]":
            p "RUN!!" with vpunch
            show oj surprised with dissolve
            oj "Wha- Again!?"
            scene black with dissolve
            "You leave the Tennis Court"
            scene bg sports_day  at blurTransform with dissolve
            $ add_date_score(-5)
            show oj date c angry with dissolve
            oj "W-what are you doing!?"
            oj "[md.name] isn't even here anymore!"
            p "Hahaha, I should have seen the look on your face."
            show oj blush with dissolve
            oj "Hmpf."
            pt "She's a bit mad, but it has its charm."

        "Let's get going! [date_hint_5]":
            p "Let's get going then."
            p "I don't think we need to run this time."
            $add_date_score(5)
            show oj serious with dissolve
            oj "Thank god."

    stop music fadeout 4.0
    scene black with dissolve
    "You leave the Sports Center."
    
    $ set_date_step(4)
    if(has_seen_date_step()==False):
        $ see_date_step()
        oj "So... where are we going?"
        p "I've found a very beautiful place at the very edge of town."
        p "I'm sure you'll like it."
        oj "Hmm..."
        oj "We'll see..."

    "You and [oj.name] walk to the Train Station."
    play music m_calm_2
    scene bg train_station with dissolve
    p "So, we just need to take the train and..."
    show bg at blurTransform
    show oj date c sad at rightish with dissolve
    p "Huh?"
    p "What's wrong?"
    show oj surprised with vpunch
    oj "Oh- N-Nothing!"
    show oj blush with dissolve
    $ set_date_step(5)
    if(has_seen_date_step()==False):
        $ see_date_step()
        oj "I- I-m just not used to this-"
    else:
        oj "I'm still not used to this..."
    pt "Oh. She's used to [md.name] driving her everywhere."
    pt "No wonder why she's a bit uncomfortable."
    pt "Should I say something?"
    menu:
        
        "You've never taken the train? [date_hint_minus_5]":
            
            p "Wait, you've never taken a train?"
            $ add_date_score(-5)
            show oj angry with dissolve
            $ set_date_step(6)
            if(has_seen_date_step()==False):
                $ see_date_step()
                oj "N-No, do you have a problem with that!?"
                oj "Do you really need to make fun of me!?"
                show oj sad with dissolve
                oj "I've never been allowed to go into someone else's car, much less a train!"
                pt "Wow."
                pt "There really are people like that, huh?"
                p "Hey, it's okay."
            else:
                oj "We've done this exact same thing last time, asshole."
                oj "Are you that eager to make fun of me!?"
            p "I didn't mean to upset you."
            show oj blush with dissolve
            oj "Hmpf."
            oj "Just follow me."

        "It's ok, just follow me [date_hint_5]":
            p "Hey, it's ok."
            p "Just follow me."
            $ add_date_score(5)
            show oj blush with dissolve
            oj "Okay..."
            pt "She's really quieter than usual."
            pt "It's even cute in a way."

            
        "Calm Down [date_hint_minus_10]":
            p "Hey, calm down."
            p "It's just the train, it's nothing out of this world."
            $ add_date_score(-10)
            show oj angry with vpunch
            oj "Calm down!?"
            oj "Why you're saying that!" with vpunch
            oj "I'm already perfectly calm!" with vpunch
            pt "Oh, wow. That set her off."
            p "Hey, I didn't mean it like that, you know that."
            p "Come on, just follow me."
            show oj serious with dissolve
            oj "Hmpf."

    stop music fadeout 4.0
    scene black with dissolve
    "You get into the train."
    "The trip doesn't take very long."
    "Eventually you reach the your destination."
    play music m_calm_1
    scene bg hill_park with dissolve
    p "Here we are!"
    show oj date c neutral at rightish with dissolve
    $ set_date_step(7)
    if(has_seen_date_step()==False):
        $ see_date_step()
        oj "So it's a park, huh?"
    else:
        oj "Same park from last time, huh?"
    show oj blush with dissolve
    oj "I-It's pretty windy..."
    p "Yeah, we're quite high up here."
    p "Come on, check out the view."
    scene black with dissolve
    "You and [oj.name] go to the edge of the park."
    show bg hill_park_town with dissolve
    p "There it is."
    oj "Wow."
    oj "You can see the whole city from here."
    p "Beautiful, isn't it?"
    oj "..."
    show cut oj_edge_looking with dissolve 
    oj "It really is."
    p "..."
    p "So, what do you think?"
    show cut oj_edge_confused with dissolve 
    oj "Hm?"
    p "Of the park."
    show cut oj_edge_smile with dissolve 
    oj "Oh. I loved it."
    show cut oj_edge_looking with dissolve 
    oj "I feel... really free up here."
    menu:
        "I knew you'd like it [date_hint_15]":
            p "I knew you'd like it."
            show cut oj_edge_confused with dissolve 
            oj "You're pretty confident today, aren't you?"
            $add_date_score(15)
            show cut oj_edge_smile with dissolve 
            oj "I like that."
            "She smiles."
        
        "I'm glad you like it [date_hint_10]":
            p "I'm glad you like it."
            $add_date_score(10)
            show cut oj_edge_smile with dissolve 
            oj "It really {i}is{/i} beautiful."
            oj "Thanks for bringing me here."
            p "Don't mention it."

        "I thought you'd hate it [date_hint_minus_5]":
            p "Really?"
            p "I thought you'd hate it."
            $add_date_score(-5)
            show cut oj_edge_angry with dissolve 
            oj "O-Of course not!"
            oj "Who do you think I am!?"
            oj "I'm still a girl, geez."
            p "Sorry."

    scene black with dissolve
    "After some time, you and [oj.name] find a place to sit down."
    show bg hill_park_bench with dissolve
    p "There, there's some benches over there."
    p "Take a seat."
    scene black with dissolve
    "You sit beside [oj.name]."
    show cut oj_hill_bench_sad_smile with dissolve
    oj "It's really quiet here."
    p "Is that a bad thing?"
    show cut oj_hill_bench_smile with dissolve
    oj "No, I actually like it."
    pt "I don't know why, but that came out a bit sad."
    p "Is something bothering you?"
    show cut oj_hill_bench_confused with dissolve
    oj "N-No!"
    show cut oj_hill_bench_sad_smile with dissolve
    oj "I-I mean..."
    show cut oj_hill_bench_sad with dissolve
    oj "... maybe."
    p "Wanna talk about it?"
    oj "I don't know..."
    pt "Looks like she's ready to open up."
    pt "Maybe I should ask something."
    menu:
        "About her parents [date_hint_15]":
            p "Is it about your parents?"
            $add_date_score(15)
            show cut oj_hill_bench_sad_smile with dissolve
            oj "... yes."
            show cut oj_hill_bench_sad with dissolve
            oj "I mean, it's them who put [md.name] on my ass all the time."
            oj "If it weren't for them, I'd be able to live a normal life."
            show cut oj_hill_bench_sad_smile with dissolve
            oj "Like you, or the other girls from school."
            p "Hey, everyone has their own problems."
            p "Your parents seem tough, but all they want is to protect you."
            p "I don't agree on what they do, but I can see they care about you."
            show cut oj_hill_bench_sad with dissolve
            oj "Maybe..."

        "About [md.name] [date_hint_5]":
            p "Is it about [md.name]?"
            $add_date_score(5)
            show cut oj_hill_bench_sad_smile with dissolve
            oj "In a way... yeah."
            oj "It's just..."
            show cut oj_hill_bench_sad with dissolve
            oj "I really wanted to be able to do this."
            show cut oj_hill_bench_sad_smile with dissolve
            oj "I mean, going out with you, like we're doing right now."
            show cut oj_hill_bench_sad with dissolve
            oj "But every time we go out we need to figure out something to lose [md.name]."
            oj "It would be so much easier if it was..."
            show cut oj_hill_bench_sad_smile with dissolve
            oj "... normal."
            p "Hey, don't worry about that."
            p "What's important is that we're here right now."
            p "Yeah, it's a pain to have to deal with [md.name]..."
            p "But it's not like it's her fault or anything."
            show cut oj_hill_bench_sad with dissolve
            oj "You're right..."

    play music m_calm_2
    show cut oj_hill_bench_sad_smile with dissolve
    oj "It's just that..."
    oj "Some times I feel like I'm trapped, you know?"
    show cut oj_hill_bench_sad with dissolve
    oj "I failed school just so I could live freely a little bit..."
    oj "But even that didn't work."
    $ set_date_step(8)
    if(has_seen_date_step()==False):
        $ see_date_step()
        pt "Wait. Something doesn't sound right."
        p "What do you mean by \"failed school\"?"
        show cut oj_hill_bench_confused with dissolve
        oj "Hmm... I don't think I've ever told you, huh?"
        show cut oj_hill_bench_sad_smile with dissolve
        oj "I mean-"
        oj "I didn't really need the course."
        oj "I failed high school on purpose."
        p "Wait... I don't get it."
        p "So you mean you got bad grades on purpose?"
        show cut oj_hill_bench_sad with dissolve
        oj "... Yes."
        p "Why though?"
        show cut oj_hill_bench_angry with dissolve
        oj "Because I don't want to go to college overseas!"
        show cut oj_hill_bench_sad with dissolve
        oj "I like it here..."
        oj "And if I go, I feel like I'll never live {i}my{/i} life."
        oj "If I were there, in college, I'd be living how my parents want to."
        show cut oj_hill_bench_angry with dissolve
        oj "But {i}I{/i} don't want that!"
        show cut oj_hill_bench_sad with dissolve
        oj "But they'd never understand..."
        pt "Wow. Looks like she's been through a lot."
    else:
        oj "And I still don't want to move overseas."
        oj "But my parents would never understand..."
    p "Have you talked to them about this?"
    show cut oj_hill_bench_confused with dissolve
    oj "Well... I tried."
    show cut oj_hill_bench_sad with dissolve
    oj "But they always say I'll come around."
    oj "They don't take me seriously at all..."
    oj "Sometimes I think they don't really see me as..."
    show cut oj_hill_bench_angry with dissolve
    oj "I don't know, {i}a person{/i}?"
    oj "It's just-"
    show cut oj_hill_bench_sad with dissolve
    oj "It's complicated..."
    pt "[oj.name] seems to be in a bad place right now."
    pt "What should I say?"
    menu:
        "I'm here for you [date_hint_15]":
            p "Hey, I'm here for you."
            p "And to me, you are indeed a {i}person{/i}."
            p "A beautiful, smart, and charming person."
            $add_date_score(15)
            show cut oj_hill_bench_sad_smile with dissolve
            oj "Thanks, [p.name]."
            oj "That means a lot."
            oj "Really."
            p "Don't mention it."
            p "And hey, we're pretty free right now, aren't we?"


        
        "That's rough [date_hint_5]":
            p "That's... rough."
            p "I wish I could do something to help."
            $add_date_score(5)
            show cut oj_hill_bench_sad_smile with dissolve
            oj "I don't think there's anything you can do about it..."
            show cut oj_hill_bench_sad with dissolve
            oj "It's just-"
            oj "Well, that's between me and my parents, after all."
            p "I mean..."
            p "We're pretty free right now, aren't we?"


    
    p "In this moment, we could do anything we want!"
    p "That must count for something, right?"
    show cut oj_hill_bench_smile with dissolve
    oj "I think you're right."
    p "See?"
    p "Let's just enjoy the rest of the day, and forget about out worries."
    p "We're pretty free {i}right now{/i}, and that's what's important."

    scene black with dissolve
    "You spend some more time, chatting in the park bench."
    p "It's starting to get dark..."
    p "Maybe we should go to the station."
    show cut oj_walk_town_angry with dissolve
    "You and [oj.name] walk down the hill."

    oj "Weird... [md.name] didn't even call me this time."
    oj "She should've realized we're gone already."
    oj "Did you say something to her?"
    p "I didn't say anything..."
    show cut oj_walk_town_sad with dissolve
    oj "Last time she also didn't scold me or anything..."
    pt "... this would be so much easier if I could just tell her."
    pt "Even so, I should say something."
    
    menu:
        "Maybe she's rooting for us [date_hint_5]":
            p "I don't know, maybe she's rooting for us?"
            $add_date_score(5)
            show cut oj_walk_town_angry with dissolve
            oj "Maybe..."
            show cut oj_walk_town_sad with dissolve
            oj "But even so, she's not the type go against orders just because of that."
            oj "If my parents find out that she's leaving me alone, she could get fired."
            show cut oj_walk_town_neutral with dissolve
            oj "She wouldn't be dumb enough to do that..."
            pt "..."
            pt "Maybe I should keep quiet..."

        "Maybe we got lucky again [date_hint_0]":
            p "Maybe we just got lucky again."
            show cut oj_walk_town_sad with dissolve
            oj "Maybe..."
            oj "But that's too much of a coincidence to be true."
            show cut oj_walk_town_angry with dissolve
            oj "Maybe she's plotting something?"
            p "I don't know, she doesn't seem the type of person to do that."
            show cut oj_walk_town_sad with dissolve
            oj "I think you're right..."


    "There's a silence between you."
    pt "[oj.name] seems way more open today than she was last time."
    pt "Seems like we're getting used to each other."
    show cut oj_walk_town_neutral with dissolve
    "Your eyes meet."
    pt "This might be time to try something."
    pt "Should I go for a kiss?"
    menu:
        "Kiss [date_hint_15]":      
            show cut oj_walk_town_kiss_1 with dissolve
            "You stop and look at [oj.name]."
            "She looks directly into your yes."
            pt "This feels like the right moment."      
            show cut oj_walk_town_kiss_2 with dissolve
            "As you get closer to [oj.name], she gets ready for a kiss."
            scene black with dissolve
            "Your lips touch each other."
            "You can feel the warmth of her breath."
            "Gently, your lips melt into each other."
            "You can feel her tongue pressing against yours."
            "She gets closer to you while kissing."
            "You can feel her body against yours."
            "Her tongue against your tongue, her chest against your chest."
            "... and maybe something else down there."
            "After some time, [oj.name] breaks your kiss."
            show cut oj_walk_town_kiss_2 with dissolve
            show cut oj_walk_town_kiss_1 with dissolve
            oj "That was..."
            $add_date_score(15)
            oj "... really good."
            p "It really was."


        "Don't kiss [date_hint_0]":
            pt "Maybe that's not the time..."


    $ end_date()   
    
    scene black with dissolve
    "You keep walking in the direction of the train station."
    show bg hill_evening at blurTransform
    show oj date c neutral 
    with dissolve



    if(date_score>=date_next):
        pt "I feel like [oj.name] is way more open today."
        pt "Seems like she really enjoyed our date."

        if(oj.affection<=sceneAffection):
            $increase_affection("oj", 1)        
        menu:            
            "Go to my place":                
                p "Hey."
                oj "Hm?"
                p "Wanna go back to my place?"
                show oj happy with dissolve
                oj "Of course."
                show oj blush with dissolve
                oj "... isn't that obvious?"
                pt "Oh... ok."
                p "Just checking."
                p "Let's go then."
                
                jump oj_date_sex
            "Nevermind":
                pt "But maybe it's better not to call her over."
    else:
        pt "We've had a good time, but it doesn't seem like [oj.name] is in the mood."
        pt "I should try again another day."
        
    
    
    scene black with dissolve
    "You and [oj.name] go your separate ways."
    "You come back to your apartment."
    jump my_room

label oj_date_sex:

    $ start_replay()

    $ has_seen = has_seen_scene("oj_date_sex")

    stop music
    scene black with dissolve
    "You and [oj.name] get to your apartment."
    play music m_sexy
    scene bg room_night with dissolve
    p "Here we are." 
    play sound s_switch
    scene bg room_night_lights
    "You turn on the lights."

    
    image cut oj_sex_01 = Movie(play="cut oj_sex_01.webm")
    image cut oj_sex_02 = Movie(play="cut oj_sex_02.webm")
    
    image cut oj_sex_06 = Movie(play="cut oj_sex_06.webm")
    
    image cut oj_sex_09 = Movie(play="cut oj_sex_09.webm")
    image cut oj_sex_10 = Movie(play="cut oj_sex_10.webm")
    image cut oj_sex_11 = Movie(play="cut oj_sex_11.webm")
    image cut oj_sex_12 = Movie(play="cut oj_sex_12.webm")
    image cut oj_sex_13 = Movie(play="cut oj_sex_13.webm")

    scene black with dissolve

    show cut oj_sex_01 with dissolve
    if(has_seen==False):
        oj "Hm... so this is your place, huh?"
        oj "It's not as bad as I thought it would be."
        pt "That's... good?"
        pt "She probably lives on a mansion, she might not be used to such a small apartment."
    else:
        oj "Fufu... Your place is so simple..."
    oj "It's kinda cute, actually."
    p "T-thanks, I guess?"
    show cut oj_sex_02 with dissolve
    oj "Fufu, you're welcome."
    oj "Such a place just for yourself..."
    oj "It's perfect for things like this."
    oj "Let's get going, shall we?"
    p "What do you mean-"
    play sound s_clothes
    show cut oj_sex_03 with dissolve
    "[oj.name] begins removing her jacket."
    pt "Oh, already?"
    if(has_seen==False):
        pt "I didn't think she'd be so upfront about it."
    else:
        pt "She's always so upfront about it."
    play sound s_clothes
    show cut oj_sex_04 with dissolve
    "She completely removes it."
    "She makes eye contact with you."
    show cut oj_sex_05 with dissolve
    pt "Damn, [oj.name] has some great boobs!"
    pt "The uniform in school doesn't really show it..."
    pt "... but this tight shirt makes them irresistible."
    pt "Fuck, I can't take my eyes off them!"
    show cut oj_sex_06 with dissolve
    oj "Fufu, did you like the view?"
    pt "Damn, her expression says it all."
    p "Y-yeah, how could I not?"
    p "You're really hot [oj.name]."
    oj "Oh, but you haven't seen anything yet."
    play sound s_clothes
    show cut oj_sex_07 with dissolve
    "She starts removing her skirt."
    pt "Wow, already?"    
    if(has_seen==False):
        pt "I thought [oj.name] would be completely different regarding sex."
        pt "I thought she'd be... more of a tease, I guess?"
    else:
        pt "[oj.name] is so hot..."
        pt "At least this time she's not toying with me."
    show cut oj_sex_08 with dissolve
    play sound s_clothes
    pt "Damn, I'm already starting to get a boner."
    pt "I wonder what she would think about it..."
    show cut oj_sex_09 with dissolve
    oj "That's better, don't you agree?"
    p "Fuck yeah!"
    pt "[oj.name] has got an amazing body."
    pt "That semi-transparent pantyhose..."
    pt "And the tight shirt..."
    pt "That's so hot!"
    oj "Oh, already with an erection, I see?"
    pt "So she noticed."
    oj "Sit down, let me help you with that."
    pt "So upfront!"
    p "Ok..."
    scene black with dissolve
    "You sit down by the side of the bed."
    "[oj.name] removes your pants."
    show cut oj_sex_10 with dissolve
    if(has_seen==False):
        oj "Fufu, it's bigger than I thought!"
    else:
        oj "Fufu... It's so big..."
    "She says that while grabbing your cock."
    pt "Fuck, her soft hands around my dick..."
    pt "Feel so good!"
    pt "And she didn't event start moving yet."
    show cut oj_sex_11 with dissolve
    pt "I can see her ass from this angle..."
    pt "Damn, that pantyhose is really erotic."
    pt "Are those pink panties behind it?"
    pt "Either way... [oj.name]'s ass..."
    pt "It's straight up perfect!"
    show cut oj_sex_10 with dissolve
    oj "I guess I should start moving like this..."
    show cut oj_sex_12 with dissolve
    "She slowly strokes your cock back and forth."
    pt "Fuck, she's good at it!"
    pt "Her soft hands slide back and forth, applying gentle pressure."
    p "Fuck, this feels good!"
    oj "Fufu, of course it does."
    oj "Suck a big... hard cock..."
    oj "We're gonna have a lot of fun tonight."
    show cut oj_sex_13 with dissolve
    "She picks up the speed."
    pt "D-damn, she's going faster!"
    oj "Do you like that?"
    pt "Every time she strokes my shaft..."
    pt "It's like an electric current runs through it!"
    p "T-that feels good!"
    p "[oj.name]... if you keep this up..."
    oj "Oh, already?"
    show cut oj_sex_10 with dissolve
    oj "I guess I let myself go a little bit."
    "She stops moving."
    p "What?"
    show cut oj_sex_14 with dissolve
    "She gets up."
    oj "We can't waste that erection on just a handjob."
    oj "There's more fun to be had tonight still..."
    play sound s_clothes
    show cut oj_sex_15 with dissolve
    "She begins removing her top."
    show cut oj_sex_16 with dissolve
    oj "We've only just begun."
    pt "[oj.name]'s breasts!"
    pt "Fuck, they look good!"
    pt "Tonight is gonna be a {i}loooong{/i} night!"
    $add_desire("oj",15)
    stop music
    play sound s_knock
    show cut oj_sex_17 with vpunch
    oj "W-what was that?"
    pt "Wait, the door?"
    pt "But who could it-"
    md "{size=14}Miss [oj.name], are you there?"
    play music m_tense_2
    show cut oj_sex_18 with dissolve
    
    if(has_seen==False):
        oj "Grr, of course!"
    else:
        oj "Come on, AGAIN!?"
    oj "Just when things were starting to get good!"
    oj "Fuck, I swear, she shows up at the worst possible moment!"
    
    if(_in_replay is None):
        if(oj.affection<=6):
            p "Wait, so that  means..."
            oj "Yeah, we'll have to stop here."
            oj "Fuck, that damn [md.name]..."
            md "{size=14}Miss [oj.name]???"
            oj "I'M GETTING OUT!!!" with vpunch
            oj "Sorry for that."
            play sound s_clothes 
            scene black with dissolve
            "She gets back on her clothes."
            scene bg room_night_lights at blurTransform with dissolve
            show oj date c angry with dissolve
            oj "Fuck [md.name]."
            show oj serious with dissolve
            oj "Next time we'll go further."
            show oj f with dissolve
            oj "See you then."
            play sound s_thud
            scene bg room_night_lights with vpunch
            "She slams the door on her way out."
            pt "That was... unexpected."
            "You stand alone in your room, with your dick out."
            pt "Damn, if it were't for [md.name]!"
            scene black with dissolve       
            pt "Now, to take care of this boner..."
            $pass_time(1)
            jump my_room
        else:
            play music m_sexy
            show cut oj_sex_16 with dissolve
            oj "Though... I think I have an idea."
            if(persistent.content_group==False):
                $ renpy.notify("A scene has been filtered due to content settings")
            menu:
                "Continue" if persistent.content_group:
                    oj "Wait just a second."                    
                    scene black with dissolve
                    "[oj.name] goes in the direction of the door."
                    pt "Wait, she's gonna answer the door like that!?"
                    md "M-Miss [oj.name]!"
                    md "W-why a-are you dressed like that!?"
                    "You hear some rustling by the door."
                    
                "Stop here":
                    scene black with dissolve
                    "You decide to stop here."
                    "[oj.name] goes back home with [md.name]."
                    $pass_time(1)
                    jump my_room

    
    
    image cut oj_sex_24 = Movie(play="cut oj_sex_24.webm")
    image cut oj_sex_25 = Movie(play="cut oj_sex_25.webm")
    image cut oj_sex_26 = Movie(play="cut oj_sex_26.webm")
    image cut oj_sex_27 = Movie(play="cut oj_sex_27.webm")
    image cut oj_sex_28 = Movie(play="cut oj_sex_28.webm")
    image cut oj_sex_29 = Movie(play="cut oj_sex_29.webm")
    image cut oj_sex_30 = Movie(play="cut oj_sex_30.webm")
    image cut oj_sex_31 = Movie(play="cut oj_sex_31.webm")
    image cut oj_sex_32 = Movie(play="cut oj_sex_32.webm")
    image cut oj_sex_33 = Movie(play="cut oj_sex_33.webm")
    image cut oj_sex_34 = Movie(play="cut oj_sex_34.webm")
    image cut oj_sex_35 = Movie(play="cut oj_sex_35.webm")

    image cut oj_sex_38 = Movie(play="cut oj_sex_38.webm")

    show cut oj_sex_19 with dissolve
    oj "Come in [md.name], we'll need your help."
    
    if(has_seen==False):
        md "B-but Miss [oj.name], y-you shouldn't be doing this sort of-"
        oj "Exactly."
        oj "That's why you're gonna do it for me."
    else:
        md "M-Miss- You weren't doing-"
        oj "Of course we were!"
        md "Y-You're not thinking of doing this again-"
        oj "Of course I am!"
    show cut oj_sex_20 with dissolve
    
    if(has_seen==False):
        md "EEEEEHHHH!?"
        p "Wait- WHAT?"
        md "I-Is he n-naked!?"
        "She looks at your still hard cock."
    else:
        md "M-Master [p.name]..."
        md "He's already naked-"
        "She looks at your still hard cock."
    show cut oj_sex_21 with dissolve
    oj "Of course he is."
    
    if(has_seen==False):
        oj "[md.name], I want you to do your best to please [p.name]."
        md "B-but Miss [oj.name], t-this is wholly inappropriate!"
        oj "It is an order."
    else:
        oj "[md.name], I want you to do your best to please [p.name] again."
        oj "Just like last time."
        md "B-But Miss-"
        oj "It is an order."
    play sound s_clothes
    show cut oj_sex_22 with dissolve
    oj "Let's start by taking off these clothes."
    if(has_seen==False):
        md "B-But Miss [oj.name]-"
        oj "Relax [md.name]. [p.name] will be gentle with you."
        oj "Aren't you, [p.name]?"
        p "Uh- Y-Yeah!"
        pt "I wasn't expecting that at all!"
        pt "Is this even real!?"
    else:
        md "B-But Miss [oj.name]-"
        oj "Relax [md.name]. It's gonna be just like last time."
        pt "Damn-"
        pt "I can't believe this is happening again!"        
    play sound s_clothes
    show cut oj_sex_23 with dissolve
    "[oj.name] finishes removing [md.name]'s clothes."
    if(has_seen==False):
        pt "Wow, [md.name] got an amazing body too!"
        pt "Such a skinny and tall body..."
        pt "And is that a tattoo too?"
    else:
        pt "[md.name]'s body really is something else..."
        pt "Such a skinny and tall body..."

    oj "So, [md.name]..."
    oj "What are you gonna do?"
    "[md.name] starts blushing."
    md "I-I'll please Master [p.name]..."
    pt "Fuck! Just hearing her say that gets me even harder!"
    oj "Fufu, good girl."
    oj "Now, kneel down."
    scene black with dissolve
    "[oj.name] pushes [md.name] down."
    show cut oj_sex_24 with dissolve
    "She holds [md.name]'s arms."
    pt "Fuck!"
    pt "She's already so close to my cock!"
    "[md.name] keeps staring at your dick."
    "She blushes even more."
    pt "This is just surreal."
    show cut oj_sex_25 with dissolve
    
    if(has_seen==False):
        p "A-are you sure this isn't too much?"
        oj "Relax, she'll like it."
        oj "Besides, she's been messing with our dates."
        oj "Doesn't she deserve some punishment?"
        pt "[oj.name] sure holds a grudge."
        pt "But somehow this sounds more playful than angry."
    else:
        p "A-are you sure this isn't too much?"
        oj "Don't you remember last time?"
        oj "She's into this kind of stuff."
        pt "I guess she's right."

    show cut oj_sex_26 with dissolve
    
    if(has_seen==False):
        p "Y-yeah, but isn't this wrong?"
        p "I-I mean, aren't we forcing her too much?"
        oj "Ow, come on, don't pretend you're not enjoying this."
        oj "She could leave any time, and she hasn't yet."
        oj "What is so hard to understand?"
        "[md.name] keeps staring at your cock while you're discussing with [oj.name]."
    else:        
        "[md.name] keeps staring at your cock."
        md "{size=14} His cock looks so good..."
    md "{size=14} E-excuse me then..."
    show cut oj_sex_27 with dissolve
    pt "W-wait, she started sucking!"
    p "Wait- F-fuck!"
    md "*shrlp* *shrlp*"
    pt "F-fuck! What even is this!?"
    "She gently sucks your cock."
    pt "Fuck, she sucks good!"
    "You can feel her gently moving her tongue around your dick."
    show cut oj_sex_28 with dissolve
    
    if(has_seen==False):
        oj "See, I told you."
        oj "She likes this sort of stuff."
    else:
        oj "See? Just like last time-"
        oj "Fufu..."
    oj "And who could resist such a fine cock right in front of them?"
    oj "No one, no one could."
    p "I- Fuck!"
    pt "I guess she's right."
    show cut oj_sex_29 with dissolve
    md "*shrlp* Mmh- *shrlp*"
    "[md.name] keeps sucking."
    pt "F-fuck, her head is so good!"
    pt "And was that a moan?"
    pt "I-I guess she's really enjoying it."
    show cut oj_sex_26 with dissolve
    md "Mhhm- Master [p.name]..."
    "She stops for a second."
    md "May I go deeper?"
    p "W-well, o-of course!"
    show cut oj_sex_30 with dissolve
    "She instantly starts deepthroating you."
    pt "Wha- Fuck!"
    pt "She's taking it all the way!"
    md "*shrlp* Ggg- Mhm-"
    md "*shrlp* *shrlp*"
    pt "Fuck- The feeling is amazing!"
    pt "And the sounds she's making..."
    pt "Fuck!"
    pt "..."
    pt "Wait, what is [oj.name] doing?"
    show cut oj_sex_31 with dissolve
    
    if(has_seen==False):
        p "Are you masturbating?"
    else:
        p "Are you masturbating again?"
    "You ask while [md.name] is still sucking you."
    oj "Y-Yeah, you've got a problem with that?"
    oj "I-It's hot in here, don't you see?"
    oj "And- Like- I'm..."
    pt "She's at a loss of words."
    oj "I-It's not fair that only you feel good, okay?"
    pt "That's surprisingly cute for her."
    show cut oj_sex_32 with dissolve
    md "Mh- Mhmm *shrlp*"
    "[md.name] continues sucking your dick."
    oj "{size=14}Aaah... Mmhmm..."
    pt "Fuck... [oj.name] is moaning too..."
    pt "Fuck, this feels so good!"
    show cut oj_sex_33 with dissolve
    "[md.name] starts going faster, keeping eye contact with you."
    p "Wait- F-Fuck!"
    pt "The sudden shift in speed..."
    p "Fuck- If you keep this up I'll..."
    md "*shrlp* *shrlp* *shrlp*"
    pt "She continues sucking!!!"    
    show cut oj_sex_34 with dissolve
    oj "Mmmhmm... A-aaah!"
    oj "Hhhhhmmmm...!"
    pt "[oj.name] continues masturbating..."
    pt "S-she's going hard at it!"
    oj "Mmmh- Aaah! Ah- Mmmm...!"
    pt "F-fuck... her moans..."
    show cut oj_sex_35 with dissolve
    pt "With [md.name] sucking me like that..."
    pt "And [oj.name] going that hard..."
    pt "Fuck, I can't take it anymore!"
    p "I- I'm..."
    p "I'm gonna cum!"
    oj "Y-yes, c-cum all over her face!"
    show cut oj_sex_36 with cum1
    show cut oj_sex_36 with cum2
    show cut oj_sex_37 with cum3
    oj "Mmmh- AaaaAAaaaahh!"
    md "Mmmhhnmm..."
    pt "F-fuck!"
    pt "T-that..."
    pt "That was amazing!"
    show cut oj_sex_38 with dissolve
    md "Thanks for the cum Master [p.name]."
    "She says while catching her breath."
    p "Y-yeah..."
    p "A- Are you okay?"
    md "Of course, Master [p.name]."
    md "You've got a really pleasing cock."
    oj "W-what are you two chatting about!?"
    oj "A-and what's with that smile on your face, [md.name]!?"
    oj "Y-You weren't supposed to enjoy that!"
    md "But how could I not, Miss [oj.name]?"
    md "Master [p.name] has got such an amazing dick..."
    md "Did you get a taste of it yet?"
    
    if(has_seen==False):
        oj "Ah- N- N- No..!"
    else:
        oj "Ah- N-Not {i}tonight{/i}!"
    oj "Y-you came in just when I was about to..."

    $add_desire("oj",15)

    if(_in_replay is None):
        if(oj.affection<=8):
            
            oj "B-But either way!"
            oj "T-that's all for today!"
            oj "[md.name], take me home!"
            p "Wait- But I can still keep going-"
            oj "ANOTHER DAY!" with vpunch
            pt "Oh, fuck."
            pt "Something got on [oj.name]'s nerves."
            oj "C-come on, [md.name]."
            md "Yes, Miss."
            scene black with dissolve
            "The two girls get dressed and leave."
            scene bg room_night_lights with dissolve
            pt "Well, {i}that{/i} was unexpected."
            pt "I wouldn't think [md.name] would go that hard..."
            pt "And [oj.name]..."
            pt "Was she jealous?"
            pt "Because [md.name] was sucking my dick?"
            pt "That doesn't make sense, she's the one who brought [md.name] into this."
            pt "Well, either way..."
            pt "That was amazing!"            
            scene black with dissolve
            pt "Now to take care of this boner..."
            $pass_time(1)
            jump my_room
        else:
            md "Master [p.name] is still hard."
            md "Don't you want to try it out?"
            menu:
                "Continue":
                    p "[md.name] is right."
                    p "I could go for another round."
                    oj "W-what do you m-mean!?" with vpunch
                    p "This."                    

                "Stop here":
                    scene black with dissolve
                    "You decide to stop here."
                    "You wait outside with [oj.name] until she finds a cab back home."
                    $pass_time(1)
                    jump my_room


    
    image cut oj_sex_39 = Movie(play="cut oj_sex_39.webm")
    image cut oj_sex_40 = Movie(play="cut oj_sex_40.webm")
    image cut oj_sex_41 = Movie(play="cut oj_sex_41.webm")
    image cut oj_sex_42 = Movie(play="cut oj_sex_42.webm")
    image cut oj_sex_43 = Movie(play="cut oj_sex_43.webm")
    image cut oj_sex_44 = Movie(play="cut oj_sex_44.webm")
    image cut oj_sex_45 = Movie(play="cut oj_sex_45.webm")
    image cut oj_sex_46 = Movie(play="cut oj_sex_46.webm")
    image cut oj_sex_47 = Movie(play="cut oj_sex_47.webm")
    image cut oj_sex_48 = Movie(play="cut oj_sex_48.webm")

    image cut oj_sex_50_in = Movie(play="cut oj_sex_50_in.webm")


    image cut oj_sex_51_out = Movie(play="cut oj_sex_51_out.webm")


    scene black with dissolve
    "You push [oj.name] onto the bed."
    play sound s_thud
    show cut oj_sex_39 with vpunch
    oj "W-wha- What are you doing?"
    p "What does it look like?"
    p "Don't you want to do this?"
    oj "W-well, I do... B-But-"
    oj "That was so sudden!"
    oj "B-Besides, [md.name] is right here-"
    show cut oj_sex_40 with dissolve
    md "I don't mind it, Miss [oj.name]."
    md "Besides, Master [p.name]'s got a really nice cock."
    if(has_seen==False):
        md "I'm sure you will like it."
    else:
        md "I'm sure you remember how it feels..."
    show cut oj_sex_39 with dissolve
    p "See? [md.name] doesn't mind."
    oj "Y-Yeah- B-But!"
    oj "Just..."
    oj "..."
    if(has_seen==False):
        oj "Be gentle, okay?"
        pt "Wow. I wouldn't imagine [oj.name] saying something like this."
        pt "She seemed so confident just a moment ago."
    else:
        oj "I thought we would have tonight just for ourselves..."
    pt "Either way..."
    p "I'll be gentle, don't worry."
    p "I'll put it in now."
    oj "O-Ok..."
    show cut oj_sex_41 with dissolve
    pause 0.9
    show cut oj_sex_42 with dissolve
    oj "Mmmmhhmm- Aaaahh!"
    oj "I-It's in!"
    pt "It just slid inside!"
    pt "She's already so wet... No wonder why it went in so easily."
    pt "[oj.name] feels warm, and tight..."
    pt "Damn, this feels good!"
    oj "Mmmh- I-It's all the way..."
    oj "I-It's too big, it's filling me up!"
    p "Are you ok?"
    oj "Y-yeah, it feels good..."
    p "I'll start moving then."
    show cut oj_sex_43 with dissolve
    "You start slowly thrusting your hips."
    oj "Mmhm- Aaah-"
    oj "Mmhmm..."
    "[oj.name] begins moaning softly."
    pt "Fuck, that's so erotic."
    pt "And her pussy feels amazing!"
    oj "T-This..."
    oj "This feels really good!"
    oj "D-don't... Don't stop!"
    "You notice more wet sounds."
    pt "Wait, is [md.name]..."
    show cut oj_sex_44 with dissolve
    pt "She started masturbating!"
    md "{size=14}Mmmm..."
    pt "She's doing while glancing at us..."
    pt "And she's moaning a little bit too."
    pt "Fuck, seeing this while fucking [oj.name]'s pussy..."
    pt "I can't control myself!"
    show cut oj_sex_45 with dissolve
    "You start thrusting stronger and deeper."
    oj "Mh- Aaah- Uhmmmm!"
    oj "I-It's going deeper!"
    oj "Mhm- Aaaah!"
    oj "I-It's- Mmmh- g-going all the way!"
    pt "[oj.name]'s pussy... is getting even more wet!"
    pt "Her big breasts bounce every time I thrust..."
    oj "Mhm- Oooh... Mmhhm!"
    pt "She's moaning a lot too!"
    pt "Fuck, this is so good..."
    show cut oj_sex_46 with dissolve
    md "{size=14}Mmmm- Aaah!"
    pt "[md.name] is also picking up the pace..."
    pt "She even shifted her bra!"
    pt "[oj.name]'s got big boobs, but [md.name]'s are quite cute as well..."
    pt "Fuck, I can't decide where to look anymore!"
    show cut oj_sex_45 with dissolve
    oj "[p.name]..."
    oj "I wanna feel even more..."
    oj "I'm- I'm starting to feel really good!"
    oj "P-Please..."
    oj "M-Make me feel more good!"
    pt "Fuck, I can't take this anymore!"
    show cut oj_sex_47 with dissolve
    "You lose control, thrusting faster and faster."
    oj "O-ohhh! Y-Yees!"
    oj "Th-that's it! R-tight there!"
    oj "Mmhm- Aaaahh! Y-Yes!"
    pt "I'm not even thinking anymore..."
    "Lewd sounds echo trough the room."
    oj "Mmh- T-this is too good!"
    oj "[md.name] was right... Your cock feels too good!"
    oj "Mmmmmhmm..."
    show cut oj_sex_48 with dissolve
    md "Mmh- Aaaahh...!"
    md "Mmmmmmhn!"
    "[md.name] is furiously masturbating."
    "She's matching the speed of your thrusts with her fingers."
    pt "I wonder what she's thinking about..."
    md "Mmmmh..."
    show cut oj_sex_47 with dissolve
    oj "[p.name]... I'm almost there!"
    oj "I'm... I'm gonna cum!"
    oj "If you keep this up I'm gonna cum!"
    pt "Fuck, that does it!"
    p "I'm cumming too!"
    menu:
        "Cum inside":            
            show cut oj_sex_49_in with cum1
            show cut oj_sex_49_in with cum2
            show cut oj_sex_49_in with cum3
            oj "Mmmh- AAAaaaAAAaaahhh!"
            md "Mmmmmm- Aaahh!"
            pt "Fuck! That was intense!"            
            show cut oj_sex_50_in with dissolve
            oj "It's... all inside me..."
            oj "I can feel it..."
            md "*pant* *pant*"
            md "Well done, Master [p.name]."
            pt "Looks like [md.name] came too..."
            pt "Damn, this was amazing."
        "Cum outside":
            
            show cut oj_sex_49_out with cum1
            show cut oj_sex_49_out with cum2
            show cut oj_sex_50_out with cum3
            oj "Mmmh- AAAaaaAAAaaahhh!"
            md "Mmmmmm- Aaahh!"
            pt "Fuck! That was intense!"                   
            show cut oj_sex_51_out with dissolve
            oj "It's... all over me..."
            oj "I'm all sticky..."
            md "*pant* *pant*"
            md "Well done, Master [p.name]."
            pt "Looks like [md.name] came too..."
            pt "Damn, this was amazing."

    $add_desire("oj",-50)



    scene black with dissolve
    "After a while, you three clean yourselves and get dressed."
    show bg room_night_lights at blurTransform
    show md uniform f neutral at leftish
    show oj date c blush
    with dissolve
    oj "T-that was..."
    oj "Really good."
    show oj neutral with dissolve
    oj "Was it good for you too?"
    p "Yeah, of course!"
    p "Both you and [md.name] are amazing."
    show oj blush with dissolve
    oj "I-I'm glad you think that..."
    show oj sad with dissolve
    oj "Now I gotta go..."
    show oj happy with dissolve
    oj "See you later."
    md "Until next time, Master [p.name]."
    
    scene black with dissolve

    "[oj.name] and [md.name] get back to their car and drive home."
    scene bg room_night with dissolve 
    pt "That was unbelievable!"
    pt "Both [oj.name] and [md.name]..."
    pt "Fuck, they're so hot!"
    pt "I can't even imagine what else we might get into."
    pt "Turns out [oj.name] is also really cute during sex."
    pt "Man, I can't wait."
    scene black with dissolve


    window hide
    $ renpy.end_replay()
    $ unlock_scene("oj_date_sex")
    $ pass_time(1)
    jump my_room

label oj_locker_sex_prep:
    $ sceneAffection = 10

    stop music fadeout 4.0
    pt "Okay, time to change..."
    pt "Wait..."
    play music m_funky
    show oj uniform f neutral with dissolve
    show bg at blurTransform
    pt "[oj.name]!?"

    $ has_seen = has_seen_scene("oj_locker_sex")

    pt "What is she doing here!?"
    if(has_seen ==  False):
        show oj c blush with dissolve
        oj "You're finally here."
        p "[oj.name]?"
        p "What are you doing here?"
        p "And what do you mean by \"finally\"?"
        show oj neutral with dissolve
        oj "Oh, that."
        oj "It's because I've been waiting for you."
        oj "And since you're here..."
    else:        
        show oj neutral with dissolve
        oj "Oh- You've finally arrived."
    $ playIfNotPlaying(m_sexy)
    
    if(will_jd_cockblock()==True):
        if(has_seen==True):
            $ who_cockblock = "oj"
            jump jd_cockblock_locker

    show cut oj_locker_sex_prep with dissolve
    oj "Let's have some sex."

    
    if(oj.affection<sceneAffection):
        $ increase_affection("oj", 1)

    pt "Fuck!"
    pt "She's not wearing any panties!"
    pt "[oj.name] is really straightforward!"
    pt "But we're still in school..."
    pt "What should I do?"



    menu:
        "Have sex":
            if timeOfDay=="morning":
                $ pass_time(1)
            p "How could I say no?"
            p "Come over here."
            jump oj_locker_sex


        "Ask for something else" if (has_seen_scene("oj_locker_sex")):
            p "I'm actually thinking of something else..."
            scene black with dissolve
            if(unlock_desire and oj.affection>=9):
                show screen DesireUI("oj")            
            show bg locker_boy at blurTransform
            show oj uniform c neutral
            with dissolve
            oj "What is it?"
            jump oj_locker_call_menu

        "It's too risky":
            p "Hmm... how to even say that..."
            p "I think it's too risky to do it in school."
            p "I'm sure you'll understand..."
            play music m_funky
            scene bg locker_boy at blurTransform
            show oj uniform c angry
            with vpunch
            oj "Tsk."
            oj "You, of all people, saying that?"
            oj "That's hard to believe."
            p "Ouch."
            p "But seriously, it might be too risky to do it in school."
            p "Let's do this another time, ok?"
            show oj uniform c blush with dissolve
            oj "Hmpf."
            oj "If you say so..."
            scene bg locker_boy with dissolve
            "She gets out of the lockers, slightly angry."
            pt "She didn't like that at all..."            
            scene black with dissolve            
            scene bg locker_boy  with dissolve
            jump locker_choice_menu

label oj_locker_sex:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)

    scene black with dissolve

    "[oj.name] leans against the lockers, and sticks her ass out."
    "Your penis slides inside her with no resistance."
    
    image cut oj_locker_sex_01 = Movie(play="cut oj_locker_sex_01.webm")
    image cut oj_locker_sex_02 = Movie(play="cut oj_locker_sex_02.webm")
    image cut oj_locker_sex_03 = Movie(play="cut oj_locker_sex_03.webm")
    image cut oj_locker_sex_04 = Movie(play="cut oj_locker_sex_04.webm")

    show cut oj_locker_sex_02 with dissolve
    oj "Oooh... Y-Yes!"
    oj "T-That's what I'm talking about...!"
    oj "Aaah-... Mmmhm!"
    oj "Y-Your c-cock!"
    oj "I-It's going all the way!"
    pt "Fuck, [oj.name] is so wet..."
    pt "My dick easily slides in and out!"
    pt "She must have been so horny..."
    show cut oj_locker_sex_01 with dissolve
    pt "Fucking her from behind like this..."
    pt "Her ass is in full view!"
    pt "She's got a modest ass... but that's kinda cute in a way."
    oj "Mhhm... That feels good..."
    oj "Ummhm... I've missed your cock..."
    oj "D-Don't leave me waiting all this time no more, o-okay!?"
    pt "Well... if she asks so..."
    show cut oj_locker_sex_03 with dissolve
    "You start going even faster."
    oj "Oooohhh-!"
    oj "Mmhm- T-That...!"
    oj "F-Fuck, that feels really good!"
    "Pleasure starts building up as you go faster..."
    pt "[oj.name]'s pussy feels really good..."
    pt "And she's getting even more wet!"
    pt "And the way her breasts bounce as I thrust..."
    pt "I can't control myself!"
    show cut oj_locker_sex_04 with dissolve
    oj "Y-Yes! T-that just it!"
    oj "R-Right there, right there!"
    pt "I can feel her pussy squeezing my dick..."
    oj "Oooh... [p.name]!"
    oj "If you keep going like this..."
    p "F-Fuck... I'm almost there!"
    oj "D-Dont..."
    oj "D-Don't you dare cum without me...!"
    oj "I..."
    oj "I'm cumming too..."
    oj "L-Let's... together...!"

    menu:
        "Cum inside":
            show cut oj_locker_sex_05_in with cum1
            show cut oj_locker_sex_05_in with cum2
            show cut oj_locker_sex_05_in with cum3
            oj "Mmhhhmmmmmmmm...!"
            oj "Aahhh... Mmmhm.... aaAaaah!"
            oj "Y-You're..."
            oj "You're really good..."
            oj "And your cum..."
            oj "All inside me..."

        "Cum outside":
            show cut oj_locker_sex_05_out with cum1
            show cut oj_locker_sex_05_out with cum2
            show cut oj_locker_sex_06_out with cum3            
            oj "Mmhhhmmmmmmmm...!"
            oj "Aahhh... Mmmhm.... aaAaaah!"
            oj "Y-You're..."
            oj "You're really good..."
            oj "And your cum..."
            oj "All over me..."

    
    scene black with dissolve
    "After some time, you clean yourselves up."

    $ renpy.end_replay()
    $ add_desire("oj",-50)
    $ unlock_scene("oj_locker_sex")

    scene bg locker_boy at blurTransform
    show oj uniform c neutral
    with dissolve
    oj "That was really good."
    oj "Don't leave me waiting next time, okay?"
    show oj blush with dissolve
    oj "I-I don't like having to ask."

    
    scene black with dissolve
    if(got_changed==False):
        "Eventually, you got changed and went to class."
        $got_changed =True

    jump class

label oj_sit_behind:
    show cut sit_oj with dissolve
    pt "Okay, here I am."
    
    if(oj.affection<4):
        pt "[oj.name] is always on her phone, but at least during class she's paying attention."
        pt "She doesn't really show, but she's got a really great body!"
        pt "I really want to try doing something with her..."

    $ isCommando = oj.desire>=90


    if(isCommando==False):
        $ skirtUp = WeightedChoice([
                                    ("yes", 0.3),
                                    ("no", 0.7)
                                    ])

        if(fakeLuck==True or oj.desire>=70):
                $skirtUp = "yes"

        if(skirtUp=="no"):
            show cut sit_oj_skirt with dissolve
            pt "She's got a fine ass, though."
            pt "I can't start having lewd thoughts right now."
            pt "Class is gonna be hard..."
        
        else:
            show cut sit_oj_panties with dissolve
            pt "HER PANTIES!"
            pt "Her skirt folded over when she sat down!"
            pt "Did she notice?"
            pt "This is a great opportunity."

            menu:
                "Drop an eraser":
                    pt "I gotta be subtle about this..."
                    "You drop your eraser, but nobody seems to notice it."
                    pt "Now to retrieve it..."
                    show cut sit_oj_close with dissolve
                    pt "She's... right there..."
                    pt "Such a tight ass!"
                    pt "I gotta resist the urge!"
                    if(has_pic("pic oj_class_panties") == False):
                        pt "If I'm fast I can take a picture with my phone..."
                        pt "Should I take a picture?"
                        menu:
                            "Yes":
                                $unlock_pic("pic oj_class_panties")
                                play sound s_pic                        
                                hide black
                                show black
                                show pic oj_class_panties with pic_flash
                                pause
                                pt "Yes!"
                                pt "Looks like she didn't notice it."
                                pt "Now I need to act natural."
                            "No":
                                pt "Better not risk it."
                
                    scene cut sit_oj with dissolve
                    "You retrieve your eraser and sit down."
                    pt "Great, now I have a boner..."
                "Do nothing":
                    pt "I should leave it. She's gonna notice sooner or later."
    


    if(isCommando==True):
        stop music fadeout 4.0
        show cut sit_oj_commando_1 with dissolve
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
                show cut sit_oj_commando_2 with dissolve
                pt "Fuck!"
                pt "She's not wearing anything at all!"
                pt "... is this on purpose?"
                pt "Or did she just forget them, somehow?"
                pt "..."
                pt "[oj.name]'s bare ass is just..."
                pt "Damn, I wanna mess with her so bad."
                pt "But it's to risky to do anything in class."                
                show cut sit_oj_commando_1 with dissolve
                "You get back to your seat."
                pt "Well..."
                pt "At least I have a nice view for the class."
                show cut sit_oj_commando_3 with dissolve
                pt "...!"
                pt "Wait..."
                pt "Did she notice me!?"
                pt "She's smiling..."            
                $ add_desire("oj",5)
                pt "So it was on purpose!?"    
                scene black with dissolve
                show cut sit_oj with dissolve
                "She gets back to her original position."
                pt "[oj.name]..."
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

label oj_locker_changing:
    pt "I can see someone!"
    
    play music m_sexy

    if(oj.desire<95):
        show cut ojou_changing with dissolve
        pt "It's [oj.name]!"
        pt "She's in her underwear!"
        oj "This uniform isn't cute enough!"
        oj "I should really ask [md.name] to do some adjustments..."
        pt "[oj.name]'s boobs are surprisingly big!"
        pt "And is that a pink bra?"
        pt "She's so hot..."

        if(has_pic("pic oj_changing") == False):
            pt "If I'm fast I can take a picture with my phone..."
            pt "Should I take a picture?"
            menu:
                "Yes":
                    $unlock_pic("pic oj_changing")
                    play sound s_pic
                    scene black
                    show pic oj_changing with pic_flash
                    pause
                    pt "Yes!"
                    pt "I've got a photo of [oj.name]'s body!"
                    pt "It's a shame my angle is so limited..."
                "No":
                    pt "Better not risk it."
            
            scene black with dissolve
            scene bg locker_boy  with dissolve

            pt "Wow, that was great!"
            pt "I need to thank that pervert teacher one of those days."
            pt "I'll just change real quick!"
    else:        
        image cut oj_locker_mast_1 = Movie(play="cut oj_locker_mast_1.webm")
        show cut oj_locker_mast_1 with dissolve
        pt "Wait..."
        pt "She's masturbating!?" with vpunch
        pt "Fuck!"
        pt "She must be so horny to start masturbating right there in the lockers!"
        oj "Mhm- Ah- Mmmhm!"
        oj "I-It... feels good!"
        pt "I can hear her moaning!"
        pt "And she even took out her breasts!"
        oj "Umm- Aah-!"
        oj "T-this is all [p.name]'s fault!"
        pt "Oh, she's blaming me?"
        pt "I need to fix that asap, then."
        oj "Aah- Hhhm!"
        oj "T-that- That's it!"
        oj "Mmmhmm...!"
        oj "I'm-"
        show cut oj_locker_mast_2 with cum1
        show cut oj_locker_mast_2 with cum2
        show cut oj_locker_mast_2 with cum3
        oj "AaaaAAAaaahh!"
        oj "I- I came..."
        $ add_desire("oj",-20)
        oj "Doing this is school..."
        oj "That's a bit much..."

        scene black with dissolve
        $ unlock_achievement("a_locker_masturbation")
        scene bg locker_boy  with dissolve

        pt "[oj.name] is so horny right now..."
        pt "We need to find time to fuck!"
        pt "Now to take care of this boner and change into my uniform..."
    
    jump hallway

label oj_beach_titjob:

    $start_replay()
    $playIfNotPlaying(m_sexy)
    scene black with dissolve
    "You and [oj.name] manage to get away from [md.name]."
    "You two go to a remote part of the beach."
    

    image cut oj_beach_titjob_1 = Movie(play="cut oj_beach_titjob_1.webm")
    image cut oj_beach_titjob_2 = Movie(play="cut oj_beach_titjob_2.webm")
    image cut oj_beach_titjob_3 = Movie(play="cut oj_beach_titjob_3.webm")
    image cut oj_beach_titjob_4 = Movie(play="cut oj_beach_titjob_4.webm")
    image cut oj_beach_titjob_5 = Movie(play="cut oj_beach_titjob_5.webm")


    show cut oj_beach_titjob_prep with dissolve
    oj "Fufu, we're finally by ourselves."
    pt "Damn."
    pt "Sometimes I forget how hot [oj.name]'s body is."
    pt "And this swimsuit just makes it look better!"
    oj "You were talking about my boobs..."
    oj "Let me do something for you."
    oj "Take off your pants."
    scene black with dissolve
    "[oj.name] gets closer, and kneels down in front of you."

    show cut oj_beach_titjob_1 with dissolve
    "She squeezes your cock in between her breasts."
    pt "Damn, [oj.name]'s are so soft!"
    pt "It feels good just having them against my cock."
    oj "It's so hard already..."
    oj "Is this just from my boobs?"
    p "They feel really good."
    oj "Fufu, I'm glad."
    oj "But I bet this feels even better..."
    show cut oj_beach_titjob_2 with dissolve
    "She starts moving her breasts along your shaft."
    pt "Fuck, she wasn't kidding!"
    p "This feels even better."
    oj "Fufu, of course it does."
    pt "The gentle pressure of her breasts against my cock..."
    pt "It feels unreal!"
    show cut oj_beach_titjob_3 with dissolve
    pt "Her swimsuit shifted to the side..."
    pt "I can see her nipples!"
    pt "Fuck, this feels so erotic!"
    oj "Fufu, were you thinking of something naughty?"
    oj "I can feel you throbbing, you know?"
    p "I was just thinking about how your breasts are amazing."
    oj "They really are, aren't they?"
    oj "But what if I do this..."
    show cut oj_beach_titjob_4 with dissolve
    "She starts licking your tip, while still moving her breasts."
    p "F-fuck!"
    pt "This feels amazing!"
    oj "Mmm... Tastes good..."
    oj "Your cock... it's so nice."
    oj "So hard, in between my breasts..."
    show cut oj_beach_titjob_5 with dissolve
    "She keeps moving and licking."
    oj "Mmmhhmmmm..."
    oj "I can taste your precum..."
    pt "Fuck."
    pt "I can't last any longer like this..."
    p "[oj.name]..."
    p "If you keep this up..."
    p "I'm gonna cum!"
    oj "Mmmh... Go ahead..."
    oj "I wanna feel your cum too."
    pt "Damn-!"
    show cut oj_beach_titjob_6 with cum1
    show cut oj_beach_titjob_6 with cum2
    show cut oj_beach_titjob_7 with cum3
    oj "Fufu, look at how much you came."
    oj "You must really love my breasts."
    oj "Your cum... All over me..."
    oj "Makes me think of all kinds of things..."    
    $ add_desire("oj",15)
    oj "But let's leave that for later."
    oj "Let's clean up before [md.name] finds us."
    scene black with dissolve
    "You clean yourselves up, and return to the beach."
    scene bg beach_evening at blurTransform
    show oj bikini c neutral 
    with dissolve
    oj "That was really hot."
    oj "Next time let's go further, okay?"
    show oj happy with dissolve
    oj "I wanna feel good too, you know?"
    p "Of course!"
    scene black with dissolve
    "Eventually you leave the beach."

    $ renpy.end_replay()
    $ unlock_achievement("a_oj_beach_titjob")
    $ unlock_scene("oj_beach_titjob")    
    $ pass_time(1)
    jump main_map

label oj_changing_sex:

    $start_replay()
    $playIfNotPlaying(m_sexy)
    scene black with dissolve
    "You and [oj.name] manage to get in the changing room with nobody else noticing."
    

    image cut oj_changing_sex_1 = Movie(play="cut oj_changing_sex_1.webm")
    image cut oj_changing_sex_2 = Movie(play="cut oj_changing_sex_2.webm")
    image cut oj_changing_sex_3 = Movie(play="cut oj_changing_sex_3.webm")
    image cut oj_changing_sex_4 = Movie(play="cut oj_changing_sex_4.webm")


    show cut oj_changing_sex_prep_1 with dissolve
    oj "I don't know... I still feel it's too risky."
    p "Don't worry, we just have to be quiet."
    oj "Okay..."
    play sound s_clothes
    show cut oj_changing_sex_prep_2 with dissolve
    "She starts undressing."
    pt "Oh, she's wearing some cute underwear."
    show cut oj_changing_sex_prep_3 with dissolve
    oj "Aren't you gonna undress too?"
    p "Oh, yeah-"
    p "I was just admiring you."
    oj "Hmpf."
    scene black with dissolve
    "You take off your clothes and push [oj.name] into the wall."
    show cut oj_changing_sex_1 with dissolve
    oj "Mmmhm- AaaaaAAhh-!"
    oj "Y-Your cock... it's already all the way inside!"
    pt "[oj.name]'s pussy is already so wet..."
    p "Does it feel good?"
    oj "Ohhh- Y-Yes..."
    oj "We-"
    oj "We can't make too much noise-"
    show cut oj_changing_sex_2 with dissolve
    pt "[oj.name]'s pussy feels amazing!"
    pt "It contracts every time I thrust..."
    pt "It's tighter than usual even."
    pt "Is she nervous?"
    oj "Mh- Aahh-"
    oj "Mmhm-"
    pt "She's suppressing her moans..."
    pt "That's kinda cute actually."
    show cut oj_changing_sex_4 with dissolve
    "You start going faster."
    oj "Oooh- Mmmhmmmm!"
    oj "Y-You-"
    oj "You're going too fast- Mmmhm!"
    p "Does it feel good?"
    oj "O-Of course!"
    oj "Mmh- It's just..."
    oj "It's hard not to moan like that..."
    show cut oj_changing_sex_3 with dissolve
    "You can hear wet sounds every time you thrust."
    p "You're really wet though."
    oj "Y-yes... aaah!"
    oj "It- It's because if feel so good!"
    oj "Y-Your cock- mmhm!"
    oj "And we-"
    oj "We aren't supposed to do it here-"
    oj "B-But if feels so good!"
    show cut oj_changing_sex_4 with dissolve
    "You get closer and closer to the edge."
    p "I'm almost there..."
    oj "M-Me too!"
    oj "Let's go together-!"   
    
    menu:
        "Cum inside":
            show cut oj_changing_sex_5_in with cum1
            show cut oj_changing_sex_5_in with cum2
            show cut oj_changing_sex_5_in with cum3
            oj "Mmmmhhmm- AaaaaAAaaaahhh!"
            $ add_desire("oj",-50)
            "She struggles to contain her orgasm, letting a loud moan slip in."
            oj "F-Fuck... I was too loud!"
            oj "We have to get out fast..."
            oj "A-At least you did it inside..."
        "Cum outside":
            show cut oj_changing_sex_5_out with cum1
            show cut oj_changing_sex_5_out with cum2
            show cut oj_changing_sex_6_out with cum3
            oj "Mmmmhhmm- AaaaaAAaaaahhh!"
            $ add_desire("oj",-50)
            "She struggles to contain her orgasm, letting a loud moan slip in."
            oj "F-Fuck... I was too loud!"
            oj "We have to get out fast..."
            oj "But I'm all covered with your cum..."
            oj "We- We can't get caught!"

    scene black with dissolve
    "You quickly put back your clothes, and dash out of the store."
    show bg town_night at blurTransform
    show oj casual c angry
    with vpunch
    oj "That was too risky!"
    oj "We almost got caught!"
    p "But that's only because you moaned too loud..."
    oj "And who's fault is that!?" with vpunch
    show oj blush with dissolve
    oj "Let's-"
    oj "Let's be more careful next time, okay?"

    scene black with dissolve

    "Eventually you two go your separate ways."


    window hide
    $ renpy.end_replay()
    $ pass_time(1)
    $ unlock_achievement("a_oj_changing_sex")
    $ unlock_scene("oj_changing_sex")    
    jump main_map

label oj_other_girls:
    play music m_calm_2
    p "Hey, [oj.name]."
    show oj c neutral with dissolve
    oj "Hm?"
    p "I've been meaning to ask..."
    p "How do you feel about the other girls?"
    oj "What about them?"
    p "I mean..."
    p "What do you think of them?"
    p "Are you guys doing well?"
    show oj blush with dissolve
    oj "I guess so..."
    show oj neutral with dissolve
    oj "I've been spending some time with [sh.name]."
    oj "Turns out we have a lot of interests in common."
    show oj serious with dissolve
    oj "That also means I've been spending a lot of time with [sp.name] too..."
    show oj angry with dissolve
    oj "They're glued to each other or something."
    show oj neutral with dissolve
    oj "But either way..."
    oj "I also like [pr.name] very much."
    show oj surprised with dissolve
    oj "She's really smart, you know?"
    show oj neutral with dissolve
    oj "And [ot.name]..."
    oj "She's really shy, it seems."
    oj "But we still speak to each other from time to time."
    show oj happy with dissolve
    oj "They're all very fun."
    p "I'm glad you think that."
    show oj neutral with dissolve
    oj "Sure beats staying at home with [md.name], that's for sure."    
    if(pr.affection>=5 or ot.affection>=5 or sp.affection>=5 or sh.affection>=5): 
        stop music
        $ talk_other_girls_oj = True
        show oj neutral with dissolve
        oj "So, you're dating them too, right?"
        play music m_sexy
        p "Oh- Y-Yes..."
        p "How did you know?"
        show oj angry with dissolve
        oj "You know we talk to each other, right?"
        oj "You were bound to come up some time or another."
        p "Is that so..."
        p "Does this bother you?"
        show oj neutral with dissolve
        oj "Hm?"
        oj "Why should it?"
        show oj serious with dissolve
        oj "You think I'd be jealous over such a small little thing?"
        p "Well... Y-you never know, right?"
        show oj angry with dissolve
        oj "Hmpf."
        show oj neutral with dissolve
        oj "So just you know..."
        oj "That doesn't bother me at all."
        show oj blush with dissolve
        oj "In fact, that might be a little bit... interesting."
        pt "Looks like [oj.name] really doesn't mind."
        pt "And her expression..."
        pt "Is she thinking the same thing as me?"
    p "Well..."
    p "See you back in class, then!"
    show oj happy with dissolve
    oj "Okay."
    scene black with dissolve
    "After talking with her, you go back the the hallway."
    jump hallway

label oj_see_movie:
    scene black with dissolve
    p "Hey, [oj.name], wanna go and see a movie?"
    oj "A movie?"
    p "Yeah."
    oj "Right now?"
    p "Yep."
    oj "Hmmmm... D-damn."
    oj "Okay, I think I can."
    oj "I'll get ready and meet you there."
    "You wait a little bit by the mall."
    play music m_calm_2
    scene bg movie_snack with dissolve
    "She should be here any second now."
    show bg at blurTransform
    show oj date f neutral zorder 1 with dissolve
    oj "[p.name]?"
    pt "Oh, there she is."
    show md uniform f neutral at rightish zorder 0 with dissolve
    pt "Oh, [md.name] too."
    pt "That's expected, [oj.name] still can't go out by herself."
    show oj c neutral with dissolve
    oj "Sorry for taking so long."
    show oj blush with dissolve
    oj "I tried to get rid of [md.name], but with no luck..."
    pt "I see..."
    "You nod politely to [md.name]."
    p "Well, let's get going then?"
    show oj neutral with dissolve
    oj "Of course."

    scene black with dissolve
    "You and [oj.name] end up getting tickets for an action movie."
    "You two quickly get to your seats, with [md.name] following closely behind."
    show cut oj_movie with dissolve
    oj "At least she has the decency to seat on the back rows."
    oj "So, movie seems interesting."
    oj "I don't usually watch these kind of movies, let's hope it's good."
    
    scene cut oj_movie_screen with dissolve
    "The movie begins."
    "It's about a secret agent trying to uncover a country-wide conspiracy."
    "It's a mix of action and mystery movie. It seems quite good."

    scene black with dissolve

    if(oj.desire>=80):
        stop music fadeout 4.0
        show cut oj_movie_horny with dissolve
        oj "So..."
        oj "I don't think [md.name] can see us from up there."
        p "Are you thinking of something lewd?"
        play music m_sexy
        oj "Fufu."
        oj "Yes."
        oj "Let me see if I can do this..."
        scene black with dissolve
        "[oj.name] gets on her knees in front of your seat."
        oj "I think this will work..."
        play sound s_clothes
        "She unzips your pants and pulls out your cock."
        oj "Oh, you're hard already?"
        oj "Fufu, that's how I like it [heartEmoji]"
        image cut oj_movie_hj_1 = Movie(play="cut oj_movie_hj_1.webm")

        show cut oj_movie_hj_1 with dissolve
        "She starts stroking your cock."
        oj "[whisper]So hard..."
        oj "[whisper]I bet you've been looking forward to this, haven't you?"
        pt "Well, it's not really something I expected-"
        oj "[whisper]Such big, hard cock..."
        oj "[whisper]It's a shame we can't do much more than this without getting seen."
        oj "[whisper]I bet you'd love to put your cock between my breasts, don't you?"
        p "[whisper]Y-Yeah..."
        oj "[whisper]Fufu. Shame we can't do that right now."
        oj "[whisper]Let's do that another time, then."
        oj "[whisper]Are you already close?"
        oj "[whisper]I can see some precum leaking out-"
        p "[whisper]Yeah, I'm almost there..."
        oj "[whisper]Let me see you cumming, [p.name]."
        show cut oj_movie_hj_2 with cum1
        show cut oj_movie_hj_2 with cum2
        show cut oj_movie_hj_2 with cum3
        "She instantly starts sucking as you begin to cum."
        p "Oh- F-fuck!"
        p "That feels good...!"
        oj "[whisper]Fhufhu... *slrp*"
        show cut oj_movie_hj_3 with dissolve
        oj "[whisper]Suck thick cum..."
        oj "[whisper]That makes me so horny..."
        oj "[whisper]We really need to find some time to do something more than this..."
        $ add_desire("oj",15)
        scene black with dissolve
        "After making sure she's clean, [oj.name] quietly goes back to her seat."
        show cut oj_movie_horny with dissolve
        oj "Did that felt good?"
        p "It was amazing!"
        oj "Fufu, of course it was."
        scene black with dissolve
        "You two try to go back to watching the movie, but by now it's almost ending."
        $ unlock_achievement("a_movie_hj")
    else:
        "The movie ends with the main character destroying the conspirator's headquarters."
        scene bg mall at blurTransform
        show md uniform f neutral at rightish
        show oj date c neutral
        with dissolve
        oj "Well, that was definitely a movie."
        show oj blush with dissolve
        oj "It's not high art, but it's at least entertaining."
        show oj neutral with dissolve
        oj "Not a complete waste of time."
        oj "Either way, it's a fun excuse to get out of the house."
        $ add_desire("oj",5)
        pt "Seems like she didn't {i}really{/i} like the movie..."
        pt "But for her, simply getting out of the house seems to be a good thing."
        pt "And [md.name] didn't really bother us, which is another good thing."

    scene black with dissolve
    "You hang out a bit more in the mall, but eventually it's time to leave."
    "Eventually you go back to town."
    $ pass_time(1)
    jump main_map

label oj_invite_home:
    play music m_calm_2
    show bg at blurTransform
    show oj uniform c neutral 
    with dissolve
    oj "[p.name]."
    p "Oh, hey [oj.name]"
    show oj angry with dissolve
    oj "Is that girl still following you around?"
    p "You mean [jd.name]?"
    p "Well, yes..."
    p "But I haven't seen her since the class finished."
    show oj happy with dissolve
    oj "Good."
    show oj neutral with dissolve
    oj "So, do you want to go to my place?"
    p "You mean..."
    oj "My home, yes."
    pt "Oh. She's very straightforward."
    p "Well, sure!"
    show oj happy with dissolve
    oj "Great!"
    oj "I'll send you the address."
    oj "You can come by anytime you want."
    show oj neutral with dissolve
    oj "Just ring the doorbell by the gates and [md.name] will pick you up."
    p "Okay."
    oj "Glad that's settled."
    if(timeOfDay=="night"):
        oj "Now I'll be going, I have some shopping to do before [md.name] comes."
    else:
        oj "Now I have to go, [md.name] is already waiting outside."
    p "Okay, see you later!"

    $ unlock_oj_home = True
    hide oj with dissolve
    if(timeOfDay=="evening"):
        scene bg hallway_evening with dissolve
    if(timeOfDay=="night"):
        scene bg hallway_night with dissolve
    "[oj.name] leaves the hallway."
    $ renpy.notify("You can now visit "+oj.name+"'s home!")
    return

label oj_invite_home_alt:
    play music m_calm_2
    show bg at blurTransform
    show oj uniform c neutral 
    with dissolve
    oj "[p.name]."
    p "Oh, hey [oj.name]"
    oj "I'll cut straight to the point."
    oj "Do you want to go to my place?"
    p "You mean..."
    oj "My home, yes."
    pt "Oh. She's very straightforward."
    p "Well, sure!"
    show oj happy with dissolve
    oj "Great!"
    oj "I'll send you the address."
    oj "You can come by anytime you want."
    show oj neutral with dissolve
    oj "Just ring the doorbell by the gates and [md.name] will pick you up."
    p "Okay."
    oj "Glad that's settled."
    if(timeOfDay=="night"):
        oj "Now I'll be going, I have some shopping to do before [md.name] comes."
    else:
        oj "Now I have to go, [md.name] is already waiting outside."
    p "Okay, see you later!"

    $ unlock_oj_home = True
    hide oj with dissolve
    if(timeOfDay=="evening"):
        scene bg hallway_evening with dissolve
    if(timeOfDay=="night"):
        scene bg hallway_night with dissolve
    "[oj.name] leaves the hallway."
    $ renpy.notify("You can now visit "+oj.name+"'s home!")
    return

label oj_beach_romance:
    $ has_seen = has_seen_scene("oj_beach_romance")
    scene black with dissolve
    p "So..."
    p "Wanna hang out a little bit more?"
    p "While the sun is up, that is."
    scene bg beach_evening at blurTransform
    show md uniform f neutral at rightish2
    show oj bikini c neutral
    with dissolve
    oj "Oh?"
    oj "Do you have something in mind?"
    p "I might."
    show oj blush with dissolve
    oj "Well... As long as we don't go in the water..."
    oj "... and [md.name] doesn't find a way to ruin it."
    

    if(has_seen==False):
        p "Hmm, in that case..."
        p "Hey [md.name], can I borrow [oj.name] for a second?"
        show oj surprised with dissolve
        oj "W-wait-!"
        show md happy with dissolve
        md "Of course, Master [p.name]."
        md "I'm sure she'll be safe with you."
        p "See, she's okay with it."
        show oj blush with dissolve
        oj "..."
        oj "... when did you two get this close anyway?"
        p "Oh? Is that a hint of jealousy that I hear?"
        show oj angry with vpunch
        oj "O-Of course not!"
        scene black with dissolve
        "You to begin to walk alongside the beach."        
        scene bg beach_evening at blurTransform
        with dissolve
        p "I feel like you and [md.name] are getting along a bit better now."
        show oj bikini c blush at rightish with dissolve
        oj "Well, you could say that..."
        show oj angry with dissolve
        oj "I guess she's not that annoying anymore..."
        show oj blush with dissolve
        oj "And I get that she's just doing her job, but..."
        p "But?"
        show oj angry with vpunch
        oj "But it's still frustrating!"
        oj "Having her follow me around all the time!"
        show oj sad with dissolve
        oj "But I guess that's not {i}her{/i} fault, really."
        "[oj.name] shows a hint of sadness."
        p "... that would be your parents, right?"
        oj "Yeah..."
        show oj serious with dissolve
        oj "Like... I just want to do whatever I want, you know?"
        oj "Instead of having to tell them everything that I do, and everywhere that I go!"
        show oj blush with dissolve
        stop music fadeout 4.0
        oj "I know things have gotten better recently..."
        oj "And I know it's mostly because of you."
        oj "So..."
        show oj sad with dissolve
        oj "T-thanks."
        p "..."
        play music m_funky
        p "... are you okay?" with vpunch
        p "Do you have a fever!?" with vpunch
        p "Because that doesn't sound like you at all!" with vpunch
        show oj angry
        oj "COME ON!" with vpunch
        oj "I'M TRYING TO BE SINCERE HERE!" with vpunch
        oj "CAN'T YOU SEE I'M HAVING A MOMENT!?" with vpunch
        p "Hahahahahahahaha~!"
        show oj blush with dissolve
        oj "Hmpf-"
        oj "[whisper]Can't a girl try to have a goddamn moment in this town!?"
        "She mutters under her breath."
        oj "..."
        show oj happy with dissolve
        oj "Pfft-!"
        "[oj.name] can't help but let out a chuckle."
        p "See- That's more like it."
        stop music fadeout 4.0
        show oj neutral with dissolve
        oj "Aaahhh... I guess it is."
        p "Oh, and we're here."
        scene bg pier_evening with dissolve
        "You two reach the small pier at the edge of the beach."
        play music m_calm_2
        show bg at blurTransform
        show oj bikini c neutral at rightish
        with dissolve
        oj "I guess we walked all the way to the pier already, huh?"
        oj "We should head back before-"
        p "Nah, let's wait a little bit more."
        oj "Hm?"
        show oj blush with dissolve
        oj "Well, if you say so..."
        scene black with dissolve
        "[oj.name] sits by the side of the pier."
        show cut oj_romance_01 with dissolve
        oj "So... the pier was your plan?"
        oj "You know there's people around, right?"
        oj "If you want to get naughty, behind the rocks is the better-"
        p "It's not about that."
        oj "I doubt it."
        p "It's true!"
        p "Come on, let me do my thing."
        p "It's almost time already."
        oj "Hm?"
        "You gesture towards the horizon."
        p "The sun should be setting just about now."
        scene black with dissolve
        oj "The sun?"
        "[oj.name] stands up and gazes towards the sea."
        show cut oj_romance_02 with dissolve
        oj "... so, a sunset?"
        oj "That's your plan?"
        p "Well, it's a bit cliche, but I think it works."
        oj "Fufu~ I guess it does."
        oj "The sunset is probably really beautiful from here."
        p "Not as beautiful as you."
        play music m_funky
        show cut oj_romance_02_blush with vpunch
        oj "...!" 
        oj "O-O-Of course...!"
        pt "I guess that got her by surprise."
        p "You're blushing."
        oj "I-I'm not!" with vpunch
        p "You are."
        stop music fadeout 4.0
        oj "I'M NOT!!!" with vpunch
        scene black with dissolve
        "You two sit at the very edge of the pier."
        show cut oj_romance_03 with dissolve
        play music m_emotional fadein 1.0
        "You two hug each other, gazing at the setting sun."
        oj "... I guess this {i}is{/i} romantic, after all."
        p "I know."
        oj "..."
        oj "... I've always wanted to do this..."
        oj "Being here with you like this... "
        oj "That's something that I thought I'd never be able to do."
        oj "Thanks, [p.name]."
        "You tighten you grip around her waist."
        p "No need to thank me. Let's just enjoy this together."
        "She puts her head on your shoulder."
        "After a moment of silence, she calls to you."
        oj "[p.name]..."
        p "Hm?"
        oj "You know that I love you, right?"
        "Your heart skips a beat."
        pt "Wow, [oj.name] got really sentimental all of a sudden."
        p "I had my suspicions."
        oj "Fufu~ Of course you did."
        "You feel her getting more comfortable on your shoulders."
        pt "What should I say?"
        menu:
            "I love you too":
                p "I love you too [oj.name]."
                oj "Fufu~ Of course you do."
                "She says in a sarcastic tone."
                oj "But I'm glad."
                oj "Really."
            "Remain silent":
                p "W-Well..."
                oj "You don't need to say it anything."
                p "..."
                oj "Let's just stay like this a bit longer..."
        scene black with Dissolve(2.0)
        "You remain together until the sun completely sets."
        oj "I think it's time to go back."
        p "Yeah, it's gonna get dark real soon."
        "You two go back to [md.name]."
        show cut oj_romance_04 with dissolve
        oj "[p.name]..."
        oj "Thanks for today."
        oj "It means a lot."
        p "No need to thank me."
    else:
        scene black with dissolve
        show cut oj_romance_03 with dissolve
        "You and [oj.name] watch the sunset together."
        scene black with dissolve        
        show cut oj_romance_04 with dissolve

    
    oj "Guess I'll see you soon then."
    oj "I still have a curfew, unfortunately."
    p "Maybe I'll drop by your place tonight."
    oj "Fufu~ Feel free."
    oj "Bye, [p.name]."

    scene black with dissolve

    "You two go your separate ways."
    "You return back to town."

    
    $ unlock_scene("oj_beach_romance")
    $ pass_time(1)
    jump main_map



label oj_room:
    $ playIfNotPlaying(m_calm_2)

    if(weekday!="sun" and weekday!="sat" and timeOfDay!="morning"):
        show md uniform c neutral with dissolve
        md "Come on in, Master [p.name]."
        scene black with dissolve    
        "[md.name] lets you in."
        show md uniform c neutral with dissolve
        md "[oj.name] is waiting for you in her room."
        md "Just follow that hallway and enter the door on your left."
        p "Oh, ok!"
        if(md.affection>1):
            pt "It's so weird talking with her while she's working."        
        scene black with dissolve  
    else:
        scene black with dissolve    
        "You come in and lock the door behind you."
        pt "I think [oj.name]'s room is that way..."
       

    scene black with dissolve

    
    if(timeOfDay=="morning"):
        scene bg oj_room_day with dissolve
    elif(timeOfDay=="noon"):
        scene bg oj_room_day with dissolve
    elif(timeOfDay=="evening"):
        scene bg oj_room_evening with dissolve
    elif(timeOfDay=="night"):
        scene bg oj_room_night with dissolve
    elif(timeOfDay=="midnight"):
        scene bg oj_room_night with dissolve

    if(timeOfDay=='night' or timeOfDay=='midnight'):
        $ oj_current_outfit = "pajama"                       
        show oj pajama f happy 
        show bg at blurTransform
        with dissolve
        oj "So you finally arrived."
        pt "Oh, she's wearing her pajamas!"
        show oj neutral with dissolve
        oj "It's been a long time since I had someone other than the maids enter my room."
        oj "You should feel honored!"
    else:    
        $ oj_current_outfit = "casual"                  
        show oj casual f happy 
        show bg at blurTransform
        with dissolve 
        oj "So you finally arrived."
        show oj neutral with dissolve
        oj "It's been a long time since I had someone other than the maids enter my room."
        oj "You should feel honored!"

    jump oj_choice_room

label oj_home_sleep:
    play music m_calm_2
    scene black with dissolve
    "At the end of the day..."
    oj "..."
    oj "... I think I'm getting sleepy already."
    oj "Shall we?"
    "[oj.name] lays on your chest."
    scene cut oj_sleeping with dissolve
    pt "I can feel her breasts pressed against my body."
    pt "Her breathing on my chest..."
    pt "How can she make such a wholesome thing feel lewd?"
    pt "Well- I'm not complaining."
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
    scene bg oj_room_day at blurTransform
    show oj casual c neutral
    with dissolve
    oj "Wake up [p.name]!"
    show oj serious with dissolve
    oj "You sure sleep a lot, don't you?"
    show oj happy with dissolve
    oj "Come on, let's get ready together."
    scene black with dissolve
    "You and [oj.name] get ready for the day."
    "Eventually you two go out."
    jump main_map

label oj_home_pajama:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)

    scene black with dissolve


    
    image cut oj_home_pajama_01 = Movie(play="cut oj_home_pajama_01.webm")
    image cut oj_home_pajama_02 = Movie(play="cut oj_home_pajama_02.webm")
    image cut oj_home_pajama_03 = Movie(play="cut oj_home_pajama_03.webm")
    image cut oj_home_pajama_04 = Movie(play="cut oj_home_pajama_04.webm")
    image cut oj_home_pajama_05 = Movie(play="cut oj_home_pajama_05.webm")
    image cut oj_home_pajama_06 = Movie(play="cut oj_home_pajama_06.webm")


    show cut oj_home_pajama_prep with dissolve
    oj "How does it feel seeing me in my pajamas?"
    pt "More erotic than I expected..."
    pt "There's nothing much about it- it's just a big shirt-"
    pt "But somehow it feels lewd?"
    oj "Fufu- Is that an erection already?"
    oj "Let's not waste any time then-"
    scene black with dissolve
    "[oj.name] lays on her bed."
    oj "Come- let's do it from behind like this."
    "She shifts her panties to the side."
    oj "This is gonna be a good one..."
    show cut oj_home_pajama_01 with dissolve
    "You position yourself between her legs and start thrusting."
    oj "Oooh yes~ That's it!"
    pt "Fuck- Her pussy feels great in this position!"
    pt "And she's more wet than usual too-"
    pt "Is this because we aren't doing it in school?"
    oj "Mmmmhhmm... I can feel your cock hitting the deepest place-"
    oj "Mhhmmm... Amazing!"
    show cut oj_home_pajama_02 with dissolve
    oj "Yes~ Keep thrusting like that!"
    oj "Fufu- Your cock feels amazing!"
    pt "Her pussy is tighter than usual-"
    pt "Is it because of this position!?"
    oj "Mmmhmm... AaaAaah..."
    pt "She's starting to moan pretty hard."
    show cut oj_home_pajama_03 with dissolve
    pt "I can feel my tip hitting her deepest places-"
    pt "Fuck- This feels good!"
    pt "And to be grabbing her nice ass as well..."
    pt "This is amazing!"
    p "I'll start going harder now."
    oj "Wait- Not ye-"
    show cut oj_home_pajama_04 with vpunch
    "You turn her around, grab her leg, and start thrusting."
    oj "aaAAaah-!"
    oj "F-Fuck- I-I wasn't ready- Mmmhmm!"
    pt "Fuck- It feels even better like this!"
    pt "And now I can see her big breasts bouncing around-"
    show cut oj_home_pajama_05 with dissolve
    oj "Oh- N-No! Mmmhm~"
    oj "T-this feels too good!"
    oj "I-I- Mmmhmm!"
    oj "I-I can't think straight!"
    pt "Fuck- The look on her face is so erotic..."
    pt "She's usually very dominant- To see her taken by the pleasure like this..."
    pt "Fuck- That's something else!"
    show cut oj_home_pajama_06 with dissolve
    pt "Her pussy is dripping juices!"
    pt "I can go even faster now..."
    pt "Fuck- I can't contain myself!"
    oj "Mmmhmm- AaaaAAaahh..."
    oj "T-This... Mmmhmm-!"
    oj "T-This is too good-"
    oj "[p.name]- I-I might-"
    p "I'm close too!"
    oj "aaAAAaaahh~ T-Together!"
    show cut oj_home_pajama_07_in with cum1
    show cut oj_home_pajama_07_in with cum2
    show cut oj_home_pajama_07_in with cum3
    oj "AaaAAAAaaaAaaaahhhnnnmmm...!"
    $ add_desire("oj",-50)
    oj "Ooohh~ [p.name]'s cum..."
    oj "It always feels... so good..."
    oj "Inside me..."
    scene black with dissolve
    "You and [oj.name] rest a little bit."
    oj "T-That was..."
    oj "... really good."
    "She says that in a more sincere tone."
    p "It was good for me too."
    oj "[heartEmoji]"

    $ renpy.end_replay()
    $ unlock_scene("oj_home_pajama")
    jump oj_home_sleep

label oj_home_tennis:
    $ start_replay()
    $ ask_time_of_day([("Day", "morning"), ("Evening", "evening"), ("Night", "night")])
    $ playIfNotPlaying(m_sexy)

    scene black with dissolve
    

    
    $ tint_to_show = day_tint
    if timeOfDay=="evening":        
        $ tint_to_show = evening_tint
    if timeOfDay=="night" or timeOfDay=="midnight":        
        $ tint_to_show = night_tint

    image cut oj_home_tennis_01 = Movie(play="cut oj_home_tennis_01.webm")
    image cut oj_home_tennis_02 = Movie(play="cut oj_home_tennis_02.webm")
    image cut oj_home_tennis_03 = Movie(play="cut oj_home_tennis_03.webm")
    image cut oj_home_tennis_04 = Movie(play="cut oj_home_tennis_04.webm")
    image cut oj_home_tennis_05 = Movie(play="cut oj_home_tennis_05.webm")
    image cut oj_home_tennis_06 = Movie(play="cut oj_home_tennis_06.webm")

    show cut oj_home_tennis_prep at tint_to_show with dissolve
    oj "So you have a thing for this uniform?"
    p "Well, is {i}is{/i} a pretty small skirt."
    p "And you've got a big ass, so..."
    oj "Fufu~ You're so straightforward."
    oj "There, let me do something for you."
    scene black with dissolve
    oj "Sit on the bed."
    "[oj.name] gets on top of you."
    "She lowers herself into your cock."
    show cut oj_home_tennis_01 at tint_to_show with dissolve 
    oj "Oooh- That's it!"
    "She rides you while facing away."
    pt "F-fuck! I can't see it, but-"
    pt "[oj.name]'s pussy feels so good in this position!"
    pt "It's going all the way-!"
    show cut oj_home_tennis_02 with dissolve
    oj "Fufu~"
    oj "You like that?"
    oj "You like my pussy?"
    p "Y-yeah!"
    oj "Of course you do."
    oj "It's written all over your face [heartEmoji]"
    show cut oj_home_tennis_03 with dissolve
    pt "D-damn, the way she's riding me-!"
    pt "I-it feels better than usual!"
    oj "Mmhmm- Y-yes..."
    oj "Yes- This is good!"
    oj "And I barely had to shift my uniform!"
    oj "You're right... It's fun to do it like this [heartEmoji]"
    play sound s_clothes
    show cut oj_home_tennis_04 with dissolve
    "[oj.name] throws away her shirt and starts moving faster."
    oj "T-time- Mmhmm-!"
    oj "T-time to do it properly though!"
    pt "Her pussy! She's riding all the way from the tip to the base of my cock!"
    pt "The way she moves-"
    pt "Fuck, that's so good!"
    show cut oj_home_tennis_05 with dissolve
    oj "Mmhmm- Oooh-"
    oj "Y-yes- K-Keep your cock hard like that!"
    pt "D-damn, I can barely see her breasts!"
    pt "They're bouncing so much!"
    pt "I want to grab them-! I wanna grab them so bad!"
    "As you reach around for them..."
    show cut oj_home_tennis_06 with vpunch
    "[oj.name] begins riding even harder."
    pt "F-fuck!"
    oj "Hmm- AaAaah-!"
    oj "D-don't you dare do anything~ Mmhmm!"
    oj "K-Keep it up just like this!"
    oj "I'm almost...!"
    oj "Just like this~ With [p.name]'s cock!"
    oj "I-I'm- I'm cumming!"
    "As if to follow her, you pass over the edge."
    show cut oj_home_tennis_07 with cum1
    show cut oj_home_tennis_07 with cum2
    show cut oj_home_tennis_07 with cum3   
    oj "AaaAAAAAAaaAaAAahhh-!"
    $ add_desire("oj",-50)
    oj "Oooh... Y-yes..."
    oj "Oh, I can feel it inside!"
    oj "So much cum..."
    oj "Yes, that's good..."
    scene black with dissolve
    "You and [oj.name] rest a little bit."

    $ renpy.end_replay()
    $ unlock_scene("oj_home_tennis")
    jump oj_home_sleep

label oj_home_bikini:
    $ start_replay()
    $ ask_time_of_day([("Day", "morning"), ("Evening", "evening"), ("Night", "night")])
    $ playIfNotPlaying(m_sexy)

    scene black with dissolve
    

    
    $ tint_to_show = day_tint
    if timeOfDay=="evening":        
        $ tint_to_show = evening_tint
    if timeOfDay=="night" or timeOfDay=="midnight":        
        $ tint_to_show = night_tint

    image cut oj_home_bikini_01 = Movie(play="cut oj_home_bikini_01.webm")
    image cut oj_home_bikini_02 = Movie(play="cut oj_home_bikini_02.webm")
    image cut oj_home_bikini_03 = Movie(play="cut oj_home_bikini_03.webm")
    image cut oj_home_bikini_04 = Movie(play="cut oj_home_bikini_04.webm")
    image cut oj_home_bikini_05 = Movie(play="cut oj_home_bikini_05.webm")
    image cut oj_home_bikini_06 = Movie(play="cut oj_home_bikini_06.webm")

    show cut oj_home_bikini_prep at tint_to_show with dissolve
    pt "Yeah- that swimsuit is too hot!"
    oj "You're done admiring my body?"
    p "Not yet."
    oj "Fufu, that's cute."
    oj "Come, lay down."
    scene black with dissolve
    "You lay down on the bed, and [oj.name] gets on top of you."
    oj "So hard already..."
    show cut oj_home_bikini_01 at tint_to_show with dissolve 
    "[oj.name] shifts her swimsuit, and slides herself into your cock."
    oj "Mmmhmmmmm-!"
    oj "It feels so good right when it enters [heartEmoji]"
    pt "F-fuck! That was too sudden!"
    pt "[oj.name]'s pussy- In full view like this!"
    pt "This makes me even harder then usual!"
    show cut oj_home_bikini_02 with dissolve
    pt "Her breast have popped out of the swimsuit too-!"
    pt "[oj.name]'s body is straight up amazing!"
    oj "Mmmhmm- Yes~"
    oj "How do you like that?"
    oj "Aren't you amazed by my body?"
    pt "Fuck yeah I am!"
    show cut oj_home_bikini_03 with dissolve
    "She slides up and down, letting your cock reach her deepest spot."
    pt "T-this feels so good!"
    oj "Mmhmm- Yes..."
    pt "Her pussy is so wet as well..."
    pt "She must be feeling it too."
    show cut oj_home_bikini_01 with dissolve
    oj "Fufu- Yeah, give me your cock!"
    oj "Your face says it all..."
    oj "I'm amazing, am I not?"
    pt "Seeing her get cocky like that..."
    pt "Yeah, I can't resist it."
    scene black with dissolve
    oj "W-wait, what are you doing!?"
    "You push [oj.name] onto her bed, and get on top of her."
    oj "W-wait- N-No-!"
    play sound s_thud
    show cut oj_home_bikini_04  at tint_to_show with vpunch
    "Pressing her against the bed, you begin aggressively thrusting."
    oj "N-No-! Mmhmm-!"
    oj "Y-You can't- aAaah!"
    oj "You can't take control like that!"
    "*splat* *splat* *splat*"
    pt "Somehow [oj.name] has gotten even wetter."
    show cut oj_home_bikini_05 with dissolve
    pt "Fuck- Look at how her breasts bounce!"
    pt "The swimsuit can barely restrain them..."
    pt "Yeah, I don't think I can control myself much longer!"
    oj "Oooh- Mmhmmm~"
    oj "aAah..."
    "[oj.name] stops protesting and starts moaning harder."
    show cut oj_home_bikini_06 with dissolve
    oj "Ooh- Mmhmm-!"
    oj "[p.name]'s dick..."
    oj "S-So deep inside me!"
    oj "Ooh~ Mmmhmm-!"
    oj "It feels so good!"
    oj "It feels so good that I might-"
    p "I'm almost there too."
    oj "T-together then! T-together, please!"
    show cut oj_home_bikini_07 with cum1
    show cut oj_home_bikini_07 with cum2
    show cut oj_home_bikini_07 with cum3   
    oj "MMmhmm- AaaAAAAAAaaAaAAahhh-!"
    $ add_desire("oj",-50)
    oj "Ooh- Uuuhf..."
    oj "Y-You... you can't keep doing that..."
    oj "Y-you're gonna break me one of these days..."
    scene black with dissolve
    "You and [oj.name] rest a little bit."

    $ renpy.end_replay()
    $ unlock_scene("oj_home_bikini")
    jump oj_home_sleep


label oj_home_anal:    
    $ start_replay()
    $ has_seen = has_seen_scene("oj_home_anal")    
    $ ask_time_of_day([("Day", "morning"), ("Evening", "evening"), ("Night", "night")])
    $ playIfNotPlaying(m_sexy)

    scene black with dissolve

    "[oj.name] leaves the room to prepare herself."
    pt "..."
    pt "Gotta give time for her to prepare herself."
    pt "I can't just go in sticking into her butt-"
    

    
    $ tint_to_show = day_tint
    if timeOfDay=="evening":        
        $ tint_to_show = evening_tint
    if timeOfDay=="night" or timeOfDay=="midnight":
        $ tint_to_show = night_tint

    image cut oj_anal_01 = Movie(play="cut oj_anal_01.webm")
    image cut oj_anal_02 = Movie(play="cut oj_anal_02.webm")
    image cut oj_anal_03 = Movie(play="cut oj_anal_03.webm")
    image cut oj_anal_04 = Movie(play="cut oj_anal_04.webm")
    image cut oj_anal_05 = Movie(play="cut oj_anal_05.webm")
    image cut oj_anal_06 = Movie(play="cut oj_anal_06.webm")
    image cut oj_anal_07 = Movie(play="cut oj_anal_07.webm")
    image cut oj_anal_08 = Movie(play="cut oj_anal_08.webm")
    image cut oj_anal_09 = Movie(play="cut oj_anal_09.webm")
    image cut oj_anal_10 = Movie(play="cut oj_anal_10.webm")
    image cut oj_anal_11 = Movie(play="cut oj_anal_11.webm")
    image cut oj_anal_12 = Movie(play="cut oj_anal_12.webm")
    image cut oj_anal_13 = Movie(play="cut oj_anal_13.webm")
    image cut oj_anal_14 = Movie(play="cut oj_anal_14.webm")
    image cut oj_anal_15 = Movie(play="cut oj_anal_15.webm")
    image cut oj_anal_16 = Movie(play="cut oj_anal_16.webm")
    image cut oj_anal_17 = Movie(play="cut oj_anal_17.webm")
    image cut oj_anal_18 = Movie(play="cut oj_anal_18.webm")
    image cut oj_anal_19 = Movie(play="cut oj_anal_19.webm")
    image cut oj_anal_20 = Movie(play="cut oj_anal_20.webm")

    oj "... done."
    p "Oh!"
    show cut oj_anal_prep at tint_to_show with dissolve
    oj "O-Okay, I'm ready."
    "[oj.name] comes back into the room, no panties this time."
    oj "Honestly, that's embarrassing..."
    p "We don't have to do it if you don't want to."
    oj "S-Shut up!"
    oj "L-Let's just do it, okay!?"

    scene black with dissolve
    oj "Where's the lube?"
    p "Here. Let me help you."
    "You place [oj.name] on the edge of the bed."
    show cut oj_anal_01 at tint_to_show with dissolve 
    "She sticks her butt out."
    pt "Fuck-! What a view!"
    pt "[oj.name]'s bare ass, right in front of me..."
    pt "That instantly got me hard!"
    show cut oj_anal_02 with dissolve 
    oj "C-come on!"
    oj "Are you gonna keep staring at it forever?"
    oj "It's not even the first time you've seen me..."
    p "Oh, sorry."
    p "I was just admiring you."
    oj "Hmpf~!"
    scene black with dissolve
    "You squeeze a good amount of lube on her ass."
    oj "E-Eeeek~!"
    oj "I-It's cold-!"
    p "It's gonna get hot in no time though..."
    "You massage her asshole, spreading the lube."
    show cut oj_anal_03 at tint_to_show with dissolve 
    "You slip one finger inside her."
    oj "Ah- W-w-wait~!" with vpunch
    "Her sphincter tightens around your finger."
    oj "M-Move slower!" with vpunch
    p "I'm already going pretty slow-"
    oj "J-Just give me some time, okay!?"
    show cut oj_anal_04 with dissolve 
    oj "T-that's still a bit weird- Mmhm~!"
    p "But does it feel good?"
    oj "Y-yeah, but-"
    oj "mHmm~!"
    "[oj.name] lets out a moan."
    pt "Oh, I can tell she's into it."
    show cut oj_anal_03 with dissolve 
    p "Don't worry- we have plenty of time."
    "You keep teasing [oj.name] until she's comfortable moving on."
    scene black with dissolve
    oj "Mmhmmm... I-I think I can take it now..."
    show cut oj_anal_05 at tint_to_show with dissolve 
    "You stare at [oj.name]'s lubed up asshole."
    pt "Fuck- That's so erotic..."
    pt "I didn't think [oj.name] would get used to anal this fast..."
    pt "Fuck, I want to fuck this asshole so bad!"
    "You move towards her, ready to penetrate her ass-"
    show cut oj_anal_04 with vpunch 
    oj "W-wait wait wait!"
    oj "N-Not like this!"
    scene black with dissolve
    oj "Let me get on top."
    p "Oh? So you wanna take the lead?"
    oj "O-of course-!"
    oj "If I let you fuck me like that, you'll tear me apart!"
    pt "She's not wrong..."
    show cut oj_anal_06  at tint_to_show with dissolve 
    "You get on the bed while [oj.name] rides you."
    "Your erect cock pressed up against her firm ass cheeks."
    pt "F-fuck-!"
    pt "Her ass is sandwiching my cock!"
    pt "I can barely control myself-"
    oj "S-so hard already!"
    show cut oj_anal_07 with dissolve 
    oj "You've really been waiting for this, huh?"
    p "Well..."
    oj "Hmpf!" with vpunch
    oj "What a pervert...!"
    p "I'm not the only one here enjoying this."
    oj "S-shut up!"
    oj "I'm just gonna do it, okay?"
    show cut oj_anal_06 with dissolve 
    oj "J-Just slide it in and..."
    show cut oj_anal_08 with dissolve 
    pause 0.9
    show cut oj_anal_09 with dissolve 
    oj "Mmmmh-...!" with vpunch 
    oj "I-it's in!"
    "She slides your cock inside her, in one smooth motion."
    pt "F-fuck! I can feel her warmth all over my dick!"
    oj "Mmmh- aAah..."
    oj "W-why did that felt so good...?"
    show cut oj_anal_10 with dissolve 
    oj "Mmhmm..."
    "[oj.name] pants and moans."
    pt "She can't hide her pleasure..."
    oj "...mHmm... T-This..."
    oj "J-Just stay still like this okay?"
    show cut oj_anal_11 with dissolve 
    "You feel her insides adjusting to the girth of your cock."
    "Her asshole tightens and loosens up rhythmically, accepting your cock."
    oj "mmmhHhhm..."
    "You haven't even touched her pussy, but you can tell [oj.name]'s already pretty wet."
    pt "This is gonna be good~"
    oj "I'll start moving okay!?"
    oj "Stay still!"
    show cut oj_anal_12 with dissolve 
    "[oj.name] rides on your cock."
    p "F-fuck!"
    "The sudden rush of pleasure gets you by surprise."
    oj "Oh- mmmHhhhm-!"
    "[oj.name] immeadiatly starts moaning."
    oj "F-fuck-!"
    oj "W-why does it have to be so good~!"
    show cut oj_anal_13 with dissolve 
    oj "Aaah... Mhhhmm..."
    "[oj.name] closes her eyes, focusing on the sensation in her ass."
    oj "AaAaahh... G-good~"
    oj "Y-Your cock- Mmhmm-!"
    oj "I-I can feel it so deep~"
    oj "Mmhmm~!"
    show cut oj_anal_14 with dissolve 
    "You cock smoothly sides in and out of [oj.name]."
    pt "D-damn, this feels so good!"
    pt "And so tight!"
    "The extra tightness makes it even more stimulating."
    pt "I can't stand still anymore-"
    show cut oj_anal_15 with dissolve 
    "You grab [oj.name]'s legs, and begin moving your hips as well."    
    oj "Oooh- Mmhhhmmm-!"
    oj "A-Aaah~...!"
    pt "I was expecting for her to object but-"
    oj "Mhhmmmm-!"
    pt "She's really into it!"
    show cut oj_anal_16 with dissolve 
    "You both instinctively start moving faster."
    pt "F-fuck, [oj.name]'s ass feels amazing!"
    pt "And this view-"
    pt "There's something so erotic seeing [oj.name] get this wet without even touching her pussy!"
    pt "It's going so deep- I can feel my tip pushing against her insides!"
    show cut oj_anal_17 with dissolve 
    oj "Oh- [p.name]~!"
    oj "Mmhm-! I-It's so good~!"
    oj "I-I..."
    oj "I can't-!"
    "You feel [oj.name]'s legs losing strength."
    pt "She must be really close..."
    oj "I-I'm really-"
    play sound s_thud
    show cut oj_anal_18 with vpunch 
    "[oj.name] starts riding you faster and faster."
    p "W-wait-!"
    pt "That was too sudden! I almost came-"
    "*splat* *splat* *splat*"
    "Enough juices have dripped from [oj.name] to get your lower body drenched."
    oj "Aaah- Mmhmmm-!"
    show cut oj_anal_19 with dissolve 
    oj "Oh- FUCK!"
    oj "I can't believe it-! mmHhhm~!"
    oj "I'm almost-"
    oj "I'm almost cumming from my ass!"
    oj "T-this can't be- mHHmmmh...!"
    show cut oj_anal_20 with dissolve 
    "In a desperate final push, both of you increase the speed one final time."
    oj "OoOOoooh~ T-that's it!"
    oj "Mmmh--! F-from my ass!"
    oj "Ah- I-It's coming-!"
    p "Me too!"
    show cut oj_anal_22 with cum1
    show cut oj_anal_22 with cum2
    show cut oj_anal_22 with cum3   
    oj "AaAaah- OoooOOooooOoohh~!!!"
    $ add_desire("oj",-50)
    "You end up cumming deep inside her."
    oj "Mmmhmmmm-! T-this is-"
    show cut oj_anal_21 with dissolve 
    oj "A-Ahh... *pant* *pant*"
    oj "Hmmmm- Uhff...!"
    oj "I-I can feel... Y-Your hot cum... all the way inside me..."
    p "T-that was amazing..."
    pt "Fuck, that felt good."
    scene black with dissolve
    "After a moment, you clean yourselves up."
    oj "..."
    oj "... I still don't understand how this felt so good."
    p "Are you complaining?"
    oj "N-No-!"
    oj "I-It's just..."
    oj "M-Maybe we can do this again some other time..."
    oj "..."
    oj "... once my butt stops hurting."
    "You and [oj.name] rest a little bit."

    $ renpy.end_replay()
    $ unlock_scene("oj_home_anal")
    jump oj_home_sleep


label oj_pentup_visit:
    $ has_seen =  has_seen_scene("oj_visit_sex")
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
    oj "[oj.name]."    
    play music m_calm_2
    pt "Oh, [oj.name]!"
    pt "... why does she sound angry?"
    if(has_seen==False):
        pt "Also, why is she here this late at night?"
    else:
        pt "I wonder what it is this time..."
        pt "... though I do have an idea of what it could be."
    "You open the door for her."
    play sound s_sliding_door
    show cut oj_visit_sex_prep with dissolve
    if(has_seen==False):
        oj "Does your doorbell even fucking work!?"
        p "Oh-!"
        p "No... it doesn't."
        p "None of them work since that time the building-"
        oj "I don't care!" with vpunch
        pt "Oh, she's {i}real{/i} mad."
        oj "How the hell was I supposed to know that!?" with vpunch
        p "It just never came up, so I guess I never told you."
        p "But come on, come inside."
        "You gesture towards your apartment."
        oj "Hmpf!"
        oj "Stupid doorbell..."
    else:
        oj "..."
        p "Let me guess..."
        p "You forgot the doorbell doesn't work, right?"
        oj "... maybe."
        oj "You should sue your landlord."
        p "That's a bit too extreme..."
        p "Here, come inside."
    
    scene black with dissolve
    "You welcome [oj.name] into your place."
    scene bg room_night_lights at blurTransform
    show oj casual c angry
    with dissolve
    oj "..."
    p "How long have you been waiting out there?"
    show oj blush with dissolve
    oj "... I don't wanna talk about it."
    if(has_seen==False):
        p "Sorry, if I knew you'd come I would have told you."
        oj "I-It's okay, I know it's not your fault..."
        show oj casual c angry with dissolve
        oj "Except for choosing to live in a such rundown place."
        pt "I guess anywhere is rundown when compared to her home."
        p "Hey, the rent is cheap."
        p "And I'm living off my savings, so the cheaper the better."
        p "By the way, where's [md.name]?"
        p "I doubt she would let you come all the way over here by yourself."
        show oj happy with dissolve
        oj "Oh, [md.name]?"
        oj "Don't worry- She didn't {i}see{/i} me going out."
        oj "I made sure of that, fufu."
        pt "..."
        pt "That chuckle sounds ominous..."
        pt "I hope [md.name] is okay."
        show oj neutral with dissolve
        oj "So, let's not waste time."
        play sound s_clothes
        "[oj.name] starts taking off her clothes."
        p "Wait wait wait, what's with that all of a sudden!?" with vpunch
        show oj angry with dissolve
        oj "Oh, you still haven't got it?"
        play music m_sexy
        show oj horny with dissolve
        oj "Why would I even come here if not for {i}that{/i}..."
        "She stares directly at your cock."
        oj "We haven't done it in a while, right?"
        oj "Let's fix that."
        oj "I'm really horny right now."
        scene black with dissolve
    else:
        p "So... you managed to sneak out again?"
        show oj happy with dissolve
        oj "Yes!"
        oj "This time [md.name] didn't even object, fufu."
        pt "Poor [md.name], what has [oj.name] done to you?"        
        play music m_sexy
        show oj horny with dissolve
        oj "So..."
        "[oj.name] looks at you while taking off her ribbon."
        oj "Let's get started, shall we?"
        scene black with dissolve
    jump oj_visit_sex

label oj_visit_sex:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)
    
    scene black with dissolve

    oj  "Come on, pull it out already!"
    oj "And get on the bed!"
    oj "I wanna try something..."

    image cut oj_visit_sex_01 = Movie(play="cut oj_visit_sex_01.webm")
    image cut oj_visit_sex_02 = Movie(play="cut oj_visit_sex_02.webm")
    image cut oj_visit_sex_03 = Movie(play="cut oj_visit_sex_03.webm")
    image cut oj_visit_sex_04 = Movie(play="cut oj_visit_sex_04.webm")
    image cut oj_visit_sex_05 = Movie(play="cut oj_visit_sex_05.webm")
    image cut oj_visit_sex_06 = Movie(play="cut oj_visit_sex_06.webm")

    show cut oj_visit_sex_01 with dissolve
    "[oj.name] squeezes your cock in between her breasts."
    oj "Fufufu~"
    oj "You like that?"
    "She asks in a provocative tone."
    p "It feels amazing."
    oj "Of course it does! It's {i}my{/i} boobs, after all."
    oj "I know you love them [heartEmoji]"
    pt "She's not wrong..."
    show cut oj_visit_sex_02 with dissolve
    pt "The softness of her breasts squeezing my cock..."
    pt "Fuck- It feels so good!"
    oj "Hmmmm... Are you getting even harder?"
    oj "And your dick is getting hotter and hotter too..."
    oj "You're gonna have to last more than that tonight [heartEmoji]"
    pt "She's teasing me..."
    show cut oj_visit_sex_03 with dissolve
    pt "[oj.name] is so fucking hot."
    pt "Her body is amazing... and this attitude..."
    pt "I bet she's already soaking wet."
    pt "I can't let her have all the fun, though."


    scene black with dissolve
    "You get up, and take [oj.name] by her arms."
    oj "W-wait- I-I didn't finish yet!"
    "Without saying a word, you turn her around, and grab her by the hips."
    oj "W-w-wait, h-hold on-"
    play sound s_thud
    show cut oj_visit_sex_04 with vpunch
    "You fuck her hard from behind."
    oj "Hm- aaAaaah~!"
    oj "S-so sudden-! Mmmm!"
    oj "Aahh- [p.name]'s cock-!"
    oj "S-so good!"
    pt "All that attitude..."
    pt "I know it's just for show!"
    show cut oj_visit_sex_06 with dissolve
    oj "Mmhmm- S-So... So good!"
    "Her breasts bounce wildly as you thrust inside her."
    pt "This feels so fucking hot!"
    pt "Her breasts that were just now teasing me..."
    pt "Are now hopelessly flailing around."
    pt "And all she can do is moan."
    oj "Mm- Aaaahhhh-!"
    show cut oj_visit_sex_05 with dissolve
    pt "She's so fucking wet though."
    pt "I can feel her warmth, her pussy accepting my cock!"
    oj "aaAaahh-! Mmmhmm-!"
    pt "Her moans are getting louder and louder..."
    pt "I can feel her entire body reacting to mine."
    pt "She's almost there."
    oj "Mmmh- [p.name]- aAah!"
    oj "I-I'm gonna- I'm-"
    pt "I knew it."
    "You thrust one final time, as deep and as hard as you can."
    show cut oj_visit_sex_08 with cum1
    show cut oj_visit_sex_08 with cum2
    show cut oj_visit_sex_08 with cum3
    oj "Ah- AaaaAAAAAAaaaAaaahhhh~!"
    $ add_desire("oj",-50)
    oj "F-fuck... W-why does it have to feel so good~"
    oj "*pant* *pant*"
    show cut oj_visit_sex_07 with dissolve
    "You came deep inside her."
    oj "Y-Your cum..."
    oj "S-so hot- Mmhmm..."
    "You can feel her legs about to give out."


    scene black with dissolve

    oj "..."
    oj "... y-you."
    p "Hm?"
    oj "Y-You are no fun."
    oj "You were supposed to cum with the titjob."
    "She says it while blushing."
    p "You're saying like you didn't enjoy it."
    oj "T-that's not the point!"
   


    $ renpy.end_replay()
    $ unlock_scene("oj_visit_sex")
    jump oj_sleep_together

label oj_sleep_together:
    
    scene black with dissolve
    "You and [oj.name] sleep together."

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
    play sound s_knock
    scene bg room_day with dissolve
    "You hear someone knocking at your door."
    p "Must be [md.name] looking for you."
    show bg at blurTransform 
    show oj casual c angry
    with dissolve
    oj "Uhg... Of course."
    oj "And we just barely woke up..."
    show oj neutral with dissolve
    oj "Time to go then."
    oj "See you later, [p.name]."
    scene black with dissolve
    pt "I should get ready for the day too."    
    "You take a shower, and get ready for the day."
    jump main_map




## CHOICES

label oj_choices_front_gate:
    if(unlock_desire and oj.affection>=9):
            show screen DesireUI("oj")
    menu:
        "Spend time with [oj.name] [clockEmoji]":
            if(oj.affection<=4):
                "You tried to talk with [oj.name] during your break."
                show oj angry with dissolve
                "It didn't go well, with a lot of weird silence."
                p "I-it's almost time, so I'll be going."
                p "See you in class."
                show oj serious with dissolve
                oj "Ok."
            else:
                show oj happy with dissolve
                "You spend the break talking with [oj.name]."
                oj "Fufu- It's always nice spending time with you."
                show oj neutral with dissolve
                oj "It's almost time for class already."
                oj "Let's get going."

            $add_desire("oj",5)
            scene black with dissolve
            if(got_changed==False):
                "You got changed quickly and went to class"
                $ got_changed =True
            jump class
        
        "Ask about the other girls" if (oj.affection>=4 and talk_other_girls_oj==False):
            hide screen DesireUI
            jump oj_other_girls

        "Never mind":
            pt "Actually, I need to do something first."
            show oj angry
            oj "Hmpf."
            hide screen DesireUI
            jump hallway

label oj_choices_tennis:
    if(unlock_desire and oj.affection>=9):
        show screen DesireUI("oj")
    show oj tennis c neutral with dissolve
    oj "If it isn't [p.name]!"
    if(persistent.content_femdom==False):
        $renpy.notify("A choice has been filtered by your content settings.")
    menu:
        "Spend time with [oj.name] [clockEmoji]":
            show cut oj_tennis_3 with dissolve
            "You spend the morning talking to [oj.name]."
            $add_desire("oj",5)                            
            scene black with dissolve
            $pass_time(1)
        "Ask for a footjob  [dStart]([oj.desire]/20)[dEnd] [clockEmoji]" if oj.affection>=9 and persistent.content_femdom and unlock_desire and oj.desire>=20:
            play music m_sexy
            p "So, [oj.name]..."
            p "Wanna do something naughty?"
            $ has_seen = has_seen_scene("oj_tennis_fj")
            if(has_seen==False):
                show oj surprised with dissolve
                oj "Wait, here!?"
                p "Yeah."
                show oj serious with dissolve
                oj "Umm..."
                oj "Maybe."
            else:
                show oj surprised with dissolve
                oj "Oh-"
                show oj neutral with dissolve
                oj "You must have really enjoyed it last time, huh?"
                p "Well... yeah."
                show oj happy with dissolve
                oj "Fufu..."
            show oj neutral with dissolve
            oj "[md.name]?"
            hide oj
            show oj tennis c neutral at leftish
            show md uniform c neutral at rightish
            with dissolve
            md "Yes, Miss [oj.name]?"
            oj "See if you can get us a room there."
            md "Hm... "
            md "I believe there should be at least one relaxation room unused."
            oj "Great. Can you get us that room?"
            md "Yes, Miss."
            scene black with dissolve
            hide screen DesireUI
            "[md.name] quickly finds you two a spare room."
            jump oj_tennis_fj
        "Ask for a handjob  [dStartDis]([oj.desire]/20)[dEnd] [clockEmoji] #dis" if oj.affection>=9 and unlock_desire and oj.desire<=20:
            pass
        "Nevermind":
            p "Actually, I need to do something first."
            show oj serious with dissolve
            oj "Hm, okay."
            hide screen DesireUI
            scene black with dissolve

    "Eventually you return to town."
    jump sports_center

label oj_choices_beach:
    if(unlock_desire and oj.affection>=9):
            show screen DesireUI("oj")
    oj "Hi [p.name]!"
    menu:
        "Spend time with [oj.name] [clockEmoji]":
            show cut oj_beach_talk_2 with dissolve
            "You spend the afternoon with [oj.name]."
            $ add_desire("oj",5)
            $ pass_time(1)
            jump main_map
    
        "Watch the sunset with [oj.name] [clockEmoji]" if(oj.affection>=10):
            hide screen DesireUI
            jump oj_beach_romance

        ## BEACH SEX
        "Ask for a titjob [dStart]([oj.desire]/65)[dEnd] [clockEmoji]" if oj.affection>=9 and unlock_desire and oj.desire>=65:
            
            $ has_seen = has_seen_scene("oj_beach_titjob")

            p "Hey [oj.name]..."
            show cut oj_beach_talk_1 with dissolve
            oj "Hm?"
            p "Your boobs look amazing in this swimsuit."
            show cut oj_beach_talk_1_happy with dissolve
            oj "They do, don't they?"
            show cut oj_beach_talk_1 with dissolve
            if(has_seen==False):
                oj "Were you thinking of something naughty?"
                p "You've got me."
                show cut oj_beach_talk_1_happy with dissolve
                oj "Fufu."
                show cut oj_beach_talk_1 with dissolve
                oj "Help me lose [md.name] then."
            else:
                oj "Were you thinking of something naughty again?"
                p "You've got me."
                show cut oj_beach_talk_1_happy with dissolve
                oj "I don't blame you- my boobs are really irresistible."
                show cut oj_beach_talk_1 with dissolve
                oj "Help me lose [md.name]. Then we go to that spot from last time."

            hide screen DesireUI
            jump oj_beach_titjob
        "Ask for a titjob [dStartDis]([oj.desire]/65)[dEnd] [clockEmoji] #dis" if oj.affection>=9 and unlock_desire and oj.desire<65:
            pass  


        "Never mind":
            pt "Actually, I need to do something first."
            show cut oj_beach_talk_1_blush with dissolve
            oj "Hmpf."
            hide screen DesireUI
            jump main_map

label oj_choices_library:
    if(unlock_desire and oj.affection>=9):
            show screen DesireUI("oj")
    oj "Hey."
    menu:
        "Spend time with [oj.name] [clockEmoji]":
            scene black with dissolve
            "You keep trying to strike conversation with [oj.name] until it's time for class."
            scene bg library                
            show bg at blurTransform
            show oj casual c neutral
            with dissolve
            oj "It's almost time already. I should go change."
            show oj f neutral with dissolve
            oj "See you in class."
            $add_desire("oj",5)
            scene black with dissolve
            $pass_time(1)
            jump hallway
        "Nevermind":
            pt "Actually, I need to do something first."
            show oj blush with dissolve
            oj "Hmpf."
            hide screen DesireUI
            jump hallway

label oj_choices_clothing_store:
    if(unlock_desire and oj.affection>=9):
            show screen DesireUI("oj")
    oj "Hi [p.name]!"
    menu:
        "Spend time with [oj.name] [clockEmoji]":
            scene black with dissolve
            "You spend a short time with [oj.name], until her maid shows up."
            scene bg clothing_store
            show md uniform f neutral at leftish
            show oj casual f sad at rightish
            with dissolve
            oj "I need to go now."
            show oj serious with dissolve
            oj "See you later."
            $add_desire("oj",5)
            scene black with dissolve
            "They both leave the store."
            $pass_time(1)
            jump shopping_district


        ## CHANGING ROOM SEX
        "Have sex [dStart]([oj.desire]/80)[dEnd] [clockEmoji]" if oj.affection>=9 and unlock_desire and oj.desire>=80:
            
            $ has_seen = has_seen_scene("oj_changing_sex")

            p "Hey [oj.name]..."
            show oj c with dissolve
            oj "Hm?"
            play music m_sexy
            p "Wanna fuck here?"
            if(has_seen==False):
                show oj surprised with vpunch
                oj "Wait- Here!?"
                p "Yeah, in the changing room."
                p "Nobody's gonna see us."
                show oj blush with dissolve
                oj "That..."
                oj "That might work..."
            else:
                show oj surprised with vpunch
                oj "Wait- Again!?"
                p "Yeah-"
                p "I mean, it kinda worked out last time."
                show oj serious with dissolve
                oj "Yeah- Barely."
                p "We just need to be more careful this time."
                show oj blush with dissolve
                oj "Hmpf..."
            oj "Just be careful, okay!?"
            p "Of course!"
            oj "L-Let's go then..."
            hide screen DesireUI
            jump oj_changing_sex
        "Have sex [dStartDis]([oj.desire]/80)[dEnd] [clockEmoji] #dis" if oj.affection>=9 and unlock_desire and oj.desire<80:
            pass  


        "Nevermind":
            pt "Actually, I need to do something first."
            show oj blush with dissolve
            oj "Hmpf."
            hide screen DesireUI
            jump shopping_district

label oj_choices_locker_call:

    scene black with dissolve
    "You text [oj.name] and tell her to meet you in the locker room."

    if(unlock_desire and oj.affection>=9):
        show screen DesireUI("oj")
            
    show bg locker_boy at blurTransform
    show oj uniform c neutral
    with dissolve

    oj "So..."
    oj "What is it?"

    menu oj_locker_call_menu:

        "Ask about the other girls" if (oj.affection>=4 and talk_other_girls_oj==False):
            hide screen DesireUI
            jump oj_other_girls

        ## LOCKER SEX
        "Have Sex [dStart]([oj.desire]/80)[dEnd] [clockEmoji]" if oj.affection>=10 and unlock_desire and oj.desire>=80:
            p "Let's have sex."
            show oj neutral with dissolve
            oj "Oh, so that's what it was."
            play music m_sexy
            show cut oj_locker_sex_prep with dissolve
            oj "Let's do it then."
            hide screen DesireUI
            if(timeOfDay=="morning"):
                $pass_time(1)
            jump oj_locker_sex
            
        "Have Sex [dStartDis]([oj.desire]/80)[dEnd] [clockEmoji] #dis" if oj.affection>=10 and unlock_desire and oj.desire<80:
            pass

        "Threesome [dStart]([oj.desire]/100)[dEnd] [clockEmoji]" if oj.affection>=10 and unlock_desire and oj.desire>=100 and talk_other_girls_oj==True:
                pt "With who?"

                menu:
                    #VIOLET
                    "[pr.name] [dStart]{size=19}[heartEmoji]{/size} [pr.desire]/100[dEnd]" if talk_other_girls_pr == True and pr.desire>=100:
                        $ has_seen = has_seen_scene("pr_oj_threesome")
                        p "So..."
                        p "What do you think of a threesome with [pr.name]?"
                        if(has_seen==False):
                            show oj surprised with dissolve
                            oj "Oh- With [pr.name]?"
                            show oj neutral with dissolve
                            oj "That's gonna be interesting."
                            oj "Yeah, why not?"
                            p "Oh..."
                            p "You agreed with it a bit easier than I was expecting."
                            show oj angry with dissolve
                            oj "It's not the first time we've done something like this, if you remember."
                            p "Well- You're right."
                            show oj neutral with dissolve
                            oj "And [pr.name] is actually pretty nice."
                            oj "I wanna see how she does things."
                            p "Hm- Well..."
                            p "Should I call her, then?"
                            oj "Yes."
                            scene black with dissolve
                        else:                            
                            show oj neutral with dissolve
                            oj "Again?"
                            p "Yeah."
                            show oj happy with dissolve
                            oj "Yes."
                            p "Oh."
                            p "Okay-"
                            pt "She must have really liked last time- to answer so quickly and decisively."
                            show oj neutral with dissolve
                            oj "Will you call her or not?"
                            p "I'll do that just now."
                            scene black with dissolve
                        hide screen DesireUI
                        if(timeOfDay=="morning"):
                            $ pass_time(1)
                        jump pr_oj_threesome
                    
                    "[pr.name] [dStartDis]{size=19}[heartEmoji]{/size} [pr.desire]/100[dEnd] #dis" if talk_other_girls_pr == True and pr.desire<100:
                        pass
                    

                    #MOLLY
                    "[ot.name] [dStart]{size=19}[heartEmoji]{/size} [ot.desire]/100[dEnd]" if talk_other_girls_ot == True and ot.desire>=100:
                        $ has_seen = has_seen_scene("ot_oj_threesome")
                        p "So..."
                        p "What do you think of a threesome with [ot.name]?"
                        if(has_seen==False):
                            show oj surprised with dissolve
                            oj "Oh- With [ot.name]?"
                            show oj neutral with dissolve
                            oj "Hmmm, I guess I can do that."
                            oj "[ot.name] is cute."
                            p "I'll agree with you there."
                            p "So, should I call her?"
                            oj "Yes."
                            scene black with dissolve
                        else:                            
                            show oj neutral with dissolve
                            oj "Again?"
                            p "Yeah."
                            p "Last time it was amazing!"
                            show oj blush with dissolve
                            oj "W-Well, if you say so..."
                            scene black with dissolve
                        hide screen DesireUI
                        if(timeOfDay=="morning"):
                            $ pass_time(1)
                        jump ot_oj_threesome
                    
                    "[ot.name] [dStartDis]{size=19}[heartEmoji]{/size} [ot.desire]/100[dEnd] #dis" if talk_other_girls_ot == True and ot.desire<100:
                        pass
                    
                    
                    #AMY
                    "[sp.name] [dStart]{size=19}[heartEmoji]{/size} [sp.desire]/100[dEnd]" if talk_other_girls_sp == True and sp.desire>=100:
                        $ has_seen = has_seen_scene("sp_oj_threesome")
                        p "So..."
                        p "What do you think of a threesome with [sp.name]?"
                        if(has_seen==False):
                            show oj surprised with dissolve
                            oj "Eh? With [sp.name]?"
                            p "Yeah. Why do you look surprised?"
                            show oj blush with dissolve
                            oj "S-surprised!? W-why would you think that?"
                            show oj angry with dissolve
                            oj "I don't have a problem with [sp.name], if that what you think."
                            p "Hm..."
                            p "So you're up for the threesome?"
                            show oj blush with dissolve
                            oj "Sure."
                            p "Okay..."
                            p "I'll call her here then."
                            scene black with dissolve
                        else:                            
                            show oj blush with dissolve
                            oj "[sp.name]? Again?"
                            p "Yeah. Is there a problem?"
                            show oj blush with dissolve
                            oj "O-of course not. I don't mind."
                            p "Okay..."
                            p "I'll call her here then."
                            scene black with dissolve
                        hide screen DesireUI
                        if(timeOfDay=="morning"):
                            $ pass_time(1)
                        jump sp_oj_threesome
                    "[sp.name] [dStartDis]{size=19}[heartEmoji]{/size} [sp.desire]/100[dEnd] #dis" if talk_other_girls_sp == True and sp.desire<100:
                        pass

                    #LILY
                    "[sh.name] [dStart]{size=19}[heartEmoji]{/size} [sh.desire]/100[dEnd]" if talk_other_girls_sh == True and sh.desire>=100:
                        $ has_seen = has_seen_scene("sh_oj_threesome")
                        p "So..."
                        p "What do you think of a threesome with [sh.name]?"
                        if(has_seen==False):
                            show oj surprised with dissolve
                            oj "Oh- With [sh.name]?"
                            show oj neutral with dissolve
                            oj "Hmmmm..."
                            oj "I wasn't really expecting that, but..."
                            oj "Hmmm. Now that I think about it..."
                            oj "Yeah, I think it's gonna be fun."
                            p "You bet it will."
                            p "Besides, I think you and [sh.name] have a lot in common, actually."
                            show oj angry with dissolve
                            oj "What do you mean?"
                            p "Oh, you'll see."
                            show oj surprised with dissolve
                            oj "N-No, seriously, what do you mean!?"
                            p "I'll call her in right now."
                            oj "D-Don't ignore me!"
                            scene black with dissolve
                        else:                            
                            show oj neutral with dissolve
                            oj "Again?"
                            p "Yeah."
                            show oj happy with dissolve
                            oj "Yes."
                            show oj neutral with dissolve
                            oj "Bring her in, let's do it."
                            p "I'll do that just now."
                            scene black with dissolve
                        hide screen DesireUI
                        if(timeOfDay=="morning"):
                            $ pass_time(1)
                        jump sh_oj_threesome
                    
                    "[sh.name] [dStartDis]{size=19}[heartEmoji]{/size} [sh.desire]/100[dEnd] #dis" if talk_other_girls_sh == True and sh.desire<100:
                        pass
                    
                    
                    "Never mind":
                        jump oj_locker_call_menu


        "Threesome [dStartDis]([oj.desire]/100)[dEnd] [clockEmoji] #dis" if oj.affection>=10 and unlock_desire and oj.desire<100 and talk_other_girls_oj==True:
            pass


        "Nevermind":
            p "Actually, I need to do something first."
            show oj angry with dissolve
            oj "So why did you even call!?"
            show oj serious with dissolve
            oj "Hmpf."
            hide screen DesireUI
            scene black with dissolve
            scene bg locker_boy with dissolve
            "[oj.name] leaves the locker."
            jump locker_choice_menu

label oj_choice_room:
    if(unlock_desire and oj.affection>=9):
        show screen DesireUI("oj")
    play music m_calm_2

    if(oj.desire>=90):
        show oj c horny with dissolve
        oj "So..."
        oj "What do you wanna do?"
    else:        
        show oj c neutral with dissolve
        oj "So..."
        oj "What do you wanna do?"

    menu oj_choice_room_menu:

        "Spend the rest of the day with [oj.name] [clockEmoji]" if(timeOfDay=='morning' or timeOfDay=='noon' or timeOfDay=='evening'):
            show oj happy with dissolve
            oj "I'm so happy you're here [heartEmoji]"

            while (timeOfDay != "midnight"):
                $ pass_time(1)
            scene black with dissolve
            "You spend the rest of the day with [oj.name]."
            "At some point, night falls."
            $ oj_current_outfit = "pajama"
            scene bg oj_room_night at blurTransform with dissolve
            show oj pajama c happy with dissolve
            oj "Today was great!"
            $ add_desire("oj",10)
            jump oj_choice_room

        "Sleep with [oj.name] [clockEmoji]" if(timeOfDay=='midnight' or timeOfDay=='night'):
            show oj surprised with dissolve
            oj "Oh-! That!?"
            oj "S-Sure!"
            $ add_desire("oj",5)
            jump oj_home_sleep

        "Have Sex [dStart]([oj.desire]/70)[dEnd] [clockEmoji]" if oj.affection>=10 and unlock_desire and oj.desire>=70 and oj_current_outfit!='casual':
            hide screen DesireUI
            if(oj.desire>=90):
                oj "Just as I expected."
            else:
                show oj c horny with dissolve                
                oj "Just as I expected."
            
            if(oj_current_outfit=="pajama"):
                jump oj_home_pajama
            elif(oj_current_outfit=="tennis"):
                jump oj_home_tennis
            elif(oj_current_outfit=="bikini"):
                jump oj_home_bikini
            else:
                show cut dv_tent_1 with dissolve
                dv "This outfit has no sex scene yet."
                dv "Check back on future updates."
                hide cut with dissolve
                jump oj_choice_room_menu
            
        "Have Sex [dStartDis]([oj.desire]/70)[dEnd] [clockEmoji] #dis" if oj.affection>=10 and unlock_desire and oj.desire<70 and oj_current_outfit!='casual':
            pass

        "Anal Sex [dStart]([oj.desire]/90)[dEnd] [clockEmoji]" if oj.affection>=10 and unlock_desire and oj.desire>=90 and has_lube:
            hide screen DesireUI
           
            $ has_seen = has_seen_scene("oj_home_anal")
            if(has_seen==False):
                p "Hey, [oj.name]."
                show oj neutral with dissolve
                oj "Hm?"
                play music m_sexy
                p "Do you wanna try anal?"
                show oj surprised with vpunch
                oj "What!?"
                oj "A-anal!?"
                p "Yeah. I think it's gonna be fun."                
                show item lube with dissolve
                p "I've got some lube with me."
                hide item with dissolve
                show oj blush with dissolve
                oj "O-Of course you would..."
                oj "Hm..."
                show oj serious with dissolve
                oj "Okay. But just because I'm curious."
                p "O-Okay!"

            else:
                p "Why don't we do anal again?"
                show oj blush with dissolve
                oj "You really liked last time, huh?"
                p "Yep."
                p "Didn't you enjoy it too?"
                oj "W-well-"
                oj "You're not wrong."
            scene black with dissolve

            jump oj_home_anal
            
        "Anal Sex [dStartDis]([oj.desire]/90)[dEnd] [clockEmoji] #dis" if oj.affection>=10 and unlock_desire and oj.desire<90 and has_lube:
            pass



        "Ask her to wear something else [clothesEmoji]":
            p "Hey [oj.name]."
            p "Could you wear something else?"
            show oj neutral with dissolve
            oj "Oh? Do you have a request?"
            menu:
                "Casual Outfit" if oj_current_outfit!='casual':
                    p "Why don't you wear your usual clothes?"
                    oj "My usual clothes?"
                    oj "If you say so..."
                    $ oj_current_outfit = "casual"
                    hide oj with dissolve
                    "[oj.name] goes to change her clothes."
                    show oj f casual neutral with dissolve
                    oj "There."
                    show oj c neutral with dissolve
                    oj "This is what you wanted, right?"
                    jump oj_choice_room
                    
                "Tennis Outfit" if oj_current_outfit!='tennis':
                    p "Why don't you wear your tennis uniform?"
                    show oj surprised with dissolve
                    oj "Oh- My uniform?"
                    show oj neutral with dissolve
                    oj "Hmm... if you insist."
                    $ oj_current_outfit = "tennis"
                    hide oj with dissolve
                    "[oj.name] goes to change her clothes."
                    show oj f tennis neutral with dissolve
                    oj "T-there."
                    show oj c horny with dissolve
                    oj "Is this what you wanted?"
                    p "Yeah, that's exactly it."
                    jump oj_choice_room

                "Swimsuit" if oj_current_outfit!='bikini':
                    p "Why don't you wear your swimsuit?"
                    show oj horny with dissolve
                    oj "Fufu, you really like that one..."
                    p "Well, you look really hot using it."
                    oj "I can do that for you."
                    oj "Just give me a second."
                    $ oj_current_outfit = "bikini"
                    hide oj with dissolve
                    "[oj.name] goes to change her clothes."
                    show oj f bikini horny with dissolve
                    oj "There..."
                    show oj c happy with dissolve
                    oj "This is what you wanted, right?"
                    jump oj_choice_room


                "Pajama" if oj_current_outfit!='pajama':
                    p "Could you wear your pajamas?"
                    if(timeOfDay=="night" or timeOfDay=="midnight"):                        
                        oj "Sure."
                        $ oj_current_outfit = "pajama"
                        hide oj with dissolve
                        "[oj.name] goes to change her clothes."
                        show oj f pajama neutral with dissolve
                        oj "There."
                        show oj c horny with dissolve
                        oj "Aren't my pajamas sexy?"
                        p "Yeah they are."
                        oj "Fufu~"
                        jump oj_choice_room
                    else:
                        show oj serious with dissolve
                        oj "It's too early to be using pajamas!"
                        p "Oh- O-okay..."
                        jump oj_choice_room
                "Never mind":
                    jump oj_choice_room_menu



## TEMPLATES 

label oj_empty_scene:
    $sceneAffection = 0

    if(oj.affection==sceneAffection):
        $increase_affection("oj",1)
        $pass_time(1)
        jump main_map
    elif(oj.affection>sceneAffection):
        if(unlock_desire and oj.affection>=9):
            show screen DesireUI("oj")
        menu:
            "Spend time with [oj.name] [clockEmoji]":
                $add_desire("oj",5)
                $pass_time(1)
            "Nevermind":
                pt "Actually, I need to do something first."
                hide screen DesireUI
    else:
        "You weren't really supposed to get here"
    
    jump main_map