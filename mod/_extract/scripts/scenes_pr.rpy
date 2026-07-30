
label pr_break_talk:

    $sceneAffection = -1

    if(pr.affection==sceneAffection and getting_to_know_the_girls==True):
        stop music
        scene bg library with dissolve
        p "Studying during lunch break?"
        show bg at blurTransform
        show pr uniform f neutral with dissolve
        pr "Just revising a small thing I was thinking about."
        show pr serious with dissolve
        pr "Better to do it now while the memory is fresh."
        p "I see..."
        pt "She seems really focused on what she's doing."
        pt "It's probably better if I leave her alone."
        p "I'll leave you to it, see you back in class!"
        show pr surprised with dissolve
        play music m_calm_2
        pr "Oh, wait!"
        p "?"
        show pr with dissolve
        pr "Sorry, I didn't mean to be rude."        
        show pr happy with dissolve
        pr "I get a bit too focused when it comes to studying."      
        show pr sad with dissolve
        pr "Sorry about that."
        p "Oh, don't worry, I just didn't want to bother you."
        show pr surprised with dissolve
        pr "It's not a bother by any means!"   
        show pr happy with dissolve
        pr "It's very important that we classmates get along well."   
        show pr neutral with dissolve
        pr "Specially in such a small class."
        show pr c with dissolve
        pr "Come, sit here!"
        show pr happy with dissolve
        pr "So, what do you think about the program so far?"
        menu:
            "Feels like school":
                p "Hm, I'm not really sure."
                p "I'd say it really feels like school."                
                show pr neutral with dissolve                
                pr "It does, doesn't it?"                
                show pr happy with dissolve
                pr "If class started in the morning it would feel exactly the same!"
        p "I don't understand why it starts at noon to be honest."
        p "I'd rather go to school straight from home in the morning."
        show pr serious with dissolve
        pr "Well, I think it worked for high school, but now we're expected to work and live an adult life."
        show pr happy with dissolve
        pr "It's working quite well for me!"
        p "I'm glad, then."
        p "I still have to figure out what to do in the morning."
        p "I just wander around waiting for class to start."
        show pr neutral with dissolve
        pr "Well, if helps in any way, I like to take jog by the park during the mornings."
        show pr happy with dissolve
        pr "It's refreshing to start the day with some exercise!"
        show pr neutral with dissolve
        pr "And the park is quite beautiful, and in the morning it's not too crowded."
        show pr happy with dissolve
        pr "Why don't you try it one of these days?"
        menu:
            "Sure!":
                p "Sure, why not? I might bump into you one of these days!"
                show pr happy with dissolve
                pr "Please do! I'd love to have someone to chat!"
            "I don't know":
                p "I don't know, it's not really my thing."
                show pr neutral with dissolve
                pr "You should try at least once, maybe you'll like it!"
                show pr happy with dissolve
                pr "And If you do, you'd have someone to chat with!"
        "You keep talking until the break is over."
        show pr surprised with dissolve
        pr "Oh, it's almost time already."
        show pr happy with dissolve
        pr "Time sure flies when you're with someone, right?"
        show pr f neutral  with dissolve
        pr "We should head back to class!"
        hide pr with dissolve
        $increase_affection("pr",1,"Unlocked "+pr.name+"\'s status screen!")
        "You now know each other a bit better!"
    elif(pr.affection>sceneAffection and getting_to_know_the_girls==True):
        "I still haven't talked with all the other girls, I should focus on them first."
        jump hallway
    else:
        scene bg library with dissolve
        show bg at blurTransform
        show pr uniform f neutral with dissolve
        jump pr_choices_library

    if(got_changed==False):
        "You got changed quickly and went to class"
        $got_changed =True
    jump class

label pr_jogging:
    scene cut pr_jogging_far with dissolve
    pt "Oh, someone's there!"
    pt "I think it's [pr.name]!"
    pt "What should I do?"
    menu:
        "Take a closer look":
            scene cut pr_jogging_closer with dissolve
            pt "[pr.name] is really beautiful."
            pt "Even from behind I can tell."
            pt "Well, specially from behind."
            scene cut pr_jogging_ass with dissolve
            pt "She's got a really fine ass."
            pt "And those leggings sure do help a lot."
            if(has_pic("pic pr_running") == False):
                pt "If I'm fast I can take a picture with my phone..."
                pt "Should I take a picture?"
                menu:
                    "Yes":
                        $unlock_pic("pic pr_running")
                        play sound s_pic
                        show black
                        show pic pr_running with pic_flash
                        pause
                        pt "Yes!"
                        pt "Looks like she didn't notice it."
                        pt "Now I need to act natural."
                    "No":
                        pt "Better not risk it."
            scene cut pr_jogging_far with dissolve
            if(pr.affection>=0):                
                pt "Let's go talk to her."
                jump pr_jogging_talk
            else:
                pt "We don't actually know each other that well."
                pt "I probably shouldn't interrupt her."
                $pass_time(1)
                jump main_map
        "Just talk to her" if pr.affection>=4:
            pt "Let's go talk to her."
            jump pr_jogging_talk
        "Go back":
            pt "Yeah, it's best if she doesn't notice me."
            jump main_map

label pr_jogging_talk:
    
    $sceneAffection = 0

    scene bg park_day with dissolve
    p "Hey [pr.name]!"
    show bg at blurTransform
    show pr run f surprised with dissolve
    pr "Oh, it's [p.name]!"

    if(pr.affection==sceneAffection):
        stop music
        pt "Oh wow, she looks really good with this running clothes."
        show pr happy with dissolve
        play music m_happy
        pr "So you decided to show up!"
        pr "I'm glad!"
        p "Yeah, I remembered you told me about the park!"
        p "So you come here everyday?"
        show pr neutral with dissolve
        pr "Yes! It's quite beautiful, isn't it?"
        p "It sure is!"
        show pr happy with dissolve
        pr "Come closer, let's walk together!"
        show pr c neutral with dissolve
        pr "Now it's easier to chat!"
        show pr serious with dissolve
        pr "Let's pick up the pace."
        hide pr with dissolve
        "You both start jogging"
        p "So..."
        menu:
            "Why did you start the course?":
                p "There's just one thing I don't really get."            
                show pr run c neutral with dissolve
                pr "What?"
                p "You seem pretty smart."
                p "You are always studying, and in class you're always paying attention."
                p "How come you are in the course and not in some college?"
                
        play music m_tense_2
        show pr sad with dissolve
        pr "Oh, that..."
        "[pr.name] slows down"
        show pr f angry with dissolve
        pr "That's..."
        show pr sad with dissolve
        pr "That's a bit of a heavy subject for me."
        "[pr.name] gets visibly upset."
        p "Oh, I'm sorry! It doesn't matter anyway!"
        p "I was just a bit curious, I guess it's because I'm just happy to have you around."
        menu:
            "Try to cheer her up":
                play music m_funky
                p "Oh, there's the fountain just ahead, did we just run a lap around the park already?"
        show pr neutral with dissolve
        pr "It seems so."
        p "Here's an odd idea:"
        p "Why don't we race this next lap?"
        show pr surprised with dissolve
        pr "Race?"
        p "Yes! First one to get back to the fountain wins."
        p "What do you think?"        
        show pr happy with dissolve
        pr "I think you're gonna lose!"
        show pr f neutral with dissolve
        pr "See you back in the fountain!"
        p "Hey, wait!"
        hide pr with dissolve
        "[pr.name] runs ahead of you."
        p "Oh god, she's quite fast!"
        "You start running as fast as you can."
        scene black with dissolve
        pause 1
        scene bg park_day with dissolve
        "Back at the fountain..."
        p "Uhf... uhf..."
        p "God, you're faster that I expected..."
        show bg at blurTransform
        show pr run f happy with dissolve
        pr "I guess I won then."
        p "Yep... Oof..."
        show pr neutral with dissolve
        pr "Should we stop and rest a little bit?"
        p "Yeah... just one second..."
        hide pr with dissolve
        "You sit at the park bench"
        p "I'm definitely out of shape haha."
        show pr run c serious with dissolve
        pr "Hey, you put up at least a bit of a fight."
        p "I'm not sure if that helps."
        show pr neutral with dissolve
        pr "You just need a bit of practice, that's all!"
        show pr happy with dissolve
        pr "We can run together like this whenever you like."
        pr "It's really fun to have someone to talk to."
        p "I'm glad you think that."
        show pr neutral with dissolve
        pr "So, why don't we run a little bit more? There's still time until I have to go back."
        p "Go back?"
        show pr surprised with dissolve
        pr "I mean, get back home and get ready for the course and for work."
        show pr serious with dissolve
        pr "We can't really go to class like this, right?"
        p "Oh, you're right."
        pt "It seems she has work after class as well..."
        pt "She's really dedicated."
        p "Ok, I'm ok now."
        p "Let's pick up where we left off."
        show pr happy with dissolve
        pr "Sure!"
        scene black with dissolve

        "You stayed with each other until almost noon."
        "You talked about a lot of different stuff."

        scene bg park_day with dissolve
        show bg at blurTransform
        show pr run f neutral with dissolve
        stop music fadeout 4.0
        pr "Now I have to go! See you at class!"
        hide pr with dissolve
        "Violet leaves the park."
        pt "I like her a lot."
        pt "She's really dedicated to whatever she does, it seems."
        pt "I wonder what happened that stopped her from getting into college."
        pt "It seems to be really bad though, from her reaction."
        pt "Poor [pr.name]... I hope she's doing well."

        "You also leave the park"
        
        $increase_affection("pr",1)
        $pass_time(1)
        jump main_map
    elif(pr.affection>sceneAffection):
        jump pr_choices_park
    else:
        "You weren't really supposed to get here"
        jump main_map

label pr_cafe_talk:
    stop music fadeout 4.0
    $sceneAffection = 1

    scene bg cafe with dissolve
    

    if(pr.affection==sceneAffection):
        p "Hi [pr.name]!"
        show pr maid f blush with dissolve
        pr "!!!"
        show cut pr_cafe_1 with dissolve
        pr "Welcome to the cafe master."
        pr "May I take your order?"
        p "Uh, [pr.name]?"
        play music m_funky
        show cut pr_cafe_2 with dissolve
        pr "I'm working right now, I can't go off script!"
        p "Oh! Sorry, I saw you and figured I should say hi."
        show cut pr_cafe_1 with dissolve
        pr "I mean..."
        "She looks around the cafe."
        show cut pr_cafe_3 with dissolve
        pr "Yeah, we're not too busy right now..."
        pr "I can afford to chat a little bit."
        p "That's great!"
        menu:
            "You look really cute!":
                p "By the way, you look really cute in this uniform!"
                show cut pr_cafe_2 with dissolve
                pr "Uh... thanks..."
                pr "I'm not completely used to it still..."
        pr "B-But how did you know I worked here?"
        p "I was actually just wandering around and happened to see you here."
        p "I was not expecting seeing you in a maid uniform, so it caught me a bit by surprise."
        show cut pr_cafe_1 with dissolve
        pr "Not really the place you'd expect me working, right?"
        p "Actually I was just pleased to see you looking this cute!"
        show cut pr_cafe_2 with dissolve
        pr "Y-you, I-I mean..."
        p "Really, you look really good in this uniform!"
        pr "You've been saying that since you got here!"
        p "It is true, after all!"
        show cut pr_cafe_4 with dissolve
        pr "Well.. thanks for the compliment!"
        show cut pr_cafe_1 with dissolve
        pr "I can't say I really like this uniform."
        pr "It's a little bit too much for me..."
        show cut pr_cafe_4 with dissolve
        pr "But I'm happy if it makes you think I'm cute!"
        "As she says that, a group of girls enter the cafe."
        show cut pr_cafe_1 with dissolve
        pr "It seems I'll need to go back to work..."
        stop music fadeout 4.0
        p "What a shame! I wanted to spend a bit more time with you!"
        pr "Hm..."
        pr "There's a bookstore around here that I like to go on the weekends..."
        pr "Why don't you meet me there some time?"
        menu:
            "Is this a date?":
                p "Are you asking me on a date?"
                play music m_funky
                show cut pr_cafe_2 with dissolve
                pr "N-no! I-it's because you said you wanted to spend more time together..."
                pr "During the week I'm always on a rush, but in the weekends I have more time..."
                pr "Just meet me there if you have some time, ok?"
                p "Ok!"
            "Sure!":
                play music m_happy
                p "Sure! If I have some time I'll see you there!"
        show cut pr_cafe_4 with dissolve
        pr "Great! Now I can go back to work!"
        scene black with dissolve
        "[pr.name] goes to take the other client's orders"
        scene bg cafe_pr with dissolve
        pt "It's not really a date, but that's a good thing right?"
        pt "Well, time to go then."
        pt "It was nice seeing [pr.name] in a maid uniform."
        pt "She is really, really cute!"

        
        scene black with dissolve
        
        "By the time you realize it, it's already late at night."

        $increase_affection("pr", 1)    
        $pass_time(1)
        jump shopping_district
    elif(pr.affection>sceneAffection):
        p "Hi [pr.name]!"
        play music m_calm_2
        show bg at blurTransform
        show pr maid f happy with dissolve
        jump pr_choices_maid_cafe
    else:
        "You weren't really supposed to get here"
        jump main_map

label pr_bookstore_talk:
    $sceneAffection = 2

    stop music fadeout 4.0
    scene bg bookstore with dissolve
    p "Hey [pr.name]!"
    show bg at blurTransform
    show pr casual f happy with dissolve
    pr "Oh, hi [p.name]!"

    if(pr.affection==sceneAffection):
        pr "I'm glad you came!"
        p "Well, it's not everyday such beautiful girl asks you on a date..."
        play music m_funky
        show pr blush with dissolve
        pr "I-It's not a date!"
        show pr surprised with dissolve
        pr "We're just on a bookstore, see?"
        show pr serious with dissolve
        pr "Nothing out of the ordinary!"
        show pr blush with dissolve
        pr "Just two f-friends..."
        show pr serious with dissolve
        pr "Hanging out!"
        pt "Oh my god, she's so cute!"
        p "Relax, I'm just messing with you!"
        p "So, you said you come here often?"
        play music m_calm_1
        show pr  c happy with dissolve
        pr "Yes! It's my favorite bookstore around here!"
        show pr neutral with dissolve
        pr "It's close to work, so that helps too."
        pr "They've got all the new releases, and a fair amount of niche books too."        
        show pr sad with dissolve
        pr "I'm actually looking for one right now, but I can't find it..."
        menu:
            "Offer help":
                p "Can I help?"
                p "We'll probably find it faster if it's the two of us looking."        
        show pr surprised with dissolve
        pr "Well... if you don't mind..."
        show pr neutral with dissolve
        pr "It's a small green book, the name is 'Rules and Roses'."
        pr "It should be either on this shelf or that one over there..."
        p "I'll search over there then!"
        hide pr with dissolve
        scene bg bookstore with dissolve
        "You look around the shelves, looking for the book."
        pt "Hm... Small green book..."
        pt "Could it be this one?"
        "You take out one of the books in the shelf."
        pt "Yep! Rules and Roses!"
        pt "Historical romance, huh? Would never guess [pr.name] was into this stuff."
        pt "Let's give it to her."

        p "Hey [pr.name], I've found it!"
        p "Rules and Roses, right?"
        show bg at blurTransform
        show pr casual f surprised with dissolve
        pr "Yes! That's exactly it!"
        "Violet comes closer."
        show pr c happy with dissolve
        pr "Thank you!"
        pt "She seems comfortable getting really close to me now."
        pt "That's a great sign."
        menu:
            "Do you like romance books?":
                p "So... romance right?"
        show pr neutral with dissolve
        pr "Yes! I actually really love books like this one."
        show pr serious with dissolve
        pr "There's just something about historical romance that draws me in..."        
        show pr surprised with dissolve
        pr "But I actually like all kinds of romance books!"        
        show pr blush with dissolve
        pr "Well... maybe romance in general..."        
        show pr sad with dissolve
        pr "..."
        pr "But I don't think I have time to be thinking about romance right now..."
        p "Why not? Romance might be just around the corner!"
        show pr happy with dissolve
        pr "Well... that is true..."
        menu:
            "Ask her on a date":
                p "Speaking of romance..."
        show pr neutral with dissolve
        pr "...?"
        p "Why don't we go on a proper date next time?"
        show pr blush with dissolve
        pr "!!!"
        p "You know, since this isn't a date, after all."
        show pr surprised with dissolve
        pr "Well..."
        show pr blush with dissolve
        pr "S-sure! Why not right?"
        show pr happy with dissolve
        pr "I-I'd like to go on a date with you too..."
        p "So it's set then! I'll call you later so we can set everything up!"
        p "But for the moment..."
        p "Need help with anything else?"
        show pr surprised with dissolve
        pr "Well... there's this other book I'd like to read..."

        show black with dissolve
        "You spend the rest of the morning with [pr.name]."
        show pr happy
        hide black with dissolve
        pr "That was really fun!"
        pr "I'm glad we could spend this time together!"
        show pr sad with dissolve
        pr "But now I have to go..."
        show pr f neutral with dissolve
        pr "L-looking forward to our date!"
        hide pr with dissolve
        "[pr.name] says goodbye and leaves the store."

        scene black with dissolve

        pt "That turned out better than I expected!"
        pt "Violet is really sweet. I like her a lot already."
        pt "Well... now I have to find a good spot for this first date."
        pt "Either way, success! This is all going great!"
        
        $increase_affection("pr",1)
        "You got closer to [pr.name]!"
        $pass_time(1)
        jump main_map
    elif(pr.affection>sceneAffection):
        jump pr_choices_bookstore
    else:
        "You weren't really supposed to get here"
        jump shopping_district

label pr_library_sat:
    show bg at blurTransform
    show pr uniform f neutral with dissolve    
    jump pr_choices_library

label pr_date:
    "Hm, going on a date will probably take the whole day..."
    "Where to go?"

    $ date_2_interrupt_note = ""
    if(has_seen_scene("pr_sh_interrupt_sex")):
        $ date_2_interrupt_note = "{color=#fa0}{b}(+ Lily)"
    elif(pr.affection>=9 and sh.affection>=9):
        $ date_2_interrupt_note = "{color=#fa0}{b}(!)"


    menu:
        "Coffee Shop with [pr.name]" if(pr.affection>=4):
            jump pr_date_1
        "Watch a movie with [pr.name] [date_2_interrupt_note]" if(pr.affection>=6):
            jump pr_date_2
        "To the Beach with [pr.name]" if(pr.affection>=8):
            jump pr_date_3        
        "Call [pr.name] over" if(pr.affection>=9):
            $pass_time(3)
            jump pr_date_sex
        "Nevermind":
            jump my_room

label pr_date_1:
    $ went_date_pr = True
    $ sceneAffection = 4
    $ pass_time(3)
    stop music fadeout 4.0


    "You decide to text [pr.name]."



    ##INITALIZE THE DATE TO CHECK FOR STEPS
    $ init_date_step("pr","1")
    $start_messaging(pr)
    
    ##STEP 0
    $ set_date_step(0)
    if(has_seen_date_step()==False):
        $ msg(p,"Hey [pr.name].")
        $ msg(p,"I found a nice coffee shop that I think you'd like.")
        $ msg(p,"Wanna go?")
        $ msg(pr,"Hi [p.name]!")
        $ msg(pr,"That sounds good!")
        $ msg(pr,"I'll meet you there!")
        $ see_date_step()
    else:
        $ msg(p,"Hey [pr.name].")
        $ msg(p,"Wanna go to that coffee shop again?")
        $ msg(pr,"Yes!")
        $ msg(pr,"I'll meet you there!")
    
    $end_messaging()

    pt "Good, she accepted."
    pt "Let's get ready."

    
    scene black with dissolve

    "You head out for the coffee shop."

    if(seen_date_tutorial==False):
        show bg date tutorial with dissolve
        pause
        $seen_date_tutorial = True
    
    $ start_date(25,55,85,"pr")
    play music m_street
    scene bg pr_date_1_1 with dissolve
    pt "I'm here."
    pt "There's some people coming and going, but it's not too busy."


    ##STEP 1
    $ set_date_step(1)
    if(has_seen_date_step()==False):
        pt "This really seems like a good place for a first date."
        $ see_date_step()

    pt "Hm, seems like I'm a bit early though."
    pt "[pr.name] hasn't arrived yet."
    "You look around."

    scene bg pr_date_1_2 with dissolve
    pt "There's some food stands around here."
    pt "Maybe I should get something for [pr.name]?"
    pt "[pr.name] seems to be the romantic type, I'm sure she'll like thing like these."
    $ pr_date_buy_what = "nothing"
    menu:
        "Buy her Ice Cream [date_hint_minus_5]":
            pt "Maybe I should get her some ice cream."
            pt "Who doesn't like ice cream, right?"
            scene black with dissolve
            "You buy two ice cream cones."
            $ pr_date_buy_what = "ice cream"           
        "Buy her Pastries [date_hint_5]":
            pt "They seem to have some some colorful macaron."
            pt "I think [pr.name] will like this."
            pt "They're a bit expensive, but I think it's worth it."
            scene black with dissolve
            "You buy a few colorful macaron."
            $ pr_date_buy_what = "pastries"
        "Don't get anything [date_hint_0]":
            pt "I don't know what she likes, better not to risk it."
            pt "We're going to a coffee shop either way, so I'm sure they'll have something to eat."
            scene black with dissolve

    scene bg pr_date_1_1 with dissolve
    pt "Now I just need to wait for [pr.name]."
    pr "[p.name]!"
    pt "Hm?"
    "You turn around."
    play music m_calm_2
    show bg at blurTransform
    show pr date f surprised with dissolve
    pr "Sorry, I was a bit late!"
    p "O-oh, hey there!"

    ##STEP 2
    $ set_date_step(2)
    if(has_seen_date_step()==False):
        pt "I wasn't expecting her to be dressed like that!"
        $ see_date_step()
    
    pt "She looks so pretty!"
    p "Hey, don't worry, I just arrived myself."
    show pr happy with dissolve
    pr "That's good then, I didn't want to keep you waiting."
    if(pr_date_buy_what=="ice cream"):
        p "I also got you a little something."
        show pr surprised with dissolve
        pr "O-oh..."
        pr "T-thanks, but..."
        $ add_date_score(-5)
        show pr blush with dissolve
        pr "I don't really like ice cream."
        p "W-wait, seriously?"
        pr "Y-yeah..."
        show pr sad with dissolve
        pr "I-I'm sorry!"
        pt "Well, now I look dumb standing around with two ice cream cones."
        pt "Should've asked first if she wanted some."
        pt "Either way, it's not like I can't have the two."
        p "Hey, no worries!"
        p "More for me then haha."
        show pr blush with dissolve
        pr "If you say so..."
    elif(pr_date_buy_what=="pastries"):
        p "I also got you a little something."
        show pr surprised with dissolve
        pr "O-oh!"
        $ add_date_score(5)
        show pr happy with dissolve
        pr "Thanks, I love those!"
        "You share the macarons with [pr.name]"
        pt "I'm glad she likes them!"


    p "So, should we get a table?"
    show pr happy with dissolve
    pr "Sure!"
    scene black with dissolve
    if(pr_date_buy_what=="ice cream"):
        "You quickly finish your ice cream, and go to one of the coffee shop's tables."
    if(pr_date_buy_what=="pastries"):
        "You quickly finish your macarons, and go to one of the coffee shop's tables."

    show cut pr_coffeshop_table with dissolve
    p "This one should do it."
    pt "Hm, should I pull out her chair?"
    pt "It's the gentleman's thing to do, after all."
    pt "But like, this is a casual thing. I don't wanna look like I'm trying {i}too{/i} hard."
    menu:
        "Pull out a chair [date_hint_10]":
            p "Just a sec."
            show pr date c neutral at rightish with dissolve
            pr "...?"
            play sound s_sliding_door
            "You pull out a chair for [pr.name]."
            p "Here."
            show pr surprised with dissolve
            pr "Oh!"
            $ add_date_score(10)
            show pr happy with dissolve
            pr "Thanks!"
        "Don't pull out a chair [date_hint_0]":
            pt "I don't wanna look too desperate."
    
    scene black with dissolve
    "You and [pr.name] sit down and order some stuff from the menu."
    show cut pr_coffeshop_happy with dissolve
    pr "Everything here is so tasty!"

    ##STEP 3
    $ set_date_step(3)
    if(has_seen_date_step()==False):
        show cut pr_coffeshop_smile with dissolve
        pr "How did you find this place?"
        pt "I can't really say [t.name] suggested it..."
        p "Well, a friend recommended it to me."
        p "I thought you would like it."
        show cut pr_coffeshop_happy with dissolve
        pr "And I did!"
        $ see_date_step()
    else:
        pr "I'm glad we came back here!"
    
    pt "[pr.name]'s smile is precious."
    pt "Well, I should try to strike some conversation."
    pt "What should we talk about?"
    menu:
        "School [date_hint_minus_5]":
            p "So, how you're dealing with the course?"
            show cut pr_coffeshop_sad with dissolve  
            pr "It's working out..."
            $ add_date_score(-5)
            show cut pr_coffeshop_embarrassed with dissolve
            pr "But can we talk about something else?"
            pr "I mean... it's the weekend after all."
            pt "Oof, yeah. She's pretty busy during the weekdays."
            pt "Makes sense that she doesn't want to thing about classes on the weekend."
        "Books [date_hint_5]":
            p "So, have you been reading any other books lately?"
            $ add_date_score(5)
            show cut pr_coffeshop_smile with dissolve
            pr "Yes!"
            show cut pr_coffeshop_happy with dissolve
            pr "I've found this new book series that I just adore."
            show cut pr_coffeshop_embarrassed with dissolve
            pr "I'm even losing sleep over it..."
            show cut pr_coffeshop_smile with dissolve
            pr "But once I pick the book I can't put it down!"
            pr "The author is just that good."
            p "I see!"
            p "I'm glad you're having a good time."

        "Her looks [date_hint_10]":
            p "By the way, you're beautiful today."
            show cut pr_coffeshop_blush with dissolve
            pr "..!"            
            $ add_date_score(10)
            show cut pr_coffeshop_happy with dissolve
            pr "Thanks!"
            show cut pr_coffeshop_embarrassed with dissolve
            pr "I ended up trying a bit more today."
            pr "This is a date after all..."
            show cut pr_coffeshop_happy with dissolve
            pr "I'm glad you liked it!"

    scene black with dissolve
    "You keep chatting for some time."
    "[pr.name] seems really comfortable around you."
    
    show cut pr_coffeshop_smile with dissolve
    pr "So, there's this show I've been watching."
    pr "It's about a girl that gets adopted by this farmer couple."
    pr "At first they don't like her, because they were actually expecting a boy."
    pr "But she ends up overcoming that and making some friends."
    pr "And she's so cute!"
    pr "She's smart, and a bookworm, and does poetry, and sing!"
    pr "At first people in town don't like her too, but then..."
    "[pr.name] keeps talking about this show."
    pt "[pr.name] looks like she's quite happy."
    pt "But I don't understand a word of what she's talking about."
    pt "I guess she's just excited about the show."
    pt "Should I say something?"
    menu:
        "Change the subject [date_hint_minus_5]":
            pt "Seems like a good show!"
            pt "I've recently watched this action movie, and I liked it a lot."
            show cut pr_coffeshop_angry with dissolve
            pr "Oh..."
            $add_date_score(-5)
            show cut pr_coffeshop_embarrassed with dissolve
            pr "Is that so?"
            pr "That's cool, I guess?"
            pt "Hm, I think she didn't like that at all."
        "Keep listening [date_hint_15]":
            pt "Well, if she's happy I'm happy."
            pt "It doesn't hurt to just listen for a bit."
            "[pr.name] keeps talking about the show for a few minutes."
            pr "... and then she leaves home for college, and it's quite sad."
            pr "At least she's now closer to the boy she likes, but even then..."
            show cut pr_coffeshop_blush with dissolve
            pr "...!"
            show cut pr_coffeshop_embarrassed with dissolve
            pr "W-was I monologuing?"
            p "A little bit, yes."
            pr "S-sorry, I think I got carried away."
            p "No worries, you look cute when you're excited like that."
            $add_date_score(15)
            show cut pr_coffeshop_happy with dissolve
            pr "Hm, ok!"

    scene black with dissolve
    "You two chat a bit more."

    show cut pr_coffeshop_smile with dissolve
    pt "This is going well."
    pt "I'm having a good time, and it seems like [pr.name] is too."
    pt "Maybe it's time for me to ask a question?"
    p "So, [pr.name]..."
    show cut pr_coffeshop_neutral with dissolve
    pr "Yes?"
    p "I wanna ask you a question."
    menu:
        "Favorite color [date_hint_5]":
            p "I know this sound silly, but..."
            p "What's you favorite color?"
            show cut pr_coffeshop_happy with dissolve
            pr "Haha, you scared me there for a second."
            show cut pr_coffeshop_smile with dissolve
            $add_date_score(5)
            pr "My favorite color is purple!"
            pt "Well, that wasn't exactly a surprise."
            pr "What's yours?"
            p "Oh, mine?"
            "You tell her your favorite color."
            pr "I see!"
            pt "Well, I asked a basic question, and ended up getting a basic answer."
            pt "But I guess she didn't mind."
        "About her parents [date_hint_minus_5]":
            p "How's your relationship with your parents?"
            $add_date_score(-5)
            show cut pr_coffeshop_sad with dissolve
            pr "That's...."
            pr "That's a bit of a heavy subject for me."
            pr "I'm sorry."
            pt "She looks so sad all of a sudden."
            pt "I guess this is a heavy topic for her."
            pt "Now I feel stupid."
            p "Hey, it's ok."
            p "I shouldn't have asked."
            p "It's all good."
            p "Let's talk about something else."
            show cut pr_coffeshop_neutral with dissolve
            pr "O-ok."

        "About school [date_hint_minus_5]":
            p "So, what do you think about the course?"
            show cut pr_coffeshop_embarrassed with dissolve
            pr "Well, the course itself is alright."
            pr "I'm still studying very hard, and everyone seems nice."
            pr "I just..."
            $add_date_score(-5)
            pr "Maybe there's something better to talk about on the weekend?"
            pt "Damn, that's not good."
            pt "I should've guessed she wouldn't like to talk about it."
            pt "Thinking about it, she never mentions the course when we're hanging out."
        "About her hobbies [date_hint_10]":
            p "So, what are your hobbies?"
            p "I know you're into books and jogging, but do you have any other hobbies?"
            show cut pr_coffeshop_embarrassed with dissolve
            pr "I wouldn't call that last one a hobby haha."
            show cut pr_coffeshop_smile with dissolve
            pr "I do like reading a lot."
            show cut pr_coffeshop_embarrassed with dissolve
            pr "And I often spend more than I should on books, to be honest."
            show cut pr_coffeshop_smile with dissolve
            pr "But other than that I don't know if I have any hobbies."
            show cut pr_coffeshop_neutral with dissolve
            pr "I mean, I'm always in a rush with the course, and studying, and working."
            pr "I'd love to have more time to try stuff out."
            p "So, if you had more time, what would you like to do?"
            pr "Well..."
            show cut pr_coffeshop_embarrassed with dissolve
            pr "I know it sounds silly, but..."
            show cut pr_coffeshop_happy with dissolve
            pr "I'd love to pick up baking."
            show cut pr_coffeshop_smile with dissolve
            pr "I mean, I already cook for myself, and I've tried a few things here and there."
            show cut pr_coffeshop_embarrassed with dissolve
            pr "But I'm not even sure if what I make is even tasty or not."
            pr "I'm always my worst critic."
            p "In that case, maybe I can help you?"
            p "I mean, you're so dedicated."
            p "I'm sure whatever you make is gonna end up great!"
            $add_date_score(10)
            show cut pr_coffeshop_happy with dissolve
            pr "T-thanks!"
            pr "Next time I make something I'll make sure to save a bit for you."
            show cut pr_coffeshop_embarrassed with dissolve
            pr "J-just keep in mind that I'm just a beginner!"
            pr "I don't even know if you would like it!"
            p "Don't worry, I'll keep that in mind."

        "About her work [date_hint_5]":
            p "How did you end up working on a maid cafe?"
            show cut pr_coffeshop_blush with dissolve
            pr "Oh, that?"
            show cut pr_coffeshop_embarrassed with dissolve
            pr "Well..."
            pr "I was looking for a part-time job, and the cafe was the first one I found."
            pr "They said I would be a good fit for their staff, and I just went with it."
            show cut pr_coffeshop_smile with dissolve
            $add_date_score(5)
            pr "Everyone there is so nice to me, it helps a lot."
            show cut pr_coffeshop_embarrassed with dissolve
            pr "I'm just not used to the uniform."
            p "But you look so cute wearing it!"
            show cut pr_coffeshop_happy with dissolve
            pr "Thanks! I'm glad you think so!"
            show cut pr_coffeshop_smile with dissolve
            pr "But I think I'm doing quite well."
            pr "The work can be harder than you'd guess, but I can manage."
            pt "She really looks quite dedicated."
            pt "I hope I can see her in that uniform again soon."
            pt "I'm glad she's doing well there!"

    scene black with dissolve
    "You two keep chatting for some more time."

    show cut pr_coffeshop_smile with dissolve
    pt "It seems like the cafe is closing already."
    show cut pr_coffeshop_embarrassed with dissolve
    pr "Oh, it's already this late?"
    show cut pr_coffeshop_happy with dissolve
    pr "I didn't even notice the time!"
    p "Same."
    show cut pr_coffeshop_embarrassed with dissolve
    pr "Hm... do you mind if I ask you a strange question?"
    p "Of course not. What is it?"
    show cut pr_coffeshop_embarrassed with dissolve
    pr "W-what do you think of our date?"
    pr "I-mean, It's always nice to spend time with you, but..."
    pr "What do {i}you{/i} think? W-was the date fun for you?"
    p "Well, I..."    
    menu:
        "Loved it [date_hint_15]":
            p "Of course it was! I love spending time with you, [pr.name]."
            show cut pr_coffeshop_happy with dissolve
            pr "I-is that so?"
            $add_date_score(15)
            pr "I also love spending time with you, [p.name]!"
        "It was fun [date_hint_10]":
            p "It was a lot of fun!"
            show cut pr_coffeshop_smile with dissolve
            pr "I'm glad you think so!"
            $add_date_score(10)
    show cut pr_coffeshop_embarrassed with dissolve
    pr "To be honest, I was a bit insecure today."
    pr "I've always been afraid of you finding me boring."
    show cut pr_coffeshop_happy with dissolve
    pr "So it means a lot for me when you say that!"
    show cut pr_coffeshop_blush with dissolve
    pr "Oh, we should get ready to pay the bill, right?"
    show cut pr_coffeshop_neutral with dissolve
    pr "Let me get my card..."
    pt "It seems like [pr.name] intends to split the bill."
    pt "I mean, I guess that's fair."
    pt "But usually the guy should pay for the first date, right?"
    pt "I mean, it's the gentleman's thing to do."
    menu:
        "Pay for her [date_hint_10]":
            p "Hey, no need."
            p "Today is on me."
            show cut pr_coffeshop_blush with dissolve
            pr "O-oh!"
            pr "I mean, are you sure?"
            p "Yep, don't worry about it."
            pr "Well, if you say so..."
            $add_date_score(10)
            show cut pr_coffeshop_happy with dissolve
            pr "Thanks a lot!"
            
        "Split the bill [date_hint_0]":
            pt "Hm, better let it go."
            pt "I don't know, what if she gets offended somewhat?"
            pt "And fair is fair, anyways."       
            show cut pr_coffeshop_smile with dissolve     
            pr "Found it!"

    scene black with dissolve
    "You pay the bill and leave the coffee shop."
    
    $ end_date()

    
    scene bg pr_date_1_1 with dissolve
    show bg at blurTransform
    if(date_score>=date_next):
        if(pr.affection<=sceneAffection):
            $increase_affection("pr", 1)
        show pr date f happy with dissolve
        pr "Today was a lot of fun!"
        show pr date f neutral with dissolve
        pr "Let's go on another date next time!"
        p "For sure!"
        p "Are you still free on the weekends?"
        show pr date f happy with dissolve
        pr "Yes! Just text me and I'll find some time!"
    else:
        p "Today was fun!"
        p "Why don't we go somewhere else next time?"
        show pr date f sad with dissolve
        pr "Well..."
        show pr neutral with dissolve
        pr "Maybe we should go back here next time?"
        show pr sad with dissolve
        pr "I mean, if you don't mind..."
        pt "Well, I don't think this went quite how as I was expecting."
        pt "She doesn't look all that much excited for a next date."
        p "Ok! We can come back one of these days!"
        show pr neutral with dissolve
        pr "Ok!"
        

    if(date_score>=date_sex):
        pt "I know this is a long shot, but our date was so nice today."
        pt "Maybe she'd like to go back to my apartment?"
        p "I mean... are you still free today?"
        show pr date f neutral with dissolve
        pr "Well, I think I still have some time."
        menu:
            "Invite her to your place":
                p "Would you like to go to my place?"
                p "I mean, I'd love to spend more time with you."
                show pr blush with dissolve
                pr "O-oh! T-that?"
                show pr surprised with dissolve
                pr "I mean... sure!"
                show pr blush with dissolve
                pr "I kinda want to... {i}spend more time{/i} with you too..."
                pt "Wow, that was surprising."
                pt "I didn't think she would agree to that right on the first date."
                p "Great!"
                p "We should go then, it's actually not that far from here."
                show pr happy with dissolve
                pr "O-ok!"

                jump pr_date_sex
            "Nevermind":
                p "Actually, I just remembered that I have stuff to do today."
                p "Sorry."
                show pr happy with dissolve
                pr "Hey, no problem!"
    
    scene black with dissolve
    "You and [pr.name] go your separate ways."
    "You come back to your apartment."

    jump my_room

label pr_date_2:
    $ went_date_pr = True
    $ sceneAffection = 6
    $ pass_time(3)

    
    ##INITIALIZE THE DATE TO CHECK FOR STEPS
    $ init_date_step("pr","2")


    stop music fadeout 4.0
    scene black with dissolve
    "You text Violet asking if she wants to go see a movie."
    pr "I'd love to! Just give me some time to get ready!"
    "You get yourself ready and head out."
    
    play music m_street    
    $ start_date(15,60,80,"pr")

    scene bg mall with dissolve

    "You arrive at the mall where you are supposed to meet [pr.name]."
    pt "Quite busy here today."
    pt "I wonder if [pr.name] is already here..."
    pr "Hey! [p.name]!"
    pt "Oh, there she is!"
    play music m_calm_2
    show bg at blurTransform
    show pr date f happy with dissolve
    pt "She's dressing all pretty like last time."
    pt "How should I greet her?"
    menu:
        "Greet her normally [date_hint_0]":
            p "Hey [pr.name]!"
            p "I didn't see you there."
            
        "Compliment her [date_hint_10]":
            p "Hey [pr.name]!"
            p "You're beautiful as always today!"
            $add_date_score(10)
            show pr c happy with dissolve
            pr "Thanks!"
            pr "I'm glad you think so."

    p "Have you been waiting too long?" 
    show pr c neutral with dissolve
    pr "No, I've just arrived as well."
    show pr surprised with dissolve
    pr "Last time I was a bit late, I didn't want to repeat it!"
    p "I see."
    show pr serious with dissolve
    pr "It's a bit more busy today that I was expecting."
    show pr surprised with dissolve
    pr "We should probably go ahead and get our tickets!"
    p "I guess you're right."
    p "Should we get going then?"
    show pr happy with dissolve
    pr "Yes!"

    scene black with dissolve
    "You take the escalator and move in the direction of the movie theater."
    show cut pr_date_see_couple with dissolve
    ##STEP 0
    $ set_date_step(0)
    if(has_seen_date_step()==False):
        "As you walk through the halls, you see a couple holding hands."
        $ see_date_step()
    else:
        "As you walk through the halls, you see a couple holding hands."
        "Seems to be the same couple from last time."
    show pr date c neutral at right with dissolve
    "[pr.name] seems to have noticed them too."
    hide pr with dissolve
    pt "She seems interested in the couple."
    pt "Maybe she noticed something I didn't?"
    pt "Should I say something?"
    menu:
        "Say nothing [date_hint_0]":
            pt "It's not really polite to be commenting on other people."
            pt "It's best if I don't say anything."
        "Say it's embarrassing [date_hint_minus_10]":
            p "Isn't it a bit embarrassing to be walking like that?"
            p "Like that couple holding hands over there."
            $add_date_score(-10)
            show pr date c serious at rightish2 with dissolve
            pr "I don't think that's embarrassing at all."
            show pr neutral with dissolve
            pr "I think it's kinda cute, in fact."
            pt "Oof. I should've stayed silent."
            p "Well, I think you're right..."
            pt "Seems like [pr.name] didn't like my comment."
            pt "I gotta be more careful."
        "Say it's cute [date_hint_15]":
            p "Isn't it cute?"
            show pr date c neutral at rightish2 with dissolve 
            pr "Hm?"
            p "That couple over there, holding hands."
            p "I think it's really cute walking around like that."
            $add_date_score(15)
            show pr happy with dissolve
            pr "It is, isn't it?"
            show pr neutral with dissolve
            pr "Some people find it embarrassing, but I too think it's rather cute."
            show pr happy with dissolve
            pr "It's so romantic!"
            pt "[pr.name] is so cute."
            pt "She is definitely a romantic."
            pt "Maybe she really likes this kind of cliche stuff."


    scene black with dissolve

    ##INTERRUPTED BY LILY

    if(sh.affection>=9):
        call pr_date_2_interrupt from _call_pr_date_2_interrupt


    "After walking a bit more, you arrive at the movie theater."
    show bg movie_tickets with dissolve
    p "Hm, so those are the movies."

    ##STEP 1
    $ set_date_step(1)
    if(has_seen_date_step()==False):        
        "You look at the billboard, there's some drama, romance and action movies."
        $ see_date_step()
    else:
        "You look at the billboard, there's some drama, romance and action movies."
        pt "Nothing new compared to last time..."

    


    p "What do you want to watch?"
    show bg at blurTransform
    show pr date c surprised with dissolve
    pr "Oh, me?"
    show pr neutral with dissolve
    pr "Well, I could watch any of them."
    show pr happy with dissolve
    pr "I'll leave it up to you!"
    pt "Hm, that doesn't help."
    p "Are you sure? I want to pick something you'd like too."
    show pr surprised with dissolve
    pr "But what you like is important too!"
    show pr sad with dissolve
    pr "I also don't want to force you to watch something you don't like..."
    p "Ok then..."
    pt "I'm sure there is one she would like better, but she's too polite to say it."
    p "If that's the case..."
    pt "What movie should I choose?"
    $ pr_date_what_movie = ""
    menu:
        "Drama movie [date_hint_5]":
            $ pr_date_what_movie = "drama"
            pt "Well, drama seems like a nice middle ground."
            pt "I think [pr.name] will like it."
            p "We could go for the Drama movie then."
            $ add_date_score(5)
            show pr happy with dissolve
            pr "Ok!"
            show pr neutral with dissolve
            pr "I quite like dramas, actually."
            p "Great!"
            pt "Well, that's good."
            pt "I was afraid she wouldn't like it."
            p "Let's go then!"
            show pr happy with dissolve
            pr "Ok!"

        "Romance movie [date_hint_10]":
            $ pr_date_what_movie = "romance"
            pt "Well, a romance movie is the obvious choice, right?"
            pt "I'm sure [pr.name] will like it."
            p "We could see the Romance movie then."
            show pr surprised with dissolve
            pr "Oh! A-are you sure?"
            show pr sad with dissolve
            pr "Won't it be boring for you?"
            p "Of course not!"
            p "It's not like I can't appreciate romance either."
            p "And this one seems really good."
            $ add_date_score(10)
            show pr happy with dissolve
            p "Well then, let's see it!"
            pt "[pr.name] seems really happy about that."
            pt "Looks like this was the one she really wanted to see, after all."
        "Action movie [date_hint_minus_5]":
            $ pr_date_what_movie = "action"
            p "Why don't we watch the Action movie?"
            $ add_date_score(-5)
            show pr sad with dissolve
            pr "O-oh, that one?"
            show pr happy with dissolve
            pr "S-sure!"
            pt "Seems like she really didn't like it."
            pt "Like I thought, she's just being polite."
            p "Well, if you don't like it, we can watch-"
            show pr surprised with dissolve
            pr "N-no, it's fine!"
            show pr happy with dissolve
            pr "Let's see the one you chose."
            pt "Well. If she says so..."

    scene black with dissolve
    "After a minute in line, you and [pr.name] buy your tickets."
    scene bg movie_snack with dissolve
    "You pass by the concession stand."
    pt "Hm, maybe we should buy something."
    pt "But the movie is just about to begin..."
    pt "And I don't know what [pr.name] would like."
    pt "What should I do?"
    menu:
        "Buy Popcorn [date_hint_10]":
            $pr_date_buy_what = "popcorn"
            pt "You can't just go to the movies without getting some popcorn, right?"
            p "Just a second [pr.name], I'll go buy some popcorn."
            show bg at blurTransform
            show pr date c surprised with dissolve
            pr "Oh, I'd like to get some too."
            p "Oh."
            p "In that case I'll get the large one, that way we can share."
            $add_date_score(5)
            show pr blush with dissolve
            pr "W-well, if you don't mind."
            show pr happy with dissolve
            pr "Thanks!"            
            scene black with dissolve
            "You and [pr.name] get your popcorn."
        "Buy Chocolate [date_hint_5]":
            $pr_date_buy_what = "chocolate"
            pt "I think I'll get some chocolate."
            p "Just a second [pr.name], I'll go buy some snacks."        
            $add_date_score(5)
            show pr date c happy with dissolve    
            pr "Ok!"            
            scene black with dissolve
            "You buy some chocolate snacks."
        "Don't buy anything [date_hint_minus_5]":
            $pr_date_buy_what = "nothing"
            pt "The movie is about to start."
            pt "I don't think we have time to buy anything."
            p "Well, let's go."
            show bg at blurTransform
            show pr date c sad with dissolve
            $add_date_score(-5)
            pr "..."
            pt "Oh, looks like [pr.name] wanted to buy something."
            p "Wait, [pr.name], did you want to buy anything?"
            show pr surprised with dissolve
            pr "Oh!"
            show pr serious with dissolve
            pr "D-don't worry about it, the movie is about to start."
            p "If you say so.."
            

    if(pr_date_buy_what != "nothing"):
        scene bg movie_snack with dissolve
        show bg at blurTransform
        show pr date c surprised with dissolve
        pr "The movie is just about to start!"
        show pr serious with dissolve
        pr "We should probably get inside already."
    scene black with dissolve
    "You and [pr.name] get inside and sit down."
    show cut pr_cinema_talk with dissolve
    pr "We managed to get some good seats!"
    "As you sit down, the movie start playing."
    pr "It's already starting!"

    scene black with dissolve
    show cut pr_date_watching_movie with dissolve
    "The movie starts."
    "You and [pr.name] watch silently."

    if(pr_date_what_movie=="romance"):
        "It's a pretty decent romance movie."
        "The girl is from a small town, and when she moves to the big city she meets the guy."
        "Pretty by the books, but still enjoyable."
    if(pr_date_what_movie=="action"):
        "It's a pretty generic action movie."
        "The main character is a spy for the american government that suddenly develops super powers."
        "A bit wacky at times, but the action scenes are good."
    if(pr_date_what_movie=="drama"):
        "It's a pretty generic drama movie."
        "It revolves around a family that got kicked out of their home and are struggling to recover."
        "It's a very serious film."

    if(pr_date_buy_what=="popcorn"):
        "You share the popcorn with [pr.name]."
        $add_date_score(5)
        "Your hands touch a couple of times."
        "Every time it happens, [pr.name] takes a glance at you."
    if(pr_date_buy_what=="chocolate"):
        "You share some of your chocolate with [pr.name]."
        "She seems to like it."
        
    "The movie slows down a little bit."
    show cut pr_cinema_hand with dissolve
    pt "Her hand..."
    pt "It's right there..."
    pt "S-should I reach for her hand?"
    menu:
        "Reach for her hand [date_hint_10]":

            
            ##STEP 2
            $ set_date_step(2)
            if(has_seen_date_step()==False):        
                pt "I don't know why, but this always feels kinda awkward."
                $ see_date_step()
            else:
                pt "This still feels kinda awkward, even after all we've done."
            show cut pr_cinema_hand_hold_1 with dissolve
            "You touch [pr.name]'s hand."
            show cut pr_cinema_hand_hold_2 with dissolve
            pr "...!"
            "She glanced at you."
            pt "Crap, did she not like it?"
            $ add_date_score(10)
            show cut pr_cinema_hand_hold_3 with dissolve
            "[pr.name] silently smiles."
            show cut pr_cinema_hand_hold_1 with dissolve
            "You two continue watching the movie, now holding hands."
            pt "Her hand is so small and delicate..."
        "Don't reach for her hand [date_hint_minus_5]":
            pt "Better not to, I don't know if she would like it or not."
            show cut pr_cinema_hand_hold_not with dissolve
            pt "[pr.name] glances at you from time to time."
            $add_date_score(-5)
            pt "W-was she expecting something else?"
            show cut pr_date_watching_movie with dissolve
            "You two continue watching the movie."
    
    scene black with dissolve
    "The movie is almost ending."

    show cut pr_cinema_hand_hold_not with dissolve
    "You catch [pr.name] glancing at you."
    "Your eyes meet."
    pt "Seems like she wants something..."    
    show cut pr_cinema_kiss_1 with dissolve
    "[pr.name] turns a bit to the side to face you."
    pt "She's blushing?"
    pt "Hey eyes are asking for something."
    pt "Should I go for it?"
    menu:
        "Go for a kiss [date_hint_20]":
            "You reach closer to [pr.name]."
            "[pr.name] silently reaches too to meet you."
            show cut pr_cinema_kiss_2 with dissolve
            "Your lips touch."
            scene black with dissolve
            "You close your eyes."
            pt "[pr.name]'s soft lips..."
            pt "Her gentle kiss..." 
            show cut pr_cinema_kiss_2 with dissolve
            show cut pr_cinema_kiss_1 with dissolve
            "[pr.name] breaks the kiss."
            "She starts to whisper."
            show cut pr_cinema_confess with dissolve
            pr "... it's a bit embarrassing doing it in the movies."
            show cut pr_cinema_hand_hold_3 with dissolve
            pr "That's such a teenage thing!"
            "She quietly giggles."
            p "Was it bad?"
            show cut pr_cinema_confess with dissolve
            pr "No, it was wonderful!"
            $ add_date_score(20)
            show cut pr_cinema_hand_hold_3 with dissolve
            pr "I loved it."
            pt "Well, I loved it too."
            pt "Shame it was too quick."
        "Don't go for a kiss [date_hint_minus_10]":
            pt "Maybe I shouldn't risk it."
            $add_date_score(-10)
            show cut pr_cinema_kiss_not with dissolve
            "You can feel a bit of disappointment on [pr.name]'s glance."
            pt "Fuck, I should have gone for it."
            pt "What was I thinking?"
            pt "Now it would be awkward to try it again."
            pt "I might have ruined this date."

    scene black with dissolve
    "After some time the movie ends."
    "You two get out of the movie theater."
    play music m_street
    scene bg mall with dissolve
    p "So, what did you think of the movie?"
    show bg at blurTransform
    if(pr_date_what_movie=="romance"):
        show pr date c happy with dissolve
        pr "I loved it!"
    if(pr_date_what_movie=="drama"):
        show pr date c serious with dissolve
        pr "I actually liked it quite a lot!"
    if(pr_date_what_movie=="action"):
        show pr date c sad with dissolve
        pr "Well... it was not exactly what I was expecting."
    show pr neutral with dissolve
    pr "But what I really liked about today..."
    show pr happy with dissolve
    pr "Was to spend more time close to you!"
    show pr sad with dissolve
    pr "I don't usually have an excuse to do stuff like this..."
    show pr happy with dissolve
    pr "So I'm really happy that you're here with me!"
    pt "[pr.name] is so cute!"
    pt "What should I say?"
    menu:
        "Loved the date [date_hint_10]":
            p "And I loved to spend time with you."
            $ add_date_score(10)
            show pr blush with dissolve
            pr "L-loved, you say?"
            
        "Really liked the date [date_hint_5]":
            p "I also really liked our date!"
            $add_date_score(5)
            show pr happy with dissolve
            pr "That's good to hear!"

    show pr sad with dissolve
    pr "Sometimes I'm afraid of you finding me boring..."
    show pr happy with dissolve
    pr "But I'm happy you're liking our dates!"
    
    scene black with dissolve
    "You and [pr.name] hang out a bit more in the mall until it's time to go."

    $ end_date()

    play music m_calm_2
    scene bg mall with dissolve
    show bg at blurTransform

    if(date_score>=date_next):
        if(pr.affection<=sceneAffection):
            $increase_affection("pr", 1)
        show pr date f happy with dissolve
        pr "Today was a lot of fun!"
        show pr date f neutral with dissolve
        pr "Let's go on another date next time!"
        p "For sure!"
        p "Are you still free on the weekends?"
        show pr date f happy with dissolve
        pr "Yes! Just text me and I'll find some time!"
    else:
        p "Today was fun!"
        p "Why don't we go somewhere else next time?"
        show pr date f sad with dissolve
        pr "Well..."
        show pr neutral with dissolve
        pr "Maybe we should go back here next time?"
        show pr sad with dissolve
        pr "I mean, if you don't mind..."
        pt "Well, I don't think this went quite how as I was expecting."
        pt "She doesn't look all that much excited for a next date."
        p "Ok! We can come back one of these days!"
        show pr neutral with dissolve
        pr "Ok!"
        

    if(date_score>=date_sex):
        pt "I know this is a long shot, but our date was so nice today."
        pt "Maybe she'd like to go back to my apartment?"
        p "I mean... are you still free today?"
        show pr date f neutral with dissolve
        pr "Well, I think I still have some time."
        menu:
            "Invite her to your place":
                p "Would you like to go to my place?"
                p "I mean, I'd love to spend more time with you."
                show pr blush with dissolve
                pr "O-oh! T-that?"
                show pr surprised with dissolve
                pr "I mean... sure!"
                show pr blush with dissolve
                pr "I kinda want to... {i}spend more time{/i} with you too..."
                pt "That's a great sign, she wants to go further!"
                p "Great!"
                p "We should get going then."
                show pr happy with dissolve
                pr "O-ok!"

                jump pr_date_sex
            "Nevermind":
                p "Actually, I just remembered that I have stuff to do today."
                p "Sorry."
                show pr happy with dissolve
                pr "Hey, no problem!"
                
    jump my_room

label pr_date_3:
    $ went_date_pr = True
    $ sceneAffection = 8

    

    
    ##INITIALIZE THE DATE TO CHECK FOR STEPS
    $ init_date_step("pr","3")

    $ pass_time(3)

    stop music fadeout 4.0
    scene black with dissolve
    "You text Violet asking if she wants to go to the beach."
    pr "T-the beach?"
    pr "Well... I mean..."
    pr "If it's with you..."
    pr "Then, sure!"
    pr "Why don't we meet on that street near the beach?"
    p "Sure!"
    "You get yourself ready and head out."
    
    $ start_date(10,75,75,"pr")

    show bg pathway_day with dissolve
    "You arrive where you decided to meet."
    # STEP 0
    $ set_date_step(0)
    if(has_seen_date_step()==False):
        pt "Sometimes I forget this town has peaceful places like this."
        $ see_date_step()
    else:
        pr "This place is always peaceful like that..."
    
    pt "This is fairly close to the beach, all we need to do is go down the street, and-"
    pr "[p.name]!"
    show bg at blurTransform
    play music m_calm_2
    show pr date f happy with dissolve
    pt "Oh, [pr.name] is here already."
    pt "How should I greet her?"
    menu:
        "Normally [date_hint_0]":
            p "Hey [pr.name]!"
            p "How are you?"
            show pr c happy with dissolve
            pr "I'm doing great!"
            show pr neutral with dissolve
            pr "Specially now that I'm with you."
            pt "Ow, that's so cute."
        "Compliment [date_hint_5]":
            p "Hey [pr.name]!"
            p "You're beautiful as ever!"
            $add_date_score(5)
            show pr c happy with dissolve
            pr "Haha, thanks!"
            show pr neutral with dissolve
            pr "It feels so nice to be here with you!"
            pt "Ow, that's so cute of her."
        "Flirt [date_hint_10]":
            p "Oh wow!"
            p "What a gorgeous girl!"
            p "Who could that angel be?"
            "You say it, in a playful tone."
            show pr c blush with dissolve
            pr "Oh, I-"
            show pr happy with dissolve
            $add_date_score(10)
            pr "Aww, you spoil me."
            pr "If you keep saying stuff like that I might get used to it."
            p "As you should, because you're gorgeous."
            show pr blush with dissolve
            pr "T-thanks!"

    p "Well, should we get going then?"
    p "I don't want to waste any more time!"
    show pr happy with dissolve
    pr "S-sure!"
    scene black with dissolve
    "You two go down the street, and arrive at the beach."
    show bg beach_day with dissolve
    p "The beach is quite beautiful today."
    show pr date c sad at rightish with dissolve
    pr "It sure is..."
    pt "Wait, is that a hint of sadness?"
    p "Is there something wrong?"
    show pr surprised with dissolve
    pr "Oh, no, there's nothing wrong!"
    show pr happy with dissolve
    pr "The beach is lovely!"
    show pr neutral with dissolve
    pr "Should we go and change?"
    p "Sure!"

    scene black with dissolve
    "You two go to the changing rooms."
    pt "I'm kinda curious on what type of swimsuit [pr.name] is gonna wear."
    pt "Either way, time to change."
    play sound s_clothes
    "You change into your swimming trunks and leave the changing room."
    show bg beach_changing with dissolve
    pt "Well, now to wait for [pr.name]."
    pt "The beach is not quite empty, but not quite busy either."
    pt "I feel like this has everything to be a really good date."
    pr "[p.name]!"
    pt "Oh, [pr.name] is done..."
    show cut pr_beach_changing_1 with dissolve
    pt "... changing."
    pt "Wow!"
    pt "She looks so hot!"
    pt "[pr.name] looks {i}really{/i} good in a bikini."
    pt "Should I say something?"
    menu:
        "Cute [date_hint_5]":
            p "Wow, you look so cute!"
            scene bg beach_changing
            show pr bikini f happy
            with dissolve
            $add_date_score(5)
            pr "Thanks!"
            show pr neutral with dissolve
            pr "I also think this bikini is quite cute."
            show pr happy with dissolve
            pr "So I'm glad you agree!"
        "Hot [date_hint_10]":
            p "Wow [pr.name], you look so hot!"
            scene bg beach_changing
            show pr bikini f blush
            with dissolve
            pr "Y-you really think so?"
            p "Yeah, of course!"
            show pr surprised with dissolve
            pr "I'm..."
            show pr happy with dissolve
            $add_date_score(10)
            pr "I'm glad you think so!"
            pr "That makes me happy!"
        "Don't comment [date_hint_minus_5]":
            p "..."
            $add_date_score(-5)
            pr "W-what do you think? Did you like it?"
            p "Oh, s-sure! Of course!"
    
    scene black with dissolve
    "You walk around the beach."
    scene bg beach_day with dissolve
    show bg at blurTransform
    show pr bikini c neutral at rightish with dissolve
    pr "We need to find a good place to sit down."
    show pr sad with dissolve
    pr "Maybe with a parasol..."
    p "Well..."
    scene bg pr_date_parasol_messy with dissolve
    p "There's this place."
    p "We just need to adjust the chairs and parasol."
    p "Then it should be good for both of us."
    show pr bikini c neutral at rightish with dissolve
    pr "I think this will do."
    show pr serious with dissolve
    pr "Just a second and I'll take care of it."
    pt "Wait, what?"
    pt "Does she intend do move the chairs and mount the parasol by herself?"
    pt "Where did that come from?"
    menu:
        "Let her do it alone [date_hint_minus_5]":
            pt "Well, if she insists..."
            scene black with dissolve
            scene bg pr_date_parasol with dissolve
            "[pr.name] sets up the place all by herself."
            $add_date_score(-5)
            show pr bikini c angry at rightish with dissolve
            pr "Done."
            pt "She seems a bit tired and a bit annoyed."
            pt "Did something happen?"
        "Help her set it up [date_hint_0]":
            p "Wait, wait, I'll help you with that."
            show pr surprised with dissolve
            pr "Oh no, you don't need to, I'm used to-"
            pause 1
            show pr sad with dissolve
            pr "Oh."
            "She pauses for a second."
            show pr sad with dissolve
            pr "I mean- thanks for the help."
            pt "That was... weird."
            scene black with dissolve
            scene bg pr_date_parasol with dissolve
            "You both finish mounting the parasol."
            p "I think this does it, right?"
            show pr bikini c neutral at rightish with dissolve
            pt "Yes, I think this works."
        "Insist on doing it yourself [date_hint_10]":
            p "Wait, wait, let me do it."
            show pr surprised with dissolve
            pr "What?"
            p "Let me do it."
            p "No need for you to do this kind of stuff."
            p "You're with me, after all!"
            show pr blush with dissolve
            pr "Well... I can still help..."
            p "No, I insist."
            p "Let me spoil you a bit more."
            pr "I..."
            show pr happy with dissolve
            $add_date_score(10)
            pr "Okay then!"
            pt "There it is, the smile I want to see."
            show pr sad with dissolve
            pr "T-thanks..."
            pt "And it turns back into a frown."
            pt "What's going on with [pr.name] today?"
            scene black with dissolve
            scene bg pr_date_parasol with dissolve
            "You finish mounting the parasol."
            p "All done!"
            p "See, it was easy."
            show pr bikini c happy at rightish with dissolve
            pr "Thanks!"

    scene black with dissolve    
    show cut pr_beach_sit with dissolve
    "[pr.name] sits on the chair under the parasol."
    pt "[pr.name] is so pretty."
    pt "But I feel like there's something wrong with her today."
    pt "She's not quite... as cheerful as she uses to be."
    show cut pr_beach_talking_1 with dissolve
    "You also sit down."
    pr "It's really nice being here with you, [p.name]."
    show cut pr_beach_talking_happy with dissolve
    pr "I'm sure the day is gonna be really fun!"
    show cut pr_beach_talking_smile with dissolve
    pr "I'm looking forward to it!"
    pt "Her expression isn't matching with what she's saying."
    pt "There's something going on, I can tell."
    pt "What should I do?"
    menu:
        "Ask [date_hint_5]":
            p "Hey, [pr.name]."
            p "What's on you mind?"
            pr "N-nothing! I'm ok."
            p "[pr.name]."
            p "I can tell you're not alright."
            p "Why don't you talk about it?"
            p "I don't want you to be pretending to be fine."
            $add_date_score(5)
        "Stay silent [date_hint_minus_5]":
            p "..."
            pr "..."
            "There's an awkward silence between you two."
            $add_date_score(-5)

    play music m_tense_2
    show cut pr_beach_talking_closed_eyes with dissolve
    pr "I'm not fooling anyone, am I?"
    show cut pr_beach_talking_sad with dissolve
    pr "I didn't want to ruin the mood, you know?"
    pr "It's just that..."
    show cut pr_beach_talking_smile with dissolve
    
    # STEP 1
    $ set_date_step(1)
    if(has_seen_date_step()==False):
        $ see_date_step()
        pr "I mean, you don't need to know about that."
        pr "Why don't we just pretend everything is fine?"
        pr "I don't want to ruin our date just because of that."
        pt "She's clearly hurting."
        pt "But I don't know why."
        pt "She wants me to ignore it..."
        pt "But I don't know if I can."
    else:
        pr "I mean, you already know about how I feel about this beach..."
        pr "It's bittersweet now, but..."
        pr "A bit more bitter than I was expecting."
        pr "I don't want to ruin our date just because of that."
        pt "She still gets pretty emotional here..."
   
    pt "What should I do?"

    menu:
        "Try to help her [date_hint_10]":
            p "[pr.name]."
            p "I worry about you."
            p "I don't care about the date, I care about {i}you{/i}."
            p "So you can open up to me."
            p "I want to do whatever I can to help you."
            $ add_date_score(10)            
            show cut pr_beach_talking_smile with dissolve
            pr "T-that means a lot. Thanks."
            show cut pr_beach_talking_sad with dissolve
            pr "But... are you really sure?"
            pr "This is my problem, you don't have to get involved."
            p "It's fine by me. We can talk."
            show cut pr_beach_talking_closed_eyes with dissolve
            pr "Ok then."
        "Ignore it [date_hint_minus_10]":
            p "I mean, if you really want it, I can try to ignore it."
            p "Would that work for you?"
            show cut pr_beach_talking_smile with dissolve
            pr "Yes!"
            show cut pr_beach_talking_sad with dissolve
            p "..."
            pr "..."
            p "..."
            pr "..."
            "There's a heavy silence between you two."
            show cut pr_beach_talking_closed_eyes with dissolve            
            $ add_date_score(-10)
            pr "I-I don't think this is going to work."
            p "Hey, if that's the case, we can just... talk."
            p "You can trust me."
            pr "Ok then."

    show cut pr_beach_talking_sad with dissolve
    # STEP 1
    $ set_date_step(1)
    if(has_seen_date_step()==False):
        $ see_date_step()
        pr "The truth is..."
        pr "This beach is a special place to me."
        p "Special?"
        pr "Yes."
        pr "My mother used to take me to this beach when I was a kid."
        show cut pr_beach_talking_smile with dissolve
        pr "I've made a lot of precious memories in this place."
        pr "We lived in this area back then."
        pr "When mom was too stressed from work, she'd pick me up at school and we'd come here."
        pr "We'd spend the whole afternoon here, then we'd walk back home, still with sand on our shoes."
        pr "Those were some truly happy times."
        show cut pr_beach_talking_sad with dissolve
        pr "But... this is all in the past now."
        pr "Those memories that were once full of joy... are now bittersweet."
        p "Did something happen between you and your mother?"
        show cut pr_beach_talking_cry with dissolve
        pr "She's-"
        "Tears start running across [pr.name]'s face."
        stop music
        pr "She... passed away two years ago."
        "There's a few seconds of a really unsettling, cold silence."
        "You slowly start to process this information."
        pt "Have I misheard it?"
        pt "Did she really say {i}passed away{/i}?"
        pt "As in... gone? As in... dead!?"
        pt "FUCK."
        pt "So THAT's what she's been hiding!?"
        pt "Poor [pr.name]! If I'd known that I would never asked her to come here-"
        p "[pr.name], I'm sorr-"
        show cut pr_beach_talking_cry_hand with dissolve
        pr "It's ok."
        pr "You don't have to worry about it."
        pr "I've..."
        "She takes a long, deep breath."
        play music m_tense_2
        show cut pr_beach_talking_cry with dissolve
        pr "I've already made peace with that."
        show cut pr_beach_talking_cry_surprise with dissolve
        pr "I-I don't want you to get worried!"
        pr "I-I'm fine! I promise!"
        p "How can you!? I mean-"
        pr "I told you, I'm fine."
        show cut pr_beach_talking_cry with dissolve
        pr "I mean, I don't want you to feel guilty."
        pr "I knew this would be a bit hard for me, but that's why I didn't say anything."
        p "What?"
        show cut pr_beach_talking_cry_hand with dissolve
        pr "I mean... it's not like I don't ever come here."
        show cut pr_beach_talking_cry with dissolve
        pr "Whenever I miss her too much..."
        pr "... I come here by myself."
        pr "To try and relive those happier times."
        show cut pr_beach_talking_cry_ugly with dissolve
        pr "B-but y-you see!"
        pr "We c-can't only live it the p-past, you know?"
        "Her voice gets unstable."
        pr "I-I don't w-want this beach to be a-always, sad, you know?"
        pr "I-I want it- *snif* I want it to be happy again!"
        show cut pr_beach_talking_cry_ugly_2 with dissolve
        pr "I w-want to make more happy m-memories here!"
        show cut pr_beach_talking_cry_ugly with dissolve
        pr "A-and I wanted to m-make those memories with {i}you{/i}!"
        pr "T-that's why I didn't want it to be sad!"
        pr "T-that's why I tried to hide it..."
        show cut pr_beach_talking_cry_ugly_2 with dissolve
        pr "But now I've already ruined everything!"
        stop music fadeout 2.0
        pt "..."
    else:
        pr "I-I still..."
        "She tries to hold back her tears."      
        show cut pr_beach_talking_sad with dissolve
        pr "This place still bring so many memories..."
        pr "About mom..."
        show cut pr_beach_talking_cry_ugly_2 with dissolve
        pr "S-Sorry- I shouldn't be getting so emotional..."


    menu:
        "Give her some space [date_hint_5]":
            p "[pr.name]."
            p "Do you need some space?"
            p "You're going through a lot, and I think that might help."
            $ add_date_score(5)
            pr "Y-yes."
            p "Ok then."
            "You stay silent for a while."
            show cut pr_beach_talking_cry_hand with dissolve
            "[pr.name] cries a bit more. She wipes away her tears, trying not to draw too much attention."
            pt "She's been carrying a lot."
            pt "She lost her mother, like, two years ago."
            pt "It's no wonder she's in pain."
            pt "She tries to act so mature..."
            pt "But she's just a girl after all."
            scene black with dissolve
            "[pr.name] takes so time to recompose herself."
            show cut pr_beach_talking_cry_surprise with dissolve
            p "Do you feel any better?"
            pr "Y-yes..."

        "Ask why she was hiding it [date_hint_minus_5]":
            p "Hey, it's ok."
            p "I just don't understand why you were hiding your pain."
            p "You could've just told me that you weren't alright."
            $ add_date_score(-5)
            show cut pr_beach_talking_cry_hand with dissolve
            pr "Y-yeah, b-but then you'd be worried."
            show cut pr_beach_talking_cry_surprise with dissolve
            pr "And I don't want you to worry!"
            pr "I'm fine! I said it-"
            pr "I promise!"
            p "It's ok, it's ok."
            p "I'm not mad, don't worry about it."
            scene black with dissolve
            "[pr.name] takes so time to recompose herself."
            show cut pr_beach_talking_cry with dissolve
            p "Do you feel any better?"
            pr "Y-yes..."
        "Hug her [date_hint_15]":
            pt "..."
            play sound s_thud
            show cut pr_beach_talking_cry_surprise with dissolve
            pr "Huh..?"
            play sound s_thud
            show cut pr_beach_talking_hug with vpunch
            "You hug [pr.name]."
            "A silent, strong hug."
            "The hug of somebody who can't solve her problems."
            "A hug that says 'I'm here'."
            scene black with dissolve
            "[pr.name] breaks down."
            $ add_date_score(15)
            play music m_emotional
            pr "WwaaaaAAAAAAaaahhHHHHHh!"
            show cut pr_beach_talking_hug with dissolve
            "She starts crying uncontrollably."
            "All the while hugging you back as strongly as she's able."
            "[pr.name]'s tears scroll down her face an into your shoulders."
            pr "I'm sooooorryyyy...!"
            "She repeats that while sobbing."
            p "It's ok. You can cry as much as you need to."
            scene black with dissolve
            pr "I'm- *sob* I'm sorry..."
            pr "I didn't want to be sad!!!"
            "People start looking at you two, hugging and crying in the middle if the beach."
            pt "I'm really glad the beach isn't too busy today."
            stop music fadeout 4.0
            scene black with dissolve
            "You hug [pr.name] for some more time, until she calms down."
            show cut pr_beach_talking_cry_ugly_2 with dissolve
            p "Do you feel any better?"
            pr "Y-yes..."
            
    "There's a bit of an awkward silence between you two."
    play music m_calm_2
    show cut pr_beach_talking_smile with dissolve
    pr "I'm sorry you had to see that."    
    if(has_seen_date_step()==False):
        pr "... again..."
    menu:
        "Cheer her up [date_hint_5]":
            p "Hey, it's ok."
            p "Yeah, it caught me by surprise, but no harm done."
            p "I won't think any less of you because of it."
            p "We still have a whole day ahead of us."
            p "Why don't we focus on having some fun?"
            $ add_date_score(5)
            show cut pr_beach_talking_happy with dissolve
            pr "Sure!"
            pr "I'm feeling a lot better now..."
            pr "Let's do something fun!"
        "That's sad [date_hint_minus_5]":
            p "It's ok."
            p "I'm sorry for you."
            p "It must be really sad to have gone through this stuff."
            $ add_date_score(-5)
            show cut pr_beach_talking_sad with dissolve
            pr "It really is..."
            pt "Crap, she's getting sad again."
            pt "I should've said something else."
            
        "I'm here for you [date_hint_10]":
            p "Hey, it's ok."
            p "I'm here for you [pr.name]."
            p "If you need a shoulder to cry on, I'm here."
            p "And if you need someone to laugh together, I'm here too."
            p "What matters to me is that I'm with you."
            p "So don't worry about silly stuff like 'ruining the date'."
            p "Okay?"
            $ add_date_score(10)
            show cut pr_beach_talking_happy with dissolve
            pr "T-that really means a lot, [p.name]."
            pr "I-"
            show cut pr_beach_talking_1 with dissolve
            pr "I lo-"
            show cut pr_beach_talking_smile with vpunch
            pr "I-I mean... Thanks a lot!"
            pr "From the bottom of my heart."
    
    scene black with dissolve
    "You and [pr.name] spend the rest of the day on the beach."
    "You laugh and play together."
    "[pr.name] seems happy to be with you."

    scene bg beach_evening with dissolve
    show bg at blurTransform
    show pr bikini c surprised with dissolve
    pr "Wait, it's this time already?"
    show pr happy with dissolve
    pr "I guess time really {i}does{/i} go by when we're having fun."
    p "I had a lot of fun too."
    p "We should really do more of this in the future."
    show pr happy with dissolve
    pr "Yes!"
    show pr neutral with dissolve
    pr "I guess we need to take a shower and change already, right?"
    show pr happy with dissolve
    pr "I don't want my new dress smelling like the sea haha."
    pt "[pr.name] is in a much better mood now."
    pt "That's really good."
    pt "I still can't believe she was bottling up all that pain."
    pt "But at least now I can try my best to help her."
    scene black with dissolve
    "You and [pr.name] go and change."
    scene bg beach_changing with dissolve
    show bg at blurTransform
    show pr date f happy with dissolve
    pr "Done!"
    show pr neutral with dissolve
    pr "Why don't we go up the hill together?"
    p "That's a good idea!"
    "You extend her your hand."
    show pr blush with dissolve
    "Oh!"
    show pr c happy with dissolve
    "She grabs your hand."
    scene black with dissolve
    "You and [pr.name] go back the way you came from, holding hands the entire time."
    scene bg pathway_evening with dissolve
    show bg at blurTransform
    show pr date c neutral at rightish with dissolve
    pt "She's so close..."
    show pr happy with dissolve
    pr "I've forgotten how peaceful this part of town is."
    show pr sad with dissolve
    pr "It's quite nostalgic."
    show pr happy with dissolve
    pr "And being with you makes it all the better!"
    show pr neutral at center with dissolve
    "[pr.name] gets in front of you."
    show pr blush with dissolve
    pr "H-hey [p.name]..."
    pr "T-There's something that I want to do..."
    p "If you want to kiss, you can just ask, you know?"
    show pr surprised with dissolve
    pr "..!"
    show pr sad with dissolve
    pr "Was that so obvious?"
    p "I can read the room."
    show pr happy with dissolve
    pr "I guess it was then."
    show pr neutral with dissolve
    "[pr.name] gets closer."
    show pr kiss with dissolve
    "She reaches out to kiss you."
    "And you reach out to meet her."
    show black with dissolve
    "Her soft lips touch yours once again."
    "Her gentle kiss fills your head with lewd thoughts."
    "Your lips melt together."    
    pt "[pr.name] isn't using her tongue."
    menu:
        "Keep it innocent [date_hint_15]":
            pt "I should keep it innocent."
            pt "I don't want to ruin this at the very last second."
            hide black with dissolve
            "Your short kiss come to an end."
            show pr happy with dissolve
            pr "There."
            "She giggles."
            pt "[pr.name] is precious."

            $add_date_score(15)
        "Make it lewder [date_hint_20]" if (date_score>=date_next-20):
            play sound s_thud
            "Without breaking the kiss, you pull [pr.name]'s body closer."
            pt "Now our entire bodies are touching."
            "You start using your tongue."
            pr "Mhm!"
            pt "Fuck! That's not what [pr.name] was going for..."
            hide black with dissolve
            "You prepare to break the kiss..."
            play sound s_thud
            show black with vpunch
            "But [pr.name] pulls you back."
            pt "S-she's not holding back!"
            "Her kiss becomes hot and wet."
            "She starts making lewd sounds."
            pr "Mmmhmm...!"
            "Her tongue dances with yours."
            pt "Fuck... I'm getting a boner."
            pt "She's too close... she's gonna feel it for sure."
            "[pr.name] shows no sign of slowing down."
            "Your lewd kiss continues for some time."
            "After a while, you come to your senses."
            hide black with dissolve
            show pr blush with dissolve
            p "We-"
            p "We're on the middle of the street, y'know?"
            pr "S-sorry..."
            pr "I... lost control for a little bit."
            p "That was... intense!"
            $ add_date_score(20)
            show pr happy with dissolve
            pr "It sure was!"
    $ end_date()

    
    scene black with dissolve
    scene bg pathway_evening with dissolve
    
    "It seems like it's time to go."

    if(date_score>=date_next):
        show bg at blurTransform
        show pr date c blush with dissolve
        "[pr.name] looks at you."
        "Seems like [pr.name] is in the mood for more than just kisses."
        if(pr.affection<=sceneAffection):
            $ increase_affection("pr", 1)
        menu:
            "Go to my place":
                p "So... [pr.name]."
                p "Do you wanna come to my place?"
                show pr surprised with dissolve
                pr "Yes!"
                pt "Wow, no hesitation."
                pt "I can tell this is going to turn out great."
                p "Let's go then."
                scene black with dissolve
                "You and [pr.name] go back to your apartment." 
                jump pr_date_sex
            "Nevermind":
                pt "But maybe it's better not to call her over."
    else:
        show bg at blurTransform
        show pr date c neutral with dissolve
        pt "We've had a good time, but it doesn't seem like [pr.name] is in the mood."
        pt "I should try again another day."
        show pr happy with dissolve
        pr "We should do this again!"
    
    
    scene black with dissolve
    "You and [pr.name] go your separate ways."
    "You come back to your apartment."
    jump my_room

label pr_send_nude_1:

    $start_replay()
    stop music
    scene black with dissolve
    "Before you fall asleep, your phone rings."
    pt "What could even be at this time?"
    pt "Seems like it's a message from [pr.name]..."
    pt "I wonder what it could be..."
    show cut pr_nude_1 with dissolve
    play music m_sexy
    pause
    pt "Oh, WOW!"    
    "Below the picture there's this message:"
    pr "I snapped this picture when I was getting ready one of these days..."
    pr "I thought you would like to see it ♥"
    pt "Yeah, I'd really do."
    pt "She's definitely interested in me."
    pt "That pervert teacher will like to know about this."
    pt "But that's something for tomorrow."
    scene black with dissolve
    "You go back to sleep, now thinking about [pr.name]."
    pause 1
    $ renpy.end_replay()
    $ unlock_scene("pr_send_nude_1")
    $ unlock_achievement("a_pr_nude_1")
    $ unlock_pic("cut pr_nude_1")
    $increase_affection("pr",1)

    jump awake_from_sleep

label pr_send_nude_2:

    $start_replay()
    stop music
    scene black with dissolve
    "Before you fall asleep, your phone rings."
    pt "What could even be at this time?"
    pt "Seems like it's a message from [pr.name]..."
    pt "I wonder what it could be..."
    show cut pr_nude_2 with dissolve
    play music m_sexy
    pause
    pt "Oh, WOW!"    
    "Below the picture there's this message:"
    pr "I actually wanted to send this earlier..."
    pr "Today was really fun."
    pr "I... wanna hang out more with you."
    pt "[pr.name] is so hot."
    pt "I guess she's a lot less shy through the phone than in person, huh?"
    pt "Either way, this is going great."
    pt "..."
    pt "So hot!"
    scene black with dissolve
    "You go back to sleep, now thinking about [pr.name]."
    pause 1
    $ renpy.end_replay()
    $ unlock_scene("pr_send_nude_2")
    $ unlock_pic("cut pr_nude_2")
    $ increase_affection("pr",1)

    jump awake_from_sleep

label pr_send_nude_3:

    $start_replay()

    stop music
    scene black with dissolve
    "Before you fall asleep, your phone rings."
    pt "What could even be at this time?"
    pt "Seems like it's a message from [pr.name]..."
    pt "It is a video this time..."
    pt "I wonder what it could be."
    play music m_sexy
    image cut pr_nude_3 = Movie(play="cut pr_nude_3.webm")
    show cut pr_nude_3 with dissolve
    pause
    pt "Oh, WOW!"
    pr "Hhmm... Aaahh..."
    "Below the video there's this message:"
    pr "I can't control myself since our last date..."
    pr "I really wanna go further and further with you."
    pr "I- Hope you like this video."
    pr "I was thinking about you..."
    pt "Fuck! That's so hot!"
    pt "I wasn't expecting this from [pr.name]!"
    pt "Next date... we'll go all the way through!"
    pt "Now to take care of this boner..."
    scene black with dissolve
    "You go back to sleep, now thinking about [pr.name]."
    pause 1
    $ renpy.end_replay()
    $ unlock_scene("pr_send_nude_3")
    $increase_affection("pr",1)
    
    jump awake_from_sleep

label pr_send_nude_4:

    $start_replay()

    stop music
    scene black with dissolve
    "Before you fall asleep, your phone rings."
    pt "What could even be at this time?"
    pt "Seems like it's a message from [pr.name]..."
    pt "It is a video this time..."
    pt "I wonder what it could be."
    play music m_sexy
    image cut pr_nude_4 = Movie(play="cut pr_nude_4.webm")
    show cut pr_nude_4 with dissolve
    pr "Mhhm... [p.name]..."
    pr "I-I can't hold back anymore..."
    pr "I wanted to wait but-"
    pr "I-I c-can't stop touching myself!"
    $add_desire("pr",-20)
    pt "Fuck! It's a video of her masturbating!"
    pt "Damn, she must be really horny to send me this."
    pt "[pr.name]'s breasts, all in the open like that..."
    pt "While she gently touches herself..."
    pt "This is amazing!"
    pt "Now I need to take care of this boner..."
    scene black with dissolve
    "You go back to sleep, now thinking about [pr.name]."
    pause 1
    $ renpy.end_replay()
    $ unlock_scene("pr_send_nude_4")
    
    jump awake_from_sleep

label pr_library_hj:

    $start_replay()
    
    $ has_seen = has_seen_scene("pr_library_hj")

    $playIfNotPlaying(m_sexy)
    scene black with dissolve
    "You sit on a chair in between the bookshelves."
    "[pr.name] removes your pants."

    image cut pr_library_hj_1 = Movie(play="cut pr_library_hj_1.webm")
    image cut pr_library_hj_2 = Movie(play="cut pr_library_hj_2.webm")
    image cut pr_library_hj_3 = Movie(play="cut pr_library_hj_3.webm")
    image cut pr_library_hj_4 = Movie(play="cut pr_library_hj_4.webm")
    image cut pr_library_hj_5 = Movie(play="cut pr_library_hj_5.webm")
    image cut pr_library_hj_6 = Movie(play="cut pr_library_hj_6.webm")


    window hide
    show cut pr_library_hj_1 with dissolve
    pr "Y-you're already this hard!?"
    p "It's because you're just {i}that{/i} hot."
    pr "Mhm..."
    pr "I don't think anyone will see us here..."
    show cut pr_library_hj_2 with dissolve
    if(has_seen == False):
        pr "We could have just waited and gone to your place, you know?"
        p "Yeah, but there's something else about doing it in the school."
        p "Don't you agree?"
    else:
        pr "You just really can't control yourself, can you?"
        p "I mean... It's still really hot doing it in the school."
        p "Even if it's not the first time..."
        p "Don't you agree?"
    show cut pr_library_hj_3 with dissolve
    pr "I-I guess you're right..."
    "She says that, unbuttoning her shirt."
    pt "Her soft hands... feel so good!"
    pr "Should I take off my bra too?"
    p "Y-Yeah!"
    show cut pr_library_hj_4 with dissolve
    "She removes her bra and starts moving faster."
    pt "[pr.name]'s boobs... are just divine."
    pr "Mhmmm..."
    pr "It really {i}is{/i} kinda hot doing it in the library..."
    show cut pr_library_hj_5 with dissolve
    pr "But you need to be fast!"
    pr "We can't risk anyone finding us out!"
    p "F-fuck, [pr.name], you're going too fast..."
    p "If you keep it up, I-"
    show cut pr_library_hj_6 with dissolve
    pr "G-go ahead..."
    pt "Fuck, I'm gonna cum all over her face..."
    pt "Just the thought brings me over the edge!"
    show cut pr_library_hj_7 with cum1
    show cut pr_library_hj_7 with cum2
    show cut pr_library_hj_8 with cum3
    pr "Ooohh!"
    pr "Y-you came a bit more than I expected."
    pr "Did it feel good?"
    p "A-amazing."
    pr "Now..."
    if(has_seen == False):
        pr "How will we clean this up?"
    else:
        pr "D-Did we forget to get tissues again?"
    $add_desire("pr",15)
    scene black with dissolve
    "You find a way to sneak a few tissues into the library."
    "You finish cleaning up just as the break ends."
    p "Fuck, that felt amazing."
    pr "I'm glad it did ♥"

    window hide
    $ renpy.end_replay()
    $ unlock_achievement("a_pr_library_bj")
    $ unlock_scene("pr_library_hj")
    if(weekday=="sat"):
        $ pass_time(1)
        jump hallway
    else:
        jump class

label pr_date_sex:

    $ start_replay()

    $ has_seen = has_seen_scene("pr_date_sex")


    

    stop music
    scene black with dissolve
    "You and [pr.name] get to your apartment."
    play music m_sexy
    scene bg room_night with dissolve
    p "Here we are." 
    play sound s_switch
    scene bg room_night_lights
    "You turn on the lights."
    show pr date c blush at rightish with dissolve
    pr "..."
    p "Is everything alright?"
    show pr surprised with dissolve
    pr "Oh, it's ok! Everything is alright!"
    if(has_seen):
        show pr blush with dissolve
        pr "I'm still a little bit nervous, that's all."
    "You turn to [pr.name]."   

        
    image cut pr_sex_01 = Movie(play="cut pr_sex_01.webm")
    image cut pr_sex_02 = Movie(play="cut pr_sex_02.webm")
    image cut pr_sex_03 = Movie(play="cut pr_sex_03.webm")
    image cut pr_sex_04 = Movie(play="cut pr_sex_04.webm")
    image cut pr_sex_05 = Movie(play="cut pr_sex_05.webm")
    
    image cut pr_sex_07 = Movie(play="cut pr_sex_07.webm")
    image cut pr_sex_08 = Movie(play="cut pr_sex_08.webm")
    
    image cut pr_sex_10 = Movie(play="cut pr_sex_10.webm")
    image cut pr_sex_11 = Movie(play="cut pr_sex_11.webm")
    image cut pr_sex_12 = Movie(play="cut pr_sex_12.webm")

    scene black with dissolve
    show cut pr_sex_01 with dissolve
    if(has_seen == False):
        p "Hey."
        p "We can go as far as you're comfortable."
        p "If you think that it's too much, just tell me, ok?"
        pr "Y-yes!"
        pr "I-I mean, it's ok."
        pr "I'm just a bit nervous, that's all."
    else:
        pr "I'm still getting used to it..."
    show cut pr_sex_02 with dissolve
    pr "M-maybe..."
    pr "We can start with a kiss?"
    "You get closer to [pr.name]."
    p "Yes."
    show cut pr_sex_03 with dissolve
    "[pr.name] closes her eyes and moves closer to kiss you."
    "Her soft lips melt into yours."
    scene black with dissolve
    "You too close your eyes."
    pt "I can feel her lips, I can feel her subtle perfume..."
    "The innocent kiss gradually develops into a french kiss."
    "[pr.name] is shy with her tongue, but little by little she gets bolder."
    pr "Mmmh..."
    "You can feel [pr.name] suppressing a soft moan."
    show cut pr_sex_04 with dissolve
    "[pr.name] breaks the kiss and steps back."
    pr "T-that was..."
    pr "Really good."
    p "Should we keep going?"
    pr "Y-yes..."
    show cut pr_sex_03 with dissolve
    "You both continue the kiss from before."
    scene black with dissolve
    pr "Mm.. Aah.."
    "Your kiss starts making lewd sounds."
    "You can feel [pr.name]'s breath getting hotter and hotter."
    pr "Hhmm..."
    pt "She's no longer holding back her soft little moans."
    show cut pr_sex_04 with dissolve
    "This time it's you who break the kiss."
    pr "Hm?"
    show cut pr_sex_05 with dissolve
    "You look down at her breasts."
    pt "They are bigger than I thought."
    pt "They look like they're very soft too..."
    show cut pr_sex_04 with dissolve
    p "Can I?"
    pr "S-sure..."
    play sound s_clothes
    show cut pr_sex_06 with dissolve
    "She lowers her dress, revealing her bra."
    pt "Yep, bigger than I thought."
    show cut pr_sex_07 with dissolve
    pr "G-go ahead."
    show cut pr_sex_08 with dissolve
    "You touch [pr.name]'s breast."
    pt "They're so soft!"
    pr "Mmhmm..."
    pt "She keeps moaning..."
    p "Does it feel good?"
    pr "Y-yes..."    
    show cut pr_sex_09 with dissolve
    "You let go of her breast."
    p "Can I see them?"
    pr "Y-yeah!"
    play sound s_clothes
    show cut pr_sex_10 with dissolve
    "You push up her bra."
    p "Wow!"
    p "Your breasts are beautiful!"
    show cut pr_sex_12 with dissolve
    pr "Um... T-thanks?"
    show cut pr_sex_11 with dissolve
    "You go back to playing with her breasts."
    pr "Umm... Aaahh!"
    pt "Her moans are getting louder!"
    pt "Her soft breasts, with her cute pink nipples..."
    pt "I can't stop moving my hands!"
    pr "T-this feels good!"
    pr "Hhm... Aah..."
    show cut pr_sex_12 with dissolve
    "You let go again."
    $add_desire("pr",15)

    if(_in_replay is None):
        if(pr.affection<=6):
            pr "Hey..."
            pr "I think that's enough for today."
            pr "I-is that ok?"
            pt "Oh, what a shame."
            pt "I really wanted to keep going."
            pt "But looks like she's still not comfortable enough."
            p "Hey, it's ok."
            pr "You won't get mad if we stop now?"
            p "Like I said, we'll go as far as you're comfortable."
            p "I'm sure we'll have more opportunities to go further if you'd like."
            pr "T-thanks."
            scene black with dissolve
            "[pr.name] gets dressed again."
            scene bg room_night_lights
            show bg at blurTransform
            show pr date c blush 
            with dissolve
            pr "I-I..."
            pr "I promise we'll go farther next time!"
            p "Hey, it's ok! Don't worry about it!"
            p "Was it good for you?"
            show pr surprised with dissolve
            pr "Y-yes! It was!"
            p "Then it's good for me too."
            scene black with dissolve
            "You wait outside with [pr.name] until she finds a cab back home."
            scene bg room_night with dissolve
            pt "Well, that was good nonetheless."
            pt "I'm sure she'll get more comfortable with time."
            pt "She getting nervous... is kinda cute actually."
            pt "She's really not used to this kind of stuff."
            pt "Well, either way, a win is a win."
            pt "Now, to take care of this boner..."
            scene black with dissolve
            $pass_time(1)
            jump my_room
        else:
            menu:
                "Continue":
                    p "Should we keep going?"
                    pr "Y-yes!"
                "Stop here":
                    scene black with dissolve
                    "You decide to stop here."
                    "You wait outside with [pr.name] until she finds a cab back home."
                    $pass_time(1)
                    jump my_room


    image cut pr_sex_13 = Movie(play="cut pr_sex_13.webm")
    image cut pr_sex_16 = Movie(play="cut pr_sex_16.webm")
    
    image cut pr_sex_17 = Movie(play="cut pr_sex_17.webm")
    image cut pr_sex_18 = Movie(play="cut pr_sex_18.webm")

    scene black with dissolve
    "You sit down by the bed."
    show cut pr_sex_13 with dissolve
    pt "[pr.name]'s body is amazing."
    pt "The way her boobs are exposed..."
    pt "Is so erotic!"
    pr "I-I guess we should take off our clothes, right?"
    show cut pr_sex_14 with dissolve
    if(has_seen == False):
        pr "It's a little bit embarrassing..."
    else:
        pr "It's still a little bit embarrassing..."
    play sound s_clothes
    show cut pr_sex_15 with dissolve
    "[pr.name] removes her dress."
    show cut pr_sex_16 with dissolve
    pr "D-done..."
    pt "Wow, [pr.name] is so hot!"
    pt "Her body curves in all the right shapes."
    p "You're amazing, [pr.name]."
    pr "T-thanks!"
    p "May I-?"
    pr "Y-yes!"
    show cut pr_sex_17a with dissolve
    "You move to the corner of the bed, getting closer to [pr.name]."
    pt "Wow... [pr.name]'s panties!"
    pt "Those are different from the ones she wears at school."
    pt "Was she expecting this already?"
    pr "P-please don't stare too much..."
    "Her hips move slightly forward, as if to present her parts to you."
    p "Can I touch it?"
    pr "P-please..."
    show cut pr_sex_17 with dissolve
    "You raise your hand and softly press against her crotch with your thumb."
    pr "Mmhm!"
    "She lets out a soft moan."
    "Her hips start softly moving back and forth."
    "You move your thumb following her pace."
    pr "Aaahh..."
    pr "Mmmhmm..."
    "You can feel her panties getting moist."
    pt "I wanna take off these panties so bad..."
    pt "She's already wet and moaning, I think she won't mind if I..."
    play sound s_clothes
    show cut pr_sex_18 with dissolve
    pt "... just slide them to the side."
    pr "Aaaah!"
    pt "She sounds surprised."
    pt "[pr.name]'s pussy..."
    "You keep massaging the area around her clit."
    pr "Hhm... Aaahh!!"
    "Her hips keep moving faster."
    pr "Aah... Mmmmhm... Aah!"
    "You can tell she's getting wetter by the second."
    "As she does, her womanly scent starts filling the air."
    pr "This feels so good..."
    $add_desire("pr",15)
    show cut pr_sex_19 with dissolve
    "You stop for a moment."

    if(_in_replay is None):
        if(pr.affection<=8):
            pr "This feels so good, but..."
            pr "I don't know if I... mhn... can keep going."
            pt "Wait, now?"
            pt "I guess this was a bit intense to her."
            pt "Maybe she just wasn't prepared to go this far."
            p "Do you wanna stop here?"
            pr "I do... but I don't..."
            pr "I just... don't think I'm prepared yet."
            p "Hey, it's ok."
            p "We can continue another day."
            pr "T-thanks..."

            scene black with dissolve
            "[pr.name] gets dressed again."
            scene bg room_night_lights
            show bg at blurTransform
            show pr date c blush 
            with dissolve
            pr "I-I..."
            pr "I promise we'll go farther next time!"
            p "Hey, it's ok! Don't worry about it!"
            p "Was it good for you?"
            show pr surprised with dissolve
            pr "Y-yes! It was!"
            p "Then it's good for me too."
            scene black with dissolve
            "You wait outside with [pr.name] until she finds a cab back home."
            scene bg room_night with dissolve
            pt "Well, that was good nonetheless."
            pt "I'm sure she'll get more comfortable with time."
            pt "She getting nervous... is kinda cute actually."
            pt "She's really not used to this kind of stuff."
            pt "Well, either way, a win is a win."
            pt "But like... we were so close!"
            pt "Now, to take care of this boner..."

            scene black with dissolve
            $pass_time(1)
            jump my_room
        else:
            menu:
                "Continue":
                    pr "L-lay down, let me be on top."
                "Stop here":
                    scene black with dissolve
                    "You decide to stop here."
                    "You wait outside with [pr.name] until she finds a cab back home."
                    $pass_time(1)
                    jump my_room


    
    image cut pr_sex_20 = Movie(play="cut pr_sex_20.webm")
    image cut pr_sex_21 = Movie(play="cut pr_sex_21.webm")
    image cut pr_sex_22 = Movie(play="cut pr_sex_22.webm")
    image cut pr_sex_23 = Movie(play="cut pr_sex_23.webm")
    image cut pr_sex_24 = Movie(play="cut pr_sex_24.webm")
    image cut pr_sex_25 = Movie(play="cut pr_sex_25.webm")
    image cut pr_sex_26 = Movie(play="cut pr_sex_26.webm")
    image cut pr_sex_27 = Movie(play="cut pr_sex_27.webm")
    image cut pr_sex_28 = Movie(play="cut pr_sex_28.webm")

    image cut pr_sex_30_in = Movie(play="cut pr_sex_30_in.webm")
    image cut pr_sex_31_out = Movie(play="cut pr_sex_31_out.webm")

    "She removes her panties and gets on top of you."
    show cut pr_sex_20 with dissolve
    if(has_seen==False):
        pr "It's... big."
        pt "She says like it's a problem."
        pr "S-sorry, I'm just a bit nervous."
        p "Just go at your own pace."
        pr "I-It's ok, I can do it."
    else:
        pr "*gulp*"
        pr "I always forget how big it is..."
        pr "Let's...-"
    "She prepares to insert your cock inside her."
    if(has_seen==False):
        pr "Ok..."
    show cut pr_sex_21 with dissolve
    pause 0.9
    show cut pr_sex_22 with dissolve
    pr "Mmhh- Aaahhh!"
    "You feel her warmth around your cock."
    pt "Fuck's that felt so good!"
    pt "She's {i}really{/i} wet already."
    pr "It's- Mmhm... It's in..."
    show cut pr_sex_23 with dissolve
    "She slowly starts moving."
    pr "Aaah..."
    pt "Fuck! [pr.name]'s pussy feels amazing!"
    pt "Whenever she moves I feel a rush of pleasure running through my body!"
    pt "And we barely started!"
    show cut pr_sex_24 with dissolve
    pr "Hhhmm... Aaah..."
    pr "It's going in so deep..."
    pt "Her body is gorgeous. The subtle way her boobs move up and down..."
    pr "Mhm!"
    pt "And her cute little moans..."
    pt "Are driving me crazy!"
    show cut pr_sex_25 with dissolve
    "You grab her by the hips and start moving faster."
    pr "Mmmh... Ahhh... That's... Good!"
    pt "[pr.name] is amazing!"
    show cut pr_sex_26 with dissolve
    pr "It's going in... Hmh.. So deep!"
    pt "Her parts make lewd wet noises whenever I thrust."
    pr "Mmmhm... This feels so good!"
    pr "[p.name]... I think I'm..."
    pr "If we keep this up I might..."
    "You feel her legs start to shake."
    pt "Fuck, I can't control myself."
    show cut pr_sex_27 with dissolve
    pr "Hm.. Aaah.. Mmmh!!!"
    pr "It's- A-ah... F-fast!"
    pr "F-f..."
    pr "Oohh... it feels..."
    pr "I'm... almost..."
    show cut pr_sex_28 with dissolve
    pt "Fuck, I'm at my limit as well."
    pr "Let's... together...!"
    pt "F-fuck!"
    menu:
        "Cum Inside":
            show cut pr_sex_29_in with cum1
            show cut pr_sex_29_in with cum2
            show cut pr_sex_29_in with cum3
            pr "AaaAAAaaahhhh!!!"
            "You release it all inside her."
            show cut pr_sex_30_in with dissolve
            pr "I can feel it... Filling me up..."
            pr "Mhm... T-this..."
            pr "This feels amazing [p.name]!"
            pr "Ooof... Now I'm tired haha."
            
        "Cum Outside":
            show cut pr_sex_29_out with cum1
            show cut pr_sex_29_out with cum2
            show cut pr_sex_30_out with cum3
            pr "AaaAAAaaahhhh!!!"
            "You release it all over her."
            show cut pr_sex_31_out with dissolve
            pr "It's all... over me."
            pr "Mhm... T-this..."
            pr "This feels amazing [p.name]!"
            pr "Ooof... Now I'm tired haha."
            
    $add_desire("pr",-50)
    scene black with dissolve
    "You two stay together in bed a bit longer."
    "After a while, you get up and clean yourselves up."
    "[pr.name] gets dressed and ready to go back home."
    "You wait outside with her until she finds a cab."
    scene bg room_night with dissolve 
    pt "That was straight up amazing!"
    pt "Now I feel like me and [pr.name] can really start getting to the lewd stuff."
    pt "Who'd guess she would be so amazing in bed?"
    scene black with dissolve

    window hide
    $ renpy.end_replay()
    $ unlock_scene("pr_date_sex")
    $ pass_time(1)
    jump my_room

label pr_locker_sex_prep:
    $ sceneAffection = 10

    stop music fadeout 4.0
    pt "Okay, time to change..."
    pt "Wait..."
    play music m_funky
    show pr uniform f neutral with dissolve
    show bg at blurTransform
    pt "[pr.name]!?"

    
    $ has_seen = has_seen_scene("pr_locker_sex")

    if(has_seen == False):
        pt "What is she doing here!?"
        show pr c blush with dissolve
        pr "H-Hi [p.name]..."
        p "Oh- Hey [pr.name]!"
        p "Uh... If you don't mind me asking..."
        p "What are you doing here on the boy's lockers?"
        show pr c surprised with vpunch
        pr "T-that...!"
        pr "Well... you see..."
        pt "[pr.name] is getting nervous..."
        pt "It's kinda cute, actually."
        show pr c blush with dissolve
        pr "See..."
    else:
        pt "Could it be that she-"
        show pr c blush with dissolve
        pr "Umm... [p.name]..."
    
    stop music fadeout 4.0
    pr "It's been a long time since we've had... sex."
    pr "And I..."
    pr "I was thinking..."    
    if(will_jd_cockblock()==True):
        if(has_seen==True):
            $ who_cockblock = "pr"
            jump jd_cockblock_locker

    $ playIfNotPlaying(m_sexy)
    show cut pr_locker_sex_prep with dissolve
    pr "Maybe we could have some... right now."
    
    if(pr.affection<sceneAffection):
        $ increase_affection("pr", 1)

    pt "Fuck! She's not wearing any panties!"
    pt "For [pr.name] to come forward like this..."
    pt "She must be so horny!"
    pt "But we're still in school..."
    pt "What should I do?"

    menu:
        "Have sex":
            if timeOfDay=="morning":
                $ pass_time(1)
            p "How could I say no?"
            p "Come on, let's sit over here..."
            jump pr_locker_sex

        "Ask for something else" if (has_seen_scene("pr_locker_sex")):
            p "I'm actually thinking of something else..."
            scene black with dissolve
            if(unlock_desire and pr.affection>=9):
                show screen DesireUI("pr")            
            show bg locker_boy at blurTransform
            show pr uniform c neutral
            with dissolve
            pr "What is it?"
            jump pr_locker_call_menu


        "It's too risky":
            p "Hmm... how to even say that..."
            p "I think it's too risky to do it in school."
            p "I'm sure you'll understand..."
            play music m_funky
            scene bg locker_boy at blurTransform
            show pr uniform c blush
            with vpunch
            pr "O-Of course!"
            pr "S-Silly me..."
            pr "S-Sorry!"
            scene bg locker_boy with dissolve
            "She gets out of the lockers in a hurry."
            pt "... poor [pr.name]..."
            pt "I don't think she took that well..."
            
            scene black with dissolve
            scene bg locker_boy  with dissolve
            jump locker_choice_menu
            
            jump class


label pr_locker_sex:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)

    scene black with dissolve
    "You get on the bench, and [pr.name] sits on top of you."
    "Your cock easily slides into [pr.name]."

    
    image cut pr_locker_sex_01 = Movie(play="cut pr_locker_sex_01.webm")
    image cut pr_locker_sex_02 = Movie(play="cut pr_locker_sex_02.webm")
    image cut pr_locker_sex_03 = Movie(play="cut pr_locker_sex_03.webm")
    image cut pr_locker_sex_04 = Movie(play="cut pr_locker_sex_04.webm")

    show cut pr_locker_sex_02 with dissolve
    pr "Mmhmm... T-That's it..."
    pr "Mm- Hhhmm...!"
    pt "[pr.name] is so wet!"
    pt "And she's moaning already..."
    pt "She must have been missing this so much..."
    pr "Y-your cock..."
    pr "Mhm- Is so deep..."
    pt "[pr.name]'s got an amazing body..."
    show cut pr_locker_sex_01 with dissolve
    pt "With an amazing ass too!"
    pt "Fuck, it feels so good fucking her from behind like this."
    pt "She's so wet..."
    pt "My cock slides in and out with no problem!"
    pr "Aaah- T-that's it!"
    pr "J-Just like that!"
    pr "Your cock feels so good!"
    pt "Fuck...!"
    show cut pr_locker_sex_03 with dissolve
    "Hearing that, you increase the speed."
    pr "Ooh-! Mhm-! T-that's...!"
    pr "Mhhm- Aaah- T-that's amazing!"
    pr "Oh-! Mmmhm...! Y-Yes...!"
    pt "[pr.name] can't stop moaning!"
    pt "Damn, she's so erotic!"
    show cut pr_locker_sex_04 with dissolve
    pr "[p.name], this feel so good!"
    pr "I- I'll get addicted to this!"
    pt "I wouldn't mind that..."
    pr "Mhm- I-If..."
    pr "If you keep this up I-"
    p "You're about to cum?"
    pr "Y-Yes!"
    pr "I'm almost t-there..."
    pt "I'm almost there to..."
    pr "[p.name]- I'm... I'm-!!"
    menu:
        "Cum inside":
            show cut pr_locker_sex_05_in with cum1
            show cut pr_locker_sex_05_in with cum2
            show cut pr_locker_sex_05_in with cum3
            pr "MMmmmh- AaaaaAAAAaaahhh...!"
            pr "I'-m..."
            pr "I came..."
            pr "T-together..."
            pr "Mhm..."
            pr "I can feel it all inside me..."
        "Cum outside":
            show cut pr_locker_sex_05_out with cum1
            show cut pr_locker_sex_05_out with cum2
            show cut pr_locker_sex_06_out with cum3
            pr "MMmmmh- AaaaaAAAAaaahhh...!"
            pr "I'-m..."
            pr "I came..."
            pr "T-together..."
            pr "Mhm..."
            pr "I can feel it all over me..."

    scene black with dissolve
    "After some time, you clean yourselves up."

    $ renpy.end_replay()
    $ add_desire("pr",-50)
    $ unlock_scene("pr_locker_sex")

    scene bg locker_boy at blurTransform
    show pr uniform c blush
    with dissolve
    pr "T-that..."
    pr "That was really good..."
    p "It was amazing."
    show pr happy with dissolve
    pr "I-I'm glad you think that!"
    show pr blush with dissolve
    pr "Let's..."
    pr "Let's do more of this, okay?"

    
    scene black with dissolve
    if(got_changed==False):
        "Eventually, you got changed and went to class."
        $got_changed =True
    
    jump class

label pr_sit_behind:
    show cut sit_pr with dissolve
    pt "Okay, here I am."
    if(pr.affection<4):
        pt "[pr.name] seems concentrated, I don't want to bother her"
        pt "Is she wearing a bit of perfume?"
        pt "This is too close to her, it's so tempting..."

    $ isCommando = pr.desire>=90

    if(isCommando==False):
        $ skirtUp = WeightedChoice([
                                    ("yes", 0.3),
                                    ("no", 0.7)
                                    ])

        if(fakeLuck==True or pr.desire>=70):
                $skirtUp = "yes"

        if(skirtUp=="no"):
            show cut sit_pr_skirt with dissolve
            pt "She's got a fine ass, though."
            pt "I can't start having lewd thoughts right now."
            pt "Class is gonna be hard..."
        
        else:
            show cut sit_pr_panties with dissolve
            pt "HER PANTIES!"
            pt "Her skirt folded over when she sat down!"
            pt "Did she notice?"
            pt "This is a great opportunity."

            menu:
                "Drop an eraser":
                    pt "I gotta be subtle about this..."
                    "You drop your eraser, but nobody seems to notice it."
                    pt "Now to retrieve it..."
                    show cut sit_pr_close with dissolve
                    pt "She's... right there..."
                    pt "Such a fine ass!"
                    pt "I gotta resist the urge!"
                    if(has_pic("pic pr_class_panties") == False):
                        pt "If I'm fast I can take a picture with my phone..."
                        pt "Should I take a picture?"
                        menu:
                            "Yes":
                                $unlock_pic("pic pr_class_panties")
                                play sound s_pic                        
                                hide black
                                show black
                                show pic pr_class_panties with pic_flash
                                pause
                                pt "Yes!"
                                pt "Looks like she didn't notice it."
                                pt "Now I need to act natural."
                            "No":
                                pt "Better not risk it."
                
                    scene cut sit_pr with dissolve
                    "You retrieve your eraser and sit down."
                    pt "Great, now I have a boner..."
                "Do nothing":
                    pt "I should leave it. She's gonna notice sooner or later."
    
    if(isCommando==True):
        stop music fadeout 4.0
        show cut sit_pr_commando_1 with dissolve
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
                show cut sit_pr_commando_2 with dissolve
                pt "Fuck!"
                pt "She's not wearing anything at all!"
                pt "... is this on purpose?"
                pt "Or did she just forget them, somehow?"
                pt "..."
                pt "[pr.name]'s bare ass is just..."
                pt "Damn, I wanna mess with her so bad."
                pt "But it's to risky to do anything in class."                
                show cut sit_pr_commando_1 with dissolve
                "You get back to your seat."
                pt "Well..."
                pt "At least I have a nice view for the class."
                show cut sit_pr_commando_3 with dissolve
                pt "...!"
                pt "Wait..."
                pt "Did she notice me!?"
                pt "She's blushing..."            
                $ add_desire("pr",5)
                pt "So it was on purpose!?"    
                scene black with dissolve
                show cut sit_pr with dissolve
                "She gets back to her original position."
                pt "[pr.name]..."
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

label pr_locker_changing:
    pt "I can see someone!"
    
    play music m_sexy

    if(pr.desire<95):
        show cut president_changing with dissolve
        pt "It's [pr.name]!"
        pt "She's in her underwear!"
        pr "I shouldn't be late..."
        pt "[pr.name] is so beautiful..."
        pt "And hot!"
        pt "Her body is amazing!"

        if(has_pic("pic pr_changing") == False):
            pt "If I'm fast I can take a picture with my phone..."
            pt "Should I take a picture?"
            menu:
                "Yes":
                    $unlock_pic("pic pr_changing")
                    play sound s_pic
                    scene black
                    show pic pr_changing with pic_flash
                    pause
                    pt "Yes!"
                    pt "I've got a photo of [pr.name]'s body!"
                    pt "It's a shame my angle is so limited..."
                "No":
                    pt "Better not risk it."
            
            scene black with dissolve
            scene bg locker_boy  with dissolve

            pt "Wow, that was great!"
            pt "I need to thank that pervert teacher one of those days."
            pt "I'll just change real quick!"
    else:        
        image cut pr_locker_mast_1 = Movie(play="cut pr_locker_mast_1.webm")
        show cut pr_locker_mast_1 with dissolve
        pt "Wait..."
        pt "She's masturbating!?" with vpunch
        pt "Fuck!"
        pt "She must be so horny to start masturbating right there in the lockers!"
        pr "Hhhmm.... Aaah...."
        pt "I can hear her faint moans..."
        pr "Umm- [p.name]..."
        pt "She's calling my name!"
        pt "Damn, we need to fuck asap!"
        pr "Aah- Hhhm..."
        pr "I'm- I'm almost there...!"
        pr "Mmmmmhhhmm-...!"
        show cut pr_locker_mast_2 with cum1
        show cut pr_locker_mast_2 with cum2
        show cut pr_locker_mast_2 with cum3
        pr "AaaaAAAaaahh!"
        pr "I- I came..."
        $ add_desire("pr",-20)
        pr "I shouldn't be doing this in school..."

        scene black with dissolve
        $ unlock_achievement("a_locker_masturbation")
        scene bg locker_boy  with dissolve

        pt "[pr.name] is so horny right now..."
        pt "We need to find time to fuck!"
        pt "Now to take care of this boner and change into my uniform..."
    
    jump hallway

label pr_maid_sex:
    $ start_replay()    
    $ has_seen = has_seen_scene("pr_maid_sex")
    $ playIfNotPlaying(m_sexy)

    scene black with dissolve
    "You follow her into the storage room."
    
    image cut pr_maid_sex_1 = Movie(play="cut pr_maid_sex_1.webm")
    image cut pr_maid_sex_2 = Movie(play="cut pr_maid_sex_2.webm")
    image cut pr_maid_sex_3 = Movie(play="cut pr_maid_sex_3.webm")
    image cut pr_maid_sex_4 = Movie(play="cut pr_maid_sex_4.webm")


    show cut pr_maid_sex_prep with dissolve
    pr "W-We're here..."
    pr "I don't think anyone noticed us..."
    pr "We can't take too long, okay?"
    p "Understood."
    if(has_seen == False):
        p "But [pr.name]..."
        pr "Hm?"
        p "You look so cute in a maid uniform!"
        pr "Oh-"
        pr "T-Thanks..."
        pr "I-"
        pr "It's good that you like it."
    else:
        pr "I can't believe we're doing this again..."
        p "But it's hot, isn't it?"
        pr "..."
        pr "... it is."
        pr "L-Let's begin..."

    scene black with dissolve
    "[pr.name] quickly shifts her uniform and stands against a table."
    "You start fucking her from behind."
    show cut pr_maid_sex_2 with dissolve
    pr "Mhhm-! I-It's already in!"
    pr "Aah..! Mmh...!"
    pt "[pr.name] is really wet!"
    pt "She must be so horny right now..."
    pr "T-that..."
    pr "That feels good!"
    pr "Mmhmmm~!" 
    show cut pr_maid_sex_1 with dissolve
    pt "Fucking her from behind like that..."
    pt "[pr.name]'s got an amazing ass too."
    pt "Her body is incredible!"
    pt "She's also using some cute underwear with her uniform..."
    pt "Fuck, she is amazing!"
    pr "Ooh- Mmhhmm..."
    pr "[p.name]..."
    pr "We can't take too long..."
    p "You're right..."
    show cut pr_maid_sex_4 with dissolve
    "You pick up the pace."
    pr "Oh- AaAaah!"
    pr "T-that... S-So fast!"
    pr "It-"
    pr "Mmmhm! I-It's going in so deep!" 
    pr "[p.name]..."
    pr "It feel so good!"
    show cut pr_maid_sex_3 with dissolve
    pt "Her pussy is drawing me in even deeper!"
    pt "She's taking me all the way!"
    pt "Fuck-"
    pt "Her pussy feels so good!"
    pr "Mmhm... A-Aaah...!"
    pr "T-this..."
    pr "This is amazing!"
    show cut pr_maid_sex_4 with dissolve
    pr "[p.name], I'm-"
    pr "I'm almost there...!"
    pr "L-Let's do it together~!"

    menu:
        "Cum inside":
            show cut pr_maid_sex_5_in with cum1
            show cut pr_maid_sex_5_in with cum2
            show cut pr_maid_sex_5_in with cum3
            pr "MMmmmh- AaaaaAAAAaaahhh...!"
            pr "I'-m..."
            pr "We came..."
            pr "T-together..."
            pr "Mhm..."
            pr "I can feel it all inside me..."
        "Cum outside":
            show cut pr_maid_sex_5_out with cum1
            show cut pr_maid_sex_5_out with cum2
            show cut pr_maid_sex_6_out with cum3
            pr "MMmmmh- AaaaaAAAAaaahhh...!"
            pr "I'-m..."
            pr "We came..."
            pr "T-together..."
            pr "Mhm..."
            pr "I can feel it all over me..."

    
    $ add_desire("pr",-50)

    scene black with dissolve

    "You two do your best to clean up and leave the room unnoticed."

    show bg cafe at blurTransform
    show pr maid c serious
    with dissolve

    pr "T-That was..."
    pr "That was so irresponsible!"
    show pr angry with dissolve
    if(has_seen == False):
        pr "W-We could've got caught!"
    else:
        pr "We can't keep doing that forever!"
        pr "It's risky!"
    p "You're right, but..."
    p "The risk kinda adds to the thrill, doesn't it?"
    show pr blush with dissolve
    pr "I guess you're right..."
    pr "Let's-"
    pr "Let's try to be more subtle, okay?"

    
    scene black with dissolve

    "You spend the rest of the night with [pr.name]."
    "Eventually you go back to town."



    $ renpy.end_replay()
    $ unlock_scene("pr_maid_sex")
    $ unlock_achievement("a_pr_maid_sex")

    
    $ pass_time(1)
    jump main_map


label pr_park_assjob:

    $start_replay()
    $ has_seen = has_seen_scene("pr_park_assjob")

    $playIfNotPlaying(m_sexy)
    scene black with dissolve
    "You follow [pr.name] deeper into the park, where people can't see you."
    

    image cut pr_park_assjob_1 = Movie(play="cut pr_park_assjob_1.webm")
    image cut pr_park_assjob_2 = Movie(play="cut pr_park_assjob_2.webm")
    image cut pr_park_assjob_3 = Movie(play="cut pr_park_assjob_3.webm")
    image cut pr_park_assjob_4 = Movie(play="cut pr_park_assjob_4.webm")


    show cut pr_park_assjob_prep with dissolve
    if(has_seen == False):
        pr "By assjob..."
        pr "You mean rubbing your penis against my ass?"
        p "Yeah, pretty much it."
        pt "Damn, her ass is really nice."
        pr "I-I think we can try it out..."
    else:
        pr "You really like my ass, don't you?"
        p "Of course!"
        pr "Then..."
        pr "You can rub it... again..."
    scene black with dissolve
    "[pr.name] takes off her shirt, and you put your cock between her ass cheeks."
    show cut pr_park_assjob_1 with dissolve
    "You slide your penis in between her cheeks, rubbing against the soft fabric of her leggings."
    pt "Wow, that feels better than I expected!"
    pt "Rubbing my cock between [pr.name]'s firm ass..."
    pt "That feels good!"
    pr "Um..."
    show cut pr_park_assjob_2 with dissolve    
    if(has_seen == False):
        pr "A-Am I doing it right?"
    else:
        pr "Does it feel good?"
    p "Yeah, this feels amazing!"
    pr "I-I'm glad..."
    if(has_seen == False):
        pr "This is a little embarrassing..."
    else:
        pr "This is still a little embarrassing..."
    p "It feels really good though."
    pr "It's a little bit weird, but-"
    pr "Your hard cock in my ass..."
    pr "It's- I think it's good too..."
    show cut pr_park_assjob_3 with dissolve
    "You start moving faster."
    pr "Y-You're going faster?"
    pr "I can feel your cock throbbing..."
    pr "Does it really feel that good?"
    p "Yeah, it does."
    "You start feeling something damp a bit below your shaft."
    pt "Wait..."
    p "You're getting wet?"
    show cut pr_park_assjob_4 with dissolve
    pr "Y-yes..."
    pr "This..."
    pr "Somehow this feels good too."
    pr "Even if it's not going inside..."
    pr "But feeling your cock like this..."
    pr "It makes me wet somehow."
    show cut pr_park_assjob_3 with dissolve
    pt "Fuck, that's so hot."
    pt "I don't think I can take it anymore..."
    p "[pr.name], I'm gonna cum!"
    pr "G-Go ahead!"
    show cut pr_park_assjob_5 with cum1
    show cut pr_park_assjob_5 with cum2
    show cut pr_park_assjob_6 with cum3
    "Your cum sprays all over [pr.name] body."
    pr "I can feel..."
    pr "Your cum all over me..."
    pr "T-that makes me so wet!"    
    $ add_desire("pr",15)

    scene black with dissolve

    "You two clean yourselves up and go back to the park."

    scene bg park_day at blurTransform
    show pr run c blush
    with dissolve
    pr "That..."
    pr "That was interesting."
    show pr neutral with dissolve
    pr "N-Next time..."
    pr "Make me feel good too, okay?"
    p "Of course!"

    scene black with dissolve

    "Eventually you both leave the Park."

    window hide
    $ renpy.end_replay()
    $ pass_time(1)
    $ unlock_achievement("a_pr_park_assjob")
    $ unlock_scene("pr_park_assjob")    
    jump main_map

label pr_other_girls:
    play music m_calm_2
    p "Hey, [pr.name]."
    show pr c neutral with dissolve
    pr "Hm?"
    p "I've been meaning to ask..."
    p "How do you feel about the other girls?"
    show pr serious with dissolve
    pr "The other girls, you say..."
    show pr happy with dissolve
    pr "We've been doing well, actually."
    show pr surprised with dissolve
    pr "I didn't think we'd become friends so quickly!"
    show pr happy with dissolve
    pr "I've already known [ot.name] from the swimming class, so it was a happy surprise meeting her here."
    show pr neutral with dissolve
    pr "And [sp.name] and [sh.name] are also really fun to hang out, too."
    show pr sad with dissolve
    pr "[oj.name] seemed a bit cold and distant at first..."
    show pr neutral with dissolve
    pr "But she's susprisingly friendly once you get to know her."
    pr "So..."
    show pr happy with dissolve
    pr "I think we're doing pretty well."
    p "That's good to know."
    if(ot.affection>=5 or sp.affection>=5 or sh.affection>=5 or oj.affection>=5):
        $ talk_other_girls_pr = True
        show pr blush with dissolve
        pr "S-Since you brought that up..."
        stop music     
        pr "You've been going out with them too, right?"
        play music m_sexy   
        p "Oh- W-Well-"
        p "Y-Yeah..."
        show pr surprised with dissolve
        pr "I-It's okay, I-I don't mind...!"
        show pr happy with dissolve
        pr "You don't need to hide it either."
        show pr neutral with dissolve
        pr "It's not like we'd discussed that before or anything..."
        pr "And I really don't mind, really."
        show pr happy with dissolve
        pr "Like I said, the girls are all very nice."
        show pr neutral with dissolve
        pr "And from what I know they really like you too..."
        show pr blush with dissolve
        pr "[whisper]I-I mean, who could blame them, right?"
        pt "Oh, wow."
        pt "That turned out to be smoother than I expected."
        pt "Good to know they're all doing well."
        pt "And that opens up some possibilities..."
        show pr neutral with dissolve
        pr "[p.name]?"
        pr "Anything else you'd like to talk about?"
        p "Oh- N-nothing."
        p "That was it, really."
    p "Well..."
    p "See you back in class, then!"
    show pr happy with dissolve
    pr "Sure!"
    scene black with dissolve
    "After talking with her, you go back the the hallway."
    jump hallway

label pr_see_movie:
    scene black with dissolve
    p "Hey, [pr.name], wanna go and see a movie?"
    pr "A movie? Right now?"
    p "Yeah."
    pr "Hmmm, okay."
    pr "Just give me some time to get ready..."
    "You wait a little bit by the mall."
    play music m_calm_2
    scene bg movie_snack with dissolve
    "She should be here any second now."
    show bg at blurTransform
    show pr date f neutral with dissolve
    pr "Hi, [p.name]!"
    p "Oh, hey [pr.name]!"
    show pr c sad with dissolve
    pr "Sorry for arriving so late..."
    p "Don't worry about it."
    p "So, should we get the tickets?"
    show pr happy with dissolve
    pr "Sure!"

    scene black with dissolve
    "You and [pr.name] end up getting tickets for a romance movie."
    "You two quickly get to your seats."
    show cut pr_movie with dissolve
    pr "I've been wanting to watch this movie for some time now..."
    pr "I've heard it's really good."
    pr "Oh, it's about to start!"
    scene cut pr_movie_screen with dissolve
    "The movie begins."
    "It's about a couple who meet by chance in a business meeting, and it goes from there."
    "It's a little bit drama, a little bit romcom."

    scene black with dissolve

    if(pr.desire>=80):
        stop music fadeout 4.0
        show cut pr_movie_horny with dissolve
        pr "Hmm..."
        pr "I-I've just had a crazy idea..."
        p "What do you mean?"
        pr "Well..."
        pr "Since the room is almost empty..."
        pr "We could... you know..."
        play music m_sexy
        pr "Do something else..."
        pt "Oh, wow! [pr.name] being naughty in public..."
        pt "I wanna see where this is going."
        pr "Just... stand still for a little bit."
        scene black with dissolve
        "[pr.name] gets on her knees in front of your seat."
        pr "J-just..."
        play sound s_clothes
        "She unzips your zipper."
        pr "J-Just sit back and enjoy."
        image cut pr_movie_hj_1 = Movie(play="cut pr_movie_hj_1.webm")

        show cut pr_movie_hj_1 with dissolve
        "She pulls out your dick, and starts stroking it."
        pt "Fuck- That's good!"
        pt "Doing something like this... in the middle of a movie..."
        pt "T-That's hot!"
        pr "[whisper] W-we need to be quiet..."
        pr "[whisper] You are so hard..."
        pr "[whisper] D-Does it feel good?"
        p "[whisper] Yeah, it feels amazing!"
        pr "[whisper] G-Good..."
        pr "[whisper] Mmmh... T-this shouldn't feel this good..."
        pr "[whisper] T-Tell me when you're about to cum, okay?"
        pr "[whisper] W-we can't make a mess here..."
        pt "She's being so gentle, yet so horny..."
        p "[whisper][pr.name]- I'm about to-"
        pt "[whisper]Oh- O-Okay!"
        show cut pr_movie_hj_2 with cum1
        show cut pr_movie_hj_2 with cum2
        show cut pr_movie_hj_2 with cum3
        "As you're about to cum, she starts sucking."
        pr "[whisper]Mmmhm... It'sh sho m-much!"
        pr "[whisper]Mmm... C-Can't... Make a mess..."
        show cut pr_movie_hj_3 with dissolve
        pr "[whisper]Aaaah... Y-Yes..."
        pr "[whisper]That..."
        pr "[whisper]That was really hot."
        $ add_desire("pr",15)
        scene black with dissolve
        "After making sure she's clean, [pr.name] quietly goes back to her seat."
        show cut pr_movie_horny with dissolve
        pr "T-that..."
        pr "We can't keep doing this all the time..."
        p "But this time it was your idea."
        pr "I-I know..."
        pr "It's just... It was so hot."
        scene black with dissolve
        "You two try to go back to watching the movie, but by now it's almost ending."
        $ unlock_achievement("a_movie_hj")
    else:
        "The movie ends with the two main characters getting married."
        scene bg mall at blurTransform
        show pr date c happy
        with dissolve
        pr "Such a cute ending!"
        show pr surprised with dissolve
        pr "I especially liked the middle part, where they start going on dates."
        show pr happy with dissolve
        pr "It's so cute."
        pr "I wish more movies were as wholesome as this."
        $ add_desire("pr",5)
        pt "Seems like [pr.name] enjoyed the movie."
        pt "That's good."


    scene black with dissolve
    "You hang out a bit more in the mall, but eventually it's time to leave."
    "You go back to town."
    $ pass_time(1)
    jump main_map

label pr_invite_home:
    play music m_calm_2
    show bg at blurTransform
    show pr uniform c blush 
    with dissolve
    pr "Um... [p.name]."
    p "Oh, hey [pr.name]."
    show pr sad with dissolve
    pr "Sorry for what happened in the lockers this morning."
    pr "You ended up taking the blame for me..."
    p "Don't worry, it's nothing."
    p "[jd.name] is on my ass lately, so it was bound to happen."
    show pr neutral with dissolve
    pr "Yes..."
    show pr blush with dissolve
    pr "... by the way..."
    p "Hm?"
    pr "Since we couldn't do it in the lockers-"
    pr "W-Why don't we meet at my place one of these days?"
    pt "Oh, [pr.name] is inviting me to her home!"
    pt "She's not usually this bold!"
    p "Oh- Sure! I'd love to."
    show pr happy with dissolve
    pr "I'm glad!"
    show pr neutral with dissolve
    pr "I'll send you the address then!"    
    if(timeOfDay=="night"):
        show pr sad with dissolve
        pr "I-I hope you don't mind, but I've got to go now..."
        pr "I can't be late for work..."
    else:
        show pr serious with dissolve
        pr "Now I gotta go to the library to review today's class..."
    p "Ok, no worries!"
    p "See you later, then!"
    show pr happy with dissolve
    pr "See you later!"
    $ unlock_pr_home = True
    hide pr with dissolve
    if(timeOfDay=="evening"):
        scene bg hallway_evening with dissolve
    if(timeOfDay=="night"):
        scene bg hallway_night with dissolve
    "[pr.name] leaves the hallway."
    $ renpy.notify("You can now visit "+pr.name+"'s home!")
    return

label pr_invite_home_alt:
    play music m_calm_2
    show bg at blurTransform
    show pr uniform c blush 
    with dissolve
    pr "Um... [p.name]."
    p "Oh, hey [pr.name]."
    show pr blush with dissolve
    pr "I-I've been thinking..."
    p "Hm?"
    pr "We've already gone to your place, but not mine..."
    pr "W-Why don't we meet at my place one of these days?"
    pt "Oh, [pr.name] is inviting me to her home!"
    pt "She's not usually this bold!"
    p "Oh- Sure! I'd love to."
    show pr happy with dissolve
    pr "I'm glad!"
    show pr neutral with dissolve
    pr "I'll send you the address then!"    
    if(timeOfDay=="night"):
        show pr sad with dissolve
        pr "I-I hope you don't mind, but I've got to go now..."
        pr "I can't be late for work..."
    else:
        show pr serious with dissolve
        pr "Now I gotta go to the library to review today's class..."
    p "Ok, no worries!"
    p "See you later, then!"
    show pr happy with dissolve
    pr "See you later!"
    $ unlock_pr_home = True
    hide pr with dissolve
    if(timeOfDay=="evening"):
        scene bg hallway_evening with dissolve
    if(timeOfDay=="night"):
        scene bg hallway_night with dissolve
    "[pr.name] leaves the hallway."
    $ renpy.notify("You can now visit "+pr.name+"'s home!")
    return

label pr_room:
    $ playIfNotPlaying(m_calm_2)
    scene black with dissolve

    "[pr.name] lets you in."
    if(timeOfDay=='night' or timeOfDay=='midnight'):
        $ pr_current_outfit = "pajama"        
        show pr pajama f happy with dissolve
        pr "I'm glad you came!"
        pt "Oh, she's wearing her pajamas!"
        pr "Come in!"
        pr "Let's go to my room."
    else:
        $ pr_current_outfit = "casual"            
        show pr casual f happy with dissolve
        pr "I'm glad you came!"
        pr "Come in!"
        pr "Let's go to my room."

    scene black with dissolve

    "She brings you to her room."
    
    if(timeOfDay=="morning"):
        scene bg pr_room_day with dissolve
    elif(timeOfDay=="noon"):
        scene bg pr_room_day with dissolve
    elif(timeOfDay=="evening"):
        scene bg pr_room_evening with dissolve
    elif(timeOfDay=="night"):
        scene bg pr_room_night with dissolve
    elif(timeOfDay=="midnight"):
        scene bg pr_room_night with dissolve

    if(timeOfDay=='night' or timeOfDay=='midnight'):
                
        show pr pajama f neutral
        show bg at blurTransform
        with dissolve
    else:    
        show pr casual f neutral
        show bg at blurTransform
        with dissolve
    
    pr "There."



    jump pr_choice_room

label pr_home_sleep:
    play music m_calm_2
    scene black with dissolve
    pr "Hmm... *yawn*"
    pr "I'm feeling a bit tired..."
    pr "Is it okay if we were to sleep already?"
    scene cut pr_sleeping with dissolve
    "[pr.name] sleeps on your chest."
    pt "Sleeping with a smile..."
    pt "[pr.name] is really beautiful."
    pt "To sleep like this with her..."
    pt "It's... really good..."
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
    scene bg pr_room_day at blurTransform
    show pr casual c happy
    with dissolve
    pr "Good morning [p.name]!"
    show pr neutral with dissolve
    pr "You need to get ready for today!"
    show pr happy with dissolve
    pr "I'm about to go out as well, why don't we go together?"
    scene black with dissolve
    "You and [pr.name] get ready for the day."
    "Eventually you two go out."
    jump main_map

label pr_home_pajama:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)

    scene black with dissolve
    pr "I confess I've been wanting this for a long time."
    pr "To bring you here..."
    
    image cut pr_home_pajama_01 = Movie(play="cut pr_home_pajama_01.webm")
    image cut pr_home_pajama_02 = Movie(play="cut pr_home_pajama_02.webm")
    image cut pr_home_pajama_03 = Movie(play="cut pr_home_pajama_03.webm")
    image cut pr_home_pajama_04 = Movie(play="cut pr_home_pajama_04.webm")
    image cut pr_home_pajama_05 = Movie(play="cut pr_home_pajama_05.webm")
    image cut pr_home_pajama_06 = Movie(play="cut pr_home_pajama_06.webm")

    play sound s_clothes
    show cut pr_home_pajama_prep with dissolve
    "[pr.name] starts unbuttoning her shirt."
    pr "I-I've..."
    pr "I-I don't know- Something about having you here..."
    pr "Feels so right."
    pt "... wow."
    pt "Sometimes I forget how gorgeous [pr.name] is."
    p "It feels right for me too."
    pr "I'm glad [heartEmoji]"
    scene black with dissolve
    "[pr.name] lays on her bed."
    "She reaches for you with her arms."
    pr "Come."
    "You shift her panties sideways, and insert inside her."
    show cut pr_home_pajama_01 with dissolve 
    pr "Hhhmm- Y-Yes...!"
    pr "It feels so good..."
    pr "I-I'm so happy!"
    pt "[pr.name]..."
    pt "Not only she has an amazing body-"
    pt "But to be doing this with a smile on her face..."
    pt "Like she said- It feels {i}right{/i}."
    show cut pr_home_pajama_02 with dissolve
    "You hear wet sounds as you thrust."
    pt "[pr.name] seems to be more horny than usual..."
    pt "This is good- Her pussy feels great!"
    pr "Mmhm... aAaah-!"
    pt "Her little moans are so cute."
    pt "And her body is amazing!"
    show cut pr_home_pajama_03 with dissolve
    pt "Her breasts- Popping out of her pajama like this..."
    pt "Fuck- This makes me even harder than before!"
    pr "Ohh- Mmhhmm..."
    pr "[p.name]- Y-You..."
    pr "I-I can take it faster!"
    pt "With pleasure!"
    show cut pr_home_pajama_04 with dissolve
    "You go from a gentle thrusts to a hard fuck."
    pr "Mmh- Oooh-!"
    pr "Mmhmm- Y-Yes!"
    pr "T-That- That feels even better!"
    pr "mmH-!"
    show cut pr_home_pajama_05 with dissolve
    pt "Her breasts bounce around with our movement-!"
    pt "Fuck- This view is amazing!"
    pt "And knowing [pr.name] is enjoying this just as much as I am-"
    pt "Makes me wanna go even further!"
    show cut pr_home_pajama_06 with dissolve
    pr "Oh- Mmmhmmm-!"
    pr "T-That-"
    pr "T-That's it! Aaahh~"
    pr "T-This feels so good [p.name]!"
    pr "M-My head- It's going blank!"
    show cut pr_home_pajama_04 with dissolve
    pr "I wanna- Mmhmm-!"
    pr "I wanna do it together!"
    pr "Can you cum together with me, [p.name]?"
    p "Of course I can!"
    p "Here it goes-"
    pr "Y-yeees!"    
    show cut pr_home_pajama_07_in with cum1
    show cut pr_home_pajama_07_in with cum2
    show cut pr_home_pajama_07_in with cum3   
    pr "AaaAAAAAAaaAaAAahhh-!"
    $ add_desire("pr",-50)
    pr "Uhf- Fwa~"
    pr "T-That..."
    pr "That was like a dream [heartEmoji]"
    pr "Oh- I call feel your cum deep inside me too..."
    scene black with dissolve
    pr "Sorry... I think I got too carried away..."
    p "No, that was amazing."
    pr "I'm glad [heartEmoji]"
    "You and [pr.name] rest a little bit."

    $ renpy.end_replay()
    $ unlock_scene("pr_home_pajama")
    jump pr_home_sleep

label pr_home_maid:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)
    $ ask_time_of_day([("Day", "morning"), ("Evening", "evening"), ("Night", "night")])

    scene black with dissolve
    

    
    $ tint_to_show = day_tint
    if timeOfDay=="evening":        
        $ tint_to_show = evening_tint
    if timeOfDay=="night" or timeOfDay=="midnight":        
        $ tint_to_show = night_tint

    image cut pr_home_maid_01 = Movie(play="cut pr_home_maid_01.webm")
    image cut pr_home_maid_02 = Movie(play="cut pr_home_maid_02.webm")
    image cut pr_home_maid_03 = Movie(play="cut pr_home_maid_03.webm")
    image cut pr_home_maid_04 = Movie(play="cut pr_home_maid_04.webm")
    image cut pr_home_maid_05 = Movie(play="cut pr_home_maid_05.webm")
    image cut pr_home_maid_06 = Movie(play="cut pr_home_maid_06.webm")

    show cut pr_home_maid_prep at tint_to_show with dissolve
    pr "I-It's a little bit embarrassing..."
    pr "To do it with my uniform, that is."
    p "I find it pretty hot."
    pr "I-I can see that..."
    pr "L-Let's start..."
    scene black with dissolve
    "You lay [pr.name] on her bed."
    "Shifting her panties to the side, you insert inside her."
    show cut pr_home_maid_01 at tint_to_show with dissolve 
    pr "O-Ohh-! Mmhmm-!"
    pr "I-It's already inside!"
    "You feel the warmth of [pr.name]'s pussy surrounding your cock."
    pt "Fuck- [pr.name]'s pussy feels so good!"
    pt "She looks so innocent with her maid uniform-"
    p "You're so cute, [pr.name]."
    pr "Mhmm- T-thanks~!"
    
    show cut pr_home_maid_03 with dissolve
    pr "Mmhm- aAaah..."
    "[pr.name] moans as you thrust."
    pr "[p.name]'s cock... feels so good!"
    pr "I-I'm glad- Mmhhm-!"
    pr "I-I'm glad you're here!"

    show cut pr_home_maid_02 with dissolve
    "Her breasts jiggle slightly, held together by her lace bra."
    pt "Her entire outfit is so cute..."
    pt "But so provocative!"
    pt "And [pr.name]'s body just fits so well inside it..."
    pt "Makes me wanna go even harder!"
    play sound s_clothes
    show cut pr_home_maid_04 with dissolve
    "You shift [pr.name]'s bra, and start going deeper."
    pr "Ooh- Mmmh-!"
    pr "T-that- That feels so good!"
    pr "I can feel your cock... All the way inside me!"
    pr "aAaah- Mmmhmm-!"
    show cut pr_home_maid_05 with dissolve
    "Free from the bra, [pr.name]'s breasts bounce wildly."
    pr "AaAah- Mmhm-!"
    pt "F-fuck..."
    pt "This view is so erotic!"
    pt "I'm getting harder by the second-!"
    pt "If I'm not careful I might..."
    show cut pr_home_maid_06 with dissolve
    "Instinctively, you pick up the pace."
    pr "Oh- [p.name]-!"
    pr "Mhmmm- I-If you keep this up...!"
    pr "I'm almost- Mhm!"
    "[pr.name]'s pussy starts getting even wetter."
    pr "I-I'm so close!"
    pr "L-Let's reach it together-!"
    "As if listening to her, you reach orgasm."
    show cut pr_home_maid_07 with cum1
    show cut pr_home_maid_07 with cum2
    show cut pr_home_maid_07 with cum3   
    pr "AaaAAAAAAaaAaAAahhh-!"
    $ add_desire("pr",-50)
    pr "Uhf... aAaah..."
    pr "S-So good..."
    pr "I-I think some of it got in my uniform..."
    scene black with dissolve
    "You and [pr.name] rest a little bit."

    $ renpy.end_replay()
    $ unlock_scene("pr_home_maid")
    jump pr_home_sleep

label pr_home_bikini:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)
    
    $ ask_time_of_day([("Day", "morning"), ("Evening", "evening"), ("Night", "night")])
    scene black with dissolve
    

    
    $ tint_to_show = day_tint
    if timeOfDay=="evening":        
        $ tint_to_show = evening_tint
    if timeOfDay=="night" or timeOfDay=="midnight":        
        $ tint_to_show = night_tint

    image cut pr_home_bikini_01 = Movie(play="cut pr_home_bikini_01.webm")
    image cut pr_home_bikini_02 = Movie(play="cut pr_home_bikini_02.webm")
    image cut pr_home_bikini_03 = Movie(play="cut pr_home_bikini_03.webm")
    image cut pr_home_bikini_04 = Movie(play="cut pr_home_bikini_04.webm")
    image cut pr_home_bikini_05 = Movie(play="cut pr_home_bikini_05.webm")
    image cut pr_home_bikini_06 = Movie(play="cut pr_home_bikini_06.webm")

    show cut pr_home_bikini_prep at tint_to_show with dissolve
    pr "I-Is that a boner already?"
    pr "D-do you like my bikini that much!?"
    p "Yes! It's really beautiful on you."
    p "... and hot, as well."
    pr "T-thanks-!"
    scene black with dissolve
    "[pr.name] lays on her bed."
    pr "C-come..."
    "You shift her bikini, and insert inside her."
    show cut pr_home_bikini_01 at tint_to_show with dissolve 
    pr "Mmmh- Yesss!"
    pt "She starts moaning as you thrust."
    pt "It went in so easily..."
    pt "She must be really horny to get this wet."
    show cut pr_home_bikini_02 with dissolve
    pr "Hmm... aAaah-"
    pr "[p.name]... I-It feels so good!"
    pt "[pr.name]'s pussy feels amazing!"
    pr "Hhmm- Mmmhm!"
    pt "She's moaning pretty hard already."
    show cut pr_home_bikini_03 with dissolve
    "Her breasts bounce with each thrust."
    pt "[pr.name] look so good in that bikini..."
    pt "She's smoking hot!"
    pr "Mmmh- aAaaah... MMhmh!"
    pt "Her moans are so hot..."
    pt "And seeing her tits bounce around in that bikini..."
    pt "I can't control myself!"
    show cut pr_home_bikini_04 with dissolve
    "You begin thrusting harder."    
    pr "Oh- Y-Yees~!"
    pr "It feels really good!"
    pr "D-Don't- aaAhh-"
    pr "Don't stop!"
    "Wet, lewd sounds echo through [pr.name]'s room."
    show cut pr_home_bikini_05 with dissolve
    pr "Mmhm- aAaah- S-So good~"
    pr "AaaAh-!"
    "[pr.name] starts moaning pretty hard."
    pt "F-fuck, that's so erotic!"
    pt "And her breasts-!"
    pt "This feel amazing!"
    show cut pr_home_bikini_06 with dissolve
    "You raise her hips, now hitting her deepest stop."
    pr "[p.name]-! Ooh~!"
    pr "I-It's so deep-!"
    pr "Mmh- It's so good!"
    pt "I can't hold on much longer!"
    p "[pr.name]- I'm almost-"
    pr "M-Me too!"
    pr "T-together~!"
    show cut pr_home_bikini_07 with cum1
    show cut pr_home_bikini_07 with cum2
    show cut pr_home_bikini_07 with cum3   
    pr "Mmhm- AaaAAAAAAaaAaAAahhh-!"
    $ add_desire("pr",-50)
    pr "...aaah... Uhf..."
    pr "T-that was..."
    pr "Intense..."
    pr "Ooh-"
    scene black with dissolve
    "You and [pr.name] rest a little bit."

    $ renpy.end_replay()
    $ unlock_scene("pr_home_bikini")
    jump pr_home_sleep

label pr_rotor:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)
    
    $ ask_time_of_day([("Day", "morning"), ("Evening", "evening"), ("Night", "night")])
    scene black with dissolve
    "[pr.name] takes off her clothes."   
    $ tint_to_show = day_tint
    if timeOfDay=="evening":        
        $ tint_to_show = evening_tint
    if timeOfDay=="night" or timeOfDay=="midnight":        
        $ tint_to_show = night_tint

    image cut pr_rotor_01 = Movie(play="cut pr_rotor_01.webm")
    image cut pr_rotor_02 = Movie(play="cut pr_rotor_02.webm")
    image cut pr_rotor_03 = Movie(play="cut pr_rotor_03.webm")
    image cut pr_rotor_04 = Movie(play="cut pr_rotor_04.webm")
    image cut pr_rotor_05 = Movie(play="cut pr_rotor_05.webm")
    image cut pr_rotor_06 = Movie(play="cut pr_rotor_06.webm")

    show cut pr_rotor_prep_1 at tint_to_show with dissolve
    pr "I-I'm ready..."
    pt "I can tell [pr.name] is still a bit nervous."
    pt "That's kinda cute."
    p "Okay- let me see if it works."
    play sound s_phone_vibration
    show cut pr_rotor_prep_2 with dissolve
    "The toy vibrates as soon just as you set it up on your phone.."
    pt "Oh, this is gonna be good."
    scene black with dissolve
    "You lay [pr.name] on the bed."
    play music2 m_vibe_low volume 0.3
    pt "Now- Let's start on low."
    show cut pr_rotor_01 at tint_to_show with dissolve 
    "You hold the vibrator on [pr.name]'s crotch, stimulating her pussy through her panties."
    pr "Mmmhm-!"
    p "Is that too much?"
    pr "N-No- Mhmm!"
    pr "I-It feels good- Aaahh!"
    "You can feel [pr.name] getting wet trough her panties."
    show cut pr_rotor_02 with dissolve 
    pr "Mmhmm- T-this is good!"
    "[pr.name] is starting to moan harder."
    pt "I guess she really likes this, huh?"
    pt "I wasn't expecting her to get so wet so quickly..."
    pt "I wonder if I do this..."
    stop music2
    play sound s_clothes
    scene black with dissolve
    "You take her panties off."
    pr "Wha- W-wait!"
    play music2 m_vibe_medium
    show cut pr_rotor_03 at tint_to_show with dissolve 
    "You set the vibrator to medium, and start caressing her pussy directly."
    pr "Wha- Mmmhmm-!"
    pr "N-Not d-directly-! Mmhmm!"
    "[pr.name] squeezes your hand with her legs, reacting to the pleasure."
    pr "Aaah- Mmmh- AaaaAahhh!"
    pt "Fuck- [pr.name]'s pussy is so wet!"
    pt "The way she moans..."
    pt "Fuck- I can't get enough of teasing her."
    show cut pr_rotor_04 with dissolve 
    "She lightly thrusts her hips, squeezing her pussy against the vibrator."
    pr "Mmhmmm- Aaaahh-!"
    pr "T-this- Mmmhmm-!"
    pr "Aaah... Mmhmm!"
    "She can barely form a sentence."
    pt "Fuck- This is so hot."
    pt "I guess vibrators like this really are her weak point, huh?"
    pr "[p.name]..."
    pr "...m-more!"
    p "As you wish!"
    play music2 m_vibe_high
    show cut pr_rotor_05 with dissolve 
    "You set the vibrator to high, and start applying more pressure against her clit."
    pr "Mmmhmm- Y-Yeeeah!"
    "She raises her body, letting her breasts free."
    pr "Ohh- Mmhmm-!"
    pr "I-it feels so- Mmmhmm-!"
    pr "Aaaah-! [p.name]-!"
    pr "Aaah-! S-So good~!"
    show cut pr_rotor_06 with dissolve 
    pt "D-damn, her pussy is so wet!"
    pt "I can feel her legs starting to shake..."
    pt "She must be really close!"
    pr "Mmhmm... Aaaahh..."
    pt "Definitely."
    pt "One final push-"
    pr "Mmhm-! [p.name]- I-I'm-!"
    show cut pr_rotor_08 with cum1
    show cut pr_rotor_08 with cum2
    show cut pr_rotor_08 with cum3   
    pr "Mmhm- AaaAAAAAAaaAaAAahhh-!"
    pr "Aaah... I-I... came..."
    stop music2 fadeout 3
    $ add_desire("pr",-50)
    pr "Ahh- Uuhf..."
    pt "She's breathing so heavily..."
    pt "This was a very strong orgasm."
    show cut pr_rotor_07 with dissolve
    "You turn off the vibrator, letting [pr.name] rest."
    pt "My hand got all sticky from her juices..."
    pt "Fuck- I'm so hard right now!"
    pt "But I guess it's okay, it's [pr.name] turn to feel good right now."
    scene black with dissolve
    p "So... did you like the toy?"
    pr "Loved it [heartEmoji]"

    "You let [pr.name] rest a little bit."

    $ renpy.end_replay()
    $ unlock_scene("pr_rotor")
    jump pr_home_sleep


label pr_rotor_work:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)

    scene black with dissolve
    "[pr.name] grabs the vibrator, and disappears towards the bathroom."
    pt "I wonder if she'll really do it."
    pt "She really liked the vibrator toy though..."

    

    image cut pr_rotor_work_21 = Movie(play="cut pr_rotor_work_21.webm")

    show cut pr_rotor_work_04 with dissolve
    "[pr.name] comes back to your table."
    pr "T-there- It's in."
    "She blushes as she says it."
    pt "Wow- she really did it!"
    pt "That's hot..."
    pt "Just thinking about it gives me a boner."
    p "Okay, now-"
    play sound s_store_bell
    show cut pr_rotor_work_05 with dissolve
    pr "C-Clients!" with vpunch
    "Some girls arrive at the Cafe just as you're about to start."
    show cut pr_rotor_work_04 with dissolve
    pr "L-Let's start later, okay!?"
    scene black with dissolve
    "[pr.name], still blushing, rushes to receive the clients who just came in."


    show cut pr_rotor_work_06 with dissolve
    pr "W-welcome Masters!"
    pr "Table for two?"
    pt "..."
    pt "Just knowing she has a vibrator inside her panties right now makes me hard."
    pt "I know I shouldn't do it, but I can't resist teasing her!"
    "You pull out your phone and open the vibrator app."
    play sound s_phone_vibration
    show cut pr_rotor_work_07 with vpunch
    pr "...!"
    show cut pr_rotor_work_08 with dissolve
    "[pr.name] glances towards you."
    pt "She's blushing!"
    pt "She must have felt it..."
    show cut pr_rotor_work_09 with dissolve
    pr "Erm... W-where was I?"
    pr "Table for two, correct? J-Just follow me..."
    scene black with dissolve
    "[pr.name] takes the girls to their table, and returns to you."
    show cut pr_rotor_work_10 with dissolve
    pr "T-that was crazy!"
    p "Was it?"
    p "You dealt with it just fine."
    p "And you looked very cute too."
    pr "B-But there were clients!"
    pr "T-that's too risky! What if they noticed!?"
    show cut pr_rotor_work_11 with dissolve
    pt "It looks like she's protesting, but her body language says otherwise."
    p "I don't know..."
    p "I bet you're wet."
    p "I think you enjoy this."
    show cut pr_rotor_work_10 with dissolve
    pr "..."
    "She looks at you, neither confirming or denying."
    pt "Some part of me wants to tease [pr.name] even more..."
    pt "Let's see how far I can take this."
    play music2 m_vibe_low volume 0.3
    show cut pr_rotor_work_12 with vpunch
    "You turn on the vibrator."
    pr "Aah-!"
    play music2 m_vibe_low volume 0.1
    show cut pr_rotor_work_13 with dissolve
    pr "H-Hey- T-that's-!"
    "[pr.name] muffles a moan."
    pt "Fuck- this is so hot!"
    show cut pr_rotor_work_10 with dissolve
    pr "T-turn it off please...!"
    p "Okay okay, I'll turn it off..."
    p "Once you're finished with your shift."
    pr "N-No- T-that's too long!" with vpunch
    p "You can handle it- I believe in you."
    "[pr.name] stays silent for a second."
    pt "Is this too much? Have I gone too far?"
    pt "I can tell there's at least a part of her that's enjoying this."
    pt "But I don't wanna force her-"
    show cut pr_rotor_work_10_alt with dissolve
    pr "... okay."
    pr "I-I think I can handle it."
    pr "O-Only until the end of my shift, okay?"
    pt "She accepted it!"
    pt "I was willing to stop if she protested one more time..."
    pt "But it seems [pr.name] has a kinky side too, huh?"
    stop music2
    scene black with dissolve
    pt "Tonight is gonna be fun."
    "While [pr.name] is waiting tables..."
    play music2 m_vibe_low volume 0.3
    show cut pr_rotor_work_14 with dissolve
    pr "Aaah-!"
    pr "[whisper]W-why did he turn it on just now!?"
    pr "[whisper]Mmhmmm-!"
    "Girl A" "Hey, maid!"
    "Girl A" "Where's my order?"
    pr "Uhm-! C-coming~!"
    scene black with dissolve
    "While [pr.name] is taking orders..."
    play music2 m_vibe_medium volume 0.8
    show cut pr_rotor_work_15 with dissolve
    "Girl B" "I'll take a shortcake and a cappuccino."
    pr "O-Ok... A-A shortcake and a c-cappuccino-"
    pr "Mh-! A-Anything e-else!?"
    "Girl B" "No..."
    "Girl B" "Are you okay?"
    pr "Oh- I'm f-fine!"
    pr "[whisper]Mhm-! I-I can't let anyone notice-!"
    scene black with dissolve
    "While [pr.name] is working the register..."
    play music2 m_vibe_high volume 0.6
    show cut pr_rotor_work_16 with dissolve
    pr "[whisper]F-fuck- T-This feels too good-!"
    pr "I-I can't avoid touching my- Mmhm!"
    pr "A-at least people can't see me behind the counter... right?"
    pr "Uhf... Mmhmm-!"
    pr "I-I can't take it anymore..."
    scene black with dissolve
    "[pr.name] comes back to your table."
    play music2 m_vibe_high volume 0.2
    show cut pr_rotor_work_17 with dissolve
    pr "C-Come with me to the storage room."
    pt "She's breathing so heavily!"
    pt "I can tell she's getting off from this."
    pt "She must be so wet right now..."
    p "It's still not the end of you shift yet-"
    pr "I-I don't care! J-Just come, o-okay?" with vpunch
    pt "Wow! I didn't expect [pr.name] to be so upfront!"
    pt "I guess I have no choice then."
    stop music2
    scene black with dissolve
    "You and [pr.name] sneak into the storage room."
    "She lifts up her skirt as soon as you close the door."
    play music2 m_vibe_high volume 0.5
    show cut pr_rotor_work_18 with dissolve
    pr "Mmhm- Aaah-!"
    pr "T-take it out!"
    pr "I-I'm at my limit!"
    p "Okay- Come here."
    stop music2
    play sound s_clothes
    show cut pr_rotor_work_19 with dissolve
    "You take the vibrator out of [pr.name]'s panties."
    pt "Fuck- She's completely wet down there!"
    pt "This is so erotic- Fuck!"
    scene black with dissolve
    p "There, it's out."
    show cut pr_rotor_work_20 with dissolve
    "[pr.name] looks at you with a dazed expression."
    pr "I-I almost came back there..."
    pr "Uhff..."
    p "That was really hot."
    p "We gotta do that again sometime..."
    p "Now let's get back before-"
    pr "W-wait!" with vpunch
    pr "Y-You gotta take... Uhf- R-Responsibility..."
    p "*gulp*"
    pr "I-I can't go out until we finish this."
    "She's looking firmly at the bulge in your pants."
    p "Well- I guess there's time-"
    scene black with dissolve
    "You and [pr.name] fuck like animals in the storage room."
    show cut pr_rotor_work_21 with dissolve
    pr "Mmh-! Y-Yeees!"
    pr "T-that's it! I've been waiting for this the whole night!"
    pr "Aaah-! [p.name]!"
    pr "F-fuck me hard! F-fuck me so hard!"
    pt "[pr.name] is moaning hard!"
    pt "I've never seen her horny like this-"
    pt "F-fuck, this is so hot!"
    pr "Aaah-! T-there it is!"
    pr "I'm- I'm coming!"
    p "Me too-!"    
    show cut pr_rotor_work_22 with cum1
    show cut pr_rotor_work_22 with cum2
    show cut pr_rotor_work_22 with cum3
    pr "Mmhm- AaaAAAAAAaaAaAAahhh-!"
    $ add_desire("pr",-75)
    pr "Uhhf... Aaah..."
    pr "Ooohhh... [p.name]..."
    pr "That was... so hot..."
    pr "W-we can't get used to this..."
    scene black with dissolve

    "You and [pr.name] take a moment until she's ready to go back to her shift."
    pt "... that really turned [pr.name] on, huh?"
    pt "That's interesting."

    scene bg cafe at blurTransform
    show pr maid c blush
    with dissolve

    pr "I-I can't believe we've done this!"
    pr "H-Hope no one heard us back there..."

    scene black with dissolve

    "[pr.name] ends her shift, and you two part ways."

    $ renpy.end_replay()
    $ unlock_scene("pr_rotor_work")
    $ pass_time(1)
    jump main_map

label pr_pentup_visit:
    $ has_seen =  has_seen_scene("pr_visit_sex")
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
    pr "Ah-! I-It's [pr.name]...!"    
    play music m_calm_2
    pt "Oh, [pr.name]!"
    if(has_seen==False):
        pt "But this late at night?"
        pt "That's unexpected."
    else:
        pt "I wonder what it is this time..."
        pt "... though I do have an idea of what it could be."
    "You open the door for her."
    play sound s_sliding_door
    show cut pr_visit_sex_prep with dissolve
    pr "Um... Good evening [p.name]."
    p "Hey [pr.name]!"
    if(has_seen==False):
        p "I didn't expect to see you here."
        p "And this late at night..."
        p "Did something happen?"
        pr "N-No, no-"
        pr "It's nothing, really..."
        pr "I just..."
        pr "D-Do you mind if I come in?"
        p "Oh- Of course not!"
        p "Come in!"
    else:
        p "Come in!"
        p "Let's talk inside."
        pr "Okay..."
    
    scene black with dissolve
    "You welcome [pr.name] into your place."
    scene bg room_night_lights at blurTransform
    show pr casual c surprised
    with dissolve
    pr "E-excuse me..."
    p "Make yourself at home."
    p "Even if it's a bit of a mess..."
    if(has_seen==False):
        show pr sad with dissolve
        pr "Sorry for coming here all of a sudden..."
        pr "It's just-"
        p "Hm?"
        p "What is it?"
        stop music
        show pr horny with dissolve
        pr "It's just that we haven't been doing {i}it{/i}..."
        pr "... for some time now."
        play music m_sexy
        pt "Ooohh..."
        pt "Come to think of it, it's been a while since me and [pr.name] had proper sex."
        pr "So I was thinking that maybe..."
        pr "Maybe we can spend tonight together..."
        show pr blush with dissolve
        pr "I-If you want to, of course!"
        pt "Oh wow!"
        pt "She's not usually this straightforward..."
        pt "She must be really pent up to come here like this all of a sudden."
        pt "In that case..."
        "You gaze firmly into [pr.name]'s eyes."
        p "Of course I do."
        show pr happy with dissolve
        "She smiles, stepping closer to you."
        pr "I'm glad!"
        scene black with dissolve
    else:
        pr "It's okay!"
        show pr horny with dissolve
        pr "I just wanted to be with you..."
        play music m_sexy
        pt "Yeah, it's just like last time, then."
        p "Wanna spend the night here?"
        show pr happy with dissolve
        pr "Y-Yes!"
        scene black with dissolve
        "You two talk for a little bit, but things quickly turn sexual."
    jump pr_visit_sex

label pr_visit_sex:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)
    
    scene black with dissolve

    play sound s_clothes
    "In no time, you undress yourselves."
    pr "I want to make you feel good..."

    image cut pr_visit_sex_01 = Movie(play="cut pr_visit_sex_01.webm")
    image cut pr_visit_sex_02 = Movie(play="cut pr_visit_sex_02.webm")
    image cut pr_visit_sex_03 = Movie(play="cut pr_visit_sex_03.webm")
    image cut pr_visit_sex_04 = Movie(play="cut pr_visit_sex_04.webm")
    image cut pr_visit_sex_05 = Movie(play="cut pr_visit_sex_05.webm")
    image cut pr_visit_sex_06 = Movie(play="cut pr_visit_sex_06.webm")

    show cut pr_visit_sex_01 with dissolve
    "She gets herself on the floor and begin stroking your cock."
    pr "It's so hard..."
    pt "[pr.name]'s hands feel so good..."
    pr "Mmmm..."
    pt "Her breathing is already this heavy..."
    pt "She's really pent-up, but she still wants to give me a handjob first."
    show cut pr_visit_sex_02 with dissolve
    pt "Not that I'm complaining."
    pt "[pr.name]'s body is something else..."
    pt "I can't see much from this angle, but I can tell."
    pt "She must be so wet already..."
    show cut pr_visit_sex_03 with dissolve
    pr "[p.name]..."
    pr "How does it feel? [heartEmoji]"
    p "It feels amazing, [pr.name]."
    pr "I-I'm glad..."
    pt "If she keeps this up I might end up cumming!"
    p "[pr.name], I can't wait anymore."
    p "Come here."
    scene black with dissolve
    pr "Uh-!?"
    "You carry [pr.name] to the bed."
    p "I can't hold out anymore."
    pr "Ah... I-It's okay-!"
    play sound s_thud
    show cut pr_visit_sex_04 with vpunch
    "Pressing [pr.name] against the bed, you remove her panties and immediately begin thrusting."
    pr "Ah- T-This-!"
    pr "[p.name]'s cock...! Mmmhmmm-!"
    "[pr.name] moans with a smile on her face."
    pr "I-I've been waiting for this [heartEmoji]"
    pr "It feels so good~!"
    show cut pr_visit_sex_05 with dissolve
    pt "Just like I imagined, [pr.name] is soaking wet right now."
    pt "I guess even her can get this horny, huh?"
    "Lewd sounds echo through the room."
    pt "Fuck- This feels even better than before!"
    pt "I can feel [pr.name]'s warm pussy accepting my cock!"
    show cut pr_visit_sex_06 with dissolve
    pr "Mmmhmm- Y-yes...!"
    pr "J-Just like this~!"
    pr "Mh- Aaaahh-!"
    pt "She looks horny and happy at the same time."
    pt "I can't resist it!"
    p "[pr.name], I'm almost-"
    pr "Aahh-! M-Me too~!"
    pr "L-Let's do it together!"
    pr "Please~"
    "You instanly lose control."
    p "Fuck- I'm-...!"
    show cut pr_visit_sex_07 with cum1
    show cut pr_visit_sex_07 with cum2
    show cut pr_visit_sex_07 with cum3
    pr "MMmh- AaaaAAAaaaAAAahhhh~!"
    pr "I-I can feel it~!"
    pr "D-deep inside..."    
    show cut pr_visit_sex_08 with dissolve
    pr "Uhh... S-so good~"
    $ add_desire("pr",-50)
    "Her whole body shakes with the intensity of that orgasm."
    pr "Uhf... Mmhm..."
    pr "So... Good... [heartEmoji]"
    
    scene black with dissolve
    pr "Let's stay like this a little bit more..."
    "After a resting for a few moments, you two clean yourselves up."

   


    $ renpy.end_replay()
    $ unlock_scene("pr_visit_sex")
    jump pr_sleep_together

label pr_sleep_together:
    
    scene black with dissolve
    "You and [pr.name] sleep together."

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
    show pr casual c happy
    with dissolve
    pr "So... I'll be going then."
    pr "Thanks for the night, [p.name]."
    p "No need to thank me."
    p "I mean- I wanted it really bad too."
    p "It was great."
    show pr horny with dissolve
    pr "It really was..."
    pr "..."
    show pr surprised with dissolve
    pr "B-But look at the time!"
    pr "I'll be going, okay?"
    pr "See you later!"

    scene black with dissolve
    "You see [pr.name] off, and start preparing for the day as well."
    jump main_map


# INTERRUPTS

label pr_date_2_interrupt:
    scene black with dissolve
    scene cut pr_date_2_interrupt_01 with dissolve
    "As you walk around the mall, you notice someone."
    pt "Is that [sh.name]?"
    pt "Look like [pr.name] hasn't noticed her."
    pt "Maybe she wants to go to the movies with us?"
    pt "But if I invite her, then this won't be a date with just [pr.name] anymore."
    pt "What should I do?"
    menu:
        "Ignore her":
            pt "I better just ignore her for now..."
            scene black with dissolve
            return


        "Go talk to her (ends the date)":
            p "Hey [pr.name]."
            show pr date c neutral at rightish with dissolve
            pr "Hm?"
            p "I think that's [sh.name] over there."
            show pr surprised with dissolve
            pr "Oh, I think you're right?"
            p "Let's go talk to her."
            show pr happy with dissolve
            pr "Okay."
            $ end_date()
            $ renpy.notify("The date has been interrupted!")
            scene black with dissolve
            p "Hey, [sh.name]!"
            scene bg shop_crowd_1 at blurTransform 
            show sh date f surprised
            with dissolve
            sh "Hm?"
            show pr date c happy at rightish with dissolve
            pr "Hi [sh.name]!"
            show sh happy with dissolve
            sh "Oh, it's [p.name] and [pr.name]!"
            show sh c at leftish with dissolve
            "[sh.name] comes closer."
            sh "Nice to see you two!"
            show sh surprised with dissolve
            sh "Wait-"
            sh "Are you two on a date?"
            show pr neutral with dissolve
            pr "Yes."
            show sh blush with dissolve
            sh "Oh- I-I won't interrupt you then!"
            sh "I'll get going!"
            show pr surprised with dissolve
            pr "Oh- N-No, you're not bothering anyone!"
            show pr happy with dissolve
            pr "Me and [p.name] were going to see a movie, wanna come?"
            pt "[pr.name] is really friendly with [sh.name]."
            pt "They are friends, after all."
            show sh surprised with dissolve
            sh "Are you sure?"
            p "Yeah! It's always nice to hang out with friends."
            p "Come with us, let's watch something fun!"
            show sh happy with dissolve
            sh "Okay~!"

            scene black with dissolve
            "You three go to the Movie Theater."

            play music m_funky

            show cut pr_date_2_interrupt_02 with dissolve
            pr "Um... What about that one?"
            sh "{i}Midnight Romance{/i}? I think I've seen that one already with [sp.name]."
            sh "I don't think it's very good..."
            sh "What about {i}Shadow Beneath the Surface{i}?"
            pr "Hmm... that one looks scary."
            pr "What about that one?"
            scene black with dissolve
            "You three have some trouble deciding what to watch."
            show cut pr_date_2_interrupt_03 with dissolve
            "You end up picking a drama movie."
            pt "There's barely anyone here..."
            pt "I don't know if we picked the right movie."
            scene black with dissolve

            if(pr.affection>=10 and sh.affection>=10 and talk_other_girls_pr and talk_other_girls_sh):
                stop music fadeout 4.0
                "Shortly after the movie starts..."
                scene cut pr_date_2_interrupt_03 at blurTransform with dissolve                
                show pr date c blush at leftish with dissolve
                pr "It's quite empty today..."
                show sh date c blush at rightish with dissolve
                sh "I-I also think so..."
                pt "You can tell they're fidgeting in place."
                play music m_sexy
                pt "I think I know where this is going."
                p "There's no one in our row, right?"
                sh "I think so."
                p "You know, this gives me an idea."
                show sh horny with dissolve
                sh "I think I know what you mean."
                show pr blush with dissolve
                pr "Me too..."
                menu:
                    "Do something naughty":
                        p "Do you two wanna do something naughty?"
                        "They both nod in agreement."
                        jump pr_sh_interrupt_sex
                    "It's too risky":
                        p "But we're still in public."
                        p "I think it's too risky."
                        show sh blush with dissolve
                        sh "Y-Yeah, you're right."
                        pr "..."
                        p "We'll have to leave it for another time."
                        scene black with dissolve
            else:
                pt "Hm... I wonder if something could've happened if we three were closer."
            
            
            "You enjoy the Movies until the evening."
            "When time comes, you three go your separate ways."
            "You come back to your apartment."
            $ pass_time(1)
            jump my_room




## CHOICES

label pr_choices_maid_cafe:
    if(unlock_desire and pr.affection>=9):
        show screen DesireUI("pr")
    pr "Hey [p.name]!"
    menu:
        "Spend time with [pr.name] [clockEmoji]":
            $pass_time(1)
            show cut pr_cafe_4 with dissolve
            "You stayed with each other until late."
            $add_desire("pr",5)
            jump main_map

        ## MAID SEX
        "Have Sex [dStart]([pr.desire]/80)[dEnd] [clockEmoji]" if pr.affection>=9 and unlock_desire and pr.desire>=80:

            $ has_seen =  has_seen_scene("pr_maid_sex")

            p "Hey [pr.name]..."
            show pr c neutral with dissolve
            pr "Hm?"
            p "Wanna do something lewd?"
            play music m_sexy
            show pr surprised with dissolve
            if(has_seen==False):
                pr "Wait... right here!?"
                p "I mean... There's not a lot of movement today..."
                p "Maybe we could sneak somewhere and-"
                show pr blush with dissolve
                pr "T-The storage room..."
                pr "T-There's the storage room in the back..."
                pr "We could do that there..."
            else:
                pr "A-again!?"
                p "Yeah, why not?"
                show pr blush with dissolve
                pr "Mhm..."
                pr "I-I think no one will notice us if we do it in the storage room again..."
            pt "Wow."
            pt "It didn't take to much to convince her."
            pt "She must be really horny."
            pr "J-Just... follow me..."
            hide screen DesireUI
            jump pr_maid_sex
        "Have Sex [dStartDis]([pr.desire]/80)[dEnd] [clockEmoji] #dis" if pr.affection>=9 and unlock_desire and pr.desire<80:
            pass  


        ## MAID SEX
        "Put on a vibrator [dStart]([pr.desire]/100)[dEnd] [clockEmoji]" if pr.affection>=9 and unlock_desire and pr.desire>=100 and has_seen_scene('pr_rotor'):

            $ has_seen =  has_seen_scene("pr_rotor_work")

            p "Hey [pr.name]..."
            show pr c neutral with dissolve
            pr "Hm?"
            p "Come closer."
            play music m_sexy
            if(has_seen==False):
                show cut pr_rotor_work_01 with dissolve
                pr "What now?"
                p "Look what I've brought."
                play sound s_clothes
                show cut pr_rotor_work_02 with dissolve
                "You pull out the bullet vibrator."
                pr "W-What!? W-W-Why did you bring this here?"
                p "I want you to put it on your panties."
                pr "W-What!?" with vpunch
                p "Come on, it will be hot!"
                show cut pr_rotor_work_03 with dissolve
                pr "T-That's too risky!"
                p "That's what makes it fun."
                p "Besides, it's almost empty tonight."
                p "So it should be fine, right?"
                p "What do you think?"
                pr "..."
                pr "Give it to me."
                

            else:
                show cut pr_rotor_work_01 with dissolve
                pr "What?"
                p "Look."
                play sound s_clothes
                show cut pr_rotor_work_02 with dissolve
                pr "Wha- Again!?"
                p "Yeah."
                p "Last time was really hot."
                p "Want to do it again?"
                show cut pr_rotor_work_03 with dissolve
                pr "..."
                pr "... Only because it's empty tonight, okay?"
                pr "Give it here."

            hide screen DesireUI
            jump pr_rotor_work
        "Put on a vibrator [dStartDis]([pr.desire]/100)[dEnd] [clockEmoji] #dis" if pr.affection>=9 and unlock_desire and pr.desire<100 and has_seen_scene('pr_rotor'):
            pass  



        "Never mind":
            pt "Actually, I need to do something first."
            show cut pr_cafe_4 with dissolve
            pr "Oh, ok!"
            scene black with dissolve
            hide screen DesireUI
            jump main_map

label pr_choices_park:
    if(unlock_desire and pr.affection>=9):
            show screen DesireUI("pr")
    menu:
        "Spend time with [pr.name] [clockEmoji]":
            $pass_time(1)
            show pr neutral with dissolve
            "You stayed with each other until noon."
            $add_desire("pr",5)
            jump main_map

        ## ASSJOB
        "Ask for an assjob [dStart]([pr.desire]/65)[dEnd] [clockEmoji]" if pr.affection>=9 and unlock_desire and pr.desire>=65:
            p "Hey [pr.name]..."
            show pr c neutral with dissolve
            pr "Hm?"

            $ has_seen =  has_seen_scene("pr_park_assjob")
            if(has_seen==False):
                p "You've got a pretty nice ass, did you know that?"
                play music m_sexy
                show pr blush with dissolve
                pr "O-Oh..!"
                pr "Y-You think so...?"
                p "Of course."
                p "In fact, I wanna try something out."
                show pr surprised with dissolve
                pr "What is it?"
                p "Can you give me an assjob?"
                show pr blush with vpunch
                pr "A-An assjob!?"
                pr "T-that-"
                pr "That's certainly unusual..."
                p "... is that an yes or a no?"
                pr "W-We..."
            else:
                p "Your ass looks amazing."
                show pr c blush with dissolve
                pr "T-Thanks...?"
                pr "..."
                pr "Are you thinking of something lewd again?"
                p "... yeah."
                pr "J-Just..."
            
            pr "F-Follow me then..."


            hide screen DesireUI
            jump pr_park_assjob
        "Ask for an assjob [dStartDis]([pr.desire]/65)[dEnd] [clockEmoji] #dis" if pr.affection>=9 and unlock_desire and pr.desire<65:
            pass  

        "Nevermind":
            pt "Actually, I need to do something first."
            show pr serious with dissolve
            pr "Oh, ok!"
            hide screen DesireUI
            jump main_map

label pr_choices_library:
    if(unlock_desire and pr.affection>=9):
            show screen DesireUI("pr")
    pr "Hi [p.name]!"
    if(will_jd_cockblock()==True):
        pt "Maybe it's best to not do anything naughty while [jd.name] is out there."
    menu:
        "Spend time with [pr.name] [clockEmoji]":
            if(weekday!="sat"):
                "You talked with [pr.name] during your break."
                $add_desire("pr",5)
                show pr surprised with dissolve
                pr "Oh, it's almost time already."
                show pr happy with dissolve
                pr "Time sure flies when you're with someone, right?"
                show pr neutral with dissolve
                pr "We should head back to class!"
                if(got_changed==False):
                    "You got changed quickly and went to class"
                    $got_changed =True
                jump class
            else:
                scene black with dissolve
                "You spend the afternoon with [pr.name]."
                $add_desire("pr",5)
                $pass_time(1)
                jump main_map
        "Ask about the other girls" if (pr.affection>=4 and talk_other_girls_pr==False):
            hide screen DesireUI
            jump pr_other_girls
        "Ask for a handjob  [dStart]([pr.desire]/20)[dEnd] [clockEmoji]" if pr.affection>=9 and unlock_desire and pr.desire>=20 and will_jd_cockblock()==False:
            play music m_sexy
            p "So, [pr.name]..."
            show pr c neutral with dissolve
            pr "Hm?"
            $ has_seen =  has_seen_scene("pr_library_hj")
            if(has_seen==False):
                p "Why don't we do some naughty stuff?"
                show pr surprised with dissolve
                pr "Wait, here!?"
                p "Yeah."
                p "There's no one else around."
                p "It's kinda hot, isn't it?"
                show pr blush with dissolve
                pr "I mean... S-sure..."
            else:
                p "Wanna do some naughty stuff again?"
                show pr surprised with dissolve
                pr "Wait, here!?"
                p "Yeah."
                show pr blush with dissolve
                pr "Well..."
                pr "L-Last time it all worked out..."
                pr "I think we could do it..."

            show pr surprised with dissolve
            pr "S-sit down over there!"
            hide screen DesireUI
            jump pr_library_hj
        "Ask for a handjob  [dStartDis]([pr.desire]/20)[dEnd] [clockEmoji] #dis" if pr.affection>=9 and unlock_desire and pr.desire<=20 and will_jd_cockblock()==False:
            pass
        "Nevermind":
            pt "Actually, I need to do something first."
            show pr serious with dissolve
            pr "Ok!"
            hide screen DesireUI
            jump hallway

label pr_choices_bookstore:
    if(unlock_desire and pr.affection>=9):
            show screen DesireUI("pr")
    menu:
        "Spend time with [pr.name] [clockEmoji]":
            "You spend the morning with [pr.name]."
            $add_desire("pr",5)
            $pass_time(1)
            jump main_map
        "Nevermind":
            pt "Actually, I need to do something first."
            show pr sad with dissolve
            pr "Oh.. ok..."
            hide screen DesireUI
            jump shopping_district

label pr_choices_locker_call:

    scene black with dissolve
    "You text [pr.name] and tell her to meet you in the locker room."

    if(unlock_desire and pr.affection>=9):
            show screen DesireUI("pr")
            
    show bg locker_boy at blurTransform
    show pr uniform c neutral
    with dissolve

    pr "Here I am."
    pr "What is it that you wanted to ask?"

    menu pr_locker_call_menu:
        ## LOCKER SEX
        "Ask about the other girls" if (pr.affection>=4 and talk_other_girls_pr==False):
            hide screen DesireUI
            jump pr_other_girls
        
        "Have Sex [dStart]([pr.desire]/80)[dEnd] [clockEmoji]" if pr.affection>=10 and unlock_desire and pr.desire>=80:
            p "Let's have sex."
            show pr blush with dissolve
            pr "Oh-"
            pr "S-sex..."
            pr "I-"
            play music m_sexy
            show cut pr_locker_sex_prep with dissolve
            pr "I think we can do it..."
            hide screen DesireUI
            if(timeOfDay=="morning"):
                $pass_time(1)
            jump pr_locker_sex
            
        "Have Sex [dStartDis]([pr.desire]/80)[dEnd] [clockEmoji] #dis" if pr.affection>=10 and unlock_desire and pr.desire<80:
            pass

        "Threesome [dStart]([pr.desire]/100)[dEnd] [clockEmoji]" if pr.affection>=10 and unlock_desire and pr.desire>=100 and talk_other_girls_pr==True:
                pt "With who?"

                menu:                

                    #MOLLY
                    "[ot.name] [dStart]{size=19}[heartEmoji]{/size} [ot.desire]/100[dEnd]" if talk_other_girls_ot == True and ot.desire>=100:
                        $ has_seen = has_seen_scene("pr_ot_threesome")
                        p "So..."
                        p "What do you think of a threesome with [ot.name]?"
                        if(has_seen==False):
                            show pr surprised with vpunch
                            pr "A-A t-t-threesome-!?"
                            p "Yeah."
                            show pr blush with dissolve
                            pr "W-with [ot.name]...?"
                            p "Yeah."
                            p "I think it's gonna be fun."
                            show pr neutral with dissolve
                            pr "T-that's not... wrong."
                            show pr blush with dissolve
                            pr "I-I'm just still not used to this kind of thing..."
                            p "Hey, we can try that another time if you don't-"
                            show pr surprised with vpunch
                            pr "N-No, it's not that-!"
                            show pr neutral with dissolve
                            pr "I-I actually wanna try that out..."
                            pr "I'm just a little bit..."
                            show pr blush with dissolve
                            pr "... insecure."
                            p "Hey, don't worry about that."
                            p "I'm sure it's gonna be fun for everyone."
                            pr "I-If you say so..."
                            p "... is that a yes?"
                            show pr happy with dissolve
                            pr "Yes!"
                            p "Okay, then!"
                            p "Let me call [ot.name]..."
                            scene black with dissolve
                        else:
                            show pr surprised with dissolve
                            pr "Oh- A-again?"
                            p "Yeah, why not?"
                            show pr happy with dissolve
                            pr "Okay!"
                            p "Oh, that was fast."
                            show pr blush with dissolve
                            pr "I-I mean... last time it was fun..."
                            p "I thought so too."
                            p "Now, let's call [ot.name]..."
                            show pr happy with dissolve
                            pr "Ok!"
                            scene black with dissolve
                        hide screen DesireUI
                        if(timeOfDay=="morning"):
                            $ pass_time(1)
                        jump pr_ot_threesome
                    "[ot.name] [dStartDis]{size=19}[heartEmoji]{/size} [ot.desire]/100[dEnd] #dis" if talk_other_girls_ot == True and ot.desire<100:
                        pass
                    
                    #AMY
                    "[sp.name] [dStart]{size=19}[heartEmoji]{/size} [sp.desire]/100[dEnd]" if talk_other_girls_sp == True and sp.desire>=100:
                        $ has_seen = has_seen_scene("pr_sp_threesome")
                        p "So..."
                        p "What do you think of a threesome with [sp.name]?"
                        if(has_seen==False):
                            show pr surprised with vpunch
                            pr "A-A t-threesome with [sp.name]-!?"
                            pr "A-Are you sure?"
                            p "Well, yeah."
                            p "I'm sure [sp.name] would be down to it."
                            show pr blush with dissolve
                            pr "..."
                            pr "I think it's fine..."
                            pr "... as long as it's with you."
                            p "You won't regret it."
                            scene black with dissolve
                        else:                            
                            show pr surprised with dissolve
                            pr "Oh- A-again?"
                            p "Yeah."
                            p "Last time was awesome, don't you agree?"
                            show pr blush with dissolve
                            pr "Mhmm..."
                            pr "I can't say it was bad..."
                            scene black with dissolve       
                        hide screen DesireUI
                        if(timeOfDay=="morning"):
                            $ pass_time(1)
                        jump pr_sp_threesome
                    "[sp.name] [dStartDis]{size=19}[heartEmoji]{/size} [sp.desire]/100[dEnd] #dis" if talk_other_girls_sp == True and sp.desire<100:
                        pass

                    #LILY
                    "[sh.name] [dStart]{size=19}[heartEmoji]{/size} [sh.desire]/100[dEnd]" if talk_other_girls_sh == True and sh.desire>=100:
                        $ has_seen = has_seen_scene("pr_sh_threesome")
                        p "So..."
                        p "What do you think of a threesome with [sh.name]?"
                        if(has_seen==False):
                            show pr surprised with vpunch
                            pr "[sh.name]!?"
                            p "Yeah."
                            p "What do you think?"
                            show pr blush with dissolve
                            pr "Well..."
                            pr "If you really want it..."
                            show pr surprised with dissolve
                            pr "But do you think [sh.name] would want it too?"
                            p "Oh, I'm sure of it."
                            p "You'll see."
                            show pr blush with dissolve
                            pr "If you say so..."
                            scene black with dissolve
                        else:                            
                            show pr surprised with dissolve
                            pr "A-again?"
                            p "Yeah, what do you think?"
                            show pr blush with dissolve
                            pr "S-sure..."
                            pr "That would be... good."
                            scene black with dissolve       
                        hide screen DesireUI
                        if(timeOfDay=="morning"):
                            $ pass_time(1)
                        jump pr_sh_threesome
                    "[sh.name] [dStartDis]{size=19}[heartEmoji]{/size} [sh.desire]/100[dEnd] #dis" if talk_other_girls_sh == True and sh.desire<100:
                        pass
                    

                    #ELIZABETH
                    "[oj.name] [dStart]{size=19}[heartEmoji]{/size} [oj.desire]/100[dEnd]" if talk_other_girls_oj == True and oj.desire>=100:
                        $ has_seen = has_seen_scene("pr_oj_threesome")
                        p "So..."
                        p "What do you think of a threesome with [oj.name]?"
                        if(has_seen==False):
                            show pr surprised with vpunch
                            pr "A-A t-threesome with [oj.name]-!?"
                            p "Yeah."
                            p "I think she'd be up for it."
                            show pr blush with dissolve
                            pr "Well- A-are you sure?"
                            pr "Because s-she..."
                            pr "She's a bit intimidating, don't you think?"
                            p "Yeah, she is a little bit."
                            p "But her mask falls off really fast."
                            p "Don't worry about it- deep down you two have a lot more in common."
                            show pr neutral with dissolve
                            pr "R-really?"
                            p "Yeah. You'll see."
                            pr "If you say so..."
                            p "Is that a \"yes\", then?"
                            show pr happy with dissolve
                            pr "Y-Yes."
                            p "Ok then- I'll call her."    
                            scene black with dissolve                                      

                        else:                            
                            show pr surprised with dissolve
                            pr "Oh- A-again?"
                            p "Yeah, why not?"
                            show pr blush with dissolve
                            pr "Well- O-Okay..."
                            p "You don't have to accept if you don't want to."
                            show pr surprised with dissolve
                            pr "N-No, I want to!"
                            show pr neutral with dissolve
                            pr "It's just..."
                            show pr blush with dissolve
                            pr "[oj.name] still intimidates me a little bit."
                            p "That's just how she is."
                            show pr neutral with dissolve
                            pr "Yeah... I know."
                            p "Okay- Let me call her then."  
                            scene black with dissolve       
                        hide screen DesireUI
                        if(timeOfDay=="morning"):
                            $ pass_time(1)
                        jump pr_oj_threesome
                    "[oj.name] [dStartDis]{size=19}[heartEmoji]{/size} [oj.desire]/100[dEnd] #dis" if talk_other_girls_oj == True and oj.desire<100:
                        pass

                    
                    "Never mind":
                        jump pr_locker_call_menu


        "Threesome [dStartDis]([pr.desire]/100)[dEnd] [clockEmoji] #dis" if pr.affection>=10 and unlock_desire and pr.desire<100 and talk_other_girls_pr==True:
            pass

        "Nevermind":
            p "Actually, I need to do something first."
            show pr surprised with dissolve
            pr "Oh."
            show pr serious with dissolve
            pr "O-Ok..."
            hide screen DesireUI
            scene black with dissolve
            scene bg locker_boy with dissolve
            "[pr.name] leaves the locker."
            jump locker_choice_menu
    
label pr_choice_room:
    if(unlock_desire and pr.affection>=9):
        show screen DesireUI("pr")
    play music m_calm_2

    if(pr.desire>=90):
        show pr c horny with dissolve
        pr "So..."
        pr "W-What do you wanna do?"
    else:        
        show pr c neutral with dissolve
        pr "So, what do you wanna do?"

    menu pr_choice_room_menu:

        "Spend the rest of the day with [pr.name] [clockEmoji]" if(timeOfDay=='morning' or timeOfDay=='noon' or timeOfDay=='evening'):
            show pr happy with dissolve
            pr "I'm so happy you're here [heartEmoji]"

            while (timeOfDay != "midnight"):
                $ pass_time(1)
            scene black with dissolve
            "You spend the rest of the day with [pr.name]."
            "At some point, night falls."
            $ pr_current_outfit = "pajama"
            scene bg pr_room_night at blurTransform with dissolve
            show pr pajama c happy with dissolve
            pr "Today was so much fun!"
            $ add_desire("pr",10)
            jump pr_choice_room

        "Sleep with [pr.name] [clockEmoji]" if(timeOfDay=='midnight' or timeOfDay=='night'):
            if(pr.desire>=90):
                show pr surprised with dissolve
                pr "Oh- Just sleep?"
                show pr happy with dissolve
                pr "I'd love that too."
            else:
                show pr happy with dissolve
                "[pr.name] gives off a big smile."
                pr "I'd love that."
            $ add_desire("pr",5)
            jump pr_home_sleep

        "Have Sex [dStart]([pr.desire]/70)[dEnd] [clockEmoji]" if pr.affection>=10 and unlock_desire and pr.desire>=70 and pr_current_outfit!='casual':
            hide screen DesireUI
            if(pr.desire>=90):
                pr "I've been wanting that too..."
            else:
                show pr surprised with dissolve
                pr "Oh- Y-Yes!"
                show pr blush with dissolve
                pr "I- I wanna do it too..."
            
            if(pr_current_outfit=="pajama"):
                jump pr_home_pajama                
            elif(pr_current_outfit=="maid"):
                jump pr_home_maid
            elif(pr_current_outfit=="bikini"):
                jump pr_home_bikini
            else:
                show cut dv_tent_1 with dissolve
                dv "This outfit has no sex scene yet."
                dv "Check back on future updates."
                hide cut with dissolve
                jump pr_choice_room_menu        

        "Have Sex [dStartDis]([pr.desire]/70)[dEnd] [clockEmoji] #dis" if pr.affection>=10 and unlock_desire and pr.desire<90 and pr_current_outfit!='casual':
            pass


        "Play with Bullet Vibrator [dStart]([pr.desire]/90)[dEnd] [clockEmoji]" if pr.affection>=10 and unlock_desire and pr.desire>=90 and has_rotor:
            $ has_seen =  has_seen_scene("pr_rotor")

            p "Hey [pr.name]..."
            show pr c neutral with dissolve
            pr "Hm?"
            
            if(has_seen==False):
                p "I got us a sex toy."
                play music m_sexy
                show pr surprised with vpunch
                pr "Whaaaa-"
                pr "A-A s-sex toy?"
                p "Yeah."
                show item rotor with dissolve
                "You show her the bullet vibrator."
                hide item with dissolve
                show pr horny with dissolve
                pr "Oh- S-So it's a vibrator..."
                p "Yeah."
                p "I can control it with my phone too."
                p "You wanna try it?"
                show pr blush with dissolve
                pr "Well..."
                show pr horny with dissolve
                pr "T-that wouldn't be a bad idea..."
                pr "J-Just let me get ready, okay?"

            else:
                play music m_sexy
                p "I brought the bullet vibrator."
                show pr horny with dissolve
                pr "Oh..."
                p "Wanna play with it?"
                pr "... yes."
                pr "Just let me get ready, okay?"


            hide screen DesireUI
            jump pr_rotor
            

        "Play with Bullet Vibrator [dStartDis]([pr.desire]/90)[dEnd] [clockEmoji] #dis" if pr.affection>=10 and unlock_desire and pr.desire<90 and has_rotor:
            pass


        "Ask her to wear something else [clothesEmoji]":
            p "Hey [pr.name]."
            p "Could you wear something else?"
            show pr neutral with dissolve
            pr "What do you mean?"
            menu:
                "Casual Outfit" if pr_current_outfit!='casual':
                    p "Why don't you wear your usual clothes?"
                    pr "My usual clothes?"
                    pr "Okay..."
                    $ pr_current_outfit = "casual"
                    hide pr with dissolve
                    "[pr.name] goes to change her clothes."
                    show pr f casual neutral with dissolve
                    pr "T-there..."
                    show pr c neutral with dissolve
                    pr "I'm back into my normal clothes."
                    jump pr_choice_room

                "Maid Outfit" if pr_current_outfit!='maid':
                    p "Could you wear your maid uniform?"
                    show pr blush with dissolve
                    pr "My work uniform!?"
                    pr "W-why?"
                    p "Because it's cute."
                    p "And sexy."
                    pr "Well... I think I can..."
                    $ pr_current_outfit = "maid"
                    hide pr with dissolve
                    "[pr.name] goes to change her clothes."
                    show pr f maid blush with dissolve
                    pr "T-there..."
                    show pr c surprised with dissolve
                    pr "What do you think?"
                    p "It's so cute!"
                    show pr blush with dissolve
                    pr "T-Thanks..."
                    jump pr_choice_room
                    
                "Bikini" if pr_current_outfit!='bikini':
                    p "Could you wear your bikini?"
                    show pr blush with dissolve
                    pr "My bikini!?"
                    pr "B-But we're not going swimming..."
                    p "Well, I just find it sexy."
                    p "Can't you just put it on?"
                    pr "Hhmmm... I think I can try it..."
                    $ pr_current_outfit = "bikini"
                    hide pr with dissolve
                    "[pr.name] goes to change her clothes."
                    show pr f bikini blush with dissolve
                    pr "T-there..."
                    show pr c surprised with dissolve
                    pr "What do you think?"
                    p "It's so sexy!"
                    show pr blush with dissolve
                    pr "T-Thanks..."
                    jump pr_choice_room
                "Pajama" if pr_current_outfit!='pajama':
                    p "Could you wear your pajamas?"
                    if(timeOfDay=="night" or timeOfDay=="midnight"):                        
                        pr "Well... I think it's appropriate."
                        pr "Just a second."
                        $ pr_current_outfit = "pajama"
                        hide pr with dissolve
                        "[pr.name] goes to change her clothes."
                        show pr f pajama blush with dissolve
                        pr "T-there..."
                        show pr c neutral with dissolve
                        pr "What do you think?"
                        p "Your pajamas are so cute!"
                        pr "T-Thanks..."
                        jump pr_choice_room
                    else:
                        show pr serious with dissolve
                        pr "It's too early to be using pajamas!"
                        p "Oh- O-okay..."
                        jump pr_choice_room
                "Never mind":
                    jump pr_choice_room_menu




## TEMPLATES 

label pr_empty_scene:
    $sceneAffection = 0

    if(pr.affection==sceneAffection):
        $increase_affection("pr",1)
        $pass_time(1)
        jump main_map
    elif(pr.affection>sceneAffection):
        jump pr_emptyChoice
    else:
        "You weren't really supposed to get here"
    
    jump main_map