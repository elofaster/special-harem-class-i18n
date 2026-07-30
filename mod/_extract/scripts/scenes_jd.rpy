label jd_cockblock_locker:
    stop music
    "You hear someone outside-"
    play music m_funky
    scene cut jd_cockblock with vpunch
    if(renpy.random.random()<0.01):
        jd "STOP RIGHT THERE CRIMINAL SCUM!"
    else:
        jd "STOP RIGHT THERE!"


    scene bg locker_boy at blurTransform 
    show jd uniform c angry at leftish
    
    if(who_cockblock=="pr"):
        show pr uniform c blush at rightish
    if(who_cockblock=="ot"):
        show ot uniform c blush at rightish
    if(who_cockblock=="sp"):
        show sp uniform c surprised at rightish
    if(who_cockblock=="sh"):
        show sh uniform c surprised at rightish
    if(who_cockblock=="oj"):
        show oj uniform c angry at rightish


    with vpunch
    jd "What do you two think you're doing!?"
    
    if(who_cockblock=="pr"):
        show pr surprised with dissolve
        pr "Eh- I-I-I..."
        show pr sad with dissolve
        pr "I-I m-mean-"
        pt "Damn, she got [pr.name] nervous."
        pt "I don't want her to take the blame."
        p "Relax, I told [pr.name] it was okay to come in."
        show jd angry with vpunch
        jd "To the male locker!?"
        p "Yeah, I was just storing a book [pr.name] lent me."
        p "Isn't that right [pr.name]?"
        show pr blush with dissolve
        pr "Y-Yes! J-Just a book!"
        p "Thanks for lending it to me, by the way."
        pr "Oh- Y-Yes!"
        pr "H-Hope you like it!"
        pr "I-I-"
        pr "I'll be going now then!"
        scene black with dissolve
        "[pr.name] leaves the lockers."
        $ pr_got_cockblocked = True
    if(who_cockblock=="ot"):
        ot "Eeeehh-! W-where did you come from?"
        pt "... of course."
        pt "Gotta says something that will convince her nothing lewd was going on here."
        p "Here, [ot.name], here it is."
        "You open up your locker, and grab you phone charger."
        p "Here's the charger."
        show ot surprised with dissolve
        ot "Eh? Charger? But I-"
        p "Yes, {i}since you forgot your charger{/i}, I'm lending you mine."
        show ot blush with dissolve
        ot "Ohh... OOOHH-!"
        show ot happy with dissolve
        ot "Y-Yes, thanks a lot [p.name]!"
        show ot neutral with dissolve
        ot "T-Thanks! I'll be going then!"
        p "Yeah, see you later in class."
        p "Try not to spend all your battery playing games."
        show ot serious with dissolve
        ot "Hey, it's important work! There's this event going on this week..."
        show jd serious with dissolve
        "[jd.name] looks suspiciously at you two"
        jd "..."
        show ot blush with dissolve
        ot "E-Either way, I'll be going then!" with vpunch
        scene black with dissolve
        "[ot.name] leaves the lockers."
        $ ot_got_cockblocked = True
    if(who_cockblock=="sp"):
        show sp neutral with dissolve
        sp "Yo [jd.name]!"
        sp "Come to see [p.name] as well?"
        show jd blush with dissolve
        jd "Wha- O-Of course not!"
        show sp happy with dissolve
        sp "Really? I was sure you also wanted to fuc-"
        p "Talk!" with vpunch
        p "Talk with me, right?"
        pt "Damn it- [sp.name] has no filter!"
        show sp neutral with dissolve
        sp "..."
        show sp surprised with vpunch
        sp "Y-Yes, Talk! That's what I meant!"
        pt "... at least she got it in the end."
        show jd surprised with dissolve
        jd "N-No, I don't have anything to talk with [p.name]!"
        show sp neutral with dissolve
        sp "Huh, so why did you come here in the first place?"
        show jd blush with dissolve
        jd "I-I mean- Aunt [vn.name] told me to keep an eye on him..."
        show sp happy with dissolve
        sp "Wow, even in the lockers? She's crazy hahaha."
        show sp neutral with dissolve
        sp "Either way, 'till later [p.name]!"
        p "Yeah, until later."
        scene black with dissolve
        "[sp.name] leaves the lockers."
        $ sp_got_cockblocked = True
    if(who_cockblock=="sh"):
        show sh sad with dissolve
        sh "Aaah- J-[jd.name]!"
        pt "Damn it- she found us out."
        pt "Gotta play dumb."
        p "Oh, hey [jd.name]."
        jd "Don't you come with \"hey [jd.name]\"!"
        show jd serious with dissolve
        jd "What are you two doing alone in the locker room!?"
        p "Well, we were just finishing up talking before I go in and change."
        "You wink towards [sh.name]."
        show sh surprised with vpunch
        sh "Yeah! We were just chatting!"
        p "After all, I'm the only one who uses this locker, right?"
        p "So there's no harm, right?"
        show jd angry with dissolve
        jd "It does!!!"
        show jd surprised with dissolve
        jd "I-I mean- you could be doing-"
        show jd blush with dissolve
        jd "Y-You know, {i}stuff{/i}..."
        p "What do you mean?"
        show sh neutral with dissolve
        sh "Yeah, what do you mean [jd.name]?"
        show jd surprised with vpunch
        jd "I-I mean- N-Nothing!"
        jd "I-I might have got things wrong."
        show sh happy with dissolve
        sh "Either way, I'll be waiting for you in class [p.name]."
        scene black with dissolve
        "[sh.name] leaves the lockers."
        $ sh_got_cockblocked = True
    if(who_cockblock=="oj"):
        oj "Ummm... None of your business!?"
        "She says without a moment's hesitation."
        pt "Sometimes I forget how cold [oj.name] can be."
        show jd surprised with dissolve
        jd "Eh- I-I mean-"
        jd "G-Girls s-shouldn't be in the male's locker roo-"
        show oj neutral with vpunch
        oj "Oh? So what are {i}you{/i} doing here?"
        show jd blush with dissolve
        jd "I-I mean- Aunt [vn.name] ordered me to keep an eye on [p.name]..."
        show oj angry with dissolve
        oj "*sigh*"
        oj "Uh- this is boring."
        show oj happy with dissolve
        oj "See you later [p.name] [heartEmoji]"
        show oj serious with dissolve
        oj "Hmpf."
        "She gives [jd.name] a cold glance."
        hide oj with dissolve
        show jd surprised with dissolve
        jd "[whisper]S-She's scary..."
        scene black with dissolve
        "[oj.name] leaves the lockers."

        $ oj_got_cockblocked = True

    
    scene bg locker_boy at blurTransform 
    show jd uniform c serious
    with dissolve
    jd "Hm... that's suspicious..."
    jd "But I guess there's no harm done, right?"
    jd "Hm..."
    "She seems to be thinking about the situation."
    show jd angry with dissolve
    jd "You."
    jd "Aunt [vn.name] warned me about you."
    jd "Don't you think you'll ever fool me!"
    jd "If you're hiding something, I'll surely find out!"
    p "Yeah, yeah, not hiding anything."
    p "Mind stepping out now? I need to change into my uniform."
    show jd blush with dissolve
    jd "Ah- Y-Yes, s-sure-!"
    jd "Um... Okay- Go ahead, I'll leave."
    scene black with dissolve
    "[jd.name] leaves the lockers as well."
    pt "... fuck."
    pt "I guess this is how it's gonna be moving forward, huh?"
    pt "Better just change normally."
    play sound s_clothes
    
    if(timeOfDay=="morning"):
        $ pass_time(1)

    $ got_changed = True
    scene black with dissolve
    jump hallway

label jd_cockblock_locker_call:
    
    scene black with dissolve
    if(who_cockblock=="pr"):
        "You text [pr.name] and tell her to meet you in the locker room."
    if(who_cockblock=="ot"):
        "You text [ot.name] and tell her to meet you in the locker room."
    if(who_cockblock=="sp"):
        "You text [sp.name] and tell her to meet you in the locker room."
    if(who_cockblock=="sh"):
        "You text [sh.name] and tell her to meet you in the locker room."
    if(who_cockblock=="oj"):
        "You text [oj.name] and tell her to meet you in the locker room."
    pt "..."
    pt "She's taking a bit too long, isn't she?"
    pt "Let me check back with her-"
    play sound s_phone_vibration
    pt "Oh, it's her."

    if(who_cockblock=="pr"):
        pr "Sorry [p.name]-"
        pr "I tried going there, but [jd.name] stopped me."
        pr "We'll have to do it another time..."
    if(who_cockblock=="ot"):
        ot "Sorry [p.name]-"
        ot "I tried going there, but [jd.name] stopped me."
        ot "We'll have to do it another time..."
    if(who_cockblock=="sp"):
        sp "Sorry [p.name]-"
        sp "I tried going there, but [jd.name] stopped me."
        sp "We'll have to do it another time..."
    if(who_cockblock=="sh"):
        sh "Sorry [p.name]-"
        sh "I tried going there, but [jd.name] stopped me."
        sh "We'll have to do it another time..."
    if(who_cockblock=="oj"):
        oj "Sorry [p.name]-"
        oj "I tried going there, but [jd.name] stopped me."
        oj "We'll have to do it another time..."

    pt "Damn it."
    pt "She just doesn't let it go, does she?"
    pt "... this is going to be a problem."

    $ jd_blocked_call = True

    jump lockers

label jd_cockblock_class:
    show bg at blurTransform
    "As you go sit behind her..."
    play music m_funky
    show jd uniform c angry with vpunch
    jd "I'm the one who's going to sit there!"
    p "Eh!?"
    show jd serious with dissolve
    jd "You'll have to pick somewhere else to sit."
    jd "I'm already sitting here."
    p "Okay..."
    if(who_cockblock=="pr"):
        p "I'll sit behind [ot.name] then..."
    if(who_cockblock=="ot"):
        p "I'll sit behind [sp.name] then..."
    if(who_cockblock=="sp"):
        p "I'll sit behind [sh.name] then..."
    if(who_cockblock=="sh"):
        p "I'll sit behind [oj.name] then..."
    if(who_cockblock=="oj"):
        p "I'll sit behind [pr.name] then..."
    hide jd with dissolve
    "As you go to sit down again..."
    show jd uniform c surprised with vpunch
    jd "I-I changed my mind!"
    show jd angry with dissolve
    jd "Now I'm gonna sit {i}here{/i}!"
    p "Wha-"
    p "Come on- you're doing this on purpose."
    "She just crosses her arms and stares at you."
    jd "I guess you'll have to sit at the back."
    p "*sigh*"
    p "Okay, I'll go to the back."
    hide jd with dissolve
    "Victorious, [jd.name] sits down."
    pt "This is pretty annoying..."
    play music m_calm_1
    scene bg class_day_act2 with dissolve
    jump class_lesson

label jd_cafeteria_talk:
    if(jd.affection<=0):
        scene black with dissolve
        "You approach her."
        p "Hi there, [jd.name]."
        play music m_tense_2
        show bg cafeteria at blurTransform
        show jd uniform f serious
        with dissolve
        "She shoots a cold stare your way."
        p "Hm, [jd.name]?"
        show jd angry with dissolve
        jd "What is it?"
        p "I just wanted to say hello."
        p "Is that a problem?"
        show jd serious with dissolve
        jd "Hmm... maybe."
        pt "This is gonna be harder than I was expecting."
        pt "She really seems to dislike me."
        pt "The question is: can I turn that around?"
        p "So... waiting for [vn.name] again?"
        show jd angry with dissolve
        jd "... yes."
        p "I see..."
        p "So it is just like last time then."
        p "You arrive with her as well, right?"
        show jd serious with dissolve
        jd "Yes, we live close, so she gives me a ride usually."
        p "That's good."
        jd "..."
        p "..."
        "There's a weird silence between you two."
        p "So... you were studying, right?"
        jd "Yes."
        p "How are the classes for you? You kinda dropped in mid-course."
        show jd angry with dissolve
        jd "I still remember most of it from high school."
        jd "So all I need is a refresher."
        p "I see..."
        jd "That's why I was studying here."
        show jd serious with dissolve
        jd "Until you arrived, that is."
        p "Oh."
        p "... Am I bothering you?"
        stop music fadeout 4.0
        show jd blush with dissolve
        jd "..."
        show jd sad with dissolve
        jd "... yes, a little bit."
        pt "Huh, what's with that face?"
        p "I'm sorry then! I'll give you some space."
        show jd serious with dissolve
        jd "Thanks."
        scene black with dissolve
        pt "Well, I really don't wanna bother her."
        pt "Though I didn't feel any aggression from her right now."
        pt "... maybe this is something I can work with?"
        pt "Maybe I should try to find her {i}before{/i} class starts."
        $ increase_affection("jd",1)
        "You and [jd.name] got closer!"
        $ pass_time(1)
        pt "I should be going either way..."
        jump front_gate
    else:
        jump jd_choice_cafeteria

label jd_rooftop_talk:
   
    if(jd.affection<=1):
        "You approach her."
        p "Hey there [jd.name]."
        play music m_funky
        show bg rooftop_day at blurTransform
        show jd casual f surprised 
        with vpunch
        jd "...!"
        "She jumps in place."
        p "Oh, sorry. Did I scare you?"
        show jd blush with dissolve
        jd "I-It's okay, I-I just didn't see you there..."
        pt "Honestly, that's a cute expression."
        play music m_tense_2
        show jd serious with dissolve
        jd "So, what do you want?"
        pt "Straight to the point."
        p "I just noticed you've arrived early, that's all."
        p "I assume [vn.name] is already here as well, right?"
        jd "Yes, we arrived just about now."
        p "I see..."
        p "And you're alone here by yourself because...?"
        show jd angry with vpunch
        jd "Why would you care?"
        pt "There it is. She's closing me off."
        pt "But I'm sure I can push a little bit."
        p "Well, we're classmates, right?"
        p "It's best if we can be friends."
        jd "Aunt [vn.name] specifically told me not to be friends with you."
        p "... just because I'm a guy?"
        show jd serious with dissolve
        jd "Yes!"
        jd "We can't trust you."
        jd "You're not even supposed to be here."
        stop music fadeout 4.0
        p "... {i}we{/i}?"
        p "How about {i}you{/i}, then?"
        play music m_calm_2
        show jd blush with dissolve
        jd "... what about it?"
        p "Did I do anything weird with you?"
        jd "Well, no..."
        jd "But Aunt [vn.name]-"
        p "She's not here right now."
        show jd surprised with dissolve
        jd "...!"
        show jd blush with dissolve
        jd "..."
        show jd serious with dissolve
        jd "...!"
        show jd sad with dissolve
        jd "..."
        "Silence falls between you two one more time."
        pt "..."
        pt "Well, I don't think I can salvage this."
        p "Well, I'll be going then."
        p "I wanted to keep you company, but it seems I'm doing more harm than good."
        p "See you in class, [jd.name]."
        jd "..."
        jd "...okay..."
        $ increase_affection("jd",1)
        "You and [jd.name] got closer!"
        scene black with dissolve
        pt "She seemed... down."
        pt "Was it something I've said?"
        pt "It's not like she wanted my company either way..."
        pt "I have a feeling this awkwardness has to do with [vn.name]."
        pt "Maybe I should try to find [jd.name] outside the school?"
        pt "Hm..."
        pt "Maybe..."
        $ pass_time(1)
        jump hallway
    else:
        jump jd_choice_rooftop

label jd_food_court_talk:
   
    if(jd.affection<=2):
        pt "This might be a good opportunity to talk to her."
        pt "Since we're not in school, she shouldn't worry about [vn.name], right?"
        "You walk towards her."
        p "Oh, hey there [jd.name]!"
        jd "Hm? That voice..."
        play music m_funky
        show bg food_court at blurTransform
        show jd casual f surprised 
        with vpunch
        jd "[p.name]!?"
        show jd angry with dissolve
        jd "What are you doing here!?" with vpunch
        jd "Are you following me!?" with vpunch
        p "N-No, I'm not!"
        p "I was just around the place, and came in to grab a bite."
        p "I was actually surprised to see you here."
        show jd serious with dissolve
        jd "Hhmmmm..."
        "She looks at you suspiciously."
        jd "You promise you're not following me like a creep?"
        p "Of course I'm not!"
        jd "Hmm... I see."
        play music m_calm_2
        p "Either way, how's the weekend?"
        show jd blush with dissolve
        jd "W-w-what!?"
        "She seems surprised all of a sudden."
        p "I asked you: how's the weekend?"
        p "It's nice to have some time off school, right?"
        p "I've done a bunch of stuff today already."
        show jd surprised with dissolve
        jd "W-well..."
        show jd sad with dissolve
        jd "It's... alright."
        pt "There it is again."
        pt "I don't get it. She got sad all of a sudden again."
        pt "Maybe if I keep pushing she's gonna open up?"
        p "So... the food court..."
        p "Have you already got lunch? Because I'm thinking of ordering something myself..."
        jd "I-I've just finished..."
        "She stands there, avoiding eye contact."
        pt "Wait- could she be nervous?"
        p "I see."
        p "Hey, [jd.name]?"
        show jd surprised with dissolve
        jd "Y-yes-!?"
        p "Why are you so nervous?"
        play music m_funky
        show jd blush with vpunch
        jd "N-Nervous!? I-I'm not nervous!"
        "She says that while fidgeting in place."
        p "Well, it looks like it."
        p "Should I leave?"
        stop music fadeout 4.0
        show jd sad with dissolve
        jd "N-no... it's okay..."
        jd "I'm just... No..."
        p "Hm? What is it?"
        play music m_tense_2
        show jd blush with dissolve
        jd "I-I'm not supposed to be talking to boys, okay!?"
        jd "Aunt [vn.name] always says that I should be careful- and don't let my guard down- and..."
        show jd sad with dissolve
        jd "... d-don't let them ever get close."
        pt "Oooooh, now I see what's going on."
        pt "She's shy! And she's nervous around men."
        pt "So when I get her off-guard, she suddenly goes silent."
        pt "Seems like [vn.name] has gotten into her head as well."
        stop music fadeout 4.0
        p "Well, what do {i}you{/i} think about it?"
        show jd blush with dissolve
        jd "M-Me-?"
        jd "W-well..."
        play music m_calm_2
        show jd sad with dissolve
        jd "I-I mean... maybe not {i}all{/i} of them are bad, right?"
        jd "They can't all be bad..."
        p "I hope not."
        p "Do you think I'm bad?"
        show jd serious with dissolve
        jd "Well- I can't tell."
        jd "You're {i}suspicious{/i}, at least."
        jd "You seem nice, but the way you and the other girls in the school talk..."
        jd "There's {i}something{/i} there, I know it!"
        show jd angry with dissolve
        jd "You won't fool me!"
        pt "Oh, there's the [jd.name] that I see in the school."
        p "Well, I don't think there's anything that I could said that would convince you otherwise..."
        show jd serious with dissolve
        jd "Hmpf."
        p "But I can assure you, not all men are bad."
        p "And maybe [vn.name] isn't right about everything."
        show jd sad with dissolve
        jd "Maybe..."
        pt "This might be enough for today."
        pt "I don't wanna push too much."
        p "Well, I'm gonna go get something to eat."
        p "See you back in school, [jd.name]!"
        show jd blush with dissolve
        jd "Oh- O-Ok-!"
        jd "S-See you later then!"
        scene black with dissolve
        "You get something to go, and leave the shopping mall."
        pt "It seems [vn.name] holds a lot of power on [jd.name]."
        pt "She's annoying in school, but her true personality seems to be quite shy."
        pt "She definitely doesn't have a lot experience with guys, that's for sure."
        pt "That's something to keep in mind in the future."
        $ increase_affection("jd",1)
        "You and [jd.name] got closer!"
        $ pass_time(1)
        jump main_map
    else:
        #show bg food_court at blurTransform with dissolve
        #show jd casual f neutral with dissolve
        jump jd_choice_food_court


label jd_sit_beside:
    pt "Let's sit beside [jd.name] this time."

    scene black with dissolve
    


    if(jd.affection==4):
        pt "Seems like she stopped minding wherever I sit."
        pt "This is a good opportunity to chat a little bit."
        show cut jd_sit_idle with dissolve
        "You sit down beside [jd.name]."
        pt "She seems to be focused on what she's reading."
        show cut jd_sit_body with dissolve
        pt "[jd.name] has a pretty cute body, now that I look at it."
        pt "She wears the male uniform, so it's harder to notice."
        pt "But she's pretty cute overall."
        pt "She dresses a bit like a tomboy, but I wonder how she'd look like in more feminine clothing."
        stop music
        show cut jd_sit_annoyed with vpunch
        jd "Hey."
        jd "What are you looking at!?"
        pt "Damn, she noticed me staring."
        pt "But I don't feel like she's mad..."
        p "Well, I just noticed that you're pretty cute, that's all."
        play music m_funky
        show cut jd_sit_blush with dissolve
        jd "E-eh? C-c-c-cute!?"
        "She stutters as she says it."
        jd "Y-Y-You think I'm {i}cute{/i}?"
        p "Yeah, you're pretty cute."
        "She blushes harder."
        show cut jd_sit_annoyed with dissolve
        jd "Y-You're lying!"
        jd "You're just saying this so I go soft on you!"
        p "No, I'm being sincere."
        p "You're cute [jd.name]."
        p "I can't be the first guy to tell you that, right?"
        show cut jd_sit_blush with dissolve
        jd "."
        jd ".."
        jd "..."
        pt "Wait, am I?"
        pt "Wow, she really has {i}no{/i} experience with guys, huh?"
        show cut jd_sit_annoyed with dissolve
        jd "E-Either way, class is about to start!"
        jd "We shouldn't be talking!"
        p "Okay, okay..."
        scene black with dissolve
        pt "I wasn't expecting this reaction from her."
        pt "But I don't feel like she disliked it."
        pt "Could it be that she's opening herself more to me?"
        $ increase_affection("jd",1)
        pt "This is actually pretty good for me."
    else:
        show cut jd_sit_look with dissolve
        jd "Hey [p.name]."
        p "Hi [jd.name]."
        p "Looking good today."
        show cut jd_sit_blush with dissolve
        jd "T-T-T-thanks-!"
        scene black with dissolve

    $ playIfNotPlaying(m_calm_1)

    scene bg class_day_act2_jd with dissolve

    jump class_lesson

label jd_locker_talk:

    stop music fadeout 4.0
    jd "H-Hey [p.name]-!"
    show bg at blurTransform
    show jd casual f blush with dissolve
    jd "I-I want to talk to you..."
    play music m_tense_2
    pt "Wait- [jd.name] wants to talk with me?"
    pt "I wonder what she wants."
    p "Well, sure."
    p "What do you need?"
    jd "I-I've been thinking about some things..."
    show jd surprised with dissolve
    jd "D-Do you mind if we go somewhere more private?"
    show jd sad with dissolve
    jd "I don't want aunt [vn.name] to scold me..."
    p "Well, sure."
    p "We can talk in the lockers if you want to."
    p "Since I'm the only one who goes there."
    pt "Usually, at least..."
    show jd blush with dissolve
    jd "O-Okay-"
    scene black with dissolve
    "You both enter the locker room."
    scene bg locker_boy with dissolve
    p "There."
    show bg at blurTransform
    show jd casual f blush with dissolve
    jd "I-It's still a bit weird..."
    p "What?"
    jd "Just... getting inside the boy's lockers."
    show jd sad with dissolve
    jd "It feels... wrong."
    p "Don't worry, I'm the only one who uses this."
    p "Nobody's gonna come in, you're safe."
    jd "*sigh*"
    jd "Okay..."
    p "So, what did you want to talk about?"
    show jd surprised with dissolve
    jd "I-It's no big deal, really!"
    jd "It's just..."
    stop music
    show jd blush with dissolve
    jd "Y-Y-Y-You're cool."
    p "Well... thanks?"
    show jd surprised with dissolve
    jd "N-No, what I mean is..."
    play music m_calm_2
    show jd sad with dissolve
    jd "Sorry."
    pt "Wait- She's apologizing?"
    jd "I treated you like you were the worst guy ever-"
    jd "Sorry for being so annoying."
    show jd surprised with dissolve
    jd "B-B-B-But Aunt [vn.name] told me you were bad!"
    jd "But you aren't!"
    show jd blush with dissolve
    jd "All this time you've been so friendly to me..."
    jd "And the other girls all say you're so nice!"
    jd "Even miss [t.name] seems to like you too..."
    show jd sad with dissolve
    jd "The only one that says otherwise is aunt [vn.name]..."
    show jd surprised with dissolve
    jd "A-And I think she's wrong!"
    pt "Oh, wow."
    pt "I know [vn.name] has a lot of power over [jd.name]."
    pt "So it must be pretty hard for her to act like this."
    p "Hey, it's okay."
    p "I'm glad you like me in some way."
    p "[vn.name] seems... hard to get along."
    show jd sad with dissolve
    jd "She can be..."
    jd "I don't even know how she would act if she saw us talking like this..."
    show jd surprised with dissolve
    jd "B-But I still want to be friends with you!"
    jd "E-E-E-Even if aunt [vn.name] doesn't like it!"
    show jd angry with dissolve
    jd "It's time I stand up for myself!"
    pt "Somehow I'm glad."
    pt "This seems to be a huge step for her."
    p "So, friends then?"
    stop music fadeout 4.0
    show jd happy with dissolve
    jd "Yes! We can be friends!"
    jd "."
    jd ".."
    jd "..."
    play music m_funky
    show jd blush with vpunch
    jd "I-I-I-I mean, if you want to, of course!"
    jd "I-I-I don't even know if you like me-"
    show jd sad with dissolve
    jd "[whisper]*sigh* Did I mess it up?"
    pt "She starts stuttering when she's nervous."
    pt "That's cute."
    pt "I wonder if I'll see this [jd.name] more often now."
    p "Hey, I'd love to."
    p "Let us all be friends."
    show jd surprised with dissolve
    jd "A-Are you sure?"
    p "Yeah, I'm sure!"
    show jd happy with dissolve
    jd "O-Okay, I'm glad!"
    $ increase_affection("jd",1)
    scene black with dissolve
    "You and [jd.name] leave the locker room."
    scene bg hallway_day at blurTransform with dissolve
    show jd casual c serious with dissolve
    jd "Still... it would be troublesome if aunt [vn.name] saw us together."
    show jd sad with dissolve
    jd "So, sorry if I act too cold with you when she's around."
    p "Hey, no worries."
    p "I understand, I won't take it personally."
    show jd neutral with dissolve
    jd "I'm glad you understand."
    show jd serious with dissolve
    jd "I'll be going now, it's almost time for class, and I still need to change."
    show jd happy with dissolve
    jd "See you in class!"
    scene black with dissolve
    "[jd.name] goes ahead."
    stop music fadeout 4.0
    pt "This is some pretty good news."
    pt "I knew there was something there, [vn.name] really does get in her head."
    pt "But I'm glad we can be friends for now."
    pt "Maybe she'll stop following me around now?"
    pt "I hope so."
    pt "Either way, back to what I was doing."
    if(timeOfDay=="morning"):
        $ pass_time(1)
    play music m_calm_1
    scene bg hallway_day with dissolve
    return

label jd_beach_talk:
    
    scene black with dissolve
    play music m_calm_2
    "While walking around the beach, you notice something."
    if(jd.affection<=6):
        show cut jd_beach_01 with dissolve
        pt "Wait..."
        pt "Is that [jd.name]?"

        if(jd.affection<6):
            pt "It would be troublesome if she saw me here..."
            pt "I should go back."
            scene black with dissolve
            "You decide to go back to town."
            $ pass_time(1)
            jump main_map

        pt "Let's make sure..."
        scene black with dissolve
        "You get closer to the girl."
        show cut jd_beach_02 with dissolve
        pt "Yeah, that's definitely [jd.name]!"
        pt "I wonder what she's doing here by herself."
        pt "She doesn't look particularly excited either."
        pt "Maybe I should talk to her?"
        menu:
            "Talk to her":
                pt "This is another opportunity for us to get closer."
            "Leave her be":
                pt "Hmm, maybe not."
                pt "..."
                pt "The did look lonely though..."
                scene black with dissolve
                "You decide to go back to town."
                $ pass_time(1)
                jump main_map

        "You walk towards [jd.name]."
        p "Hey, [jd.name]!"
        show cut jd_beach_03 with vpunch
        jd "W-wha!?"
        jd "[p.name]!?"
        pt "Oh- looks like I startled her."
        pt "That's cute."
        p "You look surprised."
        jd "W-W-Well... I am."
        jd "[whisper]But how did you-"
        p "Mind if I sit down?"
        jd "Oh- O-O-Okay..!"
        scene black with dissolve
        "You sit down beside [jd.name]."
        play music m_calm_1
        show cut jd_beach_talk_1 with dissolve
        jd "S-So... What brings you here?"
        p "Well, it's Sunday, for starters. And it's hot."
        p "The beach sounded like a good place to be."
        jd "Is that so..."
        p "And you? What are you doing all by yourself at the beach?"
        show cut jd_beach_talk_2 with dissolve
        jd "Well..."
        jd "Aunt [vn.name] invited me to come-"
        play music m_funky
        p "Wait- [vn.name] is here!?" with vpunch
        show cut jd_beach_talk_1 with dissolve
        jd "Hehe, no, she's not."
        jd "It's okay, no need to worry."
        p "Ok then. It would be bad if she saw us talking like this."
        show cut jd_beach_talk_2 with dissolve
        stop music fadeout 4.0
        jd "Yeah..."
        jd "..."
        "She stays silent for a second."
        p "So... she invited you and...?"
        show cut jd_beach_talk_1 with dissolve
        play music m_calm_2
        jd "Oh- S-sorry!"
        jd "She ended up getting stuck in a business meeting of some kind."
        show cut jd_beach_talk_2 with dissolve
        jd "She texted me that just as I finished setting up here."
        jd "It would be a shame to go back home after coming here already, but..."
        jd "I don't know... The beach is not as fun when you're alone."
        p "But you're not alone anymore."
        show cut jd_beach_talk_3 with dissolve
        jd "I guess not! Hehe~"
        pt "Oh, she's smiling!"
        pt "[jd.name] is really cute."
        pt "If it were not for [vn.name], I'm sure we would've gotten along from get to."
        pt "..."
        show cut jd_beach_close with dissolve
        pt "... I guess I can't help it."
        pt "[jd.name]'s body is so hot!"
        pt "Her usual clothes don't really show her chest, but in this bikini..."
        pt "Her breasts look bigger, somehow."
        jd "[p.name]?"
        play music m_funky
        show cut jd_beach_talk_4 with vpunch
        jd "Where are you looking at!!?"
        "She covers herself, embarrassed."
        p "Oops- sorry!"
        p "I didn't mean to stare."
        jd "G-G-Good, because you shouldn't!"
        jd "W-W-We're in public!"
        p "Well, you're right."
        p "I guess you're just too cute to look away."
        jd "Stop calling me cute! I know I'm not-..."
        play music m_calm_2
        show cut jd_beach_talk_5 with dissolve
        jd "I know I'm not all that beautiful..."
        jd "Especially compared to the other girls."
        p "Wait, really? You really think that?"
        p "Because you look amazing to me."
        show cut jd_beach_talk_4 with vpunch
        jd "S-Stop saying that!"
        p "But it's the truth!"
        p "Come on, you look really hot in that bikini."
        p "You should be proud of that."
        show cut jd_beach_talk_5 with dissolve
        jd "Well... it {i}is{/i} my favorite one..."
        p "I can see why."
        jd "..."
        pt "Hmm. Now it's a bit awkward."
        pt "Maybe I should change the subject."
        p "So... wanna go for a swim?"
        show cut jd_beach_talk_3 with dissolve
        jd "Oh- Y-Yes!"
        jd "I'd love to!"
        scene black with dissolve
        "You and [jd.name] get up to head towards the sea."
        show cut jd_beach_stand with dissolve
        jd "It's been a while since I got to swim at the beach..."
        jd "You know how to swim, right?"
        p "Yeah, pretty well actually."
        show cut jd_beach_stand_3 with dissolve
        jd "Hehe, okay~!"
        pt "..."
        pt "I said I wouldn't stare, but..."
        show cut jd_beach_stand_close_1 with dissolve
        pt "Goddamn, does [jd.name] look good in this bikini!"
        pt "It's simple, and not that revealing but..."
        pt "She looks so hot!"
        show cut jd_beach_stand_close_2 with dissolve
        pt "Maybe it's because she's usually all tomboy-like."
        pt "Seeing her feminine form like that..."
        pt "It does get me thinking about {i}certain things{/i}..."
        show cut jd_beach_stand_2 with dissolve
        jd "Y-You're staring again..."
        p "Oh- S-Sorry!"
        show cut jd_beach_stand with dissolve
        jd "Come on- let's get in!"
        play sound s_splash_bg
        scene black with dissolve
        "You two get in the water."
        jd "Come on- I wanna go a little bit further."
        "You stop just as the water reaches your chest."
        play sound s_splash_sm
        play music m_funky
        show cut jd_beach_water_02 with dissolve
        jd "Hehe~ The water is so good!"
        jd "Fwaa... I missed this."
        p "You don't usually go for a swim?"
        show cut jd_beach_water_01 with dissolve
        jd "Well... Aunt [vn.name] doesn't know how to swim."
        p "Oh, really?"
        jd "Yes, really."
        jd "So when we come here, we usually stay on the shallow part."
        jd "And I didn't really had anyone else to come with..."
        show cut jd_beach_water_02 with dissolve
        jd "But now you're here!"
        jd "I'm so happy~"
        $ increase_affection("jd",1)
        pt "I guess she doesn't have many friends..."
        pt "That explains a bit of the awkwardness."
        pt "I'm glad I can be a friend to her."
        scene black with dissolve
        "You and [jd.name] end up up playing in the water for some time."
        "You both have fun and enjoy yourselves."
        "After some time, you go back to the beach."
        play music m_calm_2
        scene bg beach_day at blurTransform
        show jd bikini c happy at rightish
        with dissolve
        jd "Hehe~, that was so fuuuunn~!"
        show jd serious with dissolve
        jd "But I'm getting a bit hungry already..."
        p "Wanna get something to eat? I could grab some snack for the both of us."
        show jd happy with dissolve
        jd "Okay~!"
        pt "Another smile..."
        p "Honestly, I don't think I've ever seen you smile this much."
        show jd surprised with dissolve
        jd "...!"
        jd "Well..."
        show jd sad with dissolve
        jd "..."
        "[jd.name] stays silent for a second."
        p "Wait- Did I say something wrong?"
        show jd blush with dissolve
        jd "N-No! It's just..."
        jd "Well..."
        show jd horny at center with dissolve
        jd "T-There's something that I want to ask..."
        "She gets closer to you."
        jd "Hmm... [p.name]..."
        jd "I-I..."
        jd "What I want to say is...-"
        stop music
        show cut vn_finds_jd
        vn "WHAT ARE YOU TWO DOING!!?" with vpunch
        pt "Wha- [vn.name]!!?"
        jd "Ah- A-A-Aunt!!"
        jd "I-It's not-"
        play music m_tense_2
        scene bg beach_day at blurTransform
        show jd bikini c horny at rightish
        show vn bikini f furious at leftish
        with dissolve
        jd "I-It's not what you think!"
        vn "Oh, but it IS!"
        show vn angry with dissolve
        vn "I saw you two together, you know!?"
        vn "I've been here a while!"
        show jd surprised with dissolve
        jd "Wha-...!"
        p "H-How long you've been watching us!?"
        show vn c furious at center
        show jd f sad at rightish
        with dissolve
        "[vn.name] gets in between you two."
        play sound s_thud
        vn "LONG ENOUGH!" with vpunch
        play sound s_thud
        vn "Get your HANDS out of my NIECE, you PERVERT!" with vpunch
        "She shouts in the middle of the beach."
        "You can feel people staring at you."
        pt "Fuck...!"
        p "Come on, we were just talking!"
        p "I didn't do anything!"
        show vn angry with dissolve
        vn "Oh- but I know how it goes."
        vn "I know what guys like you think when they're \"just talking\"..."
        play sound s_thud
        show vn furious with vpunch
        vn "You see a DEFENSELESS girl, alone by herself, and you can't help but POUNCE on her!"
        "You raise your voice as well."
        play sound s_thud
        p "THAT'S NOT HOW IT IS!" with vpunch
        pt "I can't bow my head to [vn.name] all the time!"
        pt "I mean... sometimes I {i}do{/i} act like a pervert, but..."
        pt "This time I wasn't! It was sincere!"   
        play sound s_thud     
        vn "Don't you DARE use that TONE with me!" with vpunch
        play sound s_thud
        show vn angry
        show jd surprised
        stop music
        p "SO WHAT!? YOU'RE the one who started SHOUTING for NO REASON!!!" with vpunch
        pt "Fuck- That might have come out more aggressive that I expected..."
        show vn furious 
        show jd horny
        with vpunch
        vn "THAT'S IT!!!"
        show vn angry with dissolve
        vn "I knew I shouldn't have trusted [t.name] on this matter."
        vn "You're nothing but trouble, just like I thought!"
        p "Wait-"
        play sound s_thud
        show vn furious 
        show jd surprised
        with vpunch
        vn "YOU'RE EXPELLED!!!"
        stop music
        pt "What!!?"
        pt "Expelled!?"
        pt "Fuck fuck fuck fuck fuck-"
        show cut jd_beach_shout with vpunch
        jd "N-NOOOOOOO!!!!"
        "Before you have time to process, [jd.name] shouts at [vn.name]."
        jd "YOU CAN'T DO THAT, AUNT!!!!" with vpunch
        play music m_tense_2
        vn "[jd.name]!?"
        jd "Y-y-y-you can't expel [p.name] just because of that!!!"
        scene bg beach_day at blurTransform
        show vn bikini c angry at leftish
        show jd bikini c angry at rightish
        with dissolve
        jd "[p.name] didn't do anything wrong! B-B-Because..."
        show jd horny with vpunch
        jd "I'M the one who invited him!"
        show vn surprised with dissolve
        vn "What are you talking about!?"
        pt "[jd.name]..."
        show jd sad with dissolve
        jd "When you said you wouldn't come, I..."
        jd "I felt really lonely..."
        jd "S-So I texted [p.name], and he just happened to be around here..."
        pt "Wait... that's not how it happened-!"
        show jd surprised with dissolve
        jd "So [p.name] did nothing wrong, you see!"
        show jd sad with dissolve
        jd "He's only here because I asked..."
        show vn serious with dissolve
        vn "[jd.name], dear. You don't need to cover for him."
        vn "I've told you so many times."
        show vn angry with dissolve
        vn "Man like him are {i}always{/i} a bunch of perverts."
        vn "No need to lie to protect him-"
        show vn surprised
        show jd angry 
        with vpunch
        jd "I'M NOT LYING!!!"
        "She shouts again."
        pt "But she is..."
        pt "Damn, I got [jd.name] into trouble, now she's lying to cover for me!"
        show jd sad with dissolve
        jd "S-so..."
        jd "H-He did nothing wrong..."
        jd "I-It's unfair to punish him because of me..."
        show vn serious with dissolve
        vn "[jd.name]..."
        vn "Could it be that you're-"
        "She stops herself mid sentence."
        "At this point there's a small crowd forming around you three."
        vn "We can talk about that later."
        vn "Come on, let's go. I'll drop you home."
        jd "Y-Yes Aunt [vn.name]..."
        hide jd with dissolve
        "[jd.name] walks away without making eye contact."
        show vn furious at center with vpunch
        vn "AND YOU!"
        show vn angry with dissolve
        vn "If you did ANYTHING to her, consider yourself expelled."
        p "I told you already!"
        p "We were just hanging out!"
        show vn serious with dissolve
        vn "Hmpf! I'll decide that when I'm finished talking with [jd.name]."
        vn "If she did indeed call you here by her own will..."
        vn "Hm..."
        "[vn.name] has a puzzled look on her face, as if she's still thinking about something."
        show vn angry with vpunch
        vn "I don't want you near my niece anyway!!!"
        scene black with dissolve
        show cut jd_beach_end with dissolve
        "She turns her back to you, and begins walking towards the street."
        "She glares at you with a cold expression."
        pt "Fuck..."
        pt "This is bad..."
        pt "And [jd.name], I bet she's in trouble now."
        pt "I should talk to her later..."
        scene bg beach_day at blurTransform with dissolve
        "As she goes away, the people who were watching keep staring at you."
        "You can hear them whispering their judgment towards you."
        pt "Maybe I shouldn't stay here..."
        scene black with dissolve
        "You decide to go back home."
        $ jd_beach_fight = True







    else:
        show cut jd_beach_01 with dissolve
        pt "[jd.name] is here today too."
        pt "That means [vn.name] is probably around here too..."
        pt "I don't think I can stay here without causing trouble, both for me and for [jd.name]."
        pt "I better go back."
        scene black with dissolve
        "You decide to go back to town."
    
    $ pass_time(1)
    jump main_map

##NSFW

label jd_send_nude_1:

    $ start_replay()
    stop music
    scene black with dissolve
    "Before you fall asleep, your phone rings."
    pt "What could even be at this time?"
    pt "Seems like it's a message from [jd.name]..."
    pt "I wonder what it could be..."
    show cut jd_nude_1 with dissolve
    play music m_sexy
    pause
    pt "Wait- Is this from [jd.name]!?"    
    "Below the picture there's this message:"
    jd "SORRY SORRY SORRY-"
    jd "My phone slipped and it sent the picture by itself-"
    jd "Don't open it, don't open it, don't open it!"
    pt "I guess that's too late."
    jd "Forget that you saw this!"
    pt "... and that's all."
    pt "Weird, but ok."
    pt "It's a bit blurred, but [jd.name] seems to have a very cute body..."
    pt "But why was she holding her phone like this, in her underwear?"
    pt "Could it be..."
    pt "Well, something to think about."
    scene black with dissolve
    "You go back to sleep, now thinking about [jd.name]."
    pause 1
    $ renpy.end_replay()
    $ unlock_scene("jd_send_nude_1")
    $ unlock_achievement("a_jd_nude_1")
    $ unlock_pic("cut jd_nude_1")
    $ increase_affection("jd",1)

    jump awake_from_sleep

label jd_locker_changing:
    pt "I can see someone!"
    
    play music m_sexy

    #DESIRE CHECK, REDO WHEN JD HAS DESIRE
    if(True):
        show cut jd_changing with dissolve
        pt "It's [jd.name]!"
        pt "She's still changing!"
        jd "..."
        pt "She seems embarrassed."
        pt "[jd.name]'s body is actually pretty fit..."

        if(has_pic("pic jd_changing") == False):
            pt "If I'm fast I can take a picture with my phone..."
            pt "Should I take a picture?"
            menu:
                "Yes":
                    $ unlock_pic("pic jd_changing")
                    play sound s_pic
                    scene black
                    show pic jd_changing with pic_flash
                    pause
                    pt "Yes!"
                    pt "I've got a photo of [jd.name]'s body!"
                    pt "It's a shame my angle is so limited..."
                "No":
                    pt "Better not risk it."
            
            scene black with dissolve
            scene bg locker_boy  with dissolve

            pt "Wow, that was great!"
            pt "I need to thank that pervert teacher one of those days."
            pt "I'll just change real quick!"
    else:  
        pass      
        ##MASTURBATION SCENEEEE
    
    jump hallway

label jd_send_nude_2:

    $ start_replay()
    stop music
    scene black with dissolve
    "Before you fall asleep, your phone rings."
    pt "It's a message from [jd.name]!"
    jd "Hey [p.name]..."
    jd "Sorry for what happened in the beach today..."
    jd "I had a lot of fun-"
    jd "Until aunt [vn.name] arrived..."

    "You answer back."
    p "Are you ok?"
    p "You didn't have to lie to cover me up like that, you know?"
    play music m_tense_1
    jd "It's okay. She wouldn't listen to you anyway."
    jd "But that's not a complete lie either..."
    p "What do you mean?"
    jd "I actually wanted to text you back there, when I was alone."
    jd "I just didn't have the courage to do it."
    jd "So..."
    jd "I got really happy when you showed up, even if it was a coincidence."
    jd "Thanks for this morning."
    p "No need to thank me."
    p "I had a lot of fun as well."
    jd "Hm..."
    jd "This might sound weird, but..."
    p "Hm?"
    jd "Since you were looking at me in my bikini earlier..."
    jd "Uuuuhhhh-! I don't know!"
    jd "I don't think I should, but..."
    p "What is it?"
    jd "..."
    "She sends you a picture."
    jd "OMG, I SENT IT."
    jd "OMG OMG OMG"
    jd "THAT'S ALL OK!? GOOD NIGHT!"
    pt "Wait... could this be..."
    "You open the picture."
    

    show cut jd_nude_2 with dissolve
    play music m_sexy
    pause
    pt "Whoa!?"
    pt "[jd.name]'s breasts!"
    pt "What is she thinking!?"
    pt "I thought she would keep her distance because of [vn.name], but..."
    pt "I guess [jd.name] has a horny side to her."
    pt "Fuck- Her boobs are amazing!"
    
    p "Wow [jd.name]! You look amazing!"
    "."
    ".."
    "..."
    pt "She's not answering..."
    pt "Did she actually go to sleep?"
    pt "Or maybe she's too embarrassed to talk about it..."
    scene black with dissolve
    pt "So this means [jd.name]..."
    pt "I should ask her on a date some time."
    pt "But there's [vn.name]..."
    pt "Fuck- This isn't gonna be so simple."
    "..."
    "You go back to sleep, now thinking about [jd.name]."
    pause 1
    $ renpy.end_replay()
    $ unlock_scene("jd_send_nude_2")
    $ unlock_pic("cut jd_nude_2")
    $ increase_affection("jd",1)

    jump awake_from_sleep



##CHOICES

label jd_choice_cafeteria:
    if(unlock_desire and jd.affection>=9):
        show screen DesireUI("jd")
    
    "She seems to be studying."

    if(jd.affection<=5):
        menu:
            "Don't bother her":
                pt "I don't wanna bother her..."
                jump hallway
    else:

        p "Hey [jd.name]!"
        scene bg cafeteria at blurTransform
        show jd uniform f neutral
        with dissolve
        jd "Oh, hey [p.name]!"
        show jd happy with dissolve
        jd "How are you?"

        menu:
            "Spend time with [jd.name] [clockEmoji]":
                
                "You spend some time with [jd.name]."
                scene black with dissolve
                "Before you notice, it's already time to go."
                $ add_desire("jd",5)
                $ pass_time(1)
                scene bg cafeteria at blurTransform
                show jd uniform c serious 
                with dissolve
                jd "Aunt [vn.name] should be getting ready to go right about now."
                jd "I'll go meet her."
                show jd neutral with dissolve
                jd "See you."
                p "See ya!"
                hide jd with dissolve
                p "I must be going too."
                jump front_gate
            "Never mind":
                p "Actually, I need to do something first."
                show jd neutral with dissolve
                jd "Okay?"
                hide screen DesireUI
                jump hallway

label jd_choice_rooftop:
    if(unlock_desire and jd.affection>=9):
        show screen DesireUI("jd")

    "She seems to be looking at her phone."

    if(jd.affection<=5):
        menu:
            "Don't bother her":
                pt "I don't wanna bother her..."
                jump hallway
    else:

        p "Hey [jd.name]!"
        scene bg rooftop_day at blurTransform
        show jd casual f neutral
        with dissolve
        jd "Oh, hi [p.name]!"
        show jd happy with dissolve
        jd "Good morning!"

        menu:
            "Spend time with [jd.name] [clockEmoji]":
                "You spend some time with [jd.name]."
                scene black with dissolve
                "Before you notice, it's already time for class."
                $ add_desire("jd",5)
                $ pass_time(1)
                scene bg rooftop_day at blurTransform
                show jd casual c serious 
                with dissolve
                jd "Class should be starting just about now."
                jd "I'll go and change."
                show jd neutral with dissolve
                jd "See you in class."
                hide jd with dissolve
                p "I should be going too."
                jump hallway
            "Never mind":
                p "Actually, I need to do something first."
                show jd neutral with dissolve
                jd "Okay?"
                hide screen DesireUI
                jump hallway

label jd_choice_food_court:
    if(unlock_desire and jd.affection>=9):
        show screen DesireUI("jd")


    
    if(jd.affection<=5):
        menu:
            "Don't bother her":
                pt "I don't wanna bother her..."
                jump shopping_mall
    
    else:

        p "Hey [jd.name]!"
        scene bg food_court at blurTransform
        show jd casual f blush
        with dissolve
        jd "Oh, hi [p.name]!"
        show jd happy with dissolve
        jd "Good to see you here!"


        menu:
            "Spend time with [jd.name] [clockEmoji]":
                "You spend some time with [jd.name]."
                scene black with dissolve
                "Before you notice, it's already time to go."
                $ pass_time(1)
                $ add_desire("jd",5)
                scene bg food_court at blurTransform
                show jd casual c blush 
                with dissolve
                jd "It's about time for me to go..."
                show jd happy with dissolve
                jd "See you later!"
                hide jd with dissolve
                p "I should be going too."
                jump main_map
            "Never mind":
                p "Actually, I need to do something first."
                show jd neutral with dissolve
                jd "Okay?"
                hide screen DesireUI
                jump shopping_mall