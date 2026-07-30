####################################################
#                CHARISMA QUEST LINE
####################################################

label unlock_alley:
    stop music
    scene black with dissolve
    "You tried a different route today."
    scene bg alley_day with dissolve
    pt "There are some pretty shady alleyways in this town..."
    pt "There's people moving about here and there, but it still gives me a creepy vibe."
    pt "I wonder what even happens here at midnight."
    pt "Well, there's no use to keep standing around here."
    pt "I'll go back to town."
    $ renpy.notify("You can now go to the Alleyway!")
    $ unlock_alley = True
    jump main_map

label unlock_diviner:
    stop music fadeout 4.0
    scene black with dissolve
    pt "Fuck, it's this late already?"
    pt "Guess I'll take a bus home."
    "You walk around until you find a bus stop."
    scene bg town_midnight with dissolve
    pt "Guess I'll need to wait."
    pt "There's not a single soul here."
    pt "And the next bus should arrive..."
    "You look at the notice board"
    "THE BUS WILL STOP RUNNING AT 23:00 TODAY ONLY. SORRY FOR THE INCONVENIENCE."
    pt "Great, I'm screwed."
    pt "Fuck."
    pt "Actually, I'm not that far from home, if you think about it."
    pt "I might be able to make it on foot."
    pt "The city should be mostly safe, even at such hours."
    pt "... I hope, at least."
    scene black with dissolve
    "You start walking home."
    pt "That creepy alleyway should be just around the corner..."
    pt "I'll be careful around ther-"
    play music m_sexy
    show cut dv_meet_1 with dissolve
    "As you pass the alleyway, you see a figure at the distance."
    pt "Wait, is that a woman!?"
    pt "And dressed like that, at this hours?"
    pt "Why would she be in a creepy place like this?"
    show cut dv_meet_2 with dissolve
    "You follow her a bit closer."
    pt "Fuck, she's got an amazing body."
    pt "Where the hell does she even get those clothes? Where did she came from?"
    pt "Well, I shouldn't keep following her, I don't want to look like a creep."
    stop music
    dv_u "Do not worry, for I will not judge you that way."
    pt "Wait, what!?"
    play music m_tense_2
    show cut dv_meet_3 with dissolve
    dv_u "And I'm not offended by your comment on my body, it is the truth after all."
    pt "What is she talking about, can she read my mind!?"
    p "Hey, I-"
    dv_u "I know. You were just passing though, going home on foot."
    dv_u "Yet what you didn't know is that our encounter was already fated to happen."
    p "How do you know all of this!?"
    dv "I am The Diviner. It is my gift to be aware of things that have passed, are passing, or are about to pass."
    dv "Our encounter here is merely one of those things."
    dv "Yet I would prefer to continue our conversation somewhere more comfortable."
    dv "Would you be willing to follow me to my humble tent?"
    p "Well, ok, but-"
    dv "I knew you would agree. Come, we're not far."
    scene black with dissolve
    "You both take a sharp turn, and suddenly you notice a purple tent in the shadows of the alleyway."
    dv "Come."
    "You enter the tent though the purple curtains."
    show cut dv_tent_1 with dissolve
    dv "It is safe here, if that is what you wish to know."
    dv "It may be merely a humble tent, but in here everything shall be revealed in due time."
    dv "Come, sit down. You certainly have questions."
    "You sit down at a small chair across the table from her."
    show cut dv_tent_2 with dissolve
    dv "So, of what would you wish to know?"
    $ dialogue_questions = ["whoareyou","whatyoudoing"]
    menu dv_meet_questions:
        "Who are you?" if "whoareyou" in dialogue_questions:
            p "Who exactly are you?"
            dv "As I told you before, I am the Diviner."
            dv "I am blessed with the gift of clairvoyance, and as such I am aware of things no ordinary person is."
            p "So, like... magic and junk?"
            p "You can straight up see the future and read people's minds?"
            dv "Not exactly, but you wouldn't understand even if I elaborate further."
            dv "For now all you need to know is that I have the means to help you accomplish what you need."
            $dialogue_questions.remove("whoareyou")
            jump dv_meet_questions
        "What do you do here?" if "whatyoudoing" in dialogue_questions:
            p "So what exactly do you do here?"
            dv "I help the helpless, so to say."
            dv "I provide personal readings for the ones who need them, and advise them on their actions."
            dv "I can show you the path, yet if you follow it or not it is up to you."
            $dialogue_questions.remove("whatyoudoing")
            jump dv_meet_questions
    dv "Would you agree to a demonstration?"
    p "What do you mean?"
    dv "Lend me your hand and I'll provide you a personal reading, that's all."
    menu:
        "Lend her your hand":
            "She takes your hand, and reads your palm."
    dv "I see..."
    dv "You are indeed in a situation for which you are still not prepared."
    dv "You lack the Charisma to do what you need to do."
    dv "For you are tasked to romance women, but your confidence is lacking."
    dv "Yet you were already at the cusp of realizing that. All I can do is lend you the final push."
    p "What does that mean?"
    dv "I'll try to put it into words you can understand."
    dv "You are already good looking, and women would notice you more if you behaved more confidently."
    p "So all I'm lacking is confidence?"
    dv "For the moment, yes. Yet confidence alone won't accomplish more than getting noticed."
    dv "My function was to inform you of that, and with this knowledge you will be able to grow by yourself."
    p "That... helps somehow."
    play sound s_btn_start
    $ p.cha = 1
    "Charisma Score set to 1!"
    dv "And that is all I needed to tell you today."
    dv "You should go, it may be troublesome for you if you stay until too late."
    p "Hm... ok..."
    p "Do I pay you or what?"
    dv "There's no need for payment. Setting you on your path is part of my duties, and as such I won't charge you."
    dv "However, there is more I have to say to you."
    dv "You should come here again tomorrow."
    dv "For it is then that I'll truly help you with the task of bettering yourself."
    dv "I'll still be here every day, so if you need any other sort of reading I am at your disposal."
    dv "But, for now, go."
    p "Well... thanks? I'll see you later then."
    dv "You sure will."
    stop music fadeout 4.0
    scene black with dissolve
    "You leave the alleyway and head home."
    pt "What did she mean by all that?"
    pt "And is she really psychic or is she playing a trick on me?"
    pt "I don't know... there's something weird there."
    pt "But..."
    pt "So I kinda already have everything I need?"
    pt "I remember [t.name] saying I'm good looking too..."
    pt "I can try to act more confident. I guess."
    $ renpy.notify("The higher your charisma, the more scenes will be unlocked with side-girls")
    pt "Either way, it's already too late."
    pt "I'll get home and just sleep."

    #$went_dv = True
    $ unlock_diviner = True
    $ renpy.notify("You can now meet the Diviner at midnight in the Alleyway!")
    jump go_to_sleep

label dv_tent_reading:
    dv "Take a seat."
    scene cut dv_tent_2 with dissolve
    dv "What is the purpose of tonight's reading?"
    menu dv_reading:
        "About me":
            if(p.cha==1):
                dv "You have grown more confident, and as a result more women are noticing you."
                "Your Charisma Score is [p.cha]"
                dv "You still don't seem to have what is needed to talk to them."
                if(went_dv==True):
                    dv "You should come back next week for me to help you further."
            if(p.cha==2):
                dv "You now have more experience, and look apart from the crowd."
                "Your Charisma Score is [p.cha]"
                dv "You are getting more confident. You might be able to get closer to more women."
                if(went_dv==True):
                    dv "You should come back next week for me to help you further."
            if(p.cha==3):
                dv "You now have a healthy body and distinct style."
                "Your Charisma Score is [p.cha]"
                dv "You should already be able to have intercourse with some willing woman around town."
                if(went_dv==True):
                    dv "You should come back next week for me to help you further."
            if(p.cha==4):
                if(act_1):
                    dv "This is as far as you can go with your Charisma for the moment."
                    "Your Charisma Score is [p.cha]"
                    dv "Come back here after you've witness a major change in your life."
                    dv "A second act, so to say."
                else:
                    dv "You still need to broaden your horizons."
                    "Your Charisma Score is [p.cha]"
                    dv "Try visiting somewhere new, where you can try new things."
            if(p.cha==5):
                    dv "Congratulations, your Charisma is maximum."
                    dv "You have everything you need."
            jump dv_reading
        "About someone else":
            dv "Interesting. So who's fate should I attempt to read?"
            menu dv_reading_someone:
                "[pr.name]" if pr.affection>=0 and reading_pr==False:
                    dv "I see..."
                    dv "I'll start my reading now..."
                    scene black with dissolve
                    dv "Hmm... I feel a glimpse her past... her present... her future..."
                    scene cut dv_tent_2 with dissolve
                    dv "I have a reading."
                    dv "The one called [pr.name]..."
                    $reading = renpy.random.choice(pr_reading)
                    dv "[reading]"
                    dv "... that is all."
                    p "Well, thanks. That should help."
                    $reading_pr = True
                    jump dv_reading_someone
                "[ot.name]" if ot.affection>=0 and reading_ot==False:
                    dv "I see..."
                    dv "I'll start my reading now..."
                    scene black with dissolve
                    dv "Hmm... I feel a glimpse her past... her present... her future..."
                    scene cut dv_tent_2 with dissolve
                    dv "I have a reading."
                    dv "The one called [ot.name]..."
                    $reading = renpy.random.choice(ot_reading)
                    dv "[reading]"
                    dv "... that is all."
                    p "Well, thanks. That should help."
                    $reading_ot = True
                    jump dv_reading_someone
                "[sp.name]" if sp.affection>=0 and reading_sp==False:
                    dv "I see..."
                    dv "I'll start my reading now..."
                    scene black with dissolve
                    dv "Hmm... I feel a glimpse her past... her present... her future..."
                    scene cut dv_tent_2 with dissolve
                    dv "I have a reading."
                    dv "The one called [sp.name]..."
                    $reading = renpy.random.choice(sp_reading)
                    dv "[reading]"
                    dv "... that is all."
                    p "Well, thanks. That should help."
                    $reading_sp = True
                    jump dv_reading_someone
                "[sh.name]" if sh.affection>=0 and reading_sh==False:
                    dv "I see..."
                    dv "I'll start my reading now..."
                    scene black with dissolve
                    dv "Hmm... I feel a glimpse her past... her present... her future..."
                    scene cut dv_tent_2 with dissolve
                    dv "I have a reading."
                    dv "The one called [sh.name]..."
                    $reading = renpy.random.choice(sh_reading)
                    dv "[reading]"
                    dv "... that is all."
                    p "Well, thanks. That should help."
                    $reading_sh = True
                    jump dv_reading_someone
                "[oj.name]" if oj.affection>=0 and reading_oj==False:
                    dv "I see..."
                    dv "I'll start my reading now..."
                    scene black with dissolve
                    dv "Hmm... I feel a glimpse her past... her present... her future..."
                    scene cut dv_tent_2 with dissolve
                    dv "I have a reading."
                    dv "The one called [oj.name]..."
                    $reading = renpy.random.choice(oj_reading)
                    dv "[reading]"
                    dv "... that is all."
                    p "Well, thanks. That should help."
                    $reading_oj = True
                    jump dv_reading_someone
                "Nevermind":
                    dv "I see."
                    jump dv_reading
        "I changed my mind":
            dv "Understandable."
            scene cut dv_tent_1 with dissolve
            jump diviner_prep_reading
            jump main_map

label dv_charisma_1_to_2:
    dv "I've been expecting you."
    dv "Have you had time to test your newfound confidence?"
    menu:
        "Yes":
            p "Yea, some girls started noticing me in the pool and the beach."
            dv "I'm sure you've noticed some girls in places you haven't before."
        "No":
            p "No, actually."
            dv "Oh, that's unfortunate."
            dv "Maybe you should try going somewhere women tend to go with few clothes."
            p "W-what does that mean?"
            dv "Don't worry, you will find out in due time."
    dv "Either way, please take a seat."
    scene cut dv_tent_2 with dissolve
    dv "Now that you're more comfortable with your current charisma, you can try improving on it."
    p "Ok, and how would I do that?"
    dv "More important than having confidence, is having some way to stand out."
    dv "You are indeed good looking, but the way you express yourself is still too bland."
    p "So I should buy some clothes or something?"
    dv "Precisely!"
    dv "In fact, I foresee you doing just that."
    p "Well, there's the clothing store in the shopping district..."
    dv "I see you're already on the path."
    dv "A suggestion for you, alas:"
    dv "You will find yourself more involved should you go to the store during the night."
    p "So... go to the store, buy clothes at night. This will help me out?"
    dv "Indeed."
    dv "And once you've done that, be sure to return once you're ready to move on again."
    dv "That is all. You may now go."
    p "Oh, ok. See you later then."
    scene black with dissolve
    "You get out of the tent."
    pt "Well... Turns out I already needed new clothes anyway."
    pt "But why should I go at night? Does she know about something I don't?"
    pt "Either way, it's late. I should go back home."
    $q_charisma_1_to_2 = True
    jump main_map

label clothing_store_charisma_1_to_2:
    stop music fadeout 1
    scene bg clothing_store with dissolve
    pt "So... here I am in the store."
    pt "The Diviner didn't say anything more, right?"
    pt "Well... maybe I should ask the clerk for help."
    play music m_calm_2
    "You approach the store clerk and she notices you."
    show cut r_store_clerk_1 with dissolve 
    storegirl "Good evening! Do you need assistance?"
    pt "Oh, she's actually pretty."
    pt "I don't know why I never noticed that before."
    p "Hm, yes, I'm looking for some new clothes but I'm not sure what to buy."
    storegirl "Don't worry, I'm sure we will find what's best for you!"
    storegirl "So, what's the occasion?"
    p "I actually need something nice to wear from day to day."
    p "I was told I'm too bland."
    show cut r_store_clerk_2 with dissolve 
    storegirl "Don't worry! Everyone has their own style, and I'm sure we can find something to you liking!"
    show cut r_store_clerk_1 with dissolve 
    storegirl "So, you're looking for something stylish, but that you can use for work as well, right?"
    p "Y-yes, that would do."
    show cut r_store_clerk_2 with dissolve 
    storegirl "We have these shirts that I think will look great on you!"
    storegirl "It's got a nice fit, so you can use either with some jeans for a more casual look, or with some other pants for a more refined look."
    storegirl "Why don't you try them out?"
    p "Oh, these look nice!"
    p "I'll do."
    scene black with dissolve
    "You try the clothes on."
    pt "I actually look really good in this!"
    pt "I can tell this is gonna be worth it."
    "You get out of the dressing room and go back to the clerk."
    show cut r_store_clerk_1 with dissolve 
    storegirl "So, did you like it?"
    p "It looks really good! And the fit is very comfortable too."
    show cut r_store_clerk_2 with dissolve 
    storegirl "That's great."
    show cut r_store_clerk_3 with dissolve
    storegirl "Though, if you're wearing this shirt you might want to wear those as well..."
    show cut r_store_clerk_1 with dissolve 
    storegirl "Would you mind if I suggest you some more clothes?"
    p "Not at all! That would actually be of great help!"
    show cut r_store_clerk_2 with dissolve 
    storegirl "Ok, so why don't you try these as well?"
    scene black with dissolve
    "You try clothes after clothes, you like some and dislike some."
    "In the end the clerk helps you out with everything you need."
    "You spend the night trying out new clothes."
    show cut r_store_clerk_1 with dissolve 
    storegirl "That will be all, then?"
    p "Y-yes!"
    pt "Looks like I ended up buying an entire wardrobe."
    pt "My bank account is not happy."
    p "Let me get my wallet."
    scene black with dissolve
    "By the time you are done, the store is basically empty."
    show cut r_store_clerk_1 with dissolve 
    p "And that's it!"
    p "Sorry for keeping you here so late at night, I'm sure it's already past your closing hours."
    show cut r_store_clerk_2 with dissolve 
    storegirl "Don't worry about that! It was surely worth it!"
    storegirl "And you do look really good in those clothes, so that's a bit of a bonus."
    storegirl "In fact... Since it's just the two of us here..."
    play music m_sexy
    show cut r_store_clerk_4 with dissolve 
    storegirl "Would you want to help me with overtime?"
    pt "Wait, is she hitting on me?"
    pt "That Charisma thing is really something!"
    $p.cha = 2
    $q_charisma_1_to_2 = False
    $went_dv = True
    play sound s_btn_start
    "Your Charisma Score is now 2!"
    pt "Still, is she thinking of what I'm thinking?"
    menu:
        "'Help' her":
            p "I'm here for whatever you need."
            storegirl "Follow me then."
            jump r_store_sex
        "Refuse":
            play music m_calm_2
            p "Sorry, I can't."
            p "I should be home already."
            show cut r_store_clerk_3 with dissolve 
            storegirl "Hm, I see."
            show cut r_store_clerk_1 with dissolve 
            storegirl "See you next time then!"
            scene black with dissolve
            "You get out of the store."
            $pass_time(1)
            jump main_map

label dv_charisma_2_to_3:
    dv "It seems you really are working on your Charisma."
    dv "Are you having more pleasurable experiences now?"
    p "That sure is a way of putting it..."
    dv "Wonderful."
    dv "Please take a seat."
    scene cut dv_tent_2 with dissolve
    dv "Now that both your confidence and your style is in order, it is time to work on your body."
    p "Well, I don't think I really need to lose weight..."
    dv "It is not a matter of weight, it is a matter of health."
    dv "Practicing any form of exercise is essential for both your body and mind."
    dv "And that will be beneficial to you in a myriad of ways."
    p "So should I go to a gym or something?"
    dv "That is an option, yes."
    dv "I believe you can find some place like that by yourself."
    p "Well, it's not too much trouble to look for something on the internet."
    dv "Very well then."
    dv "However, I must tell you:"
    dv "This is not something you will be able to accomplish in a single day."
    dv "You will need to train for some time before you see the results."
    dv "And after you see them, only then we will be able to proceed."
    p "But wait... it might take months before I start building some muscle!"
    dv "I wasn't referring to this type of result."
    p "What? So what is it?"
    dv "You will see when the time comes."
    dv "That is all for tonight. You may now go."
    p "Well... ok. I'll be off then."
    scene black with dissolve
    stop music fadeout 4.0
    "You get out of the tent."
    pt "So... I think a gym is the better option, right?"
    pt "That way I can just go whenever I find the time."
    pt "Tomorrow I'll look for some cheap gym near my apartment."
    $q_charisma_2_to_3 = True
    jump main_map

label my_room_charisma_2_to_3:
    pt "So, now that I'm awake."
    pt "Let me check if there's any cheap gyms near me."
    show black with dissolve
    "You go to your computer and look it up."
    hide black with dissolve
    pt "Hey, there's one really close to here."
    pt "And the subscription fee is also really cheap..."
    pt "Might be worth my time."
    pt "It says here I can just pay online and use the gym whenever I want."
    pt "Well, it's decided then!"
    show black with dissolve
    $unlock_gym = True
    $renpy.notify("You can now access the Gym from your map!")
    "You get a gym subscription."
    pt "I should check it out whenever I find some time."
    jump my_room

label gym_first_charisma_2_to_3:
    stop music
    "You enter the gym."
    play music m_calm_2
    pt "Hm... so this is the gym..."
    pt "It's a bit more beat up then I expected."
    pt "But their machines seems to be in order, at least."
    pt "Not a lot of people though."
    pt "Well... there's no two ways about it."
    pt "I gotta start training."
    show black with dissolve
    "While training, you notice one other girl in the running machine."
    image cut r_gym_running = Movie(play="cut r_gym_running.webm")
    show cut r_gym_running with dissolve
    pt "Wow, she's got a great ass!"
    pt "At least training here I'm able to check those hot girls in tight pants."
    pt "I can't stare too much though, I don't want to look like a creep."
    pt "But such a tight ass!"
    hide cut with dissolve
    "You finish your training for the day."
    hide black with dissolve
    pt "Oof... I really hope this gets easier with time, because I'm beat."
    pt "But it was fun in a way."
    pt "Gotta pick my stuff and get home..."
    show r gym_girl_1 with dissolve
    hide r gym_girl_1 with dissolve
    pt "Wait..."
    pt "That girl from before..."
    pt "Was she checking me out?"
    "You look at her direction."    
    show bg at blurTransform
    show r gym_girl_1 with dissolve
    pt "Yeah, she's definitely looking at me!"
    pt "Well... I think I can acknowledge her, right?"
    menu:
        "Nod politely":
            "You give a subtle nod in her direction, and your eyes meet for a second."    
    "She returns the nod and quickly looks away."
    hide r with dissolve
    pt "Well... that was something, right?"
    pt "Maybe I can get close to her next time I'm here to train."
    scene black with dissolve
    "You pick your stuff and return to town."
    pt "I wasn't even trying to get her attention, I was just doing my stuff."
    pt "Guess this Charisma thing really works, huh?"
    $pass_time(1)
    $went_gym = True
    jump main_map

label gym_second_charisma_2_to_3:
    stop music
    "You enter the gym."
    play music m_calm_2
    pt "Time to train again!"
    pt "Let's see if I can get the hang of this."
    show black with dissolve
    "You go to the machines and start training."
    "While you're doing the exercises, you notice the girl from before."
    image cut r_gym_stretching = Movie(play="cut r_gym_stretching.webm")
    show cut r_gym_stretching with dissolve
    pt "Oh, she's here today too."
    pt "She seems to be doing some stretches..."
    pt "Can't complain though..."
    pt "She's quite fit!"
    hide cut with dissolve
    "You finish your training for the day."
    hide black with dissolve
    pt "Uhf... Uhf..."
    pt "Today was... not all that easier."
    pt "I guess I'll be struggling for some time still, huh?"    
    show r gym_girl_2 with dissolve
    hide r with dissolve
    "You get the feeling that someone is watching you."    
    show bg at blurTransform
    show r gym_girl_2 with dissolve
    pt "Oh, she's looking at me again!"
    gymgirl "Finishing up already?"
    pt "She's starting conversation! This might go somewhere!"
    p "Yeah, I guess I'm at my limit haha."
    p "I'm still trying to get the hang of it."
    gymgirl "Hey, as long as you keep coming back, you're good."
    gymgirl "The most important thing at the beginning is to form a routine."
    p "That's what I've heard."
    gymgirl "Yep!"
    "As she says this, she waves a subtle goodbye."
    gymgirl "See you later!"
    hide r with dissolve
    "She goes back to her training."
    pt "Huh, she's the one starting conversation?"
    pt "That's... quite refreshing, really."    
    scene black with dissolve
    pt "I guess it's clear she's interested in me."
    pt "Gotta do something about this next time."
    "You go back to town."
    $pass_time(1)
    $went_gym = True
    jump main_map

label gym_third_charisma_2_to_3:
    stop music
    "You enter the gym."
    play music m_calm_2
    pt "Here we go again."
    "You notice that the gym is almost empty."
    pt "Huh, I guess people are taking it easy today."
    pt "Oh, the girl from before is still here."
    image cut r_gym_practicing = Movie(play="cut r_gym_practicing.webm")
    show cut r_gym_practicing with dissolve
    pt "She seems to be practicing some kinda dance, or whatever."
    pt "Not gonna lie, I could stare all day."
    pt "..."
    pt "But I still need to train, unfortunately."
    pt "If I'm fast I can take a picture with my phone..."
    pt "Should I take a picture?"
    menu:
        "Yes":
            $unlock_pic("pic other_gym_girl")
            play sound s_pic
            scene black
            show pic other_gym_girl with pic_flash
            pause
            pt "Yes!"
            pt "I've got a photo of her ass!"
            pt "Now, back to training..."
        "No":
            pt "Better not risk it."
    scene black with dissolve
    "You do your training for the day."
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
        
    pt "I'm starting to get used to it."
    show bg at blurTransform
    show r gym_girl_1 with dissolve
    pt "Seems like that girl is taking a break too."
    menu:
        "Talk to her":
            p "Taking a break?"
    show r gym_girl_2 with dissolve
    gymgirl "Yep. Taking it lightly today."
    gymgirl "Seems I end up taking it easy when there's less people around."
    "You look around the gym."
    pt "Oh yeah, there's way less people here today."
    pt "Wait... it's just us two in the whole gym!?"
    p "It seems it's just us right now."
    show r gym_girl_3 with dissolve
    gymgirl "I'm not complaining."
    "She looks at you with a flirty expression."
    pt "I know where this is going."
    show r gym_girl_talk with dissolve
    gymgirl "Actually, there's something that I want to practice, but I need a partner to help me."
    "She comes closer to you."
    p "Well, what is it?"
    play music m_sexy
    gymgirl "Anal sex."
    pt "Fuck! She's bolder than I expected!"
    pt "She's asking for sex and I barely had to do a thing."
    pt "Is this the results the Diviner talked about?"
    $q_charisma_2_to_3 = False
    $went_gym = True
    $p.cha +=1
    play sound s_btn_start
    "Your Charisma Score is now 3!"
    pt "Now, back to the task at hand..."
    menu:
        "'Help' her":
            p "I think I can help you with that."
            gymgirl "Hihi, I though so."
            gymgirl "Turns out I have the keys to the back room..."
            gymgirl "Follow me."
            jump r_gym_sex
        "Refuse":
            p "I don't think it's the best time right now."
            p "Maybe another time."
            gymgirl "Well, it's your call."
            gymgirl "If you wanna try it just let me know."
            scene black with dissolve
            pt "Well, even without sex this is already a win."
            "You pick up your stuff and go back to town."
            $pass_time(1)    
            jump main_map

label dv_charisma_3_to_4:
    dv "Greetings."
    dv "I see that you have been using your Charisma very well lately."
    p "Well, it's all thanks to you."
    dv "Don't get confused, child. I merely set you on your path."
    dv "All you've done was just you."
    dv "And as we touched on this subject."
    dv "Please sit down, I have guidance on your next steps."
    scene cut dv_tent_2 with dissolve
    dv "I see that you have worked on your body and presentation already."
    dv "It may be time to focus on your social abilities again."
    dv "You have already gained confidence, is that right?"
    p "Yes."
    p "Everything so far has been a major confidence boost, not gonna lie."
    dv "Good."
    dv "Then it may be time to put this skill to the test."
    dv "In a more challenging environment, that is."
    p "And what would that be?"
    dv "I believe there is a place people go specifically for this type of interaction."
    dv "A place to drink, a place to dance, and a place to get intimate."
    p "You mean like a Night Club?"
    dv "Precisely."
    dv "I believe it might be worth for you to peruse one of those nightly clubs."
    p "I can certainly try."
    p "I might be able to find a nice club on the internet."
    p "There should be at least one in this part of town, right?"
    dv "For that, I defer to you."
    dv "Remember: this is a place for you to put your skills to the test."
    dv "Do not expect to succeed instantly."
    p "Ok, I won't get over my head."
    dv "Great. Then, you should be going."
    dv "It is best if you leave now."
    p "Hm, ok."
    p "Thanks."
    dv "It's merely my duty."
    scene black with dissolve
    stop music fadeout 4.0
    "You get out of the tent."
    pt "Ok, now I need to find a night club."
    pt "I can do this tomorrow morning."
    pt "Now... back to town."
    $ q_charisma_3_to_4 = True
    
    jump main_map

label my_room_charisma_3_to_4:
    pt "So, now that I'm awake."
    pt "Let me check if there's any club nearby."
    show black with dissolve
    "You look it up on your phone."
    hide black with dissolve
    pt "Found one."
    pt "It seems like a nice place, and it's not that far from the Shopping District."
    pt "Well, if I find some time at night i'll take a look."
    show black with dissolve
    $unlock_club = True
    $renpy.notify("You can now access the Night Club from your map!")
    pt "I should check it out whenever I find some time."
    jump my_room

label bar_charisma_3_to_4:
    scene black with dissolve
    "You head to the bar."
    show cut r_bargirl_1 with dissolve
    "There is a girl sitting near the counter."
    
    if(went_bar==True):
        pt "She already rejected me tonight..."
        pt "I'll try again another day."
        jump nightclub
    
    pt "She's making eye contact."
    pt "I guess this means she's interested, right?"

    show cut r_bargirl_2 with dissolve
    
    $bar_girl_points = 0
    $went_bar = True


    p "Hey."
    bargirl "Hi."
    bargirl "I haven't seen you here before."
    p "It's my first time coming here, actually."
    bargirl "That's interesting!"
    bargirl "I'm actually a regular here."
    bargirl "So, what brought you to the place?"
    menu:
        "I saw a bunch of beautiful girls around here.":
            p "There were a lot of hot girls around here, so I got curious."
            show cut r_bargirl_wrong with dissolve
            bargirl "Such a cool place and that's all you can comment on?"
            bargirl "Guys don't ever change, do they?"
            pt "Oof, I think she didn't like that."
            pt "But I think I can still salvage this."
        "The place looked interesting, nice vibe":
            p "It seemed like a cool place."
            p "It just gives off this vibe, you know?"
            $bar_girl_points += 1
            show cut r_bargirl_right with dissolve
            bargirl "It does, doesn't it?"
            bargirl "It's my favorite place in town."
            bargirl "It's chill, not too crowded and not too empty."
            bargirl "The DJ knows what he's doing too."
            pt "I think she liked my answer."
            pt "It's easier to strike conversation like that."
        "I'm here to get some pussy":
            p "I'm just here to get some pussy."
            $bar_girl_points -= 1
            show cut r_bargirl_wrong with dissolve
            bargirl "..."
            bargirl "Seriously?"
            pt "The hell was I thinking!?"
            pt "I might have doomed the night with that."
    scene black with dissolve
    "You talk a bit more."
    show cut r_bargirl_2 with dissolve
    bargirl "Either way..."
    bargirl "You seem like a nice guy."
    bargirl "What do you do for a living?"
    menu:
        "I'm studying still":
            p "Well, I'm still studying."
            p "I couldn't get into college right away, so I'm on a special course for the moment."
            p "Living on my savings while that's going on."
            $bar_girl_points += 1
            show cut r_bargirl_right with dissolve
            bargirl "Oh hey!"
            bargirl "Would you believe I'm in the exact same situation?"
            bargirl "Except the part about that fancy-pants course, that is."
            bargirl "Thank god I had some savings tho, or else I wouldn't be here."
            p "Tell me about it."
            pt "Hey, what a coincidence!"
            pt "I though I would sound pathetic telling the truth, but it's not an uncommon situation to be in, after all."
            pt "This is going somewhere!"
        "I work in a very serious job":
            p "I actually work on a very serious and important job."
            bargirl "Oh yeah, what do you work on?"
            p "I-I mean..."
            p "It's a business... I-mean, management..."
            p "I'm a business manager, that is."
            show cut r_bargirl_wrong with dissolve
            $bar_girl_points -= 1
            bargirl "So, you work on a very important business, yet you can't say anything beyond that."
            bargirl "Good luck, Mr. Businessperson"
            pt "Fuck, she saw though my lie."
            pt "She's smarter than I give her credit for."
            pt "This might have cost me the night."
        "I mostly just bum around town":
            p "I just come and go anywhere."
            p "Not gonna bother with this work stuff for a long while."
            p "It's all about living the moment, you know?"
            show cut r_bargirl_wrong with dissolve
            bargirl "Huh."
            bargirl "Some people really can live without a care in the world."
            bargirl "Makes me mad, honestly."
            pt "Fuck, it seems she didn't like that."
            pt "Maybe I sounded a bit too arrogant?"            
            pt "Let's hope this alone is not a deal breaker."
    scene black with dissolve
    "You talk a bit more."
    show cut r_bargirl_2 with dissolve
    bargirl "So..."
    bargirl "Any other plans for tonight?"
    menu:
        "I plan on pounding you hard tonight.":
            p "I'd settle for pounding you hard until you scream."
            $bar_girl_points -= 1
            show cut r_bargirl_wrong with dissolve
            bargirl "..."
            bargirl "Just a tip, dude."
            bargirl "You won't get anywhere with this language of yours."
        "I don't know, do you?":
            p "I don't know, do you have anything in mind?"
            $bar_girl_points += 1
            show cut r_bargirl_right with dissolve
            bargirl "Well, I just might."
        "It depends if you're down to fuck tonight":
            show cut r_bargirl_wrong with dissolve
            bargirl "You know, this isn't really my thing."
                
    if(bar_girl_points>=2):
        bargirl "I don't usually do this but..."
        bargirl "To heck with it, you seem like a nice enough guy."
        show cut r_bargirl_win with dissolve
        bargirl "Are you down to having a bit some fun tonight?"
        pt "Hey, that worked!"
        pt "This means..."
        $ q_charisma_3_to_4 = False
        $ p.cha +=1
        play sound s_btn_start
        "Your Charisma has increased to [p.cha]!"
        bargirl "I mean, do you wanna fuck or not?"
        menu:
            "Yes":
                bargirl "Great!"
                bargirl "Follow me!"
                jump r_bar_sex
            "No":
                p "I actually need to do something else tonight..."
                bargirl "Huh, what a shame."
                bargirl "Well, if you change your mind, you know where to find me!"
                bargirl "Now, excuse me while I go to dance."
                bargirl "See you later, cool guy!"
                scene black with dissolve
                "After that you decide to go back to town."
                if(timeOfDay=="night"):
                    $pass_time(1)
                    jump main_map
                elif(timeOfDay=="midnight"):
                    jump go_to_sleep
    else:
        show cut r_bargirl_wrong with dissolve
        bargirl "Actually, I'm not really in the mood for this."
        bargirl "Excuse me."
        scene black with dissolve
        "She gets up and goes somewhere else."
        scene bg bar with dissolve
        pt "Well, that didn't work."
        pt "I need to think things thought a little better."
        pt "The Diviner didn't say it would be easy."
        scene black with dissolve
        "After that you decide to go back to town."
        if(timeOfDay=="night"):
            $pass_time(1)
            jump main_map
        elif(timeOfDay=="midnight"):
            jump go_to_sleep

label dv_charisma_4_to_5:
    dv "I've been expecting you."
    p "Oh- H-Hi..."
    dv "It seems a lot has changed in your life, am I correct?"
    pt "Well, stuff did change in school, with [jd.name] and [vn.name] now..."
    dv "Take a seat, I'll help you with your next task."
    scene black with dissolve
    "You sit down across her."
    scene cut dv_tent_2 with dissolve
    dv "So, this will be your final test of Charisma."
    p "Wait- Final?"
    dv "Yes. There's only one more step in order for you to achieve your full potential."
    p "Well... what is it?"
    dv "You have to open up your mind."
    p "..."
    p "... that sounds a bit too generic."
    dv "I'm talking about sex."
    p "Oh."
    dv "There is only so much you can do with your hands and member alone."
    dv "Most people look for other tools after a while."
    p "Tools..."
    p "You mean sex toys!?" with vpunch
    dv "Precisely."
    dv "Find a way to acquire some of those."
    dv "Your partners will sure enjoy those new experiences."
    dv "If you've gone that far with them already, that is."
    pt "I don't know, I'm not really that familiar with sex toys..."
    pt "And I don't even know where to start looking for the stuff-"
    dv "Do not worry, I've already foreseen it."
    dv "You will get an opportunity sooner than you expect."
    p "Oh-"
    p "... okay?"
    p "So what should I do?"
    dv "Just pay attention to your phone."
    dv "That should be all."
    pt "My phone? If she says so..."
    dv "Now you may go. Do not fret."
    p "Okay, I'll be going."

    scene bg alley_midnight with dissolve
    stop music fadeout 4.0
    "You leave her tent."
    pt "Honestly I still don't-"
    play sound s_phone_vibration
    pt "Oh." with vpunch
    pt "A new message..."
    "LOOKING FOR THAT SPECIAL INGREDIENT FOR YOUR MOST LUSTFUL NIGHTS?"
    "VISIT {i}SEX, SEX AND MORE SEX{/i}, THE BEST SEX SHOP IN TOWN!"
    "OPEN DURING LATE HOURS!"
    pt "And then there's the address..."
    pt "Wait, this is what the Diviner was predicting!?"
    pt "It's not far from here..."
    pt "Might be worth a visit."
    scene black with dissolve
    "You go back to town."
    $ renpy.notify("You can now visit the sex shop.")
    $ unlock_sex_shop = True
    $ q_charisma_4_to_5 = True
    
    jump main_map

label sex_shop_charisma_4_to_5:
    stop music fadeout 4.0
    scene black with dissolve
    pt "So... the address should be this, right?"
    pt "It doesn't look like a sex shop from the outside, but..."
    "You enter the building."
    show cut sex_shop_1 with dissolve
    pt "Oh."
    play music m_calm_2
    pt "... why so many dildoes!?" with vpunch
    pt "Well, at least I know I'm in the right place."
    pt "There's the clerk..."
    show cut sex_shop_2 with dissolve
    "The clerk quickly glances at you..."
    show cut sex_shop_1 with dissolve
    "Then goes back to using her phone."
    pt "... this is awkward."
    pt "I don't know if this was the best idea, I don't even know what I need to buy yet..."
    pt "I better go back and-"
    sexshopclerk "If you need anything, just ask."
    "She says with a monotone voice, not even looking away from her phone."
    p "Um... okay."
    "You look around the shop."
    pt "They sure do have a lot of dildoes..."
    pt "Do girls even buy that stuff?"
    pt "I mean... some of them can't possibly fit inside someone, right?"
    pt "I don't know why, but I'm feeling a little bit intimidated."
    show cut sex_shop_2 with dissolve
    "The clerk looks back at you."
    sexshopclerk "... need help?"
    p "Well... I think I do."
    show cut sex_shop_1 with dissolve
    sexshopclerk "'kay, just one sec..."
    "She types something in her phone, and then..."
    show cut sex_shop_3 with dissolve
    sexshopclerk "Welcome to {i}Sex, Sex, and More Sex{/i}, your number one sex shop this side of town."
    sexshopclerk "How may I help you?"
    p "Oh, okay."
    p "It's the first time I come here, so I'm a bit lost."
    sexshopclerk "Yeah, I can tell."
    show cut sex_shop_4 with dissolve
    pt "But damn... She is pretty hot!"
    pt "And a goth no less..."
    show cut sex_shop_3 with dissolve
    sexshopclerk "So, what's it's gonna be?"
    sexshopclerk "Something for you? For you girlfriend? Boyfriend?"
    p "Well... I think it's gonna be something for me tonight."
    pt "I don't even know if the girls would like toys like that..."
    sexshopclerk "'kay, so you're looking for male toys."
    sexshopclerk "For you butt or for your dick?"
    p "F-For my dick!" with vpunch
    sexshopclerk "Hm, shame. "
    sexshopclerk "That narrows down the options quite a lot."
    sexshopclerk "You'll probably want an onahole if that's the case."
    pt "That's a masturbator, right? I've seen those, but I've never considered buying one."
    p "Yes, I think that would do."
    sexshopclerk "'kay, I should have some here in the back."
    show cut sex_shop_onahole_01 with dissolve
    "She checks some boxes behind the counter."
    sexshopclerk "Yeah, there they are."
    show cut sex_shop_onahole_02 with dissolve
    sexshopclerk "Here, how about that?"
    "She places the onahole in the counter."
    show cut sex_shop_onahole_03 with dissolve
    pt "It looks soft..."
    pt "So that's where I'd put my dick."
    pt "But..."
    show cut sex_shop_onahole_02 with dissolve
    p "Isn't that too small?"
    p "I don't think it would fit on my..."
    show cut sex_shop_onahole_04 with dissolve
    sexshopclerk "Your cock?"
    p "Y-Yeah."
    sexshopclerk "I guess I judged you wrong then."
    show cut sex_shop_onahole_05 with dissolve
    sexshopclerk "You're bigger than our average customer, y'know that?"
    "She goes back to the boxes."
    sexshopclerk "Most customers just take the small one."
    sexshopclerk "We barely sell the normal sizes..."
    p "Is that so..."
    show cut sex_shop_onahole_06 with dissolve
    sexshopclerk "There, that's the normal size."
    show cut sex_shop_onahole_07 with dissolve
    pt "Oh, okay, that's better."
    pt "The other one is indeed too small."
    pt "But still..."
    show cut sex_shop_onahole_06 with dissolve
    p "Um... about that..."
    sexshopclerk "What?"
    "..."
    show cut sex_shop_onahole_08 with dissolve
    sexshopclerk "...Oh."
    sexshopclerk "That's still too small for you?"
    p "Y-yeah..."
    sexshopclerk "Oh, wow."
    sexshopclerk "'kay, just one sec."
    show cut sex_shop_onahole_10 with dissolve
    sexshopclerk "...Hmm..."
    sexshopclerk "I'm sure we had one extra large..."
    sexshopclerk "Oh! There it is!"
    show cut sex_shop_onahole_11 with dissolve
    sexshopclerk "So, how about this one?"
    show cut sex_shop_onahole_12 with dissolve
    p "Yeah, that one would be my size."
    pt "I didn't realize it was that big compared to others..."
    show cut sex_shop_onahole_11 with dissolve
    sexshopclerk "*gulp*"
    sexshopclerk "Honestly, I think it's the first time we even sell this one."
    p "Really?"
    sexshopclerk "Yeah, really."
    sexshopclerk "I mean..."
    sexshopclerk "... wow."
    play music m_sexy
    show cut sex_shop_onahole_13 with dissolve
    sexshopclerk "If that's the case..."
    sexshopclerk "Do you wanna test it?"
    pt "Oh, I know this face..."
    menu:
        "Yes":
            p "Sure."
            sexshopclerk "Hehe, that's how I like it."
            call r_sex_shop_ona_hj from _call_r_sex_shop_ona_hj_1
        "No":
            p "N-No need, just this should be fine."
            sexshopclerk "Oh, really?"
            sexshopclerk "'kay, let me pack this one for you."


    
    scene black with dissolve
    play music m_calm_2
    "You pay up, and she packs up the toy."
    show cut sex_shop_3 with dissolve
    sexshopclerk "There."
    sexshopclerk "If you need anything else, you know our address."
    sexshopclerk "Thanks for shopping on {i}Sex, Sex and More Sex{/i}."
    sexshopclerk "Hope to see you soon."
    show cut sex_shop_1 with dissolve
    "And then she goes back to her phone."
    scene black with dissolve
    pt "That was... better than I expected."
    pt "So if I ever need any toys, now I know where to get them."
    pt "And if everything fails..."
    pt "... an onahole is fine too."
    $ q_charisma_4_to_5 = False
    $ p.cha +=1
    play sound s_btn_start
    "Your Charisma has increased to [p.cha]!"
    pt "It's already so late..."
    pt "Better to go straight to sleep."
    jump go_to_sleep

label dv_influence_desire:
    dv "Oh, is that right?"
    dv "Then take a set."
    scene cut dv_influence_1 with dissolve
    dv "So, which girl should I influence?"
    $ dv_desire_girl = ""
    menu dv_influence_desire_menu:
        "[pr.name]" if pr.affection==10:
            dv "[pr.name]?"
            $ dv_desire_girl = "pr"
        "[ot.name]" if ot.affection==10:
            dv "[ot.name]?"
            $ dv_desire_girl = "ot"
        "[sp.name]" if sp.affection==10:
            dv "[sp.name]?"
            $ dv_desire_girl = "sp"
        "[sh.name]" if sh.affection==10:
            dv "[sh.name]?"
            $ dv_desire_girl = "sh"
        "[oj.name]" if oj.affection==10:
            dv "[oj.name]?"
            $ dv_desire_girl = "oj"
        "Never mind":
            dv "I see..."
            scene cut dv_tent_1 with dissolve
            jump diviner_prep_reading
    $ who_character =  globals()[dv_desire_girl]
    dv "And what should I do?"
    menu:
        "Set her desire to 100":
            dv "Hm, so you wish for her to desire you the most?"
            dv "Very well."
            play sound s_teleport     
            show cut dv_influence_2 with Dissolve(1.0)
            pause 1       


            play sound "sound/choice_positive.wav"
            $ globals()[dv_desire_girl].desire = 100
            "{color=#faf} [who_character.name]'s desire is now 100."
            show cut dv_influence_1 with Dissolve(2.0)
            dv "Done."

        "Set her desire to 0":
            dv "Hm, so you wish for her to stop desiring you?"
            dv "Very well."
            play sound s_teleport     
            show cut dv_influence_2 with Dissolve(1.0)
            pause 1       
            play sound "sound/choice_negative.wav"
            $ globals()[dv_desire_girl].desire = 0
            $ globals()[dv_desire_girl+"_days_pent_up"] = 0
            "{color=#faf} [who_character.name]'s desire is now 0."
            show cut dv_influence_1 with Dissolve(2.0)
            dv "Done."
    
    dv "Anyone else?"
    jump dv_influence_desire_menu
    
