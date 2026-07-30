
label sp_sh_break_talk:
    
    if(sp.affection==-1 and sh.affection==-1 and getting_to_know_the_girls==True):
        stop music
        scene bg cafeteria with dissolve
        "As you approach them, [sp.name] calls you."
        play music m_funky
        show bg at blurTransform
        show sp uniform f happy at leftish with dissolve
        sp "Hey! It's [p.name]!"
        show sp neutral with dissolve
        sp "Come sit with us!"
        show sh uniform f neutral at rightish with dissolve
        "[sh.name] looks at you but stays silent."
        p "Oh, are you sure? Can I sit with you guys?"
        show sp happy with dissolve
        sp "Of course! Let's hang out!"
        hide sp 
        hide sh 
        with dissolve
        "You come closer and sit near them."
        show sp uniform c neutral at leftish2
        show sh uniform c neutral at rightish2
        with dissolve
        "Both are eating some snacks from the vending machines."
        p "So, only the vending machines working? There's no proper food?"
        show sp angry with dissolve
        sp "Yeah! I asked [t.name] and she said they're short staffed."
        sp "A shame too, they have all this space and use it for nothing!"
        show sh surprised with dissolve
        sh "B-but she said they're short staffed! We have the vending machines, it's good enough for us!"
        show sh neutral with dissolve
        sh "It's just a quick snack in between classes, we don't need too much..."
        show sp happy with dissolve
        sp "Yeah, I guess you're right."
        show sp neutral with dissolve
        sp "I can always grab something from work if I get hungry!"
        show sh angry with dissolve
        sh "I told you already! You can't eat the food!"
        sh "Mom's gonna find out and get mad with you!"
        show sp happy with dissolve
        sp "Relax [sh.name]! The boss is cool, she told me I can grab a snack from time to time!"
        show sh sad with dissolve
        sh "Nice of her to be cool with you..."
        "You stay silent, not wanting to interrupt them."
        "[sh.name] notices you."
        show sh surprised with dissolve
        sh "O-Oh, I guess we need to explain to [p.name]."
        show sp neutral with dissolve
        sp "Oh, right!"
        sp "See, [sh.name]'s mom has a Fast Food Restaurant near the Shopping District."
        show sp happy with dissolve
        sp "And I'm working there part-time!"
        show sp neutral with dissolve
        sp "[sh.name] is always worrying about me being fired, so she overreacts a little bit."
        show sh angry with dissolve
        sh "But you need the job! And Mom is a difficult person!"
        show sp happy with dissolve
        sp "Relax [sh.name], it's all good! The boss is cool!"
        show sp neutral with dissolve
        sp "Say, why don't we three hang out there when class is over?"
        sp "You're invited too [p.name]!"
        show sh sad with dissolve
        sh "I can't..."
        show sh neutral with dissolve
        sh "I need stay here and study in the library."
        sh "I have to get good grades after all."
        show sh serious with dissolve
        sh "In the morning we do sports, so I have to study at night!"
        "They started talking to each other again."
        pt "Maybe it's time for a question?"
        p "So, you guys do sports?"
        show sp surprised with dissolve
        sp "Yes!"
        show sp happy with dissolve
        sp "I play basketball in Sports Center!"
        show sp neutral with dissolve
        sp "And [sh.name] runs track too!"
        show sh neutral with dissolve
        sh "Do you do sports too, [p.name]?"
        p "Hmm, no I don't actually."
        p "I've passed by the Sports Center, but I haven't looked into anything yet."
        show sp happy with dissolve
        sp "So you should come by the gymnasium then!"
        show sp neutral with dissolve
        sp "I'm always there in the morning, I can show you the place!"
        p "Next time I'm around I'll check it out!"
        show black with dissolve
        "You keep talking until break is over."        
        show sh surprised
        hide black with dissolve
        sh "Oh, it's time to get back to class!"
        show sh neutral with dissolve
        sh "Shall we go?"

        scene black with dissolve

        "You return to class with [sp.name] and [sh.name]."
        pt "They seem to be quite good friends."
        pt "And they have a good dynamic."
        pt "I think we'll get along well!"

        
        $increase_affection("sp",1,"")
        $increase_affection("sh",1,"Unlocked "+sp.name+"\'s and "+sh.name+"\'s status screen!")
        "You now know [sp.name] and [sh.name] a bit better."

    elif(sp.affection>=0 and sh.affection>= 0 and getting_to_know_the_girls==True):
        "I still haven't talked with all the other girls, I should focus on them first."
        jump hallway
    else:
        scene bg cafeteria with dissolve 
        show bg at blurTransform
        show sp uniform f neutral at leftish
        show sh uniform f neutral at rightish
        with dissolve
        sp "Hey, it's [p.name]!"
        sh "Oh, hi [p.name]!"
        menu:
            "Spend time with [sp.name] and [sh.name] [clockEmoji]":
                show sh c at rightish2
                show sp c at leftish2
                with dissolve
                "You sit at the table with them."
                show black with dissolve
                "You keep talking until break is over."        
                show sh surprised
                hide black with dissolve
                sh "Oh, it's time to get back to class!"
                show sh neutral with dissolve
                sh "Shall we go?"

                scene black with dissolve
                "You return to class with [sp.name] and [sh.name]."
                $add_desire("sh",5)
                $add_desire("sp",5)
            "Ask [sp.name] about the other girls" if (sp.affection>=4 and talk_other_girls_sp==False):
                p "[sp.name], can I talk with you a little bit?"
                show sp surprised with dissolve
                sp "Oh, sure!"
                scene black with dissolve
                "You and [sp.name] go to the hallway just the two of you."
                scene bg hallway_evening at blurTransform with dissolve
                show sp uniform c neutral with dissolve
                sp "What is it?" 
                jump sp_other_girls
            "Ask [sh.name] about the other girls" if (sh.affection>=4 and talk_other_girls_sh==False):
                p "[sh.name], can I talk with you a little bit?"
                show sh surprised with dissolve
                sh "Oh, Okay!"
                scene black with dissolve
                "You and [sh.name] go to the hallway just the two of you."
                scene bg hallway_evening at blurTransform with dissolve
                show sh uniform c neutral with dissolve
                sh "What is it?" 
                jump sh_other_girls
            "Never mind":
                pt "Actually, I need to do something first."
                show sp happy with dissolve
                sp "No worries dude!"
                show sh surprised with dissolve
                sh "Yeah... it's alright."
                jump hallway

    if(got_changed==False):
        "You got changed quickly and went to class"
        $got_changed==True
    jump class

label sp_sh_beach:
    scene cut sp_sh_beach_far with dissolve
    pt "Oh, [sp.name] and [sh.name] are here!"
    pt "They're playing in the water!"
    pt "Should I take a closer look?"
    menu:
        "Yes":
            scene cut sp_sh_beach with dissolve
            pt "Oh wow! They look amazing in those bikinis!"
            scene cut sp_sh_beach_closer_1 with dissolve            
            pt "[sp.name] looks as hot as ever!"
            pt "And [sh.name] is surprisingly fit!"
            scene cut sp_sh_beach_closer_2 with dissolve
            pt "Those two seem to be having a lot of fun playing like that."
            pt "Not gonna lie, I'm tempted to join them."
            if(sp.affection>=4 and sh.affection>=4):                
                menu:
                    "Join them":
                        stop music fadeout 4.0
                        scene bg beach_day with dissolve
                        p "Hey [sp.name], [sh.name]!"
                        show bg at blurTransform
                        play music m_calm_2
                        show sp bikini f neutral at leftish with dissolve
                        sp "Hey, it's [p.name]!"
                        show sh bikini f happy  at rightish with dissolve
                        sh "Oh, hi [p.name]!"
                        show sp happy with dissolve
                        sp "So you've come to the beach too! Come on, get in the water!"
                        show sh serious with dissolve
                        sh "[sp.name], he hasn't even changed yet!"
                        show sh neutral with dissolve
                        sh "He can't come in fully clothed like that!"
                        show sp neutral with dissolve
                        sp "Why not? I've done that once!"
                        show sh serious with dissolve
                        sh "Yeah, then you had to walk home soaked!"
                        pt "Their dynamic is always amusing."
                        p "I'll go change in will be back in a second!"
                        show sp happy with dissolve
                        sp "Don't take too long!"
                        scene black with dissolve
                        "You go to the beach changing room."
                        pt "Those two look really good in those bikinis."
                        pt "I need to watch out for any boners."
                        pt "It would be really obvious in these swimming trunks."
                        "You change and go in the water with them."
                        play music m_happy
                        scene bg beach_in_water with dissolve
                        show sp bikini c happy at leftish2 with dissolve
                        sp "Yaaay! Take this!"
                        play sound s_splash_sm
                        "[sp.name] splashes water in your direction." with vpunch
                        show sh bikini c happy at rightish2 with dissolve
                        sh "A-and this!"
                        play sound s_splash_sm
                        "[sh.name] joins in too." with vpunch
                        pt "I've barely got in and I'm already soaked in salt water."
                        p "You two!!!"
                        play sound s_splash_bg
                        show sh surprised
                        show sp surprised
                        with vpunch
                        "You splash even more water at them."
                        show sh happy
                        show sp happy
                        with dissolve
                        "You three start laughing and playing in the water."
                        scene black with dissolve                        
                        scene bg beach_in_water with dissolve
                        show sp bikini c neutral at leftish2 with dissolve
                        sp "Come on guys, let's go a bit deeper! I wanna reach that rock way over there!"
                        show sh bikini c surprised at rightish2 with dissolve
                        sh "Way over there? But I can barely stand up here where we are!"
                        show sh serious with dissolve
                        sh "Not to mention that it's dangerous to go all that far!"
                        show sp happy with dissolve
                        sp "Relax [sh.name], you worry too much!"
                        show sp neutral with dissolve
                        sp "[p.name], you will come with me, right?"
                        p "I-"
                        show sh angry with dissolve
                        sh "I'm staying here either way."
                        show sh neutral with dissolve
                        sh "You'll stay here with me, right [p.name]?"
                        play music m_calm_2
                        pt "Well... that's a tough one."
                        pt "Should I go with [sp.name] or stay with [sh.name]?"
                        menu:
                            "Go with [sp.name]":
                                $unlock_achievement("a_sp_swimming")
                                p "I think I'll go with [sp.name]."
                                show sp happy with dissolve
                                sp "Yaaay!"
                                show sh serious with dissolve
                                sh "Humpf, just take care you two."
                                scene black with dissolve
                                "You go further with [sp.name]."
                                jump sp_swimming
                            "Stay with [sh.name]":                            
                                $unlock_achievement("a_sh_swimming")
                                p "I think I'll stay with [sh.name]."
                                show sh happy with dissolve
                                sh "See, [p.name] has some sense in him!"
                                show sp angry with dissolve
                                sp "You guys are no fun! I'll go by myself then!"
                                scene black with dissolve
                                "You stay closer to the beach with [sh.name]."

                                jump sh_swimming
                    "Stay alone":
                        pt "I don't wanna bother them."
            else:
                scene cut sp_sh_beach_far with dissolve
                pt "But I don't think we're nowhere close enough for that."
                pt "Well, I should move on. It would be troublesome if they noticed me."

            $pass_time(1)
            jump main_map
        "No":
            pt "It's probably best if they don't notice me."
            pt "I should leave."
            $pass_time(1)
            jump main_map

label sp_sh_threesome:    
    $ start_replay()
    $ has_seen = has_seen_scene("sp_sh_threesome")
    $ playIfNotPlaying(m_sexy)
    
    scene black with dissolve
    "You get both [sp.name] and [sh.name] into the locker room."
    show bg locker_boy at blurTransform
    show sp uniform c happy at rightish
    show sh uniform c blush at leftish
    with dissolve
    sp "Can't believe we're finally doing this!"
    sh "Y-Yeah..."
    show sp neutral with dissolve
    sp "Hehe, why you're so shy all of a sudden?"
    sp "Haven't you guys been doing it already?"
    show sh serious with dissolve
    sh "Y-yeah- B-But it's different with three of us..."
    show sp happy with dissolve
    sp "Come on, it's gonna be fun!"
    sp "Here- Let me help you get out of these clothes-"
    show sh surprised with vpunch
    sh "I-I can do that myself!"
    show sh neutral with dissolve
    sh "Besides..."
    sh "What does [p.name] think?"
    p "Well, I also think it's gonna be fun."
    p "Just relax, [sh.name]."
    show sp neutral with dissolve
    sp "See?"
    sp "No reason to be shy at this point."
    show sh blush with dissolve
    sh "Mhm..."
    sh "O-Okay- Let's start then..."

    
    image cut sp_sh_threesome_01 = Movie(play="cut sp_sh_threesome_01.webm")
    image cut sp_sh_threesome_02 = Movie(play="cut sp_sh_threesome_02.webm")
    image cut sp_sh_threesome_03 = Movie(play="cut sp_sh_threesome_03.webm")
    image cut sp_sh_threesome_04 = Movie(play="cut sp_sh_threesome_04.webm")
    image cut sp_sh_threesome_05 = Movie(play="cut sp_sh_threesome_05.webm")
    image cut sp_sh_threesome_06 = Movie(play="cut sp_sh_threesome_06.webm")
    image cut sp_sh_threesome_07 = Movie(play="cut sp_sh_threesome_07.webm")

    image cut sp_sh_threesome_10 = Movie(play="cut sp_sh_threesome_10.webm")

    play sound s_clothes
    scene black with dissolve
    "You three start stripping out of your clothes."
    show cut sp_sh_threesome_prep with dissolve
    pt "Damn- they look really good together."
    pt "[sh.name] is a bit shy..."
    pt "But knowing her, that won't last long."
    sp "Wow [sh.name]! Your boobs are really cute!"
    sh "Ah- T-thanks?"
    sh "I-I kinda wish they were bigger though..."
    sp "Nah, I bet [p.name] loves them just like that."
    sp "Just look at how hard he already is!"
    "They both turn to you."
    p "You two look so good, that can't be helped."
    sp "See?"
    sh "Mmmhm... [p.name]'s cock..."
    sh "Let me start then..."
    scene black with dissolve
    "You sit down at the bench, and [sh.name] gets in between your legs."
    "[sp.name] also crouches, following [sh.name]."
    show cut sp_sh_threesome_01 with dissolve
    "She starts by giving you a blowjob."
    sh "*slrp* Mmmhmm... *slrp*"
    pt "Damn- her blowjob feels so good!"
    sp "Oh wow, she's really going at it."
    sp "I'm kinda jealous, honestly."
    sh "Mmmhmm... *slrp*"
    pt "She's focused on the blowjob..."
    "Her tongue plays around your shaft as she moves."
    p "Fuck- that feels good."
    sp "I bet it does."
    sp "Maybe if I do something like this..."
    show cut sp_sh_threesome_02 with dissolve
    "[sp.name] reaches closer, and starts tonguing your shaft."
    sp "How dhoes that fheel?"
    pt "Fuck-! That's so good!"
    pt "To have the two of them around my cock-"
    pt "This is amazing!"
    sh "Mmmhm- *slrp* *slrp*"
    sp "Mmmh- Aaah- S-so hard..."
    "[sh.name] starts to pick up the pace."
    show cut sp_sh_threesome_03 with dissolve
    sp "[sh.name]...! If you go this fast I can't lick him too!"
    "[sh.name] looks at [sp.name], not wanting to let go."
    sh "*slrp* Mmhm- Mmmhm!"
    "She keep sucking hard."
    pt "D-damn-!"
    sp "[sh.name], let me have him too!"
    sh "Mhm- Mhmmm-!"
    sp "Here, give me that!"
    scene black with dissolve
    "She steals your cock from [sh.name]."
    show cut sp_sh_threesome_04 with dissolve
    sh "H-Hey, that's not fair!"
    "[sp.name] starts sucking, even harder than [sh.name]!"
    pt "Fuck-! She's really good too-!"
    sh "[sp.name], he was just about to cum!"
    sh "I did all the work- I deserve to have it!"
    sp "*slrp* *slrp* *slrp*"
    "She keeps sucking, ignoring [sh.name]'s protests."
    pt "Fuck- this feels so good-!"
    pt "I wish I could enjoy a bit more of this, but-"
    p "Hey girls..."
    scene black with dissolve
    "[sp.name] lets go of your cock."
    show cut sp_sh_threesome_05 with dissolve
    sp "Hm?"
    p "I'm on the edge, but-"
    p "I think there's a way we can solve this problem."
    sh "Oh?"
    sh "H-how?"
    p "Here, just follow my lead-"
    scene black with dissolve
    p "Use your hands, just like this-"
    show cut sp_sh_threesome_06 with dissolve
    sp "Oooh- I see..."
    "They both start stroking, just like you said."
    "Their hands slide on your cock, lubed by their saliva."
    sh "I guess this feels good too, right?"
    sp "Yeah- this is fun!"
    "They very quickly find a rhythm, and start moving in sync."
    show cut sp_sh_threesome_07 with dissolve
    pt "Fuck- Both their hands- moving like that..."
    sp "His cock is so wet and slippery..."
    sp "And is that precum?"
    sh "Yes, this means he's about to cum."
    pt "Fuck- Having them both giving me a handjob at the same time-"
    p "Here it comes-!"
    show cut sp_sh_threesome_08 with cum1
    show cut sp_sh_threesome_08 with cum2
    show cut sp_sh_threesome_09 with cum3
    "You end up cumming all over their faces."
    sh "Ooooh, yeess~"
    sh "[p.name]'s cum..."
    sp "Yeah- it's the best!"
    sp "So hot and sticky..."
    if(persistent.content_lesbian):
        show cut sp_sh_threesome_10 with dissolve
        sp "[sh.name]... it got all over your face..."
        sh "Y-yeah- yours too..."
        sp "Let me fix that for you..."
        sh "Okay..."
        show cut sp_sh_threesome_11 with vpunch
        "They suddenly start kissing!"
        sh "Mmmhm- aaah..."
        sh "[sp.name]... There's still some over here~"
        "They kiss passionately, with their faces drenched in your cum."
        pt "Fuck- I just came but..."
        pt "I'm back full mast again!"

    
    show cut sp_sh_threesome_10 with dissolve
    sh "That was..."
    sp "... good."
    sh "But [p.name] is still hard..."
    sp "Yes... We're gonna have to do more than that..."
    scene black with dissolve
    sp "Now the real thing starts..."
    "Already hard again, you and the girls get up."
    
    image cut sp_sh_threesome_12 = Movie(play="cut sp_sh_threesome_12.webm")
    image cut sp_sh_threesome_13 = Movie(play="cut sp_sh_threesome_13.webm")
    image cut sp_sh_threesome_14 = Movie(play="cut sp_sh_threesome_14.webm")
    image cut sp_sh_threesome_15 = Movie(play="cut sp_sh_threesome_15.webm")
    image cut sp_sh_threesome_16 = Movie(play="cut sp_sh_threesome_16.webm")
    image cut sp_sh_threesome_17 = Movie(play="cut sp_sh_threesome_17.webm")
    image cut sp_sh_threesome_18 = Movie(play="cut sp_sh_threesome_18.webm")
    image cut sp_sh_threesome_19 = Movie(play="cut sp_sh_threesome_19.webm")
    image cut sp_sh_threesome_20 = Movie(play="cut sp_sh_threesome_20.webm")
    image cut sp_sh_threesome_21 = Movie(play="cut sp_sh_threesome_21.webm")
    image cut sp_sh_threesome_22 = Movie(play="cut sp_sh_threesome_22.webm")
    image cut sp_sh_threesome_23 = Movie(play="cut sp_sh_threesome_23.webm")

    "You grab [sh.name] from behind."
    show cut sp_sh_threesome_12 with dissolve
    sh "Mhmm... Yess-!"
    "[sh.name]'s pussy is already drenched."
    pt "She must be so horny..."
    pt "Fuck- this feels better than usual!"
    sp "Oh... Y-you're starting with [sh.name]?"
    "She says, already rubbing herself."
    sp "Mmmhm... I-I guess t-that's fair..."
    show cut sp_sh_threesome_13 with dissolve
    "From behind, you insert deeply inside [sh.name]."
    sh "Mmmh... [p.name]'s cock..."
    sh "It feels so good!"
    "Her pussy gets even wetter as she says that."
    sp "Mmhmm... [sh.name]..."
    sp "I bet it feels amazing."
    show cut sp_sh_threesome_14 with dissolve
    "[sp.name] keeps touching herself, as if following your rhythm with [sh.name]."
    sh "Mmmhm- aaAaah...!"
    sp "Mm- Y-you guys..."
    sp "If you keep fucking like that I might get jealous..."
    sp "Mmhm..."
    "She keep touching herself, harder this time."
    "Her moans and [sh.name]'s mix together."
    pt "Time to pick up the pace..."
    show cut sp_sh_threesome_15 with dissolve
    "You hold [sh.name] by her arms, and start moving faster."
    sh "Oooh- [p.name]! T-that!"
    sh "Mmmhm- Aaah..."
    sh "N-Not so sudden-!"
    sh "Mmmhmmm!"
    sp "D-dangit guys-"
    sp "T-that looks good..."
    "Wet sounds echo through the room, coming from both [sh.name] and [sp.name]."

    show cut sp_sh_threesome_16 with dissolve
    pt "Fuck, seeing both their bodies like that..."
    pt "I didn't know I could get this hard!"
    pt "[sh.name]'s petite body..."
    pt "And [sp.name]'s toned body..."
    pt "Fuck, they're the perfect combination!"
    show cut sp_sh_threesome_17 with dissolve
    sp "F-fuck- Even just watching like this-"
    sp "I'm already so wet..."
    "You can see [sp.name] getting faster with her hands."
    sh "Mmmhm-- A-aaah..."
    "That, combined with [sh.name]'s cute moans..."
    pt "I-I can't hold back anymore!"
    show cut sp_sh_threesome_18 with dissolve
    "You start going harder."
    sh "Oooh- Mmmhm!!!"
    sh "[p.name]- S-So h-hard!"
    sh "Mmmhm- Y-yees!"
    sp "Mhm- Aah- Mmmhm-!"
    "[sp.name] also goes harder, as if to synchronize with you two."
    show cut sp_sh_threesome_19 with dissolve
    "Their breasts jiggle wildly as you thrust."
    sh "Mmmh- T-this feels amazing!"
    sh "Y-Yes- Keep going!"
    sh "Mmmhmm-!"
    "[sh.name]'s moans get louder and lewder."
    sh "Mmhm- T-that's it!"
    sh "S-so deep!"
    show cut sp_sh_threesome_20 with dissolve
    sp "Mmmhm- Y-You guys-"
    sp "Fuck, you're going so hard-!"
    sp "I- Mmmhm-!"
    sp "I-I want some of that!"

    if(persistent.content_lesbian):
        show cut sp_sh_threesome_18 with dissolve
        sp "Fuck- I don't care anymore!"
        scene black with dissolve
        "Suddenly, [sp.name] crouches down by your and [sh.name]'s legs."
        show cut sp_sh_threesome_21 with dissolve
        sh "Wait- [sp.name]!"
        "She starts licking [sh.name]'s pussy!"
        sp "Mmmhmm..."
        sh "Oh- N-No, [sp.name]-!"
        sh "Mmmhmm-! A-aaaAAaah!"
        sh "T-This... This feels too good!"
        pt "Fuck- this is sexy as hell!"
        show cut sp_sh_threesome_22 with dissolve
        sp "Mmmh- Mmmhmm!"
        sh "Oooh! T-that's it!"
        pt "She's licking [sh.name] pretty aggressively..."
        pt "Damn- I can feel her tongue rubbing against my shaft too!"
        pt "This is crazy!"
        show cut sp_sh_threesome_23 with dissolve
        sh "Mmmhm! [sp.name]!"
        sh "T-this-"
        sh "J-Just keep going like this!"
    
    sh "Aaaaah..."
    sh "[p.name]-"
    sh "I'm- I'm just about to-"
    show cut sp_sh_threesome_24 with cum1
    sh "Mmmmhmmmm- AaaaaAAAAaaaahhh-!"
    $ add_desire("sh",-30)
    "[sh.name] orgasms."
    sh "Mmhm- Uhf- T-that..."
    sh "That was too good..."
    scene black with dissolve
    sh "Uhf-... that was intense..."
    "You pull it out, still rock hard."
    show cut sp_sh_threesome_25 with dissolve
    sp "Oh- [p.name] is still this hard!"
    sh "He is..."
    sh "You didn't cum, did you?"
    p "No, not yet."
    sp "Hehe, that means it's my turn now!"
    sp "Come here-"

    scene black with dissolve

    
    image cut sp_sh_threesome_26 = Movie(play="cut sp_sh_threesome_26.webm")
    image cut sp_sh_threesome_27 = Movie(play="cut sp_sh_threesome_27.webm")
    image cut sp_sh_threesome_28 = Movie(play="cut sp_sh_threesome_28.webm")
    image cut sp_sh_threesome_29 = Movie(play="cut sp_sh_threesome_29.webm")
    image cut sp_sh_threesome_30 = Movie(play="cut sp_sh_threesome_30.webm")
    image cut sp_sh_threesome_31 = Movie(play="cut sp_sh_threesome_31.webm")
    image cut sp_sh_threesome_32 = Movie(play="cut sp_sh_threesome_32.webm")
    image cut sp_sh_threesome_33 = Movie(play="cut sp_sh_threesome_33.webm")
    image cut sp_sh_threesome_34 = Movie(play="cut sp_sh_threesome_34.webm")
    image cut sp_sh_threesome_35 = Movie(play="cut sp_sh_threesome_35.webm")
    image cut sp_sh_threesome_36 = Movie(play="cut sp_sh_threesome_36.webm")
    image cut sp_sh_threesome_37 = Movie(play="cut sp_sh_threesome_37.webm")
    
    "[sp.name] bends over."
    pt "Fuck- this is too good to be true..."
    sp "What are you waiting for? Just put it in already!"
    show cut sp_sh_threesome_26 with dissolve
    "You slide your cock inside [sp.name]'s wet pussy."
    sp "Fuck yeah, that's it!"
    sp "Mmmhm- [p.name]'s is awesome!"
    sh "Oh, you're already going inside her..."
    sh "Inside [sp.name]'s pussy..."
    show cut sp_sh_threesome_27 with dissolve
    sp "Mmmhm- Yeah!"
    sp "Hmmm-! T-that's it!"
    sp "Fuck me like that!"
    pt "Damn- [sp.name] is hornier than usual."
    pt "Is this because of [sh.name]?"
    sh "Hmmmm... this looks really good..."
    show cut sp_sh_threesome_28 with dissolve
    sp "Oh- It's reaching the deepest part!"
    sp "Mmhm- Aaaah!"
    sp "Mmmhmm-!"
    "[sp.name]'s pussy tightens as you thrust."
    sh "[p.name]'s cock is amazing isn't it?"
    sp "F-fuck! Mhhmm- Y-yeah!"
    sh "Hmmm...."
    "[sh.name] reaches closer to you both."
    play sound s_thud
    show cut sp_sh_threesome_29 with vpunch
    "She slaps [sp.name]'s ass!"
    sp "Ouch! Hey, [sh.name], that hurt!"
    sh "Hehe, but it seems like [p.name] liked it..."
    pt "Oh, there it comes."
    pt "[sh.name] is showing her horny side again."
    sh "Don't you wanna fuck her even harder, [p.name]?"
    "She says that while squeezing [sp.name]'s cheek."
    show cut sp_sh_threesome_30 with dissolve
    sp "Aaah- D-Don't keep teasing him [sh.name]!"
    sp "Mmhm- aaaAaah..."
    show cut sp_sh_threesome_31 with dissolve
    "You thrust harder inside [sp.name]."
    sp "Mmmhm-! Y-You're going even deeper!"
    sp "Mmmhmm-!"
    sh "Hehe, she seems to be liking it."
    sh "You can go even faster, right?"
    p "Yeah."
    show cut sp_sh_threesome_30 with dissolve
    sp "Wait- if you go even faster-!"
    show cut sp_sh_threesome_32 with vpunch
    "You pick up the speed."
    sp "Ooohhhh-!"
    sp "Mmmmhmmm-! T-that!"
    sp "F-fuck, that feels good!"
    sh "It does, doesn't it?"
    "She says that, already bent over by [sp.name]'s side."
    show cut sp_sh_threesome_34 with dissolve
    sh "[p.name]'s cock, all the way inside you."
    sh "It feels amazing, right?"
    sp "Mmmhm- Y-yess!"
    sp "[p.name]'s cock is the best!"
    sp "S-So d-deep!"
    show cut sp_sh_threesome_33 with dissolve
    pt "Damn- I'm almost at my limit..."
    pt "And [sh.name]'s pussy, all in the open like that..."
    pt "Fuck, that isn't helping!"
    show cut sp_sh_threesome_34 with dissolve
    sp "Mmmhm- Aaah-!"
    show cut sp_sh_threesome_32 with dissolve
    pt "That coupled with [sp.name]'s moans-"
    if(persistent.content_lesbian):
        show cut sp_sh_threesome_35 with dissolve
        pt "Wait-"
        pt "Are they kissing again!?"
        sp "Mmm- Hmmhm-!"
        "Her moans are muffled by [sh.name]'s kiss."
        show cut sp_sh_threesome_36 with dissolve
        sh "Mmhm- Fwa..."
        sh "[sp.name]'s face looks so lewd..."
        sh "I can't resist it..."
        "[sp.name] keeps moaning with closed eyes, accepting the sudden kiss."
        sp "Mmmhmm... Aah-! Mhmm!"
        show cut sp_sh_threesome_37 with dissolve
        sh "Mmmhmmm..."
        "They're both in a daze..."
        "Fuck- this is even better than I imagined!"
        "Seeing them like that-"
        show cut sp_sh_threesome_35 with dissolve
        "You increase the pace one last time."
        sp "Fwa- [p.name]-!"
    sp "If you keep going like that I'm gonna-"
    sp "Fuck- It's coming-!"
    show cut sp_sh_threesome_38 with cum1
    sp "Mmmhhmm- AaaaAAaaaaaAAAAaaahhh!"
    $ add_desire("sp",-30)
    "She orgasms intensely."
    sp "Uhf- Mmh- AaaAaaah..."
    sp "M-Man, t-that..."
    sp "That was unbelievable."
    scene black with dissolve
    "You pull out of [sp.name], with your cock twitching."
    pt "I managed not to cum this time too-"
    pt "But damn- My cock is throbbing!"
    show cut sp_sh_threesome_39 with dissolve
    sp "Uhf... Uhf..."
    sh "That was a really strong orgasm."
    sp "Fuck- yeah it was."
    sp "Damn- [p.name] went a lot harder this time..."
    sh "Hehe, that was the same thing with me..."
    scene black with dissolve
    sh "You didn't cum yet, right [p.name]?"
    p "Not yet, but I'm at the edge."
    sp "I-I think I can go a little bit more if you want..."
    show cut sp_sh_threesome_40 with dissolve
    "They both bend over and present their pussies to you."
    pt "This is unreal..."
    pt "[sh.name]'s petite ass, and [sp.name]'s toned ass..."
    pt "They're both drenched in juices..."
    pt "What should I do?"
    menu:
        "Cum inside [sp.name]":
            p "[sp.name], come here-"
            scene black with dissolve
            image cut sp_sh_threesome_41_sp = Movie(play="cut sp_sh_threesome_41_sp.webm")
            "Begin thrusting wildly inside [sp.name]."
            show cut sp_sh_threesome_41_sp with dissolve
            sp "Mmhm-! Oh-! [p.name]!"
            sp "MMmh- You're going so hard again!"
            sp "F-fuck, I'm still sensitive!"
            pt "[sp.name]'s pussy-"
            pt "Fuck, I'm so close to the edge that I can't even think straight!"
            pt "Her pussy feels so good!"
            pt "I-"
            p "Fuck-"
            p "[sp.name], I'm cumming!"
            sp "Mmhmm- Y-yeees!"
            show cut sp_sh_threesome_42_sp with cum1
            show cut sp_sh_threesome_42_sp with cum2
            show cut sp_sh_threesome_42_sp with cum3
            sp "Oooohhh- mMmmmMMMhhm!"
            "You unload all your cum inside her."
            sp "Y-yes- Mmhmm!"
            sp "[p.name]'s cum... it feels amazing!"
            sp "F-fuck- I think I came again..."
            $ add_desire("sp",-30)
            
        "Cum inside [sh.name]":
            p "[sh.name], come here-"
            image cut sp_sh_threesome_41_sh = Movie(play="cut sp_sh_threesome_41_sh.webm")
            "Begin thrusting wildly inside [sh.name]."
            show cut sp_sh_threesome_41_sh with dissolve
            sh "Mmhmm! Y-Yes-!"
            sh "[p.name]'s cock-! It's so hard!"
            sh "Mmmhmm- Y-You can cum inside okay?"
            sh "Mhmm... J-Just the thought of [p.name]'s cum..."
            sh "I-It almost makes me cum!"
            p "Fuck- I'm about to-"
            sh "Y-yes-!"
            show cut sp_sh_threesome_42_sh with cum1
            show cut sp_sh_threesome_42_sh with cum2
            show cut sp_sh_threesome_42_sh with cum3     
            sh "Mmmhm- AaaAAAaaaaahhhh!!!" 
            "You unload all your cum inside her."
            sh "Mmmhm... T-that's it..."
            sh "[p.name]'s cum... all inside me..."
            sh "It feels so good, I even came again-!"      
            $ add_desire("sh",-30)

        "Cum outside both":
            p "I think I have an idea."
            image cut sp_sh_threesome_41_out = Movie(play="cut sp_sh_threesome_41_out.webm")
            scene black with dissolve
            "You come closer to them, and begin stroking your cock."
            show cut sp_sh_threesome_41_out with dissolve
            sh "Oh, you're gonna do it outside?"
            sp "Mmhm- Uhf... [p.name]'s cum..."
            sp "He's about to shower us in it."
            sh "That's... so hot!"
            pt "Damn, with such a nice view, I can't hold it back anymore!"
            show cut sp_sh_threesome_42_out with cum1
            show cut sp_sh_threesome_42_out with cum2
            show cut sp_sh_threesome_43_out with cum3
            sh "Mmhm- [p.name]'s cum!"
            $ add_desire("sh",-20)
            sp "I-It's so hot-!"
            $ add_desire("sp",-20)
            "You cover them both with your cum."

    scene black with dissolve
    "After some time, you three get cleaned and get up."    
    show cut sp_sh_threesome_after with dissolve
    sp "Hehe, that was {i}amazing{/i}."
    sh "Yes, [sp.name] is right."
    sh "It felt really good..."
    p "That was really something else."
    sh "I think we can skip this period..."
    sp "Yeah- I don't think I can sit down like this hahaha."
    scene black with dissolve
    "You three spend some time resting and chatting in the locker room."
    "Eventually you three get out, hoping no one else notice your absence."
    $ renpy.end_replay()
    $ pass_time(1)
    $ unlock_scene("sp_sh_threesome")
    #$ unlock_achievement("a_sh_library_sex")
    
    scene black with dissolve

    if(timeOfDay=="noon" or timeOfDay=="evening"):
        if(got_changed==False):
            "Eventually, you got changed and went to class."
            $ got_changed =True

        if(timeOfDay=="evening" and weekday=="sat"):
            $ in_class = False
            $ got_changed = False

        jump class  
    else:
        "You end up skipping the last period of class."
        jump main_map  

label pr_ot_threesome:    
    $ start_replay()    
    $ has_seen = has_seen_scene("pr_ot_threesome")
    $ playIfNotPlaying(m_sexy)
    scene black with dissolve
    "You get both [pr.name] and [ot.name] into the locker room."
    show bg locker_boy at blurTransform
    show pr uniform c blush at rightish
    show ot uniform c blush at leftish
    with dissolve
    p "Right, we're finally all here."
    pr "..."
    ot "..."
    "You can feel a little bit of tension in the air."
    p "Is everything ok?"
    show pr surprised with dissolve
    pr "Y-yes-!"
    pr "I-I'm just a little bit nervous, that's all..."
    show ot surprised with dissolve
    ot "Y-Yeah... same..."
    p "Hmmm, that understandable..."
    pt "Looks like they're both to shy to take the lead."
    pt "Let me go ahead then..."
    p "Well, why don't we start taking off our clothes?"
    show ot blush with dissolve
    ot "A-Already-!?"
    show pr blush with dissolve
    pr "O-Okay..."
    pr "I-I think that's a good way to start..."
    ot "If [pr.name] says so..."   

    play sound s_clothes
    scene black with dissolve
    "You three start stripping out of your clothes."
    show cut pr_ot_threesome_prep with dissolve
    pt "Fuck, they look so good together."
    pr "...!"
    "You notice [pr.name] taking a glance at [ot.name]'s breasts."
    pr "T-they're- R-really big..."
    ot "Oh-!"
    ot "T-t-thanks...?"
    pt "They're still a little bit awkward with each other."
    ot "Y-your body..."
    ot "It's v-very beautiful too..."
    pt "That's kinda cute in it's own way, actually."
    p "So... let's begin!"
    pr "O-Oh-! O-Okay!"
    ot "Y-Yes-!"
    ot "I-I think I can start with this..."
    scene black with dissolve
    "[ot.name] approaches while you sit on the bench."
    ot "S-Since I know you like this ..."
    ot "T-that's a good way to start, r-right?"

    image cut pr_ot_threesome_01 = Movie(play="cut pr_ot_threesome_01.webm")
    image cut pr_ot_threesome_02 = Movie(play="cut pr_ot_threesome_02.webm")
    
    image cut pr_ot_threesome_04 = Movie(play="cut pr_ot_threesome_04.webm")
    
    image cut pr_ot_threesome_06 = Movie(play="cut pr_ot_threesome_06.webm")

    show cut pr_ot_threesome_01 with dissolve
    "[ot.name] starts by giving you a titjob."
    pt "Oh- wow!"
    pt "Her breasts feel better than I remember!"
    pr "Oh, y-you can do that!?"
    pr "I-It's swallowing [p.name]'s penis whole!"
    ot "Y-Yes... [p.name] usually likes when I do that..."
    pt "S-she's not wrong!"
    pt "But for some reasons this feels better than the other times..."
    pt "Is this because [pr.name] is here?"
    show cut pr_ot_threesome_02 with dissolve
    "She begins moving faster, licking the tip of your penis."
    p "D-damn- T-that feels good!"
    pt "Stroking my cock with her breasts- and licking the tip like this-!"
    pt "Fuck, this is amazing!"
    pr "Oooh-!"
    pr "Y-You can even do that..."
    "You can feel a little bit of jealousy on [pr.name]'s voice."
    pr "[p.name]'s penis looks so hard..."
    pr "I wish mine were big enough to do that."    
    show cut pr_ot_threesome_03 with dissolve
    "[ot.name] stops her titjob, letting your cock rest in between her breasts."
    ot "...But yours should be big enough to do this though."
    pr "Y-You really think so?"
    ot "Yeah? H-haven't you two tried already?"
    pr "N-No, actually..."
    ot "It's not that hard..."
    ot "And [p.name] really likes it."
    pt "Agreed."
    ot "Wanna try?"
    pr "W-well..."
    pr "What do you think, [p.name]?"
    p "I think it would feel amazing."
    "She blushes a little bit harder."
    pr "I-If that's the case..."
    scene black with dissolve
    ot "Let's switch places then."
    ot "Now just use your hands to squeeze your boobs around his penis."
    pr "L-Like this?"
    show cut pr_ot_threesome_04 with dissolve
    "Aided by [ot.name], [pr.name] starts giving you a titjob."
    pr "A-Am I doing it right?"
    ot "Yeah! Just keep up like this!"
    pr "I can feel [p.name]'s hardness through my breasts..."
    pr "Does it feel good?"
    p "T-that feels great!"
    pt "D-damn- I thought she'd be a bit more clumsy but-"
    pt "This feels really, {i}really{/i} good!"
    ot "See, what did I tell you?"
    ot "I bet [p.name] is loving it!"
    pt "S-she's not wrong!"
    pr "Mmmhmm..."
    pr "Is this precum already?"
    "[pr.name]'s eyes are glued to your penis."
    pt "Looks like she's enjoying herself."
    pt "But I don't think I can keep taking this anymore-"
    show cut pr_ot_threesome_05 with dissolve
    p "G-girls..."
    "They both stop and look at you."
    pr "Hm?"
    ot "What is it?"
    p "If you keep up like this I'm gonna cum-"
    ot "Oh, already?"
    p "Yeah, so I wanna try something out."
    scene black with dissolve
    pt "Just do it like this-"
    "You gesture both to squeeze in between your legs."
    show cut pr_ot_threesome_06 with dissolve
    pt "Fuck- that's it!"
    pt "A double titjob!"
    pr "D-does it feel good?"
    pt "The softness of both her breasts..."
    pt "Squeezing into my dick..."
    p "It feels like heaven!"
    ot "Hehe, I'm glad."
    ot "I didn't know this would work-"
    ot "[whisper]I thought this only worked in doujinshis..."
    pt "Damn-"
    pt "Having both their breasts squeezing cock like this..."
    ot "Oh- It's pulsating already-!"
    pr "That means [p.name] is about to cum..."
    pt "And they talking over it like this..."
    pt "Fuck!"
    p "I-I'm gonna-"    
    show cut pr_ot_threesome_07 with cum1
    show cut pr_ot_threesome_07 with cum2
    show cut pr_ot_threesome_08 with cum3
    pt "Fuck, I came!"
    pr "Oooh-!"
    ot "T-that was a big one!"
    pr "[p.name]'s cum..."
    pr "Y-you came so much!"
    p "H-how could I {i}not{/i}!?"
    p "You two were amazing."
    scene black with dissolve
    "Still hard, you get up."
    show cut pr_ot_threesome_09 with dissolve
    p "Now we can begin it for real."
    ot "Oh- Y-You're still this hard!?"
    pr "T-that's..."
    pr "[p.name]'s penis- It looks so hard..."
    pr "Hmm..."
    pr "[ot.name]... do you mind if I go first?"
    ot "Oh- N-not at all!"
    pt "The look on [pr.name]'s face..."
    pt "Yeah, she's 100\% turned on."
    pr "If so..."

    
   
    
    image cut pr_ot_threesome_10 = Movie(play="cut pr_ot_threesome_10.webm")
    image cut pr_ot_threesome_11 = Movie(play="cut pr_ot_threesome_11.webm")
    image cut pr_ot_threesome_12 = Movie(play="cut pr_ot_threesome_12.webm")
    image cut pr_ot_threesome_13 = Movie(play="cut pr_ot_threesome_13.webm")
    image cut pr_ot_threesome_14 = Movie(play="cut pr_ot_threesome_14.webm")
    image cut pr_ot_threesome_15 = Movie(play="cut pr_ot_threesome_15.webm")
    image cut pr_ot_threesome_16 = Movie(play="cut pr_ot_threesome_16.webm")
    image cut pr_ot_threesome_17 = Movie(play="cut pr_ot_threesome_17.webm")
    image cut pr_ot_threesome_18 = Movie(play="cut pr_ot_threesome_18.webm")
    image cut pr_ot_threesome_19 = Movie(play="cut pr_ot_threesome_19.webm")
    image cut pr_ot_threesome_20 = Movie(play="cut pr_ot_threesome_20.webm")

    scene black with dissolve
    "You lay on the ground."
    "Immediately, [pr.name] gets on top of you."
    p "[ot.name], come here too..."
    "You gesture for her to bring her lower body close to your face."
    show cut pr_ot_threesome_10 with dissolve
    "[pr.name] slides your cock inside her pussy."
    pr "Mmmhm- J-Just like I thought-!"
    pr "Mhm-! Y-you're so hard!"
    pt "Fuck, she's so wet!"
    pr "Mmhm... A-aah..."
    pr "T-this feels so good..."
    pt "[pr.name] is enjoying herself..."
    pt "Meanwhile..."
    show cut pr_ot_threesome_13 with dissolve
    "You start licking [ot.name]'s pussy."
    ot "Oh- Y-you're d-doing that!?"
    pt "Looks like she's a bit surprised."
    pt "Fuck- having [ot.name]'s pussy so close, while fucking [pr.name]-!"
    pt "This is amazing!"
    ot "Mmmhm- T-that feels r-really good!"
    "[ot.name]'s pussy starts dripping as you keep pressing your tongue against her clit."
    ot "Aaaaah... Mhm-!"
    pt "F-fuck, this feels so erotic."
    show cut pr_ot_threesome_12 with dissolve
    pr "Mmmhm... Mmmhm-!"
    pt "[pr.name]'s pussy feel so great-"
    pt "I can tell she's getting wetter every time I thrust."
    pr "[p.name]... [p.name]'s cock..."
    pr "It feels really good [heartEmoji]"
    show cut pr_ot_threesome_11 with dissolve
    ot "Mmhm- I-I b-bet it does-..."
    ot "Mmhm-!"
    "[ot.name] can't contain her moans."
    ot "[pr.name]..."
    ot "[p.name]- I-Is really good, isn't he?"
    show cut pr_ot_threesome_10 with dissolve
    pr "Y-yes... H-he's amazing-!"
    pt "Hearing that..."
    pt "I can't help but go harder!"
    show cut pr_ot_threesome_14 with dissolve
    pr "OooOoooh-!"
    pr "I-It's going even deeper!"
    pr "MmmHmmm-!"
    "You can feel [pr.name]'s pussy contracting around your cock."
    pt "Fuck, this is so good!"
    show cut pr_ot_threesome_15 with dissolve
    "Without even noticing, you start going harder on [ot.name] too."
    ot "Ooh- [p.name]-!"
    ot "T-that-! That feels really good!"
    ot "Mmmhm-!"
    pt "I can't see them, but-"
    pt "I bet [ot.name] is making a really lewd face right now!"
    show cut pr_ot_threesome_16 with dissolve
    pr "Mmhmm- Y-yes..."
    ot "aaAaah- Mmmhm-!"
    "Their moans start blending into each other."
    "You three's lewd sounds keep echoing through the locker."
    pt "Fuck-!"
    show cut pr_ot_threesome_17 with dissolve
    "[ot.name] starts putting more weight into your face."
    pt "Her legs are starting to give in."
    ot "Ohh- Mmmhmm-!"
    "The added pressure makes her moan even louder!"
    ot "Mmmhm- [p.name]-!"
    ot "T-that's it-!"
    pr "Mmhmm- I-I-"
    pr "I b-bet that feels good- Mmmhm-!"
    pt "The tone of [pr.name]'s voice-"
    pt "Looks like she's already close to the edge."
    pt "If so-"
    show cut pr_ot_threesome_18 with vpunch
    pr "OoOOOOh-! [p.name]-!"
    "You start thrusting even deeper and faster-!"
    pr "T-that-!"
    pr "T-that feels even better-!"
    pr "I-It's s-so d-deep- Mmmhm-!"
    ot "[pr.name]- Y-your breasts-"
    show cut pr_ot_threesome_19 with dissolve
    ot "[whisper] t-they're bouncing really hard-"
    ot "[whisper] this is so hot-!"
    "You can barely hear [ot.name]'s whispers."
    pt "F-fuck, I wish I could see them-!"
    pt "B-But having them both like this-"
    show cut pr_ot_threesome_20 with dissolve
    "The movement between you three start to synchronize."
    pt "This is the best!"
    pr "Oh- [p.name]-! Mmmhmm-!"
    pr "I-I'm- I'm a-about to-!"
    ot "T-that must feel so- Mmmh!"
    ot "D-don't hold back [pr.name]-!"
    pr "T-this-!"
    pr "I'm gonna-!"    
    show cut pr_ot_threesome_21 with cum1
    pr "Mmmmhm- AaaaAAAAAaaaaAaaahh-!"
    $ add_desire("pr",-30)
    pr "Uhf- Mmmhm-!"
    pr "I-I..."
    pr "I came..."
    pr "Oooh- [p.name]..."
    pr "Y-you are so good..."    
    scene black with dissolve
    "With [pr.name]'s orgasm, you take a moment to stop."   
    
   
    
    image cut pr_ot_threesome_23 = Movie(play="cut pr_ot_threesome_23.webm")
    image cut pr_ot_threesome_24 = Movie(play="cut pr_ot_threesome_24.webm")
    image cut pr_ot_threesome_25 = Movie(play="cut pr_ot_threesome_25.webm")
    image cut pr_ot_threesome_26 = Movie(play="cut pr_ot_threesome_26.webm")
    image cut pr_ot_threesome_27 = Movie(play="cut pr_ot_threesome_27.webm")
    image cut pr_ot_threesome_28 = Movie(play="cut pr_ot_threesome_28.webm")
    image cut pr_ot_threesome_29 = Movie(play="cut pr_ot_threesome_29.webm")
    image cut pr_ot_threesome_30 = Movie(play="cut pr_ot_threesome_30.webm")
    image cut pr_ot_threesome_31 = Movie(play="cut pr_ot_threesome_31.webm")
    image cut pr_ot_threesome_32 = Movie(play="cut pr_ot_threesome_32.webm")
    
    
    show cut pr_ot_threesome_22 with dissolve 
    "Still rock hard, you get up."
    pt "Damn- They look really hot like this."
    pr "Y-You're still this hard..."
    pr "You didn't cum?"
    p "Not yet- I wanna make this last."
    ot "[p.name]- I-I was almost cumming to..."
    ot "Y-You can go again?"
    p "Yep!"
    pr "I'd help b-but..."
    pr "L-let me rest a little bit..."
    p "Don't worry, it's okay."
    scene black with dissolve
    "[ot.name] gets up, and puts herself between you and the lockers."
    ot "L-let's do it like this- okay?"
    "She bends over and looks back at you."
    pt "Fuck- I can't resist this-"
    show cut pr_ot_threesome_23 with dissolve
    "You slide your cock inside [ot.name]."
    ot "Oooh-! T-that's it!"
    pt "[ot.name]'s pussy is so wet-!"
    pt "No wonder she was close to cumming."
    ot "Oooh- Mmmhm~"
    "She starts moaning pretty much instantly."
    show cut pr_ot_threesome_24 with dissolve
    pt "Damn- [ot.name]'s round butt looks so good from this angle!"
    pt "And her pussy feels so good!"
    ot "Mmmhmm~ Aaaahh-!"
    pt "She's still moaning pretty loud."   
    "You notice [pr.name] glancing at you and [ot.name]."
    show cut pr_ot_threesome_25 with dissolve
    pr "T-that-"
    "She says between heavy breaths."
    pr "T-that must feel really good..."
    pt "She may be tired- but she still looks really horny."
    pt "Is this awakening something in her?"
    ot "[p.name]- C-can you go harder-?"
    pt "D-damn-"
    pt "Of course I will!"
    show cut pr_ot_threesome_26 with dissolve
    ot "Oooh- T-that's it, that's it-!"
    "You begin going deeper into [ot.name]."
    "You hear a loud splash every time you thrust."
    pt "She's literally dripping wet!"
    ot "Ohh- T-that feels so goooood~!"
    show cut pr_ot_threesome_27 with dissolve
    pt "Her pussy keep sucking me in-!"
    ot "Mmmhm-! Aaaahh-!"
    ot "[p.name]'s cock-!"
    ot "I-It's the best-!"
    "[ot.name] starts moaning progressively louder."
    pr "[ot.name]'s pussy-"
    show cut pr_ot_threesome_28 with dissolve
    pr "[p.name]'s cock is stretching it all out-!"
    pt "[pr.name] is staring pretty hard at my and [ot.name]'s parts-"
    pt "I can't tell why, but this feels so hot!"
    pr "T-this..."
    pr "This must feel so good-"
    pr "I can't look away-!"
    pt "Fuck- I'm already getting close-"
    show cut pr_ot_threesome_29 with dissolve
    "Instinctively, you start thrusting faster and faster."
    ot "Oooh-! [p.name]-!"
    ot "S-so f-fast-! Mmmhmm-!"
    ot "Mmh- Aaahh- Ooh-!"
    pt "Damn- [ot.name]'s pussy feels amazing!"
    pt "And her breasts bouncing around like that-"
    pt "I can't keep my eyes away from them-!"
    show cut pr_ot_threesome_30 with dissolve
    pr "Mmhmm- I-I can't contain myself..."
    pr "[ot.name]'s moans-"
    pr "T-that must be feeling amazing."
    pr "I wish I- Mmmhm-!"   
    show cut pr_ot_threesome_31 with dissolve
    pt "Oh, [pr.name] is touching herself!"
    pt "Fuck, she really {i}is{/i} all that horny!"
    pr "Mmhmn-!"
    pr "[p.name]'s cock..."
    pr "[ot.name]- She's moaning so hard..."
    pr "[whisper]I-I want that..."
    pt "With [pr.name] watching us like that-"
    pt "Time to finish this!"
    show cut pr_ot_threesome_32 with dissolve   
    "You pick up the pace one final time."
    ot "Mmmhm-! [p.name]-!"
    ot "T-that's it-! I-I'm already-"
    ot "Aaah-!"
    ot "I-I'm gonna cum-!"
    "You end it with one last thrust."    
    show cut pr_ot_threesome_33 with cum1
    ot "Ooooh~ Mmmhhh aaaAAAAaaaaAAAAaahhh-!"
    $ add_desire("ot",-30)
    ot "Oohhh~ Uuhhff..."
    ot "T-that~"
    ot "I never had one so intense~"
    
    scene black with dissolve
    "[ot.name]'s legs give out, and she falls to the ground."
    
    show cut pr_ot_threesome_34 with dissolve
    ot "Wait- Y-you didn't cum!?"
    pr "I-I thought you were about to-"
    p "Like I said- I wanted this one to last."
    p "But I'm already on the edge."
    pt "I've never been so close to the edge before-"
    pt "Fuck, I can barely think straight."
    p "Get up you two, and stand against the locker."
    pr "Oh- O-okay."
    ot "O-okay..."
    scene black with dissolve
    show cut pr_ot_threesome_35 with dissolve
    pr "You mean like this?"
    ot "Uuhf... Y-yeah, l-like this?"   
    show cut pr_ot_threesome_36 with dissolve
    "They both stick their butts towards you."
    p "Y-yeah- that's perfect."
    pt "Fuck, I can barely talk straight."
    pt "I better do this while I'm still able to think!"    
    pt "What should I do?"
    menu:
        "Cum inside [pr.name]":
            p "[pr.name]..."
            scene black with dissolve
            pr "W-wait- Y-you're-!"
            "You slide you cock inside [pr.name]."
            image cut pr_ot_threesome_37_pr = Movie(play="cut pr_ot_threesome_37_pr.webm")
            show cut pr_ot_threesome_37_pr with dissolve
            "Begin thrusting wildly inside her."
            pr "Ooooh- [p.name]-!"
            pr "T-that-! Mmmhmmm-!"
            pr "I-I love that-!"
            pr "Y-Your cock- All the way inside-!"
            pr "Mmmhmm-!"
            "You keep thrusting, your vision flashing white with every thrust."
            pr "Y-Your cock is throbbing so much-!"
            pr "I-I'm-"
            pr "I'm about to go again-!"
            "Release finally comes."            
            show cut pr_ot_threesome_38_pr with cum1
            show cut pr_ot_threesome_38_pr with cum2
            show cut pr_ot_threesome_38_pr with cum3
            pr "Oh- Mmmmhmmmmm-!"
            pr "AaaAAaaaaahh-!"
            $ add_desire("pr",-30)
            pr "A-All y-your cum-"
            pr "D-deep inside me..."
            pr "I-I..."
            pr "I love it [heartEmoji]"
            
        "Cum inside [ot.name]":
            p "[ot.name]..."
            scene black with dissolve
            ot "Oh Y-you're gonna-!"
            "You slide you cock inside [ot.name]."
            image cut pr_ot_threesome_37_ot = Movie(play="cut pr_ot_threesome_37_ot.webm")
            show cut pr_ot_threesome_37_ot with dissolve
            "Begin thrusting wildly inside her."
            ot "[p.name]-! W-wait, I'm still really sensitive!"
            ot "Mmmhmm-! AaaaAAAaaahh!"
            ot "T-this-!"
            ot "Fuck- T-this feels even better-!"
            ot "F-fuuuckk meeee~"
            "You keep thrusting, your vision flashing white with every thrust."
            ot "Oooh-!"
            ot "S-So- C-close!"
            ot "I'm-!"
            ot "I'm about to cum again-!"
            "Release finally comes."
            show cut pr_ot_threesome_38_ot with cum1
            show cut pr_ot_threesome_38_ot with cum2
            show cut pr_ot_threesome_38_ot with cum3
            ot "Mmmmm-! AaaAAAAAAAAaaaaAaaahhh~!"
            $ add_desire("ot",-30)
            ot "Uhf... Mmmhm..."
            ot "Aaahh..."
            ot "T-that..."
            ot "T-that was so sudden..."
            ot "I-I didn't know I could go twice like this~"

        "Cum outside both":
            p "I think I have an idea."
            image cut pr_ot_threesome_37_out = Movie(play="cut pr_ot_threesome_37_out.webm")
            scene black with dissolve
            "You come closer to them, and begin stroking your cock."
            show cut pr_ot_threesome_37_out with dissolve
            ot "Oh- Y-You're stroking your cock-"
            pr "[p.name]'s cock..."
            pt "Fuck- They look so good like that-"
            pt "I don't even care anymore-!"
            show cut pr_ot_threesome_38_out with cum1
            show cut pr_ot_threesome_38_out with cum2
            show cut pr_ot_threesome_39_out with cum3
            "You cum over their bodies."
            pr "Ooooooh-! [p.name]'s cum-!"
            $ add_desire("pr",-20)
            ot "I-It's so hot!"
            $ add_desire("ot",-20)
            ot "T-that's-"
            ot "That's so much cum [heartEmoji]"
            pr "This feels so hot..."
            pt "Fuck- their asses covered in my cum-"
            pt "D-damn- I wish I could go again, but at this rate I'll end up passing out."

    scene black with dissolve
    "After some time, you three get cleaned and get up."
    show cut pr_ot_threesome_after with dissolve
    ot "T-that was..."
    ot "Really, {i}really, {b}really{/b}{/i} good."
    ot "I-I've never came so hard like this..."
    pr "Y-yes..."
    pr "That was-"
    pr "W-way better than I expected..."
    pr "I feel so erotic-"
    p "Fuck, and I feel really tired."
    p "Let's take this period off and rest."
    pr "Yeah- We better do that."
    scene black with dissolve
    "You three spend some time resting and chatting in the locker room."
    "Eventually you three get out, hoping no one else notice your absence."
    $ renpy.end_replay()
    $ pass_time(1)
    $ unlock_scene("pr_ot_threesome")
    #$ unlock_achievement("a_sh_library_sex")
    
    scene black with dissolve

    if(timeOfDay=="noon" or timeOfDay=="evening"):
        if(got_changed==False):
            "Eventually, you got changed and went to class."
            $ got_changed =True

        if(timeOfDay=="evening" and weekday=="sat"):
            $ in_class = False
            $ got_changed = False

        jump class  
    else:
        "You end up skipping the last period of class."
        jump main_map  

label pr_oj_threesome:    
    $ start_replay()    
    $ has_seen = has_seen_scene("pr_oj_threesome")
    $ playIfNotPlaying(m_sexy)
    scene black with dissolve
    "You get both [pr.name] and [oj.name] into the locker room."
    show bg locker_boy at blurTransform
    show pr uniform c blush at rightish
    show oj uniform c neutral at leftish
    with dissolve
    p "Right, we're finally all here."
    oj "Hey there, [pr.name]."
    pr "Oh- H-Hi [oj.name]."
    oj "You don't need to be nervous, you know?"
    show oj happy with dissolve
    oj "Let's enjoy this."
    show pr surprised with dissolve
    pr "Oh- Y-Yeah! Okay!"
    oj "You're so cute."
    show pr blush with dissolve
    pr "T-thanks...?"
    show oj neutral with dissolve
    oj "Let's not leave [p.name] waiting, then."


    play sound s_clothes
    scene black with dissolve
    "You three start stripping out of your clothes."
    show cut pr_oj_threesome_prep with dissolve
    p "Wow, you two look so good."
    oj "Fufu- Of course I do."
    pr "Eh- T-thanks!"
    oj "How does it feel to have two gorgeous beauties just for you?"
    pt "Wow, her ego is still the same."
    pt "But I wouldn't disagree with her."
    p "Feels like a dream."
    pr "..."
    "You notice [pr.name] blushing more than usual."
    p "We'll go at our own pace."
    "You say that to [pr.name], and she nods back."
    oj "What are we waiting for?"
    oj "Let's start!"

    scene black with dissolve

    "[oj.name] pushes you into the bench- and finishes pulling out your clothes."
    oj "Fufu- You're already this hard..."
    oj "Does he get like that with you too, [pr.name]?"
    pr "Y-yes- Pretty much instantly."
    oj "Of course he does."
    

    image cut pr_oj_threesome_01 = Movie(play="cut pr_oj_threesome_01.webm")
    image cut pr_oj_threesome_02 = Movie(play="cut pr_oj_threesome_02.webm")
    image cut pr_oj_threesome_03 = Movie(play="cut pr_oj_threesome_03.webm")
    
    image cut pr_oj_threesome_05 = Movie(play="cut pr_oj_threesome_05.webm")
    image cut pr_oj_threesome_06 = Movie(play="cut pr_oj_threesome_06.webm")
    image cut pr_oj_threesome_07 = Movie(play="cut pr_oj_threesome_07.webm")
    image cut pr_oj_threesome_08 = Movie(play="cut pr_oj_threesome_08.webm")

    show cut pr_oj_threesome_01 with dissolve
    "[oj.name] grabs your shaft, and starts stroking your cock's head."
    oj "Fufu- Let's tease you for a little bit."
    oj "How does it feel? Good?"
    "You nod."
    pt "Fuck- even if it's just the tip-"
    pr "S-so you can do that too..."
    "[pr.name] keeps looking at [oj.name] playing with your cock."
    show cut pr_oj_threesome_02 with dissolve
    oj "Hmmm... how about now?"
    "She switches the position, now caressing you cock with the palm of her hand."
    pt "Damn- That feels good."
    oj "Fufu..."
    oj "My hand is getting sticky- Could this be precum?"
    pr "A-already?"
    "[pr.name] lets that out in surprise."
    oj "Fufu- that's cute."
    show cut pr_oj_threesome_03 with dissolve
    "[oj.name] switches to a proper handjob."
    oj "You're already this close to the edge- but you gotta hold on."
    oj "It's [pr.name] who's gonna finish you off."
    pr "Wait- Me!?"
    oj "Yeah- It wouldn't be fun for you to just stand there and watch, would it?"
    pr "I guess it wouldn't..."
    pt "H-How can she keep talking so casually while still stroking a dick!?"
    oj "Here- come here."
    scene black with dissolve
    "[oj.name] lets go of your cock, giving space for [pr.name] to come in."
    show cut pr_oj_threesome_04 with dissolve
    pr "Oh wow- [p.name] is pulsating already."
    oj "It's because he can't resist me."
    "She says that, while forming a smug smile."
    "[pr.name] looks at you."
    pr "Y-you're okay?"
    p "Y-yeah- I think I can hold on a little bit more."
    pr "Okay then-"
    show cut pr_oj_threesome_05 with dissolve
    "[pr.name] starts giving you a blowjob."
    oj "Oh yeah- that must feel good."
    p "Y-Yeah-!"
    oj "She's doing a great job..."
    oj "You must be loving that."
    pr "Mmmhm... *slrp*"
    oj "Fufu, that {i}is{/i} hot."
    oj "Let's make it hotter."
    show cut pr_oj_threesome_07 with vpunch
    "[oj.name] grabs [pr.name]'s head, and starts pushing her to go deeper."
    pr "Mmmmhmm-!"
    pt "Fuck-! T-this feels better than it was supposed to!"
    show cut pr_oj_threesome_06 with dissolve
    oj "Yes- Keep going like that."
    pr "Mmhm-!!!"
    "[pr.name] makes noises in protest."
    oj "No, no, I know you can take it."
    oj "Look- [p.name] is loving it."
    pt "Fuck- I can't say this isn't hot."
    pt "But [pr.name] doesn't look very comfortable."
    scene black with dissolve
    p "Actually- how about we change things up."
    oj "What do you mean?"
    "[pr.name] lets go of you cock."
    pr "Uhf... Y-yeah- L-let's change it up."
    oj "Oh- O-okay then."
    "You gesture for both of them to approach."
    show cut pr_oj_threesome_08 with dissolve
    oj "Hhmmm- Is this how you want it?"
    "Both of them start caressing your cock with their tongues."
    pr "Mhmm... *slrp*- [p.name]'s cock..."
    "[pr.name] keeps licking your glans, while [oj.name] focuses on your shaft."
    pt "Fuck- This feels amazing!"
    oj "Mhm- *slrp* you're almost there, aren't you?"
    pr "Yes- *slrp* I can feel it coming..."
    pt "D-damn- They're not wrong- I'm at the edge!"
    "[oj.name] looks you in the eye."
    oj "Don't hold back."
    pt "Damn-"
    show cut pr_oj_threesome_09 with cum1
    show cut pr_oj_threesome_09 with cum2
    show cut pr_oj_threesome_10 with cum3
    "You end up cumming all over their faces."
    oj "Mmmhmm- Yeees~"
    pr "[p.name]'s cum..."
    pr "S-so hot...!"
    scene black with dissolve
    "You stand up."
    show cut pr_oj_threesome_11 with dissolve
    pr "Oooh... s-still hard..."
    oj "It's not gonna go down that easily, isn't it?"
    pt "Even if I just came- I'm still rock hard."
    pt "But how could I {i}not{/i} be!?"
    oj "Fufu... Now begins the fun part."
    oj "[pr.name], you can take him first."
    pr "Oh- O-okay..."
    pr "[p.name]..."

    scene black with dissolve    
    
    image cut pr_oj_threesome_12 = Movie(play="cut pr_oj_threesome_12.webm")
    image cut pr_oj_threesome_13 = Movie(play="cut pr_oj_threesome_13.webm")
    image cut pr_oj_threesome_14 = Movie(play="cut pr_oj_threesome_14.webm")
    image cut pr_oj_threesome_15 = Movie(play="cut pr_oj_threesome_15.webm")
    image cut pr_oj_threesome_16 = Movie(play="cut pr_oj_threesome_16.webm")
    image cut pr_oj_threesome_17 = Movie(play="cut pr_oj_threesome_17.webm")
    image cut pr_oj_threesome_18 = Movie(play="cut pr_oj_threesome_18.webm")
    image cut pr_oj_threesome_19 = Movie(play="cut pr_oj_threesome_19.webm")
    image cut pr_oj_threesome_20 = Movie(play="cut pr_oj_threesome_20.webm")
    image cut pr_oj_threesome_21 = Movie(play="cut pr_oj_threesome_21.webm")
    image cut pr_oj_threesome_22 = Movie(play="cut pr_oj_threesome_22.webm")
    image cut pr_oj_threesome_23 = Movie(play="cut pr_oj_threesome_23.webm")
    image cut pr_oj_threesome_24 = Movie(play="cut pr_oj_threesome_24.webm")
    image cut pr_oj_threesome_25 = Movie(play="cut pr_oj_threesome_25.webm")
    image cut pr_oj_threesome_26 = Movie(play="cut pr_oj_threesome_26.webm")
    image cut pr_oj_threesome_27 = Movie(play="cut pr_oj_threesome_27.webm")

    "You lay [pr.name] on the ground, and [oj.name] sits beside both of you."
    p "I'm gonna put it in, ok?"
    pr "Y-yeah- Go ahead."
    oj "You two are so cute."
    show cut pr_oj_threesome_12 with dissolve
    "You insert your cock inside [pr.name]."
    pr "Mmmhm-!"
    pt "D-damn! She's really wet- but still tight!"
    pt "She must be nervous with [oj.name] here with us."
    pr "Mmhm- Aaaah..."
    pr "It feels good..."
    oj "Wow, I'm kinda jealous."
    show cut pr_oj_threesome_13 with dissolve
    "[oj.name] says that, with a smug smile."
    oj "Such passionate fucking."
    oj "You're really gentle with her, that's so cute."
    oj "We don't usually do it like that, do we?"
    pt "She's teasing me..."
    show cut pr_oj_threesome_14 with dissolve
    pt "[oj.name]..."
    pt "Her body is amazing, specially her chest..."
    pt "She's teasing me right now, but I know she'll fold once I get to her."
    pr "Mmmhm... [p.name]..."
    show cut pr_oj_threesome_15 with dissolve
    "You shift your focus to [pr.name]."
    pt "[pr.name] is amazing as well."
    pt "To the point where it's hard to resist..."
    pr "[p.name]-"
    pr "You can go faster..."
    show cut pr_oj_threesome_13 with dissolve
    oj "Yes [p.name], why don't you try going faster?"
    pt "... such a damn tease."
    show cut pr_oj_threesome_16 with dissolve
    "You start thrusting more aggressively."
    pr "Mhm-! Y-Yes-!"
    "You can feel her pussy contracting around your dick."
    pt "Damn- [pr.name]'s pussy is something else."
    pt "She moans harder every time I thrust."
    pr "Mmhm-! A-aah-!"
    show cut pr_oj_threesome_17 with dissolve
    oj "Yeah, give it to her."
    "[oj.name] shifts her position so she's slightly over [pr.name]."
    oj "Fufu, this is a great view, by the way."
    oj "You're such a lucky girl, [pr.name]."
    oj "[p.name]'s cock is amazing, isn't it?"
    pr "Mmmhm- Aaaah-!"
    show cut pr_oj_threesome_18 with dissolve
    pt "[pr.name] can only moan in response."
    pt "Her pussy- It keeps getting wetter and tighter."
    pt "I can barely control my hips!"
    pr "Mmhmm... Mmmhm!"
    pt "Such cute moans."
    pt "[pr.name]'s body..."
    show cut pr_oj_threesome_19 with dissolve
    pt "And [oj.name]'s ..."
    pt "Damn- They're both so hot!"
    pt "Having both of them with me-"
    pt "I don't think I can hold back anymore!"
    show cut pr_oj_threesome_20 with dissolve
    "You start thrusting violently."
    pr "Oh- [p.name]-! That-"
    pr "Mmhm-! T-that's it!"
    "[pr.name]'s eyes roll with pleasure."
    pt "Fuck- She's so wet!"
    pr "Mmmh- Aaah- Y-yes~"
    "Her breasts bounce with your movement."
    show cut pr_oj_threesome_21 with dissolve
    oj "Oh, yeeees~"
    oj "Those breasts sure look amazing."
    oj "You're really hot, did you know that [pr.name]?"
    pr "Mmmhm- Aaaaah-!"
    oj "Fufu- I'll take that as a yes."
    show cut pr_oj_threesome_23 with dissolve
    pt "... not only [pr.name], [oj.name]."
    pt "Damn- Her breasts look amazing from this angle."
    pt "[oj.name]..."
    pt "I'll give her something a little bit later."
    show cut pr_oj_threesome_22 with dissolve
    pr "Uhf- Mmmhm! Aaah~!"
    "[pr.name] moans get louder and louder."
    pt "She must be really close to her edge."
        
    if(persistent.content_lesbian):
        oj "Let me help you a little bit [pr.name]..."
        pr "Wha-"
        show cut pr_oj_threesome_24 with vpunch
        pr "Wait- [oj.name]!?"
        "[oj.name] leans in and starts sucking on [pr.name]'s nipple."
        pr "Wha- T-that-!"
        pr "Mmmhmm-! W-what are you doing!?"
        show cut pr_oj_threesome_25 with dissolve
        oj "Mhm~!"
        "She answers with a tiny, sharp moan."
        pt "D-damn- she's really holding onto it!"
        pt "I'm kinda jealous, honestly."
        "She's sucking with enough force to lift [pr.name] breasts."
        show cut pr_oj_threesome_26 with dissolve
        pr "That- Mhm!"
        pr "That actually feels good-!"
        pr "I'm- Mhhm-!"
        pt "Damn- that's hot."
        show cut pr_oj_threesome_27 with dissolve
        pt "... I never thought I'd see something like this."
        pt "This whole thing is just too erotic-!"
        pr "Mmmhm- AaaAAah-!"
        pr "[p.name]- [oj.name]- I'm-!"
        pr "I-I'm almost-"
    else:
        pr "[p.name]... I-I'm-"
        pr "I'm almost there."
        pt "Let's finish this-"
    show cut pr_oj_threesome_28 with cum1
    pr "MMMhhmm-! AaaaAAAAaaaAaah~!"    
    $ add_desire("pr",-30)
    "Her hips shake with her orgasm."
    pr "Uhhff... [p.name]..."
    pr "T-that's amazing!"
    scene black with dissolve
    pt "Okay, I've managed to hold back my own orgasm."
    pt "Gotta be ready for [oj.name]."
    show cut pr_oj_threesome_29 with dissolve
    oj "Oh, you're hard already?"
    oj "Don't tell me you didn't cum with [pr.name]."
    pr "H-He didn't..."
    "[pr.name] says that, while lying on the ground."
    p "I wanna make this one last."
    oj "Oh my~"
    oj "We're gonna have fun [heartEmoji]"
    pr "I-I'm a bit tired so..."

    scene black with dissolve

    image cut pr_oj_threesome_30 = Movie(play="cut pr_oj_threesome_30.webm")
    image cut pr_oj_threesome_31 = Movie(play="cut pr_oj_threesome_31.webm")
    image cut pr_oj_threesome_32 = Movie(play="cut pr_oj_threesome_32.webm")
    image cut pr_oj_threesome_33 = Movie(play="cut pr_oj_threesome_33.webm")
    image cut pr_oj_threesome_34 = Movie(play="cut pr_oj_threesome_34.webm")
    image cut pr_oj_threesome_35 = Movie(play="cut pr_oj_threesome_35.webm")
    image cut pr_oj_threesome_36 = Movie(play="cut pr_oj_threesome_36.webm")
    image cut pr_oj_threesome_37 = Movie(play="cut pr_oj_threesome_37.webm")
    image cut pr_oj_threesome_38 = Movie(play="cut pr_oj_threesome_38.webm")
    image cut pr_oj_threesome_39 = Movie(play="cut pr_oj_threesome_39.webm")
    image cut pr_oj_threesome_40 = Movie(play="cut pr_oj_threesome_40.webm")
    image cut pr_oj_threesome_41 = Movie(play="cut pr_oj_threesome_41.webm")
    
    oj "Don't worry- leave this to me."
    "[oj.name] immediately sits on top of you."
    "She forces your cock inside her."
    show cut pr_oj_threesome_30 with dissolve
    oj "Oh yes, I've been waiting for this."
    oj "[p.name]'s cock~"
    pt "[oj.name] is already dripping wet!"
    pt "Did she get this way just from teasing me and [pr.name]?"
    oj "Mmmhmm~ So good!"
    show cut pr_oj_threesome_31 with dissolve
    "[pr.name] sits silently watching you both."
    oj "Oh, looking at [pr.name], are we?"
    oj "Fufu, you're with me now."    
    show cut pr_oj_threesome_30 with dissolve
    oj "Eyes on me."
    p "With pleasure."    
    pt "Though, I wonder how this looks from [pr.name]'s perspective."
    show cut pr_oj_threesome_33 with dissolve
    pt "[oj.name]'s got a pretty nice ass, after all"
    pt "Fuck- this feels good."
    pt "[oj.name] is really amazing!"
    show cut pr_oj_threesome_32 with dissolve
    pt "Her body..."
    pt "Her pussy and breasts, so close to me."
    pt "Fuck- She's so hot."
    pt "No wonder she's so full of herself."
    pt "I gotta pick up the pace."

    show cut pr_oj_threesome_34 with dissolve
    "You begin thrusting harder."
    oj "Oh~ Yes!"
    oj "Fufu, I guess you can't resist me after all."
    pt "D-damn- Pleasure rushes through my cock every time I move."


    show cut pr_oj_threesome_35 with dissolve
    oj "Mmhm- Y-Yes..."
    oj "Keep going- This feels {i}really good{/i}..."
    oj "[p.name]'s cock is really the best!"
    oj "Don't you agree [pr.name]?"
    show cut pr_oj_threesome_36 with dissolve
    pr "Oh- Y-Yes, i-it is!"
    "[pr.name] looks away blushing."
    pr "... that must feel really good indeed."
    pt "She's getting horny again, I can tell."
    pt "... but I think that's inevitable from this situation."
    show cut pr_oj_threesome_37 with dissolve
    pt "I mean- Look at those breasts!"
    pt "I might be close to my limit now..."
    oj "Oh- You're close already?"
    p "H-how could you tell?"
    show cut pr_oj_threesome_35 with dissolve
    oj "Mhhmm- I can feel it twitching inside me, y'know?"
    pt "Fuck- hearing her say that makes it even more erotic."
    p "Well, playtime is over then."
    scene black with dissolve
    oj "Wha- What do you mean?"
    p "I won't hold back anymore."
    oj "Wait- you  were-"
    show cut pr_oj_threesome_38 with vpunch
    "You start thrusting and pulling her in an aggressive rhythm."
    oj "Wha- Mmmhmm-!"
    oj "Y-You're going too- Aaah!"
    oj "F-fuck- T-that feels good!"
    pt "Yes, she's already starting to crack."
    pt "Time to lay her down and ...-"
    play sound s_thud
    show cut pr_oj_threesome_38 with vpunch
    oj "N-Noooo!"
    oj "D-don't you dare take the lead!"
    show cut pr_oj_threesome_39 with dissolve
    oj "I'm- Mmhm-!"
    oj "I-I'm the one in charge!"
    oj "Aaah... Mmmhm-!"
    pt "It certainly doesn't look like it..."
    pr "[whisper]Mmmhm..."
    "You hear a faint moan coming from [pr.name]."
    show cut pr_oj_threesome_40 with dissolve
    pt "So she started masturbating, huh?"
    pr "[whisper]Mmmhm... Aaaah..."
    pr "[whisper][p.name]... and [oj.name]..."
    pr "[whisper]L-Looks... Mhm-!"
    pr "[whisper]Looks so hot~!"
    show cut pr_oj_threesome_41 with dissolve
    oj "aaAaah- [p.name]-!"
    oj "Y-You're going- T-the way you're doing it-!"
    oj "I-I'll end up-!"
    p "That's the point."
    oj "N-Nooo-!"
    oj "W-wait- Not yet-!!!"
    oj "Y-You're the one who-"
    "With one last thrust, she comes over the edge."
    show cut pr_oj_threesome_42 with cum1
    oj "Oh- AAaaaAAAAAaaaaaAAaahh-!!!"
    $ add_desire("oj",-30)
    "She shakes with a powerful orgasm."
    oj "Mmhm- T-that..."
    oj "N-No, I wasn't supposed to go first-!"
    scene black with dissolve
    "[oj.name] lies on the floor, while you get up."
    oj "Y-You were the one who's supposed to cum first!"
    oj "T-that's not fair- you always go last..."
    "She protests while on the ground."
    show cut pr_oj_threesome_43 with dissolve
    pr "[p.name] is still hard..."
    oj "Y-You weren't supposed to last that long!"
    p "You're mad you couldn't finish the job?"
    "You tease her back."
    oj "I-I didn't say that!"
    p "I'm at the edge though."
    p "Come here you two- Let me try something."
    pr "Oh- Y-yes!"
    scene black with dissolve
    "You gesture for the girls to bend over the bench."
    pr "L-Like this?"
    p "Yes."
    show cut pr_oj_threesome_44 with dissolve
    pr "T-that's a bit embarrassing..."
    oj "Hmpf- I hope you're getting a good view."
    pt "Fuck- This shit is too good to be true."
    pt "They both got amazing asses."
    pt "How am I gonna finish this?"    
    menu:
        "Cum inside [pr.name]":
            scene black with dissolve
            "You reach over [pr.name]."
            p "I saw you masturbating back there, you know?"
            pr "O-oh! S-so you did see it..."
            p "Let's finish this off with you."
            pr "Y-yes!"
            image cut pr_oj_threesome_45_pr = Movie(play="cut pr_oj_threesome_45_pr.webm")
            show cut pr_oj_threesome_45_pr with dissolve
            "You start fucking her at full speed."
            pr "Mmmhmm-! AaaAAaah-!"
            "You dig your fingers on [pr.name]'s ass as you thrust inside her."
            pr "Mmhm- Y-Yes! T-that's it!"
            pr "I-I think-"
            pr "I think we can do together...-!"
            p "Yeah- I'm at my limit!"
            pr "L-Let's- Let's cum together then!"            
            show cut pr_oj_threesome_46_pr with cum1
            show cut pr_oj_threesome_46_pr with cum2
            show cut pr_oj_threesome_46_pr with cum3
            pr "AaaaAAAAAaaaAaaaahh~!"
            $ add_desire("pr",-30)
            "You shoot it all inside [pr.name]."
            pr "Uhf- Mmmhm..."
            pr "Your cum..."
            pr "It feels so hot..."
            scene black with dissolve
            pr "I-I'm... I'm tired now..."
            
        "Cum inside [oj.name]":
            scene black with dissolve
            "You reach over [oj.name]."
            p "Let's finish this [oj.name]."
            image cut pr_oj_threesome_45_oj = Movie(play="cut pr_oj_threesome_45_oj.webm")
            show cut pr_oj_threesome_45_oj with dissolve
            "You start fucking her at full speed."
            oj "Oh- W-wait-!"
            oj "I-I just came so-"
            oj "Mmmhm-! I-I'm still sensitive!"
            p "Didn't you want me to finish inside you before?"
            oj "B-But that's different- mhm!"
            p "That's a shame, I thought this is what you wanted."
            oj "AaaAah-! D-don't you tease me-!"
            p "I'm almost there!"
            oj "I'm- Mmmh- Uhf!"
            oj "T-Twice in a row-"
            oj "I'm almost there too!"
            show cut pr_oj_threesome_46_oj with cum1
            show cut pr_oj_threesome_46_oj with cum2
            show cut pr_oj_threesome_46_oj with cum3
            oj "MMmhmm- AAAaaaaAaaaaaahhh~"
            $ add_desire("oj",-30)
            oj "Y-You..."
            oj "Y-Your cum..."
            oj "You were supposed to do this earlier-"
            scene black with dissolve
            oj "I can barely stand up now..."

        "Cum outside both":
            scene black with dissolve
            "You gesture to [pr.name] and [oj.name] to get close together."
            pt "I think this is the best way to finish this..."
            image cut pr_oj_threesome_45_out = Movie(play="cut pr_oj_threesome_45_out.webm")
            show cut pr_oj_threesome_45_out with dissolve
            "You begin stroking your cock."
            oj "Wait, you're doing outside?"
            pr "Oh, so that's why you asked us to bend over..."
            pt "Fuck- They both look so good."
            pt "I can only go one more time-"
            pt "And I can't decide between them!"
            pt "This will have to do!"
            "You go over the edge."
            show cut pr_oj_threesome_46_out with cum1
            show cut pr_oj_threesome_46_out with cum2
            show cut pr_oj_threesome_47_out with cum3
            pr "[p.name]'s cum..."
            $ add_desire("pr",-20)
            oj "It's over my butt..."
            $ add_desire("oj",-20)
            pr "It's so hot and sticky..."
            oj "Mmmhm... [p.name]..."
            scene black with dissolve

    pr "Is it always like this with you and [p.name], [oj.name]?"
    oj "Uhf... N-No... T-this time he's different..."

    "After some time, you three get cleaned and get up."
    show cut pr_oj_threesome_after with dissolve
    oj "T-that was... fun."
    pr "Y-yes..."
    oj "Even if you did you go overboard on the last part..."
    p "You were basically asking for it."
    oj "I-I didn't!"
    pr "But you {i}were{/i} moaning pretty hard back there..."
    pr "Weren't you enjoying yourself too?"
    oj "T-that's beside the point!"
    scene black with dissolve
    "You three spend some time resting and chatting in the locker room."
    "Eventually you three get out, hoping no one else notice your absence."
    $ renpy.end_replay()
    $ pass_time(1)
    $ unlock_scene("pr_oj_threesome")
    #$ unlock_achievement("a_sh_library_sex")
    
    scene black with dissolve

    if(timeOfDay=="noon" or timeOfDay=="evening"):
        if(got_changed==False):
            "Eventually, you got changed and went to class."
            $ got_changed =True

        if(timeOfDay=="evening" and weekday=="sat"):
            $ in_class = False
            $ got_changed = False

        jump class  
    else:
        "You end up skipping the last period of class."
        jump main_map  

label sp_oj_threesome:    
    $ start_replay()    
    $ has_seen = has_seen_scene("sp_oj_threesome")
    $ playIfNotPlaying(m_sexy)
    scene black with dissolve
    "You get both [sp.name] and [oj.name] into the locker room."
    show bg locker_boy at blurTransform
    show sp uniform c happy at rightish
    show oj uniform c serious at leftish
    with dissolve
    sp "Hehe, let's do this!"
    oj "Hmpf... Just so you know, I'm doing this just for [p.name]."
    show sp surprised with dissolve
    sp "But you're so hot tho!"
    show oj surprised with vpunch
    oj "Eh-"
    show oj blush with dissolve
    oj "T-thanks, I guess?"
    show sp happy with dissolve
    sp "You're welcome!"
    show sp neutral with dissolve
    sp "So, naked time?"
    p "Naked time."
    oj "..."
    play sound s_clothes
    scene black with dissolve
    "You three start stripping out of your clothes."
    show cut sp_oj_threesome_prep with dissolve
    sp "Damn [oj.name]! Where have you been hiding those massive knockers!?"
    oj "Wha-"
    oj "P-Please don't call them that!"
    sp "They're even hotter that I was expecting!"
    oj "Y-You don't need to say it like that...!"
    oj "It's embarrassing!"
    pt "Looks like [oj.name] gets pretty shy around [sp.name]..."
    pt "That's rare to see!"
    p "She's pretty hot, isn't she?"
    sp "Yep! You look amazing [oj.name]!"
    oj "Wha-!" with vpunch
    oj "C-could you guys just stop gawking and get on with it!?"
    scene black with dissolve
    "[oj.name] takes the lead and sits you down in the bench."
    oj "You're already this hard..."
    oj "Figures..."
    p "Well, seeing both you and [sp.name] at the same time..."
    oj "Yeah, yeah, I get it."
    oj "Just..."
    "She start stroking your cock."
    image cut sp_oj_threesome_01 = Movie(play="cut sp_oj_threesome_01.webm")
    image cut sp_oj_threesome_02 = Movie(play="cut sp_oj_threesome_02.webm")
    image cut sp_oj_threesome_03 = Movie(play="cut sp_oj_threesome_03.webm")
    
    image cut sp_oj_threesome_07 = Movie(play="cut sp_oj_threesome_07.webm")
    image cut sp_oj_threesome_08 = Movie(play="cut sp_oj_threesome_08.webm")
    image cut sp_oj_threesome_09 = Movie(play="cut sp_oj_threesome_09.webm")
    
    image cut sp_oj_threesome_11 = Movie(play="cut sp_oj_threesome_11.webm")

    show cut sp_oj_threesome_01 with dissolve
    oj "Just shut up and enjoy, okay?"
    "[oj.name]'s soft hands slide up and down your shaft."
    sp "Ooohhh... You really know what you're doing, don't ya?"
    oj "Fufu, of course. I know [p.name]'s cock like the back of my hand at this point."
    pt "Judging by how good this handjob feels... she's not wrong."
    oj "Fufu, look at him [sp.name]. Doesn't [p.name] look cute when he's getting handled?"
    show cut sp_oj_threesome_02 with dissolve
    sp "..."
    oj "Eh- [sp.name]!?"
    oj "What are you doing?"
    sp "Oh, sorry-"
    sp "I hadn't realized you have such a nice ass too."
    oj "Eh-!" with vpunch
    oj "W-why would you be starting at my ass!?"
    show cut sp_oj_threesome_03 with dissolve
    sp "I mean- how could I {i}not{/i}?"
    sp "It's such a nice, fit ass!"
    sp "Maybe it's because you play tennis?"
    oj "J-Just stop staring at my ass!" with vpunch
    if(persistent.content_lesbian):
        sp "No can do."
        sp "In fact..."
    
        show cut sp_oj_threesome_04 with vpunch
        "*slap*"
        show cut sp_oj_threesome_05 with vpunch
        oj "HEEYY!"
        oj "Could you NOT!?"
        show cut sp_oj_threesome_06 with dissolve
        sp "Hehe, sorry, I couldn't control myself."
        sp "Either way, it's just one little slap. How bad could it be?"
    else: 
        show cut sp_oj_threesome_06 with dissolve
        sp "Relax, I was just messing with you!"
        sp "Besides, I was just looking..."
    p "Pffft-!"
    "You let out a chuckle."
    oj "You think this is funny?"
    p "... yeah?"
    p "You gotta admit it's rare to see you like that."
    oj "Hmpf."
    oj "You know what? I'm not feeling it anymore."
    oj "Those blue balls will be your punishment."
    scene black with dissolve
    "As [oj.name] lets go of your cock..."
    sp "Oh, you're done with him already?"
    sp "Excuse me then-!"
    
    show cut sp_oj_threesome_07 with dissolve
    "[sp.name] immediately starts giving you a blowjob."
    pt "F-fuck, that was too sudden!"
    oj "Hey-! Y-you were not supposed to do that!"
    sp "*slrp* *slrp*"
    oj "Are you even listening!?"
    p "Fuck, this feels good!"
    show cut sp_oj_threesome_08 with dissolve
    sp "*slpr* *slrp* *slrp*"
    pt "Fuck- She's going pretty deep-!"
    oj "Y-you..."
    sp "Dhoes thhat fheel ghood?"
    p "Yeah- It feels amazing!"
    show cut sp_oj_threesome_09 with dissolve
    oj "[whisper]..."
    oj "[whisper]... t-that..."
    oj "[whisper]That actually looks kinda nice."
    oj "[whisper]I-I'll stay only until you cum, okay?"
    oj "[whisper]J-Just to make sure..."    
    show cut sp_oj_threesome_08 with dissolve
    p "Fuck [sp.name], you're on another level."
    oj "A-are you even listening!?"
    p "Fuck- I'm already close to the edge!"
    sp "*slrp* Gho ahead then-!"
    p "Actually I was thinking of something else..."
    show cut sp_oj_threesome_10 with dissolve
    "[sp.name] lets go of your cock."
    sp "What do you mean?"
    p "I actually wanna try to kinda squeeze between you two's lips."
    sp "What? Like a double blowjob?"
    p "Yeah, kinda like that..."
    oj "[whisper] ... that sounds hot..."
    oj "I-I mean! If you insist, I-I think I can do this favor for you..."
    pt "It's cute how she keeps up the act."
    scene black with dissolve
    sp "Sho... Lhike this?"
    show cut sp_oj_threesome_11 with dissolve
    p "Fuck- Y-yeah!"
    oj "*slrp* *slrp*"
    p "Fuck- this feels really good."
    oj "T-that- *slrp*"
    oj "I-It's a bit weird though..."
    p "F-fuck, I'm about to!"
    sp "Gho ahead-!"
    show cut sp_oj_threesome_12 with cum1
    show cut sp_oj_threesome_12 with cum2
    show cut sp_oj_threesome_13 with cum3
    "You shoot your load all over their faces."
    oj "Mhmmm..."
    sp "[p.name]'s cum..."
    scene black with dissolve
    show cut sp_oj_threesome_14 with dissolve
    sp "Hehe, you got it all over our faces."
    oj "Fufu- It's because he can't control himself when I'm around."
    oj "I am the best, am I not?"
    if(persistent.content_lesbian):
        sp "..."
        sp "There's some on your cheek [oj.name]."
        oj "S-so what? I mean, you're also-"
        show cut sp_oj_threesome_15 with vpunch
        "*lick*"
        show cut sp_oj_threesome_16 with vpunch
        oj "Wha-! C-can you stop doing that!!?"
        sp "Hehe, I'm just helping you clean up."
        sp "We can't leave [p.name]'s cum to waste, right?"
        oj "Y-You...-!"
  

    scene black with dissolve  
    if(persistent.content_lesbian):
        oj "You know what, that's enough for me!"
        oj "I'm leaving!"
    else:
        oj "And that's all for me."  
        oj "I'm leaving."
    sp "Oh, but [p.name] is still hard."
    p "Yeah, I can take another one."
    oj "T-that doesn't matter!"
    sp "Well..."
    sp "If you say so..."   
    
    image cut sp_oj_threesome_17 = Movie(play="cut sp_oj_threesome_17.webm")
    image cut sp_oj_threesome_18 = Movie(play="cut sp_oj_threesome_18.webm")
    image cut sp_oj_threesome_19 = Movie(play="cut sp_oj_threesome_19.webm")
    image cut sp_oj_threesome_20 = Movie(play="cut sp_oj_threesome_20.webm")
    image cut sp_oj_threesome_21 = Movie(play="cut sp_oj_threesome_21.webm")
    image cut sp_oj_threesome_22 = Movie(play="cut sp_oj_threesome_22.webm")
    image cut sp_oj_threesome_23 = Movie(play="cut sp_oj_threesome_23.webm")
    image cut sp_oj_threesome_24 = Movie(play="cut sp_oj_threesome_24.webm")
    image cut sp_oj_threesome_25 = Movie(play="cut sp_oj_threesome_25.webm")
    image cut sp_oj_threesome_26 = Movie(play="cut sp_oj_threesome_26.webm")
    image cut sp_oj_threesome_27 = Movie(play="cut sp_oj_threesome_27.webm")
    image cut sp_oj_threesome_28 = Movie(play="cut sp_oj_threesome_28.webm")

    
    show cut sp_oj_threesome_19 with vpunch
    "[sp.name] instantly gets on top of you."
    p "Fuck- I-I'm still sensitive!"
    pt "D-damn, [sp.name] is already soaking wet!"
    show cut sp_oj_threesome_20 with dissolve
    oj "Wha-"
    oj "So you guys are just gonna ignore me like that!!?"
    "[oj.name] keeps protesting."
    show cut sp_oj_threesome_18 with dissolve
    sp "Mmmhmmm yes... that's the stuff!"
    sp "Fuck, it feels even better than last time."
    sp "You're good there?"    
    show cut sp_oj_threesome_17 with dissolve
    "[sp.name]'s ass keeps bouncing in front of you."
    p "Fuck, your pussy feels so good!"
    pt "Can't complain about the view either..."
    sp "Mmhm... I'll start moving harder then!"
    show cut sp_oj_threesome_23 with dissolve
    "[sp.name] starts moving in a different pattern."
    sp "Mmmhmm-! Y-Yes!"
    sp "I-It's hitting all the right spots!"
    "*splat* *splat*"
    "You movement starts making lewd sounds."
    show cut sp_oj_threesome_22 with dissolve
    oj "[whisper] I-I mean..."
    oj "I-I think I can stay a little bit longer..."
    "She says that while sneakily sitting on the bench."
    pt "Heh, I knew she'd cave in at some point."
    pt "Her boobs look really good from this angle too."
    show cut sp_oj_threesome_24 with dissolve
    sp "Mmmhm-! Y-yeah!"
    sp "Mmhm- Your cock is the best, [p.name]!"
    sp "Mmmhm-! A-aaah!"
    pt "[sp.name] is starting to moan harder..."
    show cut sp_oj_threesome_21 with dissolve
    pt "I can also tell she's already as wet as she can be."
    pt "Fuck, she has such a perfect body."
    pt "The way she moves her hips..."
    pt "This may be time to turn up the speed-"
    show cut sp_oj_threesome_25 with dissolve
    "You start fiercely thrusting your hips."
    sp "OoooOOoooh-!"
    sp "F-fuck, that feels good!"
    sp "Ff- Mmmhm-!"
    sp "F-fuck [p.name], you're so good!"
    show cut sp_oj_threesome_26 with dissolve
    "As you thrust, your cock keeps hitting her deepest spot."
    sp "Oooh! Mmmhm-!"
    pt "Fuck, this is feeling better than I expected-!"
    pt "I can't let myself go now, I still need to do something else-"
    show cut sp_oj_threesome_27 with dissolve
    "You look towards [oj.name]"
    pt "Heh, she's masturbating."
    pt "I knew it."
    oj "[whisper]Mmmhmmm..."
    show cut sp_oj_threesome_28 with dissolve
    oj "[whisper]Mmhm... Aaah..."
    pt "This just makes everything even more erotic..."
    pt "I bet she's already soaking wet..."
    show cut sp_oj_threesome_25 with dissolve
    sp "Fuck! [p.name]!"
    sp "I'm- Mmmmhmmmm-!"
    sp "I'm about to-!"
    p "Go ahead!"
    sp "Fuck-"
    show cut sp_oj_threesome_29 with cum1
    sp "MMMhhmm-! AaaaAAAAaaaAaah~!"    
    $ add_desire("sp",-30)
    sp "Ooooh... fwa..."
    sp "T-that..."
    sp "That was intense..."
    scene black with dissolve
    sp "You didn't cum, right?"

    show cut sp_oj_threesome_30 with dissolve
    p "No, not yet."
    sp "Saving up for someone, aren't ya?"
    p "Yep!"
    oj "..."
    sp "I mean, she's was even masturbating in the end there..."
    oj "... s-so you noticed..."
    sp "I'm not blind, Lizzy!"
    oj "D-Don't you call me that!" with vpunch
    scene black with dissolve

    oj "You can still go, right?"
    p "Yeah. I can cum one more time."
    p "Come here..."

    
    image cut sp_oj_threesome_31 = Movie(play="cut sp_oj_threesome_31.webm")
    image cut sp_oj_threesome_32 = Movie(play="cut sp_oj_threesome_32.webm")
    image cut sp_oj_threesome_33 = Movie(play="cut sp_oj_threesome_33.webm")
    image cut sp_oj_threesome_34 = Movie(play="cut sp_oj_threesome_34.webm")
    image cut sp_oj_threesome_35 = Movie(play="cut sp_oj_threesome_35.webm")
    image cut sp_oj_threesome_36 = Movie(play="cut sp_oj_threesome_36.webm")
    image cut sp_oj_threesome_37 = Movie(play="cut sp_oj_threesome_37.webm")
    image cut sp_oj_threesome_38 = Movie(play="cut sp_oj_threesome_38.webm")
    image cut sp_oj_threesome_39 = Movie(play="cut sp_oj_threesome_39.webm")
    image cut sp_oj_threesome_40 = Movie(play="cut sp_oj_threesome_40.webm")
    image cut sp_oj_threesome_41 = Movie(play="cut sp_oj_threesome_41.webm")
    image cut sp_oj_threesome_42 = Movie(play="cut sp_oj_threesome_42.webm")

    
    "You and [oj.name] lay on the floor, with you on top of her."

    show cut sp_oj_threesome_31 with dissolve
    "Your cock moves smoothly inside her."
    oj "Mmmhmm-!"
    pt "Like I thought, she's already soaking wet!"
    oj "Mmmhmmm-!"
    oj "[p.name]'s cock... r-really feels better than usual today!"
    show cut sp_oj_threesome_33 with dissolve
    sp "It does, right?"
    sp "Maybe it's because it's two of us this time..."
    pt "I don't even know what they're talking about..."
    pt "But I {i}am{/i} indeed rock hard."
    show cut sp_oj_threesome_32 with dissolve
    sp "Damn, you two look so good from up here."
    sp "I'm kinda jealous, really..."
    oj "Mmmhmm-! [p.name]..."
    oj "Y-You..."
    oj "C-can you go faster?"
    sp "Hoho, that's the spirit!"
    show cut sp_oj_threesome_34 with dissolve
    "You start thrusting deeper and harder."
    oj "Ooooh-! Mmmhm-!"
    oj "T-that-!"
    oj "Mmmhm-! That's good!"
    sp "Oh wow... you're really going at it!"
    show cut sp_oj_threesome_35 with dissolve
    "[oj.name]'s breasts bounce up and down as you thrust."
    pt "Fuck- This position is really good-!"
    pt "And [oj.name]'s body... from this angle..."
    sp "Damn! You look so good from this angle!"
    show cut sp_oj_threesome_36 with dissolve
    sp "Hehe, this must be feeling amazing."
    sp "How is it, [oj.name]?"
    oj "Mmmhmm... A-Aaaah..."
    "[oj.name] keeps moaning, seemingly ignoring [sp.name]."
    sp "That good, huh?"
    sp "Hey [p.name], don't hold back on her!"
    oj "Wha- Mmmhmm-!"
    oj "What do you mean-?"
    p "Sure..."
    show cut sp_oj_threesome_37 with dissolve
    "You start thrusting as fast and as hard as you're able to."
    oj "Aaaah-! Mmmhm-!"
    oj "T-that's-!"
    oj "MMmhm-! Th-that's too much!!!"
    sp "Nah, you can take it."
    show cut sp_oj_threesome_39 with dissolve
    sp "I believe in you."
    sp "Besides, it must be feeling {i}amazing{/i}, right?"
    pt "The tone of [sp.name]'s voice suddenly changed..."
    sp "How does it feel, having [p.name]'s cock deep inside you?"
    show cut sp_oj_threesome_38 with dissolve
    oj "It- Mmmhmmm-!"
    oj "I-It feels amazing!"
    oj "I-I've- Mmmmhmmm"
    oj "I-I've never felt so good before-!"
    pt "[oj.name] is being more honest than usual..."
    pt "Gotta take note of that."
    if(persistent.content_lesbian):
        sp "Hehe... this is fun."
        sp "Mind if I help, [p.name]?"
        menu:
            "Go ahead":    
                p "Go ahead."
                sp "Hehe..."
                scene black with dissolve
                "[sp.name] gets behind [oj.name] and grabs her breasts."  
                show cut sp_oj_threesome_40 with dissolve
                sp "Damn-! They're really soft!"
                oj "Mmmhm-! M-My nipples are- Mmmhmm-!"
                oj "I'm- Mmmmhmm-!"
                oj "I'm sensitive there!"
                show cut sp_oj_threesome_41 with dissolve
                pt "Fuck, this is hotter than I was expecting!"
                sp "Hehe, her nipples are rock hard..."
                sp "She wasn't lying before..."
                oj "Mmmhmm-! I-I wasn't!"
                sp "Fufu... you're way more honest when you're getting fucked..."
                show cut sp_oj_threesome_42 with dissolve
                oj "AaaAaaah-!"
                oj "M-My breasts..."
                oj "A-And [p.name]'s cock-!"
                oj "I-I'm- Mmmmhmm!"
                oj "I-I think I'm going crazy!"
                sp "Hehehe..."
                sp "S-so you're about to cum, right?"
            "Actually...":
                p "Maybe another time."
                sp "Oh, okay."
                sp "Anyways, seems like [oj.name] is about to..."
    oj "Y-Yes! I-I'm-"
    oj "I'm just about to-!"
    sp "Don't hold back!"        
    show cut sp_oj_threesome_43 with cum1 
    oj "Mmmmmhnm- AAAAAaaaaAAAAAAAaaaAAaahhh~!"   
    $ add_desire("oj",-30)
    oj "Mmmhmm... Aaaah... F-fwa...."
    oj "I-I'm..."
    oj "*pant* j-just..."
    oj "Just give me a minute..."
    scene black with dissolve
    "You lay [oj.name] on the floor and stand up, still rock hard."
    show cut sp_oj_threesome_44 with dissolve       
    sp "Oh wow, you still didn't cum?"
    p "Just barely."
    oj "Oh... Y-you're still hard..."
    p "I actually wanna try something else."
    sp "Hehe, let's hear it."

    scene black with dissolve
    "You instruct both of them to stand up and lean against the lockers."
    sp "Like this?"
    show cut sp_oj_threesome_45 with dissolve
    p "Yeah, that's perfect."
    oj "Mhm... I can barely stand up."
    show cut sp_oj_threesome_46 with dissolve   
    p "Damn, you two got some amazing asses.!"
    sp "Hehe, thanks!"
    oj "T-thanks..."
    pt "Fuck, this view is putting me over the edge..."
    pt "How am I gonna finish this?"    
    menu:
        "Cum inside [sp.name]":
            "You approach [sp.name]."
            sp "Oh, you're gonna finish with me?"
            sp "Hehe, don't hold back!"
            p "I'm not gonna."
            sp "That's the spirit!"
            scene black with dissolve
            "You start fucking her from behind."
            image cut sp_oj_threesome_47_sp = Movie(play="cut sp_oj_threesome_47_sp.webm")
            show cut sp_oj_threesome_47_sp with dissolve   
            sp "Ooooh- Y-Yes!"
            sp "Mmmhmm-! That's it!"
            sp "Fuck- Your cock feels so good~"
            sp "I might even- N-No, I'm gonna!"
            sp "I'm gonna cum again, [p.name]!"
            p "I'm about to as well-"
            sp "L-Let's go together!"
            show cut sp_oj_threesome_48_sp with cum1    
            show cut sp_oj_threesome_48_sp with cum2    
            show cut sp_oj_threesome_48_sp with cum3
            sp "Ooooh- AaaaAAAAAaaaAaaaahh~!"
            $ add_desire("sp",-30)
            sp "Oh.... Uhf..."
            sp "D-damn [p.name]..."
            sp "You are a {i}beast{/i}!"
            sp "Fuck, this was good..."
            scene black with dissolve
            
        "Cum inside [oj.name]":
            "You approach [oj.name]."
            oj "Wait, you're gonna put inside me?"
            oj "J-Just- B-Be gentle, I'm still sensitive!"
            p "I don't think I can be gentle right now."
            oj "Wai-"
            scene black with dissolve
            "You start fucking her from behind."
            image cut sp_oj_threesome_47_oj = Movie(play="cut sp_oj_threesome_47_oj.webm")
            show cut sp_oj_threesome_47_oj with dissolve   
            oj "Mmmhmmm-!"
            pt "Fuck, my dick is so hard that I can barely think straight!"
            oj "AaaaAAaahh...! S-So fast!"
            oj "Mmmhmmm-!"
            pt "Fuck- [oj.name]'s pussy feels really good..."
            oj "I'm- D-damn..."
            oj "I-I think I'm gonna go again-!"
            p "I'm about to-"
            show cut sp_oj_threesome_48_oj with cum1    
            show cut sp_oj_threesome_48_oj with cum2    
            show cut sp_oj_threesome_48_oj with cum3
            oj "Mmmmhm-AaaaAAAAAaaaAaaaahh~!"
            $ add_desire("oj",-30)
            oj "Ooooh... wow..."
            oj "I actually... came again..."
            oj "Mmhmmm... Uhf..."
            scene black with dissolve

        "Cum outside both":
            p "Put your butts close together."
            sp "Oh, you're gonna glaze us?"
            oj "[p.name]'s cum..."
            scene black with dissolve
            "You can barely contain yourself."
            image cut sp_oj_threesome_47_out = Movie(play="cut sp_oj_threesome_47_out.webm")
            show cut sp_oj_threesome_47_out with dissolve
            pt "Fuck- Those two against the wall like that..."
            pt "With such beautiful bodies, right in front of me..."
            pt "Fuck, I'm about to burst!"
            p "Here it comes!"
            sp "Yeah!"
            show cut sp_oj_threesome_48_out with cum1
            show cut sp_oj_threesome_48_out with cum2
            show cut sp_oj_threesome_49_out with cum3
            sp "Hehe, it feels so nice and warm..."
            $ add_desire("sp",-20)
            oj "Mmmhmmm... It got all over the place!"
            $ add_desire("oj",-20)
            pt "Fuck... T-that's all I can handle..."
            pt "This is so erotic..."
            scene black with dissolve

    "After resting a little bit, you three manage to clean yourselves up."
    show cut sp_oj_threesome_after with dissolve
    sp "Man, that was a-m-a-z-i-n-g!"
    oj "T-that..."
    oj "That was actually pretty good."
    sp "Hehe, you got so shy in the end there."
    sp "That's cute!"
    oj "Eh-!" with vpunch
    oj "Hmpf!"
    pt "Fuck, they look so good next to each other..."
    pt "Their dynamic is pretty hot too."
    
    scene black with dissolve
    "You three spend some time resting and chatting in the locker room."
    "Eventually you three get out, hoping no one else notice your absence."
    $ renpy.end_replay()
    $ pass_time(1)
    $ unlock_scene("sp_oj_threesome")
    #$ unlock_achievement("a_sh_library_sex")
    
    scene black with dissolve

    if(timeOfDay=="noon" or timeOfDay=="evening"):
        if(got_changed==False):
            "Eventually, you got changed and went to class."
            $ got_changed =True

        if(timeOfDay=="evening" and weekday=="sat"):
            $ in_class = False
            $ got_changed = False

        jump class  
    else:
        "You end up skipping the last period of class."
        jump main_map  

label ot_sh_threesome:    
    $ start_replay()    
    $ has_seen = has_seen_scene("ot_sh_threesome")
    $ playIfNotPlaying(m_sexy)
    scene black with dissolve
    "You get both [ot.name] and [sh.name] into the locker room."
    show bg locker_boy at blurTransform
    show ot uniform c blush at rightish
    show sh uniform c blush at leftish
    with dissolve
    sh "H-here we are..."
    ot "Y-yeah..."
    pt "As I imagined, they're both a little shy at first."
    pt "But if I know them, that's not gonna last long."
    p "No reason to be shy, this is gonna be fun!"
    show ot neutral with dissolve
    ot "Y-Yes..."
    show sh neutral with dissolve
    sh "I-I'm sure of it..."
    sh "Hm..."
    sh "We should get undressed, right?"
    play sound s_clothes
    scene black with dissolve
    "You three start stripping out of your clothes."
    show cut ot_sh_threesome_prep with dissolve
    sh "*gasp*"
    sh "T-they're so big!"
    ot "Oh?"
    ot "I guess so? Hahaha"
    sh "Hmpf..."
    sh "[whisper]that's not fair!"
    p "Damn, you two look so good like that."
    ot "Oh-!"
    ot "T-thanks!"
    pt "[ot.name] and [sh.name]..."
    pt "Honestly, they do form a very interesting pairing."
    scene black with dissolve
    sh "So..."
    sh "Should we begin?"
    p "Oh, yeah!"

    image cut ot_sh_threesome_01 = Movie(play="cut ot_sh_threesome_01.webm")

    image cut ot_sh_threesome_03 = Movie(play="cut ot_sh_threesome_03.webm")
    image cut ot_sh_threesome_04 = Movie(play="cut ot_sh_threesome_04.webm")
    image cut ot_sh_threesome_05 = Movie(play="cut ot_sh_threesome_05.webm")
    image cut ot_sh_threesome_06 = Movie(play="cut ot_sh_threesome_06.webm")
    image cut ot_sh_threesome_07 = Movie(play="cut ot_sh_threesome_07.webm")
    image cut ot_sh_threesome_08 = Movie(play="cut ot_sh_threesome_08.webm")

    ot "Hm... [p.name] usually likes when I do this..."
    show cut ot_sh_threesome_01 with dissolve
    "[ot.name] envelops your cock in between her breasts."
    pt "D-damn! They're so soft!"
    pt "The soft pressure of her breasts squeezing my dick..."
    pt "That feels really good!"
    sh "..."
    ot "Hehe, you're really hard!"
    p "How could I not? I mean-"
    show cut ot_sh_threesome_02 with vpunch
    sh "H-Hey, that's not fair!!!"
    p "Oh?"
    ot "Eeeh??"
    sh "It's not fair!"
    sh "Y-Your boobs are too big!"
    sh "[whisper]... I can't do that with mine..."
    pt "Oh... I guess that's a sore spot for [sh.name]."
    pt "Yeah, that would make sense."
    p "L-let's leave the titjob for another time [ot.name]..."
    ot "Eh? B-But I don't get it-"
    p "L-Let's just do it, okay?"
    ot "Well... if you say so..."
    scene black with dissolve
    p "How about a blowjob then?"
    ot "Well-"
    sh "Y-Yes! I can do that!"
    "She quickly moves herself in between your legs..."
    show cut ot_sh_threesome_03 with vpunch
    "... and immediately starts sucking your dick!"
    ot "Oh wow, she's really going at it!"
    pt "Fuck- it feels so good!"
    pt "She really knows how to give a blowjob..."
    sh "*slrp* Mmmh- *slrp*"
    pt "Fuck, that feels good!"
    ot "B-but then what about me?"
    p "Well..."
    p "Why don't you two keep swapping?"
    ot "Eh!?"
    p "That would be very hot."
    "[sh.name] keep sucking."
    ot "Well... If [sh.name] is okay with it..."
    sh "HmHmm!"
    "She gives a small moan in approval."
    scene black with dissolve
    "[sh.name] lets go of your dick, shifting to the side."
    show cut ot_sh_threesome_04 with dissolve
    "[ot.name] takes her place."
    pt "Fuck! [ot.name]'s mouth feels so good too!"
    sh "Hehehe... That way we can both make [p.name] feel good."
    ot "*slrp* *slrp*"
    sh "Oh, [ot.name]'s good at it too!"
    sh "I bet [p.name] is loving it...!"
    pt "Fuck- I am!"
    pt "Getting blowjobs from different girls in such a quick succession..."
    pt "Fuck, that's erotic!"
    ot "Hhm- *slrp* *slpr*"
    sh "Hehe, my turn!"
    scene black with dissolve
    "[sh.name] swaps in."
    show cut ot_sh_threesome_05 with dissolve
    sh "*slrp* *slrp* *slrp*"
    pt "She's going harder than before!"
    ot "Hmmm... [p.name]'s penis..."
    ot "So hot and hard..."
    pt "[ot.name] seems to have gotten horny as well."
    pt "I can see that in her face."
    ot "[sh.name]..."
    ot "I want [p.name]'s dick too!"
    sh "Mmhm-!"
    show cut ot_sh_threesome_06 with dissolve
    "[ot.name] swaps in."
    sh "Fwa-"
    sh "You're getting harder and harder!"
    ot "*slrp* *slrp*"
    "[ot.name] starts sucking as hard as [sh.name]."
    "Their saliva mix and melt with your cock."
    sh "Are you liking that, [p.name]?"
    p "A lot-"
    pt "Fuck- I think I'm closing to cumming!"
    ot "mHmm-!"
    sh "I'll swap in-"
    show cut ot_sh_threesome_07 with vpunch
    pt "Fuck-!"
    pt "She's going even harder than before!"
    pt "F-fuck, that's too much!"
    ot "Fwa..."
    ot "[sh.name]... Looks like [p.name] is about to cum..."
    ot "[whisper]I know that face..."
    sh "Mmmhm- *slrp*"
    ot "I-I..."
    ot "L-Let me suck him too!"
    show cut ot_sh_threesome_08 with vpunch
    "[ot.name] pushes [sh.name] aside."
    sh "H-Hey! I wasn't finished..."
    sh "I want to be the one to take [p.name]'s-"
    p "F-fuck! I'm about to cum!"
    ot "Mmmhm-! *slrp* *slrp* *slrp*"
    sh "See [ot.name]! Let me take it!"
    p "F-Fuck, don't swap now or-!"
    show cut ot_sh_threesome_09 with cum1
    show cut ot_sh_threesome_09 with cum2
    show cut ot_sh_threesome_10 with cum3
    "You end up cumming as they fight for your cock."
    sh "Oooohh~"
    ot "[p.name]'s cum...!"
    sh "I-It went everywhere!"
    sh "[whisper]but I wanted to take it inside..."
    ot "Fwa~"
    scene black with dissolve
    p "Don't worry [sh.name], I can go another round."
    show cut ot_sh_threesome_11 with dissolve
    "You get up, still rock hard."
    sh "Oh~!"
    sh "You're still hard like that..."
    ot "Even though you've just came..."
    p "I can still go one more time."
    sh "Hihi, then we can have more fun, right?"
    ot "Yeah!"
    pt "They're all overtaken by their libido."
    pt "This is going to be fun!"
    scene black with dissolve
    p "Come here [ot.name]."
    ot "Oh- Okay!"
    "You pull [ot.name] to the ground, on all fours."    
    image cut ot_sh_threesome_12 = Movie(play="cut ot_sh_threesome_12.webm")
    image cut ot_sh_threesome_13 = Movie(play="cut ot_sh_threesome_13.webm")
    image cut ot_sh_threesome_14 = Movie(play="cut ot_sh_threesome_14.webm")
    image cut ot_sh_threesome_15 = Movie(play="cut ot_sh_threesome_15.webm")
    image cut ot_sh_threesome_16 = Movie(play="cut ot_sh_threesome_16.webm")
    image cut ot_sh_threesome_17 = Movie(play="cut ot_sh_threesome_17.webm")
    image cut ot_sh_threesome_18 = Movie(play="cut ot_sh_threesome_18.webm")
    image cut ot_sh_threesome_19 = Movie(play="cut ot_sh_threesome_19.webm")
    image cut ot_sh_threesome_20 = Movie(play="cut ot_sh_threesome_20.webm")
    image cut ot_sh_threesome_21 = Movie(play="cut ot_sh_threesome_21.webm")
    image cut ot_sh_threesome_22 = Movie(play="cut ot_sh_threesome_22.webm")
    image cut ot_sh_threesome_23 = Movie(play="cut ot_sh_threesome_23.webm")
    image cut ot_sh_threesome_24 = Movie(play="cut ot_sh_threesome_24.webm")


    
    show cut ot_sh_threesome_13 with dissolve
    "Grabbing her by the arm, you begin thrusting."
    ot "Oooh~! I-It's going so deep!"
    pt "[ot.name]'s pussy is drenching!"
    pt "She must have gotten really excited from the blowjob."
    pt "Time to give her what she wants-!"
    show cut ot_sh_threesome_14 with dissolve
    sh "So you decided to take [ot.name] first..."
    sh "T-that's unfair, you know?"
    "[sh.name] mumbles to herself."
    pt "I think [sh.name] can take this tease."
    pt "If I went with her first, she might've finished me before I got to [ot.name]."
    sh "I-I don't wanna just sit here watching..."
    show cut ot_sh_threesome_15 with dissolve
    ot "Mmmhm... A-Aaah!"
    sh "[whisper]... even though..."
    "[ot.name]'s breasts bounce as you thrust."
    pt "Fuck, [ot.name]'s body is something else!"
    ot "Mmhm-! [p.name]-!"
    show cut ot_sh_threesome_12 with dissolve    
    p "What?"
    ot "Y-You can go- Mhmh!"
    ot "H-Harder...!"
    pt "Oh, damn!"  
    show cut ot_sh_threesome_16 with dissolve
    "You start thrusting deeper and harder."
    ot "OooOooh-!"
    ot "Y-yes...! Mhhm-!"
    ot "I-it-"
    ot "It's hitting even deeper!"
    "You can feel her pussy tightening when you thrust."
    show cut ot_sh_threesome_18 with dissolve
    sh "Y-You guys..."
    pt "Oh- [sh.name] started masturbating!"
    pt "She's so horny..."
    sh "Mmmhmm-!"
    ot "Mmmh-! AaaAaah~!"
    "[ot.name]'s moans get progressively lewder."
    show cut ot_sh_threesome_19 with dissolve
    sh "T-that..."
    sh "That must feel really good~"
    sh "Being fucked by [p.name] like this..."
    sh "mHmm~...!"
    show cut ot_sh_threesome_17 with dissolve
    ot "Mmhm~! Aa- Aaaah!"
    pt "[ot.name] seems to be enjoying herself too-"
    pt "She's so wet right now!"
    pt "Such soft skin... her breasts are irresistible!"
    pt "Fuck- I can't contain myself!"
    show cut ot_sh_threesome_20 with dissolve
    "You begin thrusting wildly."
    ot "Oooh-! Mmh- [p.name]!"
    ot "T-that- aaAAahh!"
    ot "T-that's- Sooo good~!"    
    show cut ot_sh_threesome_23 with dissolve
    pt "The way her breasts bounce-"
    pt "Fuck, I should've let her continue with that titjob!"
    ot "Mhmm~~! AaaAAahh!"
    pt "She's moaning harder than ever!"
    sh "[whisper]*shlick* *shlick*"
    pt "Wait-"
    show cut ot_sh_threesome_21 with dissolve
    sh "Mmmhm- AaaAAahh~"
    "You can hear [sh.name]'s lewd wet sounds between her and [ot.name]'s moans."
    pt "When did she take off her pantyhose?"
    sh "Mmh-! Uh- Fwa~"
    show cut ot_sh_threesome_22 with dissolve
    pt "She's going hard at it!"
    pt "Seems like [sh.name] has already lost control!"
    sh "Aaaah.. Mmhm-!"
    pt "Fuck- Seeing her touch herself that way..."
    pt "That's so erotic!"
    show cut ot_sh_threesome_24 with dissolve
    ot "Mmmhmm- Aaa- Mmhm-!"
    pt "I can feel [ot.name]'s pussy contacting-"
    pt "She must be close to her limit!"
    pt "Just one final push and-"
    "You increase the pace one final time."
    ot "W-Wait- I'm gonna-!"
    show cut ot_sh_threesome_25 with cum1
    ot "Oooh-! MmmmhmAaaaAAAAaaaAaah~!"
    $ add_desire("ot",-30)
    ot "Uhf- Mmhm- Fwa~"
    ot "I-I..."
    ot "I came..."
    scene black with dissolve
    "You let go of [ot.name], and she falls on all fours."
    show cut ot_sh_threesome_26 with dissolve
    ot "Uhf- aaaAaah..."
    ot "T-that... That was intense..."
    sh "Ooh, you're still that hard?"
    sh "Hihi"
    "[sh.name] gives off a devious smile."
    ot "Uhff... S-so you didn't cum after all..."
    p "I'm saving that one for the end."
    sh "Hihi, we'll see about that."
    scene black with dissolve
    ot "Uhf... Y-You two have a go at it-"
    ot "I'm gonna rest a little bit."
    ot "[whisper][p.name] went so hard today..."
    
    image cut ot_sh_threesome_27 = Movie(play="cut ot_sh_threesome_27.webm")
    image cut ot_sh_threesome_28 = Movie(play="cut ot_sh_threesome_28.webm")
    image cut ot_sh_threesome_29 = Movie(play="cut ot_sh_threesome_29.webm")
    image cut ot_sh_threesome_30 = Movie(play="cut ot_sh_threesome_30.webm")
    image cut ot_sh_threesome_31 = Movie(play="cut ot_sh_threesome_31.webm")
    image cut ot_sh_threesome_32 = Movie(play="cut ot_sh_threesome_32.webm")
    image cut ot_sh_threesome_33 = Movie(play="cut ot_sh_threesome_33.webm")
    image cut ot_sh_threesome_34 = Movie(play="cut ot_sh_threesome_34.webm")
    image cut ot_sh_threesome_35 = Movie(play="cut ot_sh_threesome_35.webm")
    image cut ot_sh_threesome_36 = Movie(play="cut ot_sh_threesome_36.webm")
    image cut ot_sh_threesome_37 = Movie(play="cut ot_sh_threesome_37.webm")
    image cut ot_sh_threesome_38 = Movie(play="cut ot_sh_threesome_38.webm")
    image cut ot_sh_threesome_39 = Movie(play="cut ot_sh_threesome_39.webm")

    sh "My turn then!"
    show cut ot_sh_threesome_27 with vpunch
    "[sh.name] jumps on top of you, shoving your penis in her deepest parts."
    pt "F-fuck! Her pussy feels so good!"
    pt "I'm still sensitive from fucking [ot.name]-!"
    sh "Mmmhmm~ Y-Yes..."
    sh "Your cock is so much better than my fingers!"
    show cut ot_sh_threesome_28 with dissolve
    pt "[sh.name]'s pussy is so wet-!"
    pt "I guess she really was in need of this-"
    sh "Mmmhmm- Y-yes, that's it!"
    pt "Such a lewd pussy-"
    pt "[sh.name]'s lewd side is something else-!"
    show cut ot_sh_threesome_29 with dissolve
    ot "Uhff... I'm still out of breath..."
    "[ot.name] lays on the bench."
    pt "I might have gone a bit too hard on her..."
    sh "Mmh~ D-don't worry [ot.name]-!"
    show cut ot_sh_threesome_30 with dissolve
    sh "I'll finish [p.name] off for you [heartEmoji]"
    "She says that with the lewdest smile on her face."
    pt "Such a lewd girl..."
    pt "She deserves something more-"
    show cut ot_sh_threesome_31 with dissolve
    sh "Oooh~ Y-Yees!"
    "You start thrusting your hips as well."
    sh "Mhhm- Yes! I-It's going so deep!"
    sh "I can feel it-"
    sh "[p.name]'s cock filling me up-!"
    show cut ot_sh_threesome_33 with dissolve
    ot "Oh- She's really into it."
    "[ot.name] turns around to face you and [sh.name]."
    show cut ot_sh_threesome_34 with dissolve
    "Her breasts press into the bench."
    pt "Fuck, [ot.name]'s breast look so good from this position..."
    pt "It's a shame I can't appreciate them while I was fucking her."
    pt "The way they squish when pressed against the bench-"
    sh "Mmmhm-! Ooh-!"
    show cut ot_sh_threesome_32 with dissolve
    sh "You're getting-"
    sh "mmHhhm-! A-Aaah..."
    sh "Y-You're getting even harder now!"
    pt "I guess I am..."
    pt "But [sh.name]'s body is amazing as well..."
    pt "She's petite, sure, but that has it's own charm."
    pt "Seeing her from this angle..."
    pt "Screw it!"
    show cut ot_sh_threesome_35 with dissolve
    "You let go of yourself and begin thrusting even harder."
    sh "Ooooh- AaaAAAahh~!"
    sh "T-that-! S-So hard-!"
    sh "Mhhm- I-I can't even think straight!"
    show cut ot_sh_threesome_36 with dissolve
    "You hear your lewd sounds echoing through the locker room."
    pt "F-Fuck, she's so wet!"
    pt "I feel like my cock is about to explode!"
    show cut ot_sh_threesome_38 with dissolve
    ot "Oh~ So that's how it looks like when you go that hard?"
    "[ot.name] stares at you and [sh.name]."
    ot "No wonder I got so tired from it..."
    ot "[whisper]this looks like a hentai scene-!"
    show cut ot_sh_threesome_39 with dissolve
    pt "Damn [ot.name], you can't just casually show off your body like this!"
    pt "Especially when I'm already at my limit!"
    show cut ot_sh_threesome_37 with dissolve
    sh "AaaAahh- Mmmhm-!"
    sh "Oh nooo-"
    sh "I-I... Mmhm-!"
    sh "I don't think I can take it anymore~"
    sh "I don't wann- Mmmmhmm-!"
    sh "N-Noooooo..."    
    show cut ot_sh_threesome_40 with cum1    
    sh "Mmmmmhnm- AAAAAaaaaAAAAAAAaaaAAaahhh~!"   
    $ add_desire("sh",-30)
    sh "Mmmhmmm... noooo...."
    sh "Aaah- Uhff..."
    sh "I-I came..."    
    scene black with dissolve
    sh "Y-You were supposed to cum with me!"
    "[sh.name] says that while still panting."    
    show cut ot_sh_threesome_41 with dissolve       
    p "Like I said- I'm saving this for the end."
    pt "Even tho I'm already on the edge-"
    pt "Any more stimulation will make me explode!"
    sh "Eh? So you're not finished?"
    p "I actually wanted to ask you two something."
    ot "Ohh?"
    sh "W-what is it?"
    pt "There's this position that I'd like to try with you two..."    
    scene black with dissolve
    "You instruct them to get on top of each other."
    sh "Like this?"
    ot "N-No, I think it's like this-"
    ot "[whisper]I've seen this in a doujinshi once..."    
    show cut ot_sh_threesome_42 with dissolve       
    ot "Like this, right?"
    pt "Fuck."
    pt "They look so good."    
    show cut ot_sh_threesome_43 with dissolve       
    p "Yes, that's perfect."
    pt "Damn it-"
    pt "That's a perfect view of both their asses and their pussies..."
    show cut ot_sh_threesome_43 with cum3
    pt "D-Damn it!"
    pt "I almost came just from looking at them!"
    pt "I gotta end this fast-!"     
    sh "S-So what now?"

    menu:
        "Cum inside [ot.name]":
            "You approach them."
            scene black with dissolve
            "You immediately insert inside [ot.name]."
            image cut ot_sh_threesome_44_ot = Movie(play="cut ot_sh_threesome_44_ot.webm")
            show cut ot_sh_threesome_44_ot with dissolve   
            ot "Oooh- Mmmhm-!"
            ot "Y-Your- AaaAaahh-!"
            ot "Y-Your cock is so hard-!"
            ot "H-Hard than before- Mmmhm-!"
            pt "Fuck it, I can't hold back anymore!"
            show cut ot_sh_threesome_45_ot with cum1    
            show cut ot_sh_threesome_45_ot with cum2    
            show cut ot_sh_threesome_45_ot with cum3
            ot "Ooooh- AaaaAAAAAaaaAaaaahh~!"
            $ add_desire("ot",-30)
            ot "D-Did I just cum again?"
            ot "[p.name]'s cum inside me..."
            ot "I-It' feels so good!"
            scene black with dissolve
            
        "Cum inside [sh.name]":
            "You approach them."
            scene black with dissolve
            "You immediately insert inside [sh.name]."
            image cut ot_sh_threesome_44_sh = Movie(play="cut ot_sh_threesome_44_sh.webm")
            show cut ot_sh_threesome_44_sh with dissolve   
            sh "Oooh- Mmmhm-!"
            sh "[p.name]'s cock- Inside me again-!"
            sh "I love this so much [heartEmoji]"
            pt "Fuck- Taking [sh.name]'s pussy again-"
            pt "Fuck it, I can't hold back anymore!"
            show cut ot_sh_threesome_45_sh with cum1    
            show cut ot_sh_threesome_45_sh with cum2    
            show cut ot_sh_threesome_45_sh with cum3
            sh "Ooooh- AaaaAAAAAaaaAaaaahh~!"
            $ add_desire("sh",-30)
            sh "Oooohh~ Mmmhm..."
            sh "C-Cumming twice like this..."
            sh "I might get addicted-!"
            scene black with dissolve

        "Cum outside both":
            pt "F-Fuck!"
            pt "They look so good-"
            image cut ot_sh_threesome_44_out = Movie(play="cut ot_sh_threesome_44_out.webm")
            show cut ot_sh_threesome_44_out with dissolve
            "Your hand starts moving on it's own."
            pt "D-Damn it, I think this one gotta be outside-!"
            ot "Oh- Y-You're?"
            sh "T-that's so hot!"
            sh "I wanna be covered in [p.name]'s cum!"
            pt "D-Damn it!"
            show cut ot_sh_threesome_45_out with cum1
            show cut ot_sh_threesome_45_out with cum2
            show cut ot_sh_threesome_46_out with cum3
            $ add_desire("ot",-20)
            ot "Mmmhmmm... I can feel it!"
            $ add_desire("sh",-20)
            sh "S-So warm and thick..."
            sh "I love it [heartEmoji]"
            pt "Fuck it..."
            pt "Why do they look even more erotic now?"
            scene black with dissolve

    "After resting a little bit, you three manage to clean yourselves up."
    show cut ot_sh_threesome_after with dissolve
    sh "That was amazing [p.name]."
    sh "I didn't think it would be this hot..."
    ot "Yes, that was {i}really{/i} hot."
    pt "Seems like I've awakened something into both of them..."    
    scene black with dissolve
    "You three spend some time resting and chatting in the locker room."
    "Eventually you three get out, hoping no one else notice your absence."
    $ renpy.end_replay()
    $ pass_time(1)
    $ unlock_scene("ot_sh_threesome")
    #$ unlock_achievement("a_sh_library_sex")
    
    scene black with dissolve

    if(timeOfDay=="noon" or timeOfDay=="evening"):
        if(got_changed==False):
            "Eventually, you got changed and went to class."
            $ got_changed =True

        if(timeOfDay=="evening" and weekday=="sat"):
            $ in_class = False
            $ got_changed = False

        jump class  
    else:
        "You end up skipping the last period of class."
        jump main_map  

label ot_oj_interrupt_sex:
    $ start_replay()    
    $ has_seen = has_seen_scene("ot_oj_interrupt_sex")
    $ playIfNotPlaying(m_sexy)


    image cut ot_oj_date_sex_01 = Movie(play="cut ot_oj_date_sex_01.webm")
    image cut ot_oj_date_sex_02 = Movie(play="cut ot_oj_date_sex_02.webm")
    image cut ot_oj_date_sex_03 = Movie(play="cut ot_oj_date_sex_03.webm")
    image cut ot_oj_date_sex_04 = Movie(play="cut ot_oj_date_sex_04.webm")
    image cut ot_oj_date_sex_05 = Movie(play="cut ot_oj_date_sex_05.webm")
    image cut ot_oj_date_sex_06 = Movie(play="cut ot_oj_date_sex_06.webm")

    scene black with dissolve

    "You, [ot.name] and [oj.name] sneak into the changing room."
    show cut ot_oj_date_sex_prep with dissolve    
    ot "... isn't this dangerous?"
    ot "What if people see us?"
    oj "I've told [md.name] to keep an eye for us."
    oj "Fufu, don't worry~"
    oj "This just makes it hotter, right [p.name]?"
    "[oj.name] stares at your crotch."
    ot "[whisper]... you're already hard?"
    ot "Hmmm..."
    "[ot.name] blushes."
    oj "You go first [ot.name]."
    ot "O-okay..."
    scene black with dissolve
    play sound s_clothes
    "[ot.name] kneels before you, and lowers your trunks."
    ot "Oh-!"
    ot "I-It's so hard..."
    show cut ot_oj_date_sex_01 with dissolve
    "[ot.name] squeezes your cock in between her breasts."
    ot "D-does this feel good?"
    pt "Fuck-!"
    pt "She's already using her breasts-"
    "You feel the softness of her breasts, still a bit wet from the pool."
    ot "It's more slippery than usual..."
    oj "Oh- So that's how you do it."
    show cut ot_oj_date_sex_02 with dissolve
    "[oj.name] comments on you two."
    oj "Yeah, keep doing it like that [ot.name]."
    oj "Use those big breasts of yours..."
    "[ot.name] keeps focused on the titjob."
    oj "I bet it feels really good..."
    show cut ot_oj_date_sex_03 with dissolve
    "You look at [oj.name]."
    pt "Damn, she's already masturbating."
    pt "She also opened her swimsuit..."
    pt "Fuck, she looks so sexy!"
    oj "Mmhmm..."
    "You hear soft moans from [oj.name]."
    show cut ot_oj_date_sex_02 with dissolve
    ot "There's precum already..."
    oj "Oh? Fufu~"
    oj "Than [p.name] must be {i}really{/i} enjoying this..."
    scene black with dissolve
    oj "Move aside [ot.name], let me do it now."
    ot "O-Okay..."
    show cut ot_oj_date_sex_05 with dissolve
    "[oj.name] stands beside you and grabs your cock."
    oj "Fufu... you're so hard."
    oj "You really can't resist her boobs, can you?"
    "[oj.name] teases you while stroking your cock."
    oj "Is this precum or is this water from the pool?"
    oj "It doesn't matter, really~"
    show cut ot_oj_date_sex_04 with dissolve
    pt "[ot.name] is still kneeling in front of me..."
    pt "It's almost as if she's in a trance!"
    ot "[p.name]'s cock..."
    pt "She's blushing so hard..."
    pt "I can feel her hot breath on my cock."
    show cut ot_oj_date_sex_06 with dissolve
    pt "But [ot.name]'s breasts..."
    pt "They looks so hot from this angle."
    pt "They move every time she breathes..."
    pt "Fuck- I don't think I can take anymore!"
    show cut ot_oj_date_sex_05 with dissolve
    oj "Oh? Is this what I think it is?"
    pt "Damn- Of course she would notice."
    oj "You're ready to cum, right?"
    p "Y-Yeah..."
    oj "Fufu... So cute."
    oj "Come on [ot.name], [p.name]'s is gonna cum for you."
    show cut ot_oj_date_sex_04 with dissolve
    ot "Y-Yes... I want [p.name]'s cum~"
    pt "Fuck- That is gonna do it!"
    show cut ot_oj_date_sex_07 with cum1
    show cut ot_oj_date_sex_07 with cum2
    show cut ot_oj_date_sex_08 with cum3
    "You cum all over [ot.name]'s face."
    ot "Ooohhh~"
    ot "[p.name]'s cum... it's so hot~"
    $ add_desire("ot",20)
    oj "Oh, you made such a mess..."
    show cut ot_oj_date_sex_09 with dissolve
    oj "Look, you got it all over my hands..."
    "She looks at you seductively, while licking your cum from her fingers."
    oj "I love it [heartEmoji]"
    $ add_desire("oj",20)
    pt "F-fuck..."
    pt "Those two, together..."
    pt "It's almost too good to be true."
    scene black with dissolve
    "After making sure no one saw you, you three slip off the changing room."
    scene bg waterpark_changing at blurTransform with dissolve
    show oj swim2 c horny at leftish
    show ot swim2 c horny at rightish
    with dissolve
    oj "Fufu~ That was amazing."
    oj "We gotta finish this properly sometime..."
    oj "Don't you think, [ot.name]?"
    ot "Y-yes!"
    scene black with dissolve

    "You enjoy the Water Park until the evening."
    "When time comes, you three go your separate ways."
    "You come back to your apartment."

    
    $ renpy.end_replay()
    $ pass_time(1)
    $ unlock_scene("ot_oj_interrupt_sex")

    jump my_room

label pr_sh_interrupt_sex:
    $ start_replay()    
    $ has_seen = has_seen_scene("pr_sh_interrupt_sex")
    $ playIfNotPlaying(m_sexy)


    image cut pr_sh_date_sex_01 = Movie(play="cut pr_sh_date_sex_01.webm")
    image cut pr_sh_date_sex_02 = Movie(play="cut pr_sh_date_sex_02.webm")
    image cut pr_sh_date_sex_03 = Movie(play="cut pr_sh_date_sex_03.webm")
    image cut pr_sh_date_sex_04 = Movie(play="cut pr_sh_date_sex_04.webm")
    image cut pr_sh_date_sex_05 = Movie(play="cut pr_sh_date_sex_05.webm")
    image cut pr_sh_date_sex_06 = Movie(play="cut pr_sh_date_sex_06.webm")

    scene black with dissolve

    "Feeling their intentions, you end up developing an erection."
    show cut pr_sh_date_sex_prep with dissolve
    pr "Oh..."
    pr "You're already hard..."
    sh "This is risky but..."
    sh "It's all too hot..."
    "They whisper from their seats."
    scene black with dissolve
    pr "L-let me take care of that..."
    play sound s_clothes
    "[pr.name] pulls out your cock."
    pt "It's so rare for [pr.name] to take the lead like this!"
    show cut pr_sh_date_sex_01 with dissolve
    pr "*slrp* *slrp*"
    "[pr.name] starts gently sucking your dick."
    pt "D-Damn!"
    pt "She's already going at it-"
    pr "*slrp* *gulp*"
    pt "I can feel her tonguing the tip-"
    pt "Fuck, this feels good."
    sh "Mmhhmm..."
    show cut pr_sh_date_sex_02 with dissolve
    "Looking to your side, you notice [sh.name]."
    pt "She's masturbating!"
    pt "She must be so horny to do that..."
    pt "To have [pr.name] sucking me off, and [sh.name] right there..."
    pt "Fuck, this is so erotic!"
    show cut pr_sh_date_sex_03 with dissolve
    sh "[pr.name]..."
    sh "T-this feels wrong but-"
    sh "I-It's so hot!"
    sh "[p.name]'s cock..."
    sh "I want it too..."
    sh "[pr.name], can I-"
    scene black with dissolve
    "[pr.name] pulls your cock out."
    pr "Uhf... Y-yeah, go ahead..."
    show cut pr_sh_date_sex_04 with dissolve
    "[sh.name] swaps places with [pr.name]."
    "She carefully strokes your cock while licking your shaft."
    pt "Fuck- This feels so good!"
    pt "Their technique is different, but both make me so hard!"
    sh "Mmhmm... *slrp*"
    "[sh.name] moans softly as she licks your cock."
    pt "Damn! It's so hard not make noise like this..."
    "The sound from the movie muffles your wet naughty sounds."
    pr "mmHmmm... aAaah..."
    pt "What's that?"
    show cut pr_sh_date_sex_06 with dissolve
    pr "Mmhm- aAAaah..."
    "You look at [pr.name], masturbating right before you."
    pt "For [pr.name] to do this..."
    pt "She must be so wet!"
    pt "She's not usually that daring, but-"
    show cut pr_sh_date_sex_05 with dissolve
    pr "Mmhmm... [sh.name] and [p.name]..."
    pr "I want more..."
    sh "*slrp* *slpr* *lick*"
    pt "D-damn- I'm almost at my limit!"
    p "[pr.name], [sh.name], I'm almost-!"
    sh "Mhmm~!"
    pr "W-wait for me!"
    show cut pr_sh_date_sex_07 with cum1
    show cut pr_sh_date_sex_07 with cum2
    show cut pr_sh_date_sex_08 with cum3
    "Just as [pr.name] reaches closer, you release all over them."
    sh "Fwa~..."
    pr "Mmhhhmm..."
    sh "[p.name]'s cum..."
    $ add_desire("sh",20)
    pr "S-so hot..."
    $ add_desire("pr",20)
    p "F-fuck... This was so good..."


    scene black with dissolve
    sh "W-we made such a mess!"
    pr "I'm glad I brought tissues..."


    "After you clean up, you enjoy the rest of the movie."
    "When time comes, you three go your separate ways."
    "You come back to your apartment."

    
    $ renpy.end_replay()
    $ pass_time(1)
    $ unlock_scene("pr_sh_interrupt_sex")

    jump my_room

label sh_sp_interrupt_sex:
    $ start_replay()
    $ has_seen = has_seen_scene("sh_sp_interrupt_sex")
    $ playIfNotPlaying(m_sexy)


    image cut sh_sp_date_sex_01 = Movie(play="cut sh_sp_date_sex_01.webm")
    image cut sh_sp_date_sex_02 = Movie(play="cut sh_sp_date_sex_02.webm")
    image cut sh_sp_date_sex_03 = Movie(play="cut sh_sp_date_sex_03.webm")
    image cut sh_sp_date_sex_04 = Movie(play="cut sh_sp_date_sex_04.webm")
    image cut sh_sp_date_sex_05 = Movie(play="cut sh_sp_date_sex_05.webm")
    image cut sh_sp_date_sex_06 = Movie(play="cut sh_sp_date_sex_06.webm")
    image cut sh_sp_date_sex_07 = Movie(play="cut sh_sp_date_sex_07.webm")

    scene black with dissolve

    "[sp.name] brings you two to a bench behind the lighthouse."
    p "Oh wow, I wasn't expecting to see a bench here of all places."
    sp "Most people don't know about it."
    sp "Come, sit down."
    show cut sh_sp_date_sex_prep with dissolve
    "You sit down on the bench, looking towards the sea."
    pt "... Damn, they look so horny!"
    pt "This is gonna be good."
    sp "Oh, is that a boner already?"
    sh "Hihi, it looks like it."
    sh "[p.name] gets hard really easily..."
    sp "He does, doesn't he?"
    play sound s_clothes
    scene black with dissolve
    "They both jump on you and start taking off your pants."
    sh "See? This hard already."
    show cut sh_sp_date_sex_01 with dissolve
    "[sp.name] and [sh.name] start giving you a double blowjob."
    sh "*slrp* *gulp*"
    pt "F-Fuck! They're not holding back!"
    pt "[sh.name] is sucking the tip, while [sp.name] is licking my shaft!"
    pt "This feels {i}waaay{/i} better than a regular blowjob!"
    show cut sh_sp_date_sex_02 with dissolve
    pt "[sp.name] is looking at me."
    pt "That's such a horny look!"
    pt "She doesn't say anything, but I can tell what she means."
    pt "\"Does it feel good?\""
    p "Fuck yeah, it does."
    show cut sh_sp_date_sex_03 with dissolve
    pt "Having both [sh.name] and [sp.name] servicing me right now..."
    pt "That's too lewd! Too erotic!"
    pt "I want their hot bodies over mine..."
    pt "Are they wet? I bet they're dripping wet."
    pt "This feels too good!"
    show cut sh_sp_date_sex_04 with dissolve
    "As if reading your thoughts, [sh.name] picks up the speed."
    sh "*slrp* *slrp* *slrp*"
    "She starts stroking your shaft with her hands."
    pt "F-fuck, their saliva made my cock all slippery!"
    pt "I feel a rush of pleasure with every stroke!"
    show cut sh_sp_date_sex_05 with dissolve
    sp "*lick* *lick*"
    "[sp.name] keeps licking your shaft."
    pt "This feels too good!"
    pt "[sp.name]'s face..."
    pt "Looks like she's in a trance!"
    pt "This is so erotic!"
    show cut sh_sp_date_sex_06 with dissolve
    pt "[sh.name]'s petite body is right there-!"
    pt "Fuck, she's so hot!"
    pt "To see her like that while she's sucking my dick!"
    show cut sh_sp_date_sex_07 with dissolve
    pt "And [sp.name]'s athletic body-"
    pt "The things I want to do to her!"
    pt "To have them both service me at the same time..."
    pt "That's too much!"
    show cut sh_sp_date_sex_04 with dissolve
    p "[sh.name]- I'm almost-"
    "She goes for one final push, anticipating your orgasm."
    p "F-Fuck, I'm cumming!"
    show cut sh_sp_date_sex_08 with cum1
    show cut sh_sp_date_sex_08 with cum2
    show cut sh_sp_date_sex_09 with cum3
    "You cum all over [sh.name]'s face."
    sh "Fwaa~"
    sh "[p.name]'s cum..."
    $ add_desire("sh",20)
    sp "Uhf... hehe."
    sp "He came all over you [sh.name]."
    sp "I'm jealous [heartEmoji]"
    $ add_desire("sp",20)
    pt "That was... something else..."
    
    scene black with dissolve
    "After making sure no one saw you, you get back."
    scene bg lighthouse_day at blurTransform with dissolve
    show sp date c horny at leftish
    show sh date c horny at rightish
    with dissolve
    sp "So, did you like it?"
    p "Fuck yea!"
    sp "We should do this more often, don't ya think [sh.name]?"
    sh "Yes, yes we should."
    pt "I can tell they both are still horny."
    pt "But they squeezed me dry today..."
    pt "We'll have to continue another time."

    scene black with dissolve

    "You enjoy the Lighthouse until the evening."
    "When time comes, you three go your separate ways."
    "You come back to your apartment."

    
    $ renpy.end_replay()
    $ pass_time(1)
    $ unlock_scene("sh_sp_interrupt_sex")

    jump my_room


label sp_sh_lesbian:
    $ start_replay()
    $ has_seen = has_seen_scene("sp_sh_lesbian")

    pt "Hmm, no one here today."
    pt "Well, guess I'll just change."
    play sound s_clothes
    scene black with dissolve
    "You change into your uniform."
    "..."
    "Meanwhile, in the girl's lockers..."

    image cut sp_sh_lesbian_04 = Movie(play="cut sp_sh_lesbian_04.webm")
    image cut sp_sh_lesbian_05 = Movie(play="cut sp_sh_lesbian_05.webm")
    image cut sp_sh_lesbian_06 = Movie(play="cut sp_sh_lesbian_06.webm")
    image cut sp_sh_lesbian_07 = Movie(play="cut sp_sh_lesbian_07.webm")
    image cut sp_sh_lesbian_08 = Movie(play="cut sp_sh_lesbian_08.webm")
    image cut sp_sh_lesbian_09 = Movie(play="cut sp_sh_lesbian_09.webm")
    image cut sp_sh_lesbian_10 = Movie(play="cut sp_sh_lesbian_10.webm")
    image cut sp_sh_lesbian_11 = Movie(play="cut sp_sh_lesbian_11.webm")
    image cut sp_sh_lesbian_12 = Movie(play="cut sp_sh_lesbian_12.webm")

    
    $ playIfNotPlaying(m_sexy)

    scene black with dissolve

    scene bg locker_girl at blurTransform
    show sh uniform c neutral at rightish
    with dissolve
    sh "Umm, [sp.name]..."
    show sp uniform c neutral at leftish with dissolve
    sp "What is it?"
    show sh surprised with dissolve
    sh "Have you and [p.name] been..."
    sh "Y-You know... Having sex lately?"
    show sp sad with dissolve
    sp "Well... I think it's been over a week already since we last did it."
    sp "But why you asking?"
    show sp surprised with dissolve
    sp "Could it be that you guys also-"
    show sh blush with dissolve
    sh "Umm... Y-yeah..."
    sh "I-It's been a while since last time."
    if(has_seen==False):
        show sh neutral with dissolve
        sh "T-that got me thinking about that time, the three of us..."
        show sh blush with dissolve
        sh "You and me... we..."
        show sp happy with dissolve
        sp "Oh yeah-! We kissed that time!"
        sp "That was crazy hahahaha~!"
        show sh happy with dissolve
        sh "Y-Yeaa..."
        show sh sad with dissolve
        sh "I-I've been thinking..."
        sh "M-Maybe you-"
        show sh blush with dissolve
        sh "Maybe you want to try it again?"
        show sp surprised with dissolve
        sp "Oh-...!"
        sp "..."
        show sp blush with dissolve
        sp "Y-Yeah..."
        sp "I want to."
        show sh surprised with dissolve
        sh "Oh- O-Okay-!"
        sh "S-Should we...?"
    else:    
        show sh neutral with dissolve
        sh "T-that got me thinking about last time, just the two of us..."
        show sh blush with dissolve
        sh "Y-you want to try that again?"
        show sp surprised with dissolve
        sp "Oh-...!"
        sp "..."
        show sp blush with dissolve
        sp "Y-Yeah- I do."

    scene black with dissolve

    "They get close to each other."
    sp "Even though it's not the first time..."
    show cut sp_sh_lesbian_01 with dissolve
    sp "... t-this is still a bit embarrassing..."
    sh "Y-yeah..."
    "Their breathing gets heavier just imagining what they're about to do."
    sp "[sh.name]..."
    "[sp.name] leans over [sh.name]..."
    show cut sp_sh_lesbian_03 with dissolve
    "... and suddenly brings her into a deep kiss."
    sh "Mhm-!"
    "Both instantly move into a french kiss."
    "Their tongues push into each other, almost melting together."
    sh "Mmmhm... Umm-"
    "[sh.name] gets on the tip of her feet, trying not to break their kiss."
    sp "Mmmhmm- Aah..."
    "Moans start echoing through the locker room."
    show cut sp_sh_lesbian_02 with dissolve
    sh "Fwa~"
    "They break their kiss, while still staring into each other eyes."
    sp "[sh.name]... Come here..."
    sh "O-Oh-...!"
    scene black with dissolve
    play sound s_thud
    "[sp.name] pushes [sh.name] towards the lockers."
    "Both desperately start unbuttoning their clothes."
    show cut sp_sh_lesbian_04 with dissolve
    sh "Mhhm- [sp.name]~!"
    "[sp.name] slides her hand towards [sh.name]'s crotch."
    "As she reaches [sh.name]'s pussy, she feels her wetness through her clothes."
    sh "Aah- T-there- Mmmhm-!"
    sh "Aaahh... I-It's so sensitive- Mhmm!"
    show cut sp_sh_lesbian_05 with dissolve    
    sp "Y-You're already so wet... A-ah-!"
    "[sp.name] moans, while [sh.name] caresses her breasts."
    sp "T-this..."
    sp "This feels really good~"
    show cut sp_sh_lesbian_06 with dissolve
    sp "Mmmm- aAahh~"
    sh "A-ahh- A-[sp.name]~"
    "The two girls moan, while caressing each other."
    "Their movements sync up, as they let their bodies seek the pleasure."
    scene black with dissolve
    "Their caressing escalates into proper sex in no time."
    "[sh.name] rides [sp.name] in vigorous scissoring."
    show cut sp_sh_lesbian_07 with dissolve
    sh "Aaah- T-this way we both- Mmmhhmm!"
    sh "W-We both feel good~!"
    "They both instinctively start sliding their parts against each other."
    "The sounds of their fluids mixing together fill the locker room."
    show cut sp_sh_lesbian_09 with dissolve
    sp "F-fuck [sh.name]! T-this feels too good-!"
    sp "I-It's totally different from- Mmhhm!"
    "[sp.name] throws herself into the floor, only her hips moving."
    sp "I can't stop-!"
    "She stares absent-mindedly towards [sh.name], already drowning in pleasure."
    show cut sp_sh_lesbian_08 with dissolve
    sh "Mmmhmm-!"
    sp "Ah- Mmhm~!"
    "*splat* *splat* *splat*"
    "Lewd sounds echo in between their moans."
    "They don't care anymore if they're loud- All that matters now is their pleasure."
    sh "I-I can't-!"
    show cut sp_sh_lesbian_11 with dissolve
    sh "I-I can't hold much longer-!"
    "[sh.name] shouts while thrusting her hips even more viciously."
    sh "[sp.name]~! T-This- Mmhmm!"
    sh "Ooh- I'm realy close-!"
    show cut sp_sh_lesbian_10 with dissolve
    "Their pussies melt into each other."
    "They can no longer tell when one body ends and the other begins."
    "Connected by their lower bodies, [sp.name] and [sh.name] are brought to their limit."
    sh "Aah- Mmhmm~"
    sp "Ooohm- Aaah~...!"
    show cut sp_sh_lesbian_12 with dissolve
    sp "F-Fuck [sh.name]-! I'm-!"
    sp "FUCK!"
    sp "My hips- B-By themselves-!"
    sp "I-I can't think-!"
    sp "I-I'm gonna cum~!"
    show cut sp_sh_lesbian_11 with dissolve
    sh "M-Me too-! I'm- I'm...-"
    show cut sp_sh_lesbian_13 with cum1
    show cut sp_sh_lesbian_13 with cum2
    show cut sp_sh_lesbian_13 with cum3
    sh "I'm- AaaAAAAAAAAhhhhhhhh-!"
    $ add_desire("sh",-50)
    sp "Mmmhhhmmmmmmmmmm~-!!!"
    $ add_desire("sp",-50)
    "Both girls reach a strong, loud, and extremely pleasurable orgasm."
    sh "Aaah... [sp.name]..."
    sp "[sh.name]... Uhf..."
    sp "T-that was awesome..."
    sh "Y-Yeah~"
    
    scene black with dissolve
    
    "..."
    "After a while..."

    scene bg locker_girl at blurTransform
    show sh uniform c sad at rightish
    show sp uniform c sad at leftish
    with dissolve
    sh "..."
    sp "..."
    show sh blush with dissolve    
    sh "T-that was... Really good..."
    show sp surprised with dissolve
    sp "Y-yeah! I-It was great!"
    sp "..."
    show sp sad with dissolve
    sp "It feels kinda bad doing it without [p.name] though..."
    show sh neutral with dissolve
    sh "Well..."
    sh "Let's try calling him next time."
    show sp neutral with dissolve
    sp "Y-yeah-!"
    show sh blush with dissolve
    sh "B-But I don't mind doing it just us either..."
    show sp blush with dissolve
    sp "Well... M-Me too..."
    scene black with dissolve
    "At some point, both girls finish changing and get ready for class."
    
    $ renpy.end_replay()
    $ got_changed = True
    $ unlock_scene("sp_sh_lesbian")    
    if(timeOfDay=="morning"):
        $ pass_time(1)
    jump hallway

label oj_md_lesbian:
    $ start_replay()
    $ has_seen = has_seen_scene("oj_md_lesbian")

    pt "Hmm..."
    pt "I swear [oj.name] should be training here right now."
    pt "Well, maybe something happened."
    scene black with dissolve
    "You decide to go back to town."
    "Meanwhile, in the training center's guest room..."

    image cut oj_md_lesbian_01 = Movie(play="cut oj_md_lesbian_01.webm")
    image cut oj_md_lesbian_02 = Movie(play="cut oj_md_lesbian_02.webm")
    image cut oj_md_lesbian_03 = Movie(play="cut oj_md_lesbian_03.webm")
    image cut oj_md_lesbian_04 = Movie(play="cut oj_md_lesbian_04.webm")
    image cut oj_md_lesbian_05 = Movie(play="cut oj_md_lesbian_05.webm")
    image cut oj_md_lesbian_06 = Movie(play="cut oj_md_lesbian_06.webm")
    image cut oj_md_lesbian_07 = Movie(play="cut oj_md_lesbian_07.webm")
    image cut oj_md_lesbian_08 = Movie(play="cut oj_md_lesbian_08.webm")
    image cut oj_md_lesbian_09 = Movie(play="cut oj_md_lesbian_09.webm")
    image cut oj_md_lesbian_10 = Movie(play="cut oj_md_lesbian_10.webm")

    $ playIfNotPlaying(m_sexy)
    scene bg sport_center_guest_room at blurTransform
    show md uniform c neutral at leftish
    with dissolve
    md "The room is ready, Miss [oj.name]."
    show oj tennis c neutral at rightish with dissolve
    oj "Good."
    show oj blush with dissolve
    oj "Honestly... this is all [p.name]'s fault."
    oj "It's been over a week..."
    oj "What does he expect me to do!?"
    show md surprised with dissolve
    md "Is there something else that you need, Miss?"
    show oj neutral with dissolve
    oj "Oh, there is."
    show oj horny with dissolve
    oj "I'm gonna need you to be {i}really{/i} obedient right now..."
    oj "This is [p.name]'s fault, remember."
    oj "He is the one to blame here."
    show md blush with dissolve
    md "M-Miss [oj.name]-!"
    play sound s_clothes
    scene black with dissolve
    "[oj.name] takes off her panties and sits at the edge of the bed."
    show cut oj_md_lesbian_prep with dissolve
    oj "Come."
    md "B-But Miss [oj.name]-!"
    oj "It's an order [md.name]."
    oj "I'm all pent up, and I deserve an orgasm."
    oj "You're gonna give that to me, am I clear?"
    md "Y-yes, Miss [oj.name]..."
    scene black with dissolve
    "[md.name] gets on her knees, and shoves her face between [oj.name]'s thighs."
    show cut oj_md_lesbian_01 with dissolve
    oj "That's it, lick it good."
    md "*lick* *lick*"
    oj "Oh~ You {i}do{/i} know how to do this, huh?"
    oj "Yes~ That feels good..."
    oj "{i}Good girl{/i}, fufu~"
    show cut oj_md_lesbian_02 with dissolve
    md "Hmm- *lick* *lick*"
    "[md.name] licks following [oj.name]'s rhythm."
    oj "Mhm! Y-yes, a bit to the right-"
    "Following her master's orders, [md.name] adjusts her positioning."
    md "*lick*~ Like this, Miss [oj.name]?"
    oj "Oh yes- Just like that~"
    show cut oj_md_lesbian_03 with dissolve
    oj "You look so cute between my legs, fufu~"
    oj "Lick me good, [md.name]."
    oj "This is your job, you know? You gotta do {i}everything{/i} I say."
    md "*lick* Y-Yes~"
    show cut oj_md_lesbian_04 with dissolve
    "[md.name] keeps eating [oj.name]'s pussy."
    "She licks [oj.name]'s opening, then softly caresses her clitoris with the tip of her tongue."
    "The pleasure forces [oj.name] to let out a moan."
    oj "Mhhmmm~! Y-Yes..."
    oj "That's the spot!"
    oj "Mhmmm..."
    oj "Harder, [md.name]."
    play sound s_clothes
    show cut oj_md_lesbian_05 with dissolve
    oj "Pulling her top, [oj.name] orders [md.name] to go harder, and she does."
    oj "Mmhmm-! Y-Yes, that's good!"
    md "*lick* *lick*"
    oj "You like that, huh?"
    oj "Licking your Master's pussy like that?"
    md "*lick* *lick* *lick*"
    oj "Mmhmm-! Y-Yes, I know you do."
    show cut oj_md_lesbian_06 with dissolve
    "Between [md.name]'s saliva and [oj.name]'s own juices, [oj.name]'s pussy gets drenched."
    md "Mhm- *lick* *lick*"
    "The lewd sounds echo through the guest room."
    oj "Mmmh- Y-Yes~"
    oj "K-keep going like that- Mmmhmm!"
    show cut oj_md_lesbian_07 with dissolve
    oj "Mmhmm~"
    "[oj.name] starts moaning harder and harder."
    md "Hmm... Mmh- *lick* *slrp*"
    "[oj.name] can't tell, but [md.name] might be as wet as her."
    "Being ordered around, and treated like a pet-"
    "That makes [md.name] so incredibly wet."
    scene black with dissolve
    oj "[md.name]- Get on the bed, {i}now{/i}."
    md "Yes, Miss."
    oj "Quick- I can't hold any longer."
    play sound s_thud
    show cut oj_md_lesbian_08 with vpunch
    "As soon as [md.name] lays down, [oj.name] rides on top of her face."
    oj "Oh Yeeaas~ K-Keep licking!"
    oj "Don't you dare slow down!"
    md "Mmhmm-!"
    "Finding it difficult to breathe, [md.name] follows her Master's order."
    show cut oj_md_lesbian_09 with dissolve
    "[oj.name] furiously rides on [md.name]'s face, putting her whole weight on top of her maid."
    md "[oj.name]- *slrp*- I-I can't breathe-!"
    oj "D-don't care!"
    oj "Don't you dare stop now!"
    oj "I'm almost- Mmmhmm-!"
    show cut oj_md_lesbian_10 with dissolve
    md "Mmhmmmmmm-!"
    "Pinned under [oj.name], and barely able to breathe, [md.name] lets out a loud moan."
    oj "Oh~ Y-You like that huh?"
    oj "Being suffocated by your Master's pussy, huh?"
    md "mmHhhhm-! *lick* *lick*"
    oj "F-fuck- T-this feels so good~!"
    show cut oj_md_lesbian_08 with dissolve
    oj "Y-Yes- I'm almost-!"
    oj "Mmmmhmmm- H-Here it comes~!"
    show cut oj_md_lesbian_11 with cum1
    show cut oj_md_lesbian_11 with cum2
    show cut oj_md_lesbian_11 with cum3
    oj "Ah- Mhhhm! Aaaaaaahhhh~"
    $ add_desire("oj",-50)
    oj "Oooohhh~"
    oj "Oh, this was good..."
    oj "Mhmm..."    
    scene black with dissolve
    oj "T-That was good [md.name]..."
    oj "I hate to admit it, but..."
    oj "You did a good job."
    md "Thanks Miss [oj.name]."
    oj "Now clean everything up!"

    "After a while, both girls leave the guest room."
    
    $ renpy.end_replay()
    $ unlock_scene("oj_md_lesbian")
    $ pass_time(1)
    jump main_map

label pr_ot_lesbian:
    $ start_replay()
    $ has_seen = has_seen_scene("pr_ot_lesbian")

    pt "Hmm, no one here today."
    pt "Well, guess I'll just change."
    play sound s_clothes
    scene black with dissolve
    "You change into your uniform."
    "..."
    "Meanwhile, in the girl's lockers..."

    scene black with dissolve
    $ playIfNotPlaying(m_sexy)

    scene bg locker_girl at blurTransform
    show ot uniform c neutral at rightish
    with dissolve
    ot "H-Hey [pr.name]..."
    ot "There's something I wanna ask you..."
    show pr uniform c neutral at leftish with dissolve
    pr "Hm? What is it?"
    show ot blush with dissolve
    ot "A-Are you and [p.name] having sex lately?"
    show pr surprised with vpunch
    pr "W-W-W-What!!!?"
    pr "W-Why are you asking me this!?"
    show ot sad with dissolve
    ot "I mean... we haven't done it in a while..."
    ot "Is it just me?"
    show pr serious with dissolve
    pr "W-Well..."
    pr "I mean..."
    pr "W-we haven't slept together for over a week, I think..."
    show ot surprised with dissolve
    ot "So you too!"
    show pr blush with dissolve
    pr "Y-yes..."
    show ot blush with dissolve
    ot "..."
    ot "Well... I've been thinking..."
    show pr neutral with dissolve
    pr "Hm?"
    ot "I-I mean-!"
    ot "W-we have all had sex together..."
    ot "And the other girls have already finished changing..."
    ot "D-Do you wanna try it?"
    ot "J-Just the two of us?"
    show pr surprised with vpunch
    pr "S-Sex!?"
    show ot surprised with vpunch
    ot "O-Only if you want it though!"
    pr "..."
    show pr blush with dissolve
    pr "Well..."
    pr "I think [p.name] wouldn't mind..."
    pr "And I've always been a bit curious..."
    show ot blush with vpunch
    ot "M-Me too!"
    show ot neutral with dissolve
    ot "I-I mean..."
    ot "We've already done it with [p.name], so..."
    pr "Y-Yes..."
    pr "W-We can try it..."

    scene black with dissolve
    "And so..."
    play music m_funky
    show cut pr_ot_lesbian_01 with vpunch
    "They were both straight."
    pr "I KNEW IT, I CAN'T DO IT!"
    ot "IT'S NOT LIKE IN THE DOUJINSHIS AT ALL!!! Waaaa~"
    pr "S-Sorry [ot.name]!"
    pr "I-I'm a terrible a friend!"
    pr "I just can't do it with another girl!"
    ot "Yeah, it's WEIRD!"
    ot "It's totally different when we're with [p.name]!" 
    "Having put their curiosity to rest, they both give up."
    scene black with dissolve
    ot "If only one of us had a dick like [p.name]'s!"   
    pr "I-I mean... I don't think that would work at all."
    ot "But there's loads of hentai like that out there-!"
    pr "I-I mean- We'd still be girls, right?"
    pr "I don't think it would work..."
    ot "..."
    ot "You're right..."

    "..."

    "After discussing the benefits of having a dick, both [pr.name] and [ot.name] finish changing."
    
    $ renpy.end_replay()
    $ got_changed = True
    $ unlock_scene("pr_ot_lesbian")    
    if(timeOfDay=="morning"):
        $ pass_time(1)
    jump hallway


label pr_sp_threesome:    
    $ start_replay()    
    $ has_seen = has_seen_scene("pr_sp_threesome")
    $ playIfNotPlaying(m_sexy)
    scene black with dissolve
    "You get both [pr.name] and [sp.name] into the locker room."
    show bg locker_boy at blurTransform
    show pr uniform c blush at rightish
    show sp uniform c happy at leftish
    with dissolve
    sp "That's what I'm talking about!"
    show sp neutral with dissolve
    sp "I thought you wouldn't be up to it, [pr.name]."
    show pr surprised with dissolve
    pr "W-Well, [p.name] came up with the idea..."
    pr "But I can't say I'm not interested too..."
    pt "They're cute together like that."
    pt "I can tell [pr.name] is still a little bit intimited by [sp.name]."
    p "Let's begin then."
    show sp happy with dissolve
    sp "Yep!"
    play sound s_clothes
    scene black with dissolve
    "You three start stripping out of your clothes."
    show cut pr_sp_threesome_prep with dissolve
    sp "Wow [pr.name], you're so hot!"
    pr "Ah... T-thanks!"
    sp "No, really! {i}So hot!{/i}"
    pr "T-thank you!"
    "[pr.name] glances at you, as if asking for help"
    pt "She's not used to getting this much attention from other girls, I guess."
    pt "I should take the lead."
    p "You both are smoking hot."
    p "Come here."
    scene black with dissolve
    sp "Oh, I wanna try something!"
    sp "Just sit down here and... [pr.name]! Do this!"

    image cut pr_sp_threesome_01 = Movie(play="cut pr_sp_threesome_01.webm")
    image cut pr_sp_threesome_02 = Movie(play="cut pr_sp_threesome_02.webm")
    image cut pr_sp_threesome_03 = Movie(play="cut pr_sp_threesome_03.webm")

    show cut pr_sp_threesome_01 with dissolve
    "[pr.name] goes for a blowjob, while [sp.name] sits beside you grabbing your dick."
    pt "D-Damn!"
    pr "*lick* *lick*"
    "[pr.name] licks the tip of your shaft."
    sp "What do you think?"
    show cut pr_sp_threesome_02 with dissolve
    sp "Pretty hot, huh?"
    "[sp.name] asks you casually while stroking your dick."
    p "It feels really good."
    sp "I bet it does."
    sp "I can feel your cock getting harder and harder, y'know?"
    "She strenghens her grip, and keep moving up and down your shaft."
    show cut pr_sp_threesome_03 with dissolve
    pt "Fuck, this feels better than I expected!"
    pt "The pressure from [sp.name]'s hands, combined with [pr.name] licking the tip-"
    pt "I can't hold on much longer!"
    "You take a better look at [pr.name]."
    pt "Fuck- this view is so goddamn hot too-!"
    pt "[pr.name]'s body..."
    show cut pr_sp_threesome_02 with dissolve
    pt "And [sp.name]'s too..."
    pt "Fuck it!"
    sp "Oh, it's pulsating so hard!"
    sp "Here it comes [pr.name]-!"
    show cut pr_sp_threesome_04 with cum1
    show cut pr_sp_threesome_04 with cum2
    show cut pr_sp_threesome_05 with cum3
    "You cum all over [pr.name]'s face."
    pr "Mmhmmm..."
    pr "[p.name]'s cum..."
    pr "D-did I do it right?"
    p "Fuck, you were amazing."
    scene black with dissolve
    sp "Hehe, I knew you were about to cum just from feeling with my hand..."
    p "I could tell."
    show cut pr_sp_threesome_06 with dissolve
    "You get up, still rock hard."
    pr "W-wait- you're still this hard!?"
    pr "But you just came-!"
    "[pr.name] looks at you in surprise."
    sp "Hehe~ Don't underestimate [p.name]!"
    sp "He's not gonna go down with just one shot."
    scene black with dissolve
    p "It's your turn now."
    sp "Oh-!"
    image cut pr_sp_threesome_07 = Movie(play="cut pr_sp_threesome_07.webm")
    image cut pr_sp_threesome_08 = Movie(play="cut pr_sp_threesome_08.webm")
    image cut pr_sp_threesome_09 = Movie(play="cut pr_sp_threesome_09.webm")
    image cut pr_sp_threesome_10 = Movie(play="cut pr_sp_threesome_10.webm")
    image cut pr_sp_threesome_11 = Movie(play="cut pr_sp_threesome_11.webm")
    image cut pr_sp_threesome_12 = Movie(play="cut pr_sp_threesome_12.webm")

    show cut pr_sp_threesome_08 with dissolve
    "You insert your cock deep inside [sp.name], pushing her onto the lockers."
    sp "D-damn- Mmhm-!"
    sp "Y-you're not wasting any time, huh?"
    pt "[sp.name]'s pussy feels so good!"
    pt "She's already soaking wet..."
    pt "I guess I wasn't the only one having fun just now."
    show cut pr_sp_threesome_07 with dissolve
    "You thrust you cock deep inside [sp.name]."
    sp "Mmh-!"
    sp "So... Good~"
    pt "[sp.name]'s pussy feels so tight and warm..."
    pt "I can feel her muscles clenching around my cock."
    sp "Mmh... mmHH!"
    pt "... and her moaning just makes it hotter!"    
    show cut pr_sp_threesome_09 with dissolve
    "[pr.name] watches silently while you fuck [sp.name]."
    pr "..."
    pr "[whisper] that must feel so good..."
    pt "I can tell by the way she's looking at us..."
    pt "She's getting turned on, I bet."
    pt "Soon it's gonna be your turn, [pr.name]."
    show cut pr_sp_threesome_10 with dissolve
    sp "Oh- [p.name]- W-wait!"
    "You pick up the pace, thrusting harder than before."
    sp "Oh- T-this- Mmhmm!"
    sp "Fuck, this feels amazing~!"
    "The sounds of your thrusting fill the locker room."
    "But they aren't the only sounds you hear."
    show cut pr_sp_threesome_12 with dissolve
    "Right beside you, [pr.name] begins touching herself."
    pr "Mmhm..."
    pr "It must feel so- Aaah~!"
    pt "Fuck- She's masturbating!"
    pt "This kind of stuff..."
    pt "I can't contain myself!"
    show cut pr_sp_threesome_11 with vpunch
    "You thrust as hard and as fast as you can."
    sp "Mm-! [p.name]!"
    sp "Y-You... Y-your cock!"
    sp "F-fuck!"
    "You can feel [sp.name]'s pussy getting ready for an orgasm."
    sp "I-m-! I'm gonna-!"
    show cut pr_sp_threesome_13 with cum1
    sp "Oooh-! MmmmhmAaaaAAAAaaaAaah~!"
    $ add_desire("sp",-30)
    sp "Aaahff... Uhf..."
    sp "Y-You..."
    sp "You didn't have to go this hard..."
    scene black with dissolve
    "As soon as you release her, [sp.name]'s legs give out and she slides down the floor."
    show cut pr_sp_threesome_14 with dissolve
    sp "W-wait, you went this hard but still didn't cum!?"
    "[sp.name] calls out, stating at your pulsating cock."
    sp "But I thought you would've-"
    pr "[p.name]..."
    "[pr.name] interrups [sp.name]."
    pr "It's my turn now, right?"
    "[pr.name] stares at you with lust in her eyes."
    p "Come here [pr.name]."    
    image cut pr_sp_threesome_15 = Movie(play="cut pr_sp_threesome_15.webm")
    image cut pr_sp_threesome_16 = Movie(play="cut pr_sp_threesome_16.webm")
    image cut pr_sp_threesome_17 = Movie(play="cut pr_sp_threesome_17.webm")
    image cut pr_sp_threesome_18 = Movie(play="cut pr_sp_threesome_18.webm")
    image cut pr_sp_threesome_19 = Movie(play="cut pr_sp_threesome_19.webm")
    image cut pr_sp_threesome_20 = Movie(play="cut pr_sp_threesome_20.webm")
    scene black with dissolve
    "You pull down [sp.name]'s panties bring her closer to you, facing against the lockers."
    pt "I gotta slow down, I can't go this hard with [pr.name] all of a sudden."
    show cut pr_sp_threesome_15 with dissolve
    pr "Aaah- [p.name]'s cock~!"
    "She begins moaning as soons as you insert your cock inside her."
    pr "Aaah- T-this..."
    pr "T-that's it- Mmhmm!"
    pt "My cock slid in so easily..."
    pt "[pr.name] got this wet just from watching me and [sp.name], huh?"
    "You thrust rhythmically, slowly building up speed."
    show cut pr_sp_threesome_17 with dissolve
    sp "Oh damn, you're soaking wet [pr.name]!"
    "[sp.name] looks at both of you."
    sp "I can't blame you though..."
    sp "You two look... so..."
    show cut pr_sp_threesome_16 with dissolve
    pr "Aah- Mmhmm-!"
    "[pr.name] moans every time you move."
    pr "Mmhhmm- [p.name]...-!"
    pt "[pr.name]'s body is so fucking lewd sometimes..."
    pt "Just the thought of it makes me hard!"
    pt "Fucking her like this- I can't-!"
    show cut pr_sp_threesome_18 with vpunch
    "You lose your control, and thrust even harder inside [pr.name]."
    pr "Aah- [p.name]-! Mmhhhmm-!"
    pr "T-this... Your cock..."
    pr "It feels so good [heartEmoji]"
    pr "Mmhmm- A-aah!"
    "*slick* *slick*"
    "You hear [sp.name] moaning softly."
    show cut pr_sp_threesome_20 with dissolve
    sp "You two... Mmhmm-"
    sp "Look pretty good together too, y'know?"
    pt "[sp.name]'s begun masturbating too..."
    pt "I can feel how much she wans my cock too."
    "With that thought in mind, you go overboard."
    show cut pr_sp_threesome_19 with vpunch
    "You lose your reasoning."
    pr "Aaah- Mmh-!"
    pr "T-this- Hard-!"
    pr "Aaahh- Mmhmmm!"
    pr "[p.name]- That's too much!"
    pr "I- I'm gonna-"
    pr "I-m-!"
    show cut pr_sp_threesome_21 with cum1
    pr "Ah-! MmmmhmAaaaAAAAaaaAaah~!"
    $ add_desire("pr",-30)
    "[pr.name] has an intense orgasm."
    pr "Aahh... Mhmm..."
    pr "It-"
    pr "It feels good when you go hard like this..."
    scene black with dissolve
    "[pr.name] falls down onto the ground."
    show cut pr_sp_threesome_22 with dissolve
    sp "Wait- you still didn't cum!?"
    pr "...aah- W-wait..."
    pr "You didn't-?"
    p "Fuck- I'm on the edge."
    "You can barely hear your own thoughts."
    p "There's something I wanna try."
    scene black with dissolve
    "You tell [pr.name] and [sp.name] your idea."
    sp "Oh, that sounds fun."
    pr "W-Will this even work?"
    p "I don't know, I'm not thinking straight right now."

    image cut pr_sp_threesome_23 = Movie(play="cut pr_sp_threesome_23.webm")

    "[pr.name] and [sp.name] get in position."
    show cut pr_sp_threesome_23 with dissolve
    pr "L-Like this?"
    "Your cock slides between [pr.name] and [sp.name]'s buttcheeks, occasionaly bumping into their pussies and anus."
    p "F-Fuck- Yeah-!"
    pt "[pr.name] and [sp.name]'s ass-!"
    sp "That's fun~!"
    sp "I can feel the stiffness from [p.name]'s cock!"
    pr "It's so... Hot..."
    "Your cock slides in between them and her juices."
    pt "Fuck it, I didn't think this would work, but-"
    p "I can't hold on anymore!"
    pr "O-Okay..."
    sp "Here it comes!"
    show cut pr_sp_threesome_24 with cum1
    show cut pr_sp_threesome_24 with cum2
    show cut pr_sp_threesome_25 with cum3
    p "F-fuuuuuck~"
    "You cum all over [pr.name] and [sp.name]."
    sp "Hehe~ I can feel [p.name]'s cum on my ass!"
    pr "H-How can so much cum come out at once?"
    p "Girls... that felt amazing."
    scene black with dissolve
    "Still lightheaded, you and the girls clean yourselves up."
    show cut pr_sp_threesome_after with dissolve
    sp "That was {i}unbelievable{/i}!"
    sp "What do you think, [pr.name]?"
    pr "That was amazing..."
    pr "Maybe..."
    pr "Maybe we can do this again another time?"
    sp "Heck yeah!"
    scene black with dissolve
    "You three spend some time resting and chatting in the locker room."
    "Eventually you three get out, hoping no one else notice your absence."
    $ renpy.end_replay()
    $ pass_time(1)
    $ unlock_scene("pr_sp_threesome")
    
    scene black with dissolve

    if(timeOfDay=="noon" or timeOfDay=="evening"):
        if(got_changed==False):
            "Eventually, you got changed and went to class."
            $ got_changed =True

        if(timeOfDay=="evening" and weekday=="sat"):
            $ in_class = False
            $ got_changed = False

        jump class  
    else:
        "You end up skipping the last period of class."
        jump main_map  


label pr_sh_threesome:    
    $ start_replay()    
    $ has_seen = has_seen_scene("pr_sh_threesome")
    $ playIfNotPlaying(m_sexy)
    scene black with dissolve
    "You get both [pr.name] and [sh.name] into the locker room."
    show bg locker_boy at blurTransform
    show pr uniform c blush at rightish
    show sh uniform c blush at leftish
    with dissolve
    sh "..."
    pr "..."
    "There's an awkward silence between them."
    pt "Both of them are pretty shy, huh?"
    pt "Guess I'll have to take the lead."
    p "Let's begin then."
    play sound s_clothes
    "You start taking off your clothes."
    show pr surprised with dissolve
    pr "Oh- O-Okay!"
    show sh surprised with dissolve
    sh "S-Sure-!"
    scene black with dissolve
    play sound s_clothes
    "Following your lead, both of them start stripping out of their clothes."
    show cut pr_sh_threesome_prep with dissolve
    sh "..."
    sh "[whisper]... they're big!"
    p "Yeah they are."
    sh "H-Hey-!" with vpunch
    sh "Y-You weren't supposed to hear that!"
    p "It's true though. No need to be shy."
    pr "What are you two talking about?"
    "[pr.name] asks, looking slightly out of the loop."
    p "Oh, [sh.name] was just impressed by your boobs."
    sh "D-D-Don't tell her that!" with vpunch
    pr "Oh..."
    pr "T-thanks [sh.name]...?"
    scene black with dissolve
    "You sit down on the bench, while both girls approach you."
    sh "Um, [pr.name], why don't we do it like this?"
    "Both of them get in their knees right before you."
    pr "... like this?"
    sh "Yeah!"

    image cut pr_sh_threesome_01 = Movie(play="cut pr_sh_threesome_01.webm")
    image cut pr_sh_threesome_02 = Movie(play="cut pr_sh_threesome_02.webm")
    image cut pr_sh_threesome_03 = Movie(play="cut pr_sh_threesome_03.webm")

    show cut pr_sh_threesome_01 with dissolve
    "Before you realise, [pr.name] and [sh.name] are all over your cock."
    pt "Fuck! This feels good!"
    pr "*slrp* Mhmmm..."
    sh "*lick* *lick*"
    pt "The feeling of having both the tip and the shaft played with at the same time-!"
    show cut pr_sh_threesome_02 with dissolve
    sh "Fuwa~ [p.name] is so hard..."
    "[sh.name] lets out a soft moan."
    sh "I can feel it pulsating."
    pr "*slrp*"
    "[pr.name] keeps going at it, as if in a trance."
    show cut pr_sh_threesome_03 with dissolve
    pt "Damn, this is just too good!"
    pt "Having them both servicing me like that..."
    pt "Their sexy bodies so close to me- I wanna fuck them so bad!"
    "Just the thought of it brings you closer to the edge."
    show cut pr_sh_threesome_02 with dissolve
    sh "*lick* It's getting hotter!"
    sh "Are you about to cum [p.name]?"
    p "Fuck, I can't hold back!"
    pr "Hm-!"
    show cut pr_sh_threesome_04 with cum1
    show cut pr_sh_threesome_04 with cum2
    show cut pr_sh_threesome_05 with cum3
    "[pr.name] pulls back right before you cum."
    sh "S-So much cum!"
    sh "That's... hot..."
    pr "*gasp* D-Did it feel good?"
    p "Yeah, it felt amazing."
    scene black with dissolve
    "You stand up, still rock hard."
    show cut pr_sh_threesome_06 with dissolve
    p "But I still want more."
    pr "A-are you still this hard?"
    pr "Y-You just came..."
    sh "Good... [heartEmoji]"
    "[sh.name] stares at you and your cock."
    pt "Oh, that flipped her switch alright."
    sh "I wanna go first."    
    scene black with dissolve
    image cut pr_sh_threesome_07 = Movie(play="cut pr_sh_threesome_07.webm")
    image cut pr_sh_threesome_08 = Movie(play="cut pr_sh_threesome_08.webm")
    image cut pr_sh_threesome_09 = Movie(play="cut pr_sh_threesome_09.webm")
    image cut pr_sh_threesome_10 = Movie(play="cut pr_sh_threesome_10.webm")
    image cut pr_sh_threesome_11 = Movie(play="cut pr_sh_threesome_11.webm")
    image cut pr_sh_threesome_12 = Movie(play="cut pr_sh_threesome_12.webm")
    "You pull [sh.name] aside, and lay her on the floor."
    sh "Oh, t-that-!"
    show cut pr_sh_threesome_07 with dissolve
    sh "Mmmhmm-!"
    sh "Y-Yes... [p.name]'s cock!"
    "You thrust deep inside [sh.name]'s pussy."
    pt "[sh.name]'s pussy feels amazing!"
    pt "She's so wet already!"
    pt "Did she get this wet just because of the blowjob?"
    sh "Ah- Mhhm-!"
    sh "It's so good~ [heartEmoji]"
    show cut pr_sh_threesome_09 with dissolve
    "You feel [sh.name]'s body reacting to your every move."
    pt "Her pussy is pratically pulling me in!"
    pt "Despite her petite body, [sh.name]'s so fucking horny!"
    sh "Aaah~ Mmhmm-!"
    sh "I-I can feel it! Deep down inside!"
    sh "[p.name]... [p.name]'s cock feel so- A-Aaah~!"
    show cut pr_sh_threesome_08 with dissolve
    pr "..."
    "[pr.name] watches you silently as [sh.name] moans."
    sh "Aaah~ [p.name]~!"
    sh "Mh- AaAaahh~!"
    pr "..."
    pt "I can feel [pr.name]'s breath getting heavier."
    pt "She's getting turned on by this."
    pt "I think I have an idea."
    scene black with dissolve
    p "[pr.name], lay beside [sh.name]."
    pr "Oh- M-Me?"
    p "Yeah, I want to try something."
    show cut pr_sh_threesome_10 with dissolve
    pr "Aaah- Y-Your hand-!"
    "Still fucking [sh.name], you finger [pr.name] with your hand."
    sh "[pr.name]... Mmhmm~"
    pt "[pr.name] is just as wet as [sh.name]!"
    pt "I can feel her pussy tightening around my fingers!"
    sh "[p.name]... Is amazing isn't he?"
    pr "Mmhm- Y-Yes..."
    show cut pr_sh_threesome_11 with dissolve
    "Your hand and hips move on their own, synchronizing their movements."
    pt "Having them both laid out like this-"
    "You take a better look at [sh.name]'s body."
    pt "Her small breasts softly reacting every time I thrust..."
    pt "That's so fucking hot!"
    "You keep fucking [sh.name], your tip reaching her deepest part."
    sh "Aah~ Mmhhmm-!"
    show cut pr_sh_threesome_12 with dissolve
    "You fingers also dig deep inside [pr.name]."
    pr "Hmm... A-Aahh..."
    "Her juices leak out of her pussy, dripping down her raised legs."
    pt "It feels as if I'm fucking both of them at once!"
    pt "Having both [sh.name] and [pr.name] like this-"
    show cut pr_sh_threesome_10 with dissolve
    sh "Ah- [p.name]- I'm-"
    sh "I'm gonna-"
    "Before you realise, [sh.name] is already about to cum."
    "You give it one final deep thrust and..."
    show cut pr_sh_threesome_13 with cum1
    sh "Aah-! It's- MmmmhmAaaaAAAAaaaAaah~!"
    $ add_desire("sh",-30)
    sh "Aaahh... Mmhmm~"
    "[sh.name] has an intense orgasm."
    pr "[sh.name]!?"
    sh "Aah... Uhff..."
    sh "It-..."
    sh "It just felt so good~ [heartEmoji]"    
    scene black with dissolve
    "You pull out of [sh.name], giving her some time to breathe."
    show cut pr_sh_threesome_14 with dissolve
    sh "S-sorry [p.name], I came first..."
    p "Don't worry, it felt amazing."
    sh "But you're still-"
    "[sh.name] and [pr.name] stare at your hard, throbbing cock."
    pr "I-..."
    pr "I can help [p.name] with that."
    "You feel the lust in [pr.name]'s eyes."
    scene black with dissolve
    "Without a word, you move towards [pr.name]."
    
    
    image cut pr_sh_threesome_15 = Movie(play="cut pr_sh_threesome_15.webm")
    image cut pr_sh_threesome_16 = Movie(play="cut pr_sh_threesome_16.webm")
    image cut pr_sh_threesome_17 = Movie(play="cut pr_sh_threesome_17.webm")
    image cut pr_sh_threesome_18 = Movie(play="cut pr_sh_threesome_18.webm")
    image cut pr_sh_threesome_19 = Movie(play="cut pr_sh_threesome_19.webm")
    image cut pr_sh_threesome_20 = Movie(play="cut pr_sh_threesome_20.webm")

    show cut pr_sh_threesome_15 with dissolve
    "Your dick slides in with no resistance."
    pr "Aah- Y-yes-!"
    pr "[p.name]'s cock- I can feel it!"
    pr "It's so- Aaah~"
    pr "S-So hard and warm- Mmhmm~!"
    pt "She's been waiting for it this whole time..."
    pt "Fuck! Her pussy feels so good!"
    pr "Aaah~ Mmhmm..."
    pr "... [p.name]'s... A-Ahh-!"
    show cut pr_sh_threesome_16 with dissolve
    "You thrust as deep as you can inside [pr.name]."
    pr "Aah- I-It's-"
    pr "S-So deep~ Mhmm-!"
    "With every movement [pr.name]'s moans get more and more lewd."
    pt "Something about having [sh.name] here really brought out [pr.name]'s naughty side."
    show cut pr_sh_threesome_17 with dissolve
    sh "[whisper]She's moaning a lot..."
    "[sh.name] looks towards both of you."
    sh "[whisper] Is [pr.name] always like this!?"
    pr "A-Aah~ Mmhmm-!"
    "You notice [sh.name] staring."
    pt "Is [sh.name] getting turned on again?"
    pt "She just had such an intense orgasm..."
    pt "But I can feel it in her eyes. She already wants more."
    pt "Seeing her like that I-"
    show cut pr_sh_threesome_18 with dissolve
    "Turned on by that thought, you instinctively pick up the pace."
    pr "Ah- [p.name]-!"
    pr "Mh- A-Aaaahh~!"
    pr "So- A-Aah!"
    pr "So haaaard~!"
    pt "Fuck- I lost control for a moment!"
    pt "But I can't just stop right now- [pr.name]'s pussy feel so fucking good!"
    show cut pr_sh_threesome_20 with dissolve
    sh "Woah!"
    "You hear [sh.name] reacting to you an [pr.name]."
    sh "So hard..."
    sh "Her boobs! They're bouncing around like crazy!"
    pr "Aaah... Mh- [p.name]!"
    show cut pr_sh_threesome_19 with dissolve
    "You pull [pr.name] by her waist, thrusting harder and harder."
    pr "Aaah- mmh- MHHHMM~!"
    "[pr.name] loses control of her moans."
    pr "Ah- [p.name]! I'm gonna!"
    pr "I want to cum so badd-! I'm-!"
    pr "I'm gonna~!"
    show cut pr_sh_threesome_21 with cum1
    pr "Oooh-! MmmmhmAaaaAAAAaaaAaah~!"
    $ add_desire("pr",-30)
    pr "Aaahh~ Uhf... uhf..."
    pr "Ooohh~ S-So good~"
    pr "I- I think I'm gonna pass out..."
    scene black with dissolve
    "You let go of [pr.name]."
    sh "Are you okay!?"
    pr "Aah~ Y-Yes..."
    pr "Just a bit... light-headed..."
    sh "O-Okay..."    
    show cut pr_sh_threesome_22 with dissolve
    "You stand up once again, still hard."
    sh "W-wait, you didn't cum inside her!?"
    pr "Aaah... N-No, h-he didn't..."
    sh "But then [p.name] must be-"
    p "I'm on the edge, yeah."
    p "I can't hold back any longer."
    p "But I wanna try something."
    sh "Oh- O-Okay!"
    pr "I think I can try..."
    scene black with dissolve
    "You lay down, and tell the girls to get on top of you."
    pr "L-Like this?"
    p "Yeah... A bit closer together..."
    sh "I see what you mean."
    "[sh.name] and [pr.name] embrace each other, squeezing your cock between their lower bodies."

    
    image cut pr_sh_threesome_23 = Movie(play="cut pr_sh_threesome_23.webm")


    show cut pr_sh_threesome_23 with dissolve
    "Before you realize, you're thrusting your cock between both of them."
    pt "F-Fuck! This feels better than I expected!"
    sh "Like this, right?"
    "Both of them move their bodies up and down, sliding their bodies against your cock."
    sh "D-does it feel good?"
    "You feel your cock bumping against their clit, their juices and sweat serving as lube."
    p "It feels amazing!"
    pr "T-that's starting to feel good for me too..."
    sh "Me too~"
    "You feel a sudden burst of pleasure rushing inside your cock."
    p "Fuck- I can't hold back-!"
    show cut pr_sh_threesome_24 with cum1
    show cut pr_sh_threesome_24 with cum2
    show cut pr_sh_threesome_25 with cum3
    "You cum all over [pr.name] and [sh.name]'s bodies."
    p "Aahhh... Uhff..."
    "You take a second to regain your breath."
    pr "[p.name]'s cum... I-It's so hot..."
    sh "So much cum... I can't believe it~"
    scene black with dissolve
    "You three take some time to clean yourselves up."
    show cut pr_sh_threesome_after with dissolve
    sh "Oh~ We're so gonna do that again sometime!"
    pt "By the look on her face, [sh.name] really enjoyed the threesome."
    sh "What do you think [pr.name]?"
    pr "If [p.name] wants it... I guess I can't say no."
    pr "But if felt really good too [heartEmoji]"
    scene black with dissolve
    "You three spend some time resting and chatting in the locker room."
    "Eventually you three get out, hoping no one else notice your absence."
    $ renpy.end_replay()
    $ pass_time(1)
    $ unlock_scene("pr_sh_threesome")
    
    scene black with dissolve

    if(timeOfDay=="noon" or timeOfDay=="evening"):
        if(got_changed==False):
            "Eventually, you got changed and went to class."
            $ got_changed =True

        if(timeOfDay=="evening" and weekday=="sat"):
            $ in_class = False
            $ got_changed = False

        jump class  
    else:
        "You end up skipping the last period of class."
        jump main_map  


label ot_oj_threesome:    
    $ start_replay()    
    $ has_seen = has_seen_scene("ot_oj_threesome")
    $ playIfNotPlaying(m_sexy)
    scene black with dissolve
    "You get both [ot.name] and [oj.name] into the locker room."
    show bg locker_boy at blurTransform
    show ot uniform c blush at leftish
    show oj uniform c neutral at rightish
    with dissolve
    oj "Fufu~ This is gonna be fun."
    ot "Um... Y-Yes..."
    pt "I can tell [ot.name] is still a little bit intimidated by [oj.name]."
    pt "I guess I'll have to push her a little bit, until she's confortable."
    p "Let's begin then!"
    play sound s_clothes
    scene black with dissolve
    "You three start stripping out of your clothes."
    show cut ot_oj_threesome_prep with dissolve
    p "Wow [ot.name], your boobs look amazing."
    p "I can't take my eyes off them!"
    ot "A-Ah, thanks!"
    oj "..."
    oj "[whisper]... hers are even bigger then mine..."
    oj "[whisper] How's that even possible!?"
    "You notice [oj.name] muttering to herself."
    p "You look pretty hot too [oj.name]."
    oj "Hmpf!"
    pt "Am I sensing a bit of jealousy coming from [oj.name]?"
    scene black with dissolve
    oj "You know what? Sit down."
    oj "[ot.name], come here-"
    ot "O-Okay-!"
    oj "Let's put those huge boobs of yours to use!"
    image cut ot_oj_threesome_01 = Movie(play="cut ot_oj_threesome_01.webm")
    image cut ot_oj_threesome_02 = Movie(play="cut ot_oj_threesome_02.webm")
    image cut ot_oj_threesome_03 = Movie(play="cut ot_oj_threesome_03.webm")

    show cut ot_oj_threesome_01 with dissolve
    pt "F-Fuck, this is so damn hot!"
    "Before you realise, [oj.name] and [ot.name] are at your feet caressing your cock."
    ot "Does it feel good?"
    "[ot.name] squeezes your cock in between her breasts, while [oj.name] reaches around her with a handjob."
    oj "Of course it feels, can't you tell by his face?"
    oj "His cock is burning hot too~"
    oj "It must feel really good, am I right?"
    show cut ot_oj_threesome_02 with dissolve
    pt "The softness of [ot.name]'s breasts..."
    pt "Combined with [oj.name]'s skilled handjob-"
    p "Fuck- this feels amazing."
    oj "Fufu~ I knew it."
    oj "Aren't you happy [ot.name]?"
    oj "[p.name] is feeling good because of your boobs..."
    ot "Y-yeah~"
    show cut ot_oj_threesome_03 with dissolve
    oj "Fufu~ You're leaking precum already."
    oj "Is that too much stimulation for you?"
    pt "Fuck- If they keep this up I just might-"
    ot "It's pulsating!"
    p "I'm almost there-"
    oj "I can't blame you though..."
    oj "Now, cum all over [ot.name]'s giant breasts!"
    show cut ot_oj_threesome_04 with cum1
    show cut ot_oj_threesome_04 with cum2
    show cut ot_oj_threesome_05 with cum3
    "As if to answer [oj.name]'s teasing, you let go and cum."
    p "F-Fuck~!"
    ot "O-Ohh~ S-So much!"
    ot "It flew all over..."
    oj "That's more like it."
    oj "So much cum [heartEmoji]"
    scene black with dissolve
    p "That felt so good, but..."
    show cut ot_oj_threesome_06 with dissolve
    "You get up, still rock hard."
    oj "You still want more, right?"
    oj "Aren't you getting a little too greedy?"
    pt "[oj.name] is acting cocky as usual..."
    pt "I think I know what to do."
    p "Come here, [ot.name]."
    ot "O-Okay..."
    scene black with dissolve
    oj "Wait- [ot.name]!?"
    image cut ot_oj_threesome_07 = Movie(play="cut ot_oj_threesome_07.webm")
    image cut ot_oj_threesome_08 = Movie(play="cut ot_oj_threesome_08.webm")
    image cut ot_oj_threesome_09 = Movie(play="cut ot_oj_threesome_09.webm")
    image cut ot_oj_threesome_10 = Movie(play="cut ot_oj_threesome_10.webm")
    image cut ot_oj_threesome_11 = Movie(play="cut ot_oj_threesome_11.webm")
    image cut ot_oj_threesome_12 = Movie(play="cut ot_oj_threesome_12.webm")
    "You pull [ot.name] up, and start fucking her from behind."
    show cut ot_oj_threesome_07 with dissolve
    ot "A-Aah- I-It went all in!"
    pt "Damn- [ot.name]'s pussy feel so good!"
    pt "From behind like this- I can feel my cock rubbing against her insides!"
    ot "..Aaah.. Mh-"
    ot "I-It feels good~"
    "[ot.name] starts moaning as you thrust inside her."
    show cut ot_oj_threesome_09 with dissolve
    oj "H-Hey-!"
    oj "You two can't just-"
    "[oj.name] protests, glaring at both of you."
    oj "[whisper]F-fuck, I was supposed to go first!"
    show cut ot_oj_threesome_08 with dissolve
    oj "[whisper]... but her boobs look so good from this angle..."
    ot "AaaAah~ Mmhmm..."
    ot "[p.name]- Y-Your cock..."
    ot "I want-"
    ot "I want to feel it all~"
    oj "Oh, is that right?"
    scene black with dissolve
    "[oj.name] gets up, standing right beside [ot.name]."
    show cut ot_oj_threesome_12 with dissolve
    oj "Is that what you want? [p.name]'s cock?"
    ot "Y-Yes-!"
    ot "I-I can feel it~ I-It's so hard!"
    ot "I want-"
    ot "I want more~!"
    oj "Fufu~ You're so cute."
    show cut ot_oj_threesome_11 with dissolve
    "You pull [ot.name]'s arms and begin fucking her as hard as you can."
    ot "A-Aahh~!"
    ot "T-that- That's it!"
    ot "I-It's-"
    ot "It's going all the way!"
    pt "[ot.name] is so wet right now!"
    pt "I can feel my cock hitting her deepest spot!"
    pt "Fuck, this feels so good!"
    show cut ot_oj_threesome_10 with dissolve
    ot "Aaah- Mmhmmm~!"
    ot "So- G-Good~ [heartEmoji]"
    oj "Fufu~ Careful not to break her [p.name]."
    ot "A-Ahh~ I-I'm-"
    ot "Ooh~!"
    ot "I-I'm-"
    ot "I'm gonna-"
    "Feeling her pussy spasms, you give it one final push."
    show cut ot_oj_threesome_13 with cum1
    ot "Oooh-! MmmmhmAaaaAAAAaaaAaah~!"
    $ add_desire("ot",-30)
    ot "A-Ahh~"
    ot "S-So... good..."
    ot "[p.name]'s cock... is the best..."    
    scene black with dissolve
    oj "It is, isn't it?"
    "[oj.name] teases [ot.name]."
    oj "Guess what?"
    play sound s_clothes
    show cut ot_oj_threesome_14 with dissolve
    "[oj.name] takes off her panties."
    oj "It's finally my turn now [heartEmoji]"
    "Your cock twiches, just as hard as before."
    ot "W-wait, you didn't cum?"
    p "I held back a little bit."
    oj "Of course you did- You still gotta take me on."
    pt "Judging by how cocky she is, [oj.name] must be incredibly horny."
    scene black with dissolve
    oj "Sit down, I wanna be on top this time~"    
    image cut ot_oj_threesome_15 = Movie(play="cut ot_oj_threesome_15.webm")
    image cut ot_oj_threesome_16 = Movie(play="cut ot_oj_threesome_16.webm")
    image cut ot_oj_threesome_17 = Movie(play="cut ot_oj_threesome_17.webm")
    image cut ot_oj_threesome_18 = Movie(play="cut ot_oj_threesome_18.webm")
    image cut ot_oj_threesome_19 = Movie(play="cut ot_oj_threesome_19.webm")
    image cut ot_oj_threesome_20 = Movie(play="cut ot_oj_threesome_20.webm")

    "Before you realise, she's already on top of you."
    show cut ot_oj_threesome_15 with dissolve
    oj "Ooh~ Yeeeeess!"
    oj "That's more like it! Mmmm!"
    oj "You like my pussy [p.name]?"
    oj "How does it feel to be inside me?"
    pt "F-fuck, she caught off guard!"
    pt "Her pussy is so tight-"
    p "D-damn, it feels really good..."
    show cut ot_oj_threesome_16 with dissolve
    oj "Fufu~ Of course it does- Mmhm-!"
    oj "You know- a-Aaah~"
    oj "Your cock feels amazing too~"
    oj "Mhhmm-!"
    "[oj.name] keeps teasing you, but you can teel by her moans that she's enjoying herself."
    show cut ot_oj_threesome_17 with dissolve
    "You notice [ot.name] waching you two."
    ot "Y-You guys..."
    ot "T-that..."
    ot "That looks pretty hot~"
    oj "Fufu~ Now I know why you came so quick [ot.name]-"
    oj "[p.name]'s cock feels even better than usual today [heartEmoji]"
    ot "..."
    ot "[whisper]... she's not wrong..."
    scene black with dissolve
    pt "I think [oj.name] has had enough fun."
    pt "Time to pick up the pace-"
    oj "W-what- [p.name]-!"
    show cut ot_oj_threesome_18 with vpunch
    "Grabbing [oj.name] by her waist, you take control of the rhythm."
    oj "W-wait [p.name]- T-that's- Mmhmm-!"
    oj "Y-You're going too hard! A-Aaahhh~!"
    "You feel your crotch getting soaked with [oj.name]'s juices."
    oj "Aaa- Mmhmm~!"
    pt "Her moaning are getting more sincere..."
    show cut ot_oj_threesome_20 with dissolve
    ot "Ohmygod this is so hot!"
    ot "I-I can't-!"
    "You hear [ot.name] masturbating right beside you."
    pt "Fuck- She just came and she's already touching herself..."
    pt "[ot.name] must be so horny right now!"
    ot "Aahh~"
    ot "F-Fuck her hard [p.name]!"
    p "With pleasure!"
    oj "[ot.name]- T-that's not fair!"
    oj "You weren't supposed to- Mmhmmm-!"
    show cut ot_oj_threesome_19 with dissolve
    oj "Aaah~ I-It-"
    oj "Fuck- [p.name]'s cock feels so good~!"
    p "Are you about to cum [oj.name]?"
    oj "N-Noo~! I'm just-"
    oj "A-Aaahh~!"
    pt "That's a lie."
    p "Watch [ot.name]- she's about to cum."
    oj "D-Don't bring her into th- Aaahh~!"
    "You pick up the pace one final time."
    oj "N-No, nonononono-"
    oj "I'm- I'm gonna-!"
    oj "I'm gonna-"
    show cut ot_oj_threesome_21 with cum1
    oj "Oooh-! MmmmhmAaaaAAAAaaaAaah~!"
    $ add_desire("oj",-30)
    oj "Aaaahh~ F-fuuck!"
    oj "Y-Your stupid cock~ Y-You made me cum..."
    oj "Aaahh~ U-uhf..."

    scene black with dissolve
    "You give [oj.name] a second to catch her breath."
    
    show cut ot_oj_threesome_22 with dissolve
    oj "W-wait- How can you still be so hard!?"
    ot "Oh~ I-It's still..."
    p "I'm on the edge, girls."
    p "I want to end it with both of you."
    oj "W-what!? How?"
    p "I've got an idea."
    scene black with dissolve
    oj "Oooh~ Like that?"
    ot "T-that sounds hot..."
    
    image cut ot_oj_threesome_23 = Movie(play="cut ot_oj_threesome_23.webm")

    "[ot.name] and [oj.name] embrace your throbbing cock with her breasts."

    show cut ot_oj_threesome_23 with dissolve
    oj "Fufu~ You really love boobs, huh?"
    pt "T-This feels amazing!"
    pt "Getting a double tit job from both of them-"
    pt "Fuck- Their boobs are crushing my dick!"
    ot "[p.name]'s cock- It feels so hot~!"
    oj "It's because he's been holding back all this time."
    oj "Let's give him a good send-off [ot.name]."
    ot "Y-Yes~"
    pt "Having them look at me like that, while caressing my cock with their breasts-"
    p "Fuck! I'm about to-"
    show cut ot_oj_threesome_24 with cum1
    show cut ot_oj_threesome_24 with cum2
    show cut ot_oj_threesome_25 with cum3
    ot "Oh- W-whoah!"
    "You cum all over [ot.name] and [oj.name]'s boobs."
    ot "I-It's even more cum than before!"
    oj "[p.name]'s cum... So hot..."
    oj "To shoot it all like this..."
    scene black with dissolve
    oj "... must mean it felt really good~"
    p "It felt amazing- A-aah..."
    "You feel light-headed."
    p "J-Just give me a moment..."
    show cut ot_oj_threesome_after with dissolve
    oj "Fufu~ What do you think [ot.name]?"
    oj "Think [p.name] enjoyed himself?"
    ot "Yeah, he did~"
    "[ot.name] chuckles."
    pt "Damn it, those eyes."
    pt "If [ot.name] starts teasing me like [oj.name] does I'm screwed."
    scene black with dissolve
    "You three spend some time resting and chatting in the locker room."
    "Eventually you three get out, hoping no one else notice your absence."
    $ renpy.end_replay()
    $ pass_time(1)
    $ unlock_scene("ot_oj_threesome")
    
    scene black with dissolve

    if(timeOfDay=="noon" or timeOfDay=="evening"):
        if(got_changed==False):
            "Eventually, you got changed and went to class."
            $ got_changed =True

        if(timeOfDay=="evening" and weekday=="sat"):
            $ in_class = False
            $ got_changed = False

        jump class  
    else:
        "You end up skipping the last period of class."
        jump main_map  


label sh_oj_threesome:    
    $ start_replay()    
    $ has_seen = has_seen_scene("sh_oj_threesome")
    $ playIfNotPlaying(m_sexy)
    scene black with dissolve
    "You get both [sh.name] and [oj.name] into the locker room."
    show bg locker_boy at blurTransform
    show sh uniform c blush at rightish
    show oj uniform c neutral at leftish
    with dissolve
    oj "Fufu~ This is gonna be fun."
    sh "Y-Yes... I-I agree."
    sh "I-I'm sure it will be... good."
    oj "Come on [sh.name], no need to be shy."
    oj "We both have done all kinds of stuff with [p.name]."
    oj "Just enjoy it."
    show sh surprised with dissolve
    sh "O-Okay!"
    pt "Huh."
    pt "[oj.name] acts a lot kinder with [sh.name], or is that just my imagination?"
    play sound s_clothes
    scene black with dissolve
    "You three start stripping out of your clothes."
    show cut sh_oj_threesome_prep with dissolve
    oj "Huh."
    sh "W-what?"
    oj "You know, I don't usually notice but-"
    oj "You're pretty hot [sh.name]."
    sh "O-Oh! T-thanks!"
    sh "I-I mean- you're pretty hot too!"
    oj "Thanks~"
    oj "Now, let's begin, shall we?"
    oj "We don't wanna leave [p.name] just staring."
    scene black with dissolve
    if(has_seen==False):
        oj "Have you ever given [p.name] a titjob [sh.name]?"
        sh "N-No... My boobs aren't big enough for that..."
        oj "Nonsense!"
        oj "Let me help you."
    else:
        oj "So, did you try giving [p.name] a titjob yourself?"
        sh "N-No..."
        sh "I-I only did that time..."
        oj "Come on, you gotta practice!"
        oj "Here, let me help you again."
    oj "[p.name], sit there."
    oj "See- you just gotta do it like this~"

    image cut sh_oj_threesome_01 = Movie(play="cut sh_oj_threesome_01.webm")
    image cut sh_oj_threesome_02 = Movie(play="cut sh_oj_threesome_02.webm")
    image cut sh_oj_threesome_03 = Movie(play="cut sh_oj_threesome_03.webm")

    show cut sh_oj_threesome_01 with dissolve
    sh "[p.name]'s cock..."
    pt "Fuck, I can't believe what I'm seeing."
    oj "As long as you're squeezing the shaft it's gonna feel good for [p.name]."
    oj "Isn't that right?"
    "She says that staring at you."
    p "Yeah, it feels really good!"
    sh "I-If you say so..."
    show cut sh_oj_threesome_02 with dissolve
    "The soft feeling of [sh.name]'s boobs caressing your cock makes you get even harder."
    sh "I can feel it getting hot..."
    oj "See? It's working."
    oj "Your boobs are so soft [sh.name]..."
    oj "You gotta use them more!"
    pt "I didn't think this would feel so good!"
    show cut sh_oj_threesome_03 with dissolve
    sh "[oj.name]- Y-You're squeezing them too much!"
    oj "Oh- Sorry!"
    oj "But if I don't I'll lose my grip..."
    oj "And look, [p.name] is about to cum already."
    sh "Y-You're right~"
    p "H-Hey, how can you tell?"
    sh "I mean-"
    oj "We've seen it a bunch of times, you know?"
    oj "Come on- Give [sh.name] your cum."
    pt "D-damn it-!"
    show cut sh_oj_threesome_04 with cum1
    show cut sh_oj_threesome_04 with cum2
    show cut sh_oj_threesome_05 with cum3
    sh "O-Oh-!"
    "You cum in [sh.name]'s chest and face."
    oj "Oh wow, so much cum!"
    oj "It must have felt really good, huh?"
    p "Yeah, it was awesome."
    sh "I-I'm glad..."
    scene black with dissolve
    oj "Now that we're done with that..."
    show cut sh_oj_threesome_06 with dissolve
    oj "I guess it's my turn [heartEmoji]"
    oj "I'll take him first, okay [sh.name]?"
    sh "Y-Yeah!"
    sh "I gotta clean up my face anyways~"
    oj "You're still rock hard even after cumming..."
    oj "I don't wanna waste that erection [heartEmoji]" 
    
    scene black with dissolve
    oj "There- lie down."
    image cut sh_oj_threesome_07 = Movie(play="cut sh_oj_threesome_07.webm")
    image cut sh_oj_threesome_08 = Movie(play="cut sh_oj_threesome_08.webm")
    image cut sh_oj_threesome_09 = Movie(play="cut sh_oj_threesome_09.webm")
    image cut sh_oj_threesome_10 = Movie(play="cut sh_oj_threesome_10.webm")
    image cut sh_oj_threesome_11 = Movie(play="cut sh_oj_threesome_11.webm")
    image cut sh_oj_threesome_12 = Movie(play="cut sh_oj_threesome_12.webm")

    "[oj.name] gets on top of you."
    show cut sh_oj_threesome_07 with dissolve
    oj "Mmmhmmm~ Y-yes!"
    oj "That's it!"
    pt "Fuck- my cock slid all the way inside her!"
    pt "When did she get this wet!?"
    oj "Aaah~ [p.name]'s cock..."
    oj "So good~!"
    pt "Fuck- not only her pussy feels amazing, but this view..."
    pt "I can see everything!"
    show cut sh_oj_threesome_08 with dissolve
    oj "Fufu~ Like what you see?"
    pt "Damn, did she notice me staring?"
    oj "There- I'll make us both feel really good~"
    "Moving her waist up and down, she stimulates the whole lenght of your cock."
    oj "Fuck, I love it when it goes in~"
    show cut sh_oj_threesome_09 with dissolve
    sh "T-that must feel so good~"
    sh "Taking [p.name]'s cock like that..."
    "You notice [sh.name] staring at you and [oj.name]."
    sh "I-I..."
    sh "I can't wait until it's my turn..."
    pt "Her eyes... I can feel the lust in her gaze."
    show cut sh_oj_threesome_10 with dissolve
    oj "D-damnt it, your cock feels so good!"
    "Without warning [oj.name] starts moving faster."
    "You feel a sudden rush of pleasure every time she pulls back your cock."
    pt "She's bringing it all the way up to the tip-"
    pt "Almost slipping out- Fuck!"
    pt "This feels so fucking good!"    
    p "D-Damn- [oj.name]-!"
    show cut sh_oj_threesome_11 with dissolve    
    oj "Y-Yeah- AaAaah-"
    oj "It feels amazing, doesn't it!?"
    oj "T-this- Mmhmm-!"
    oj "This is all your fault!"
    oj "Fuck- this feels so good~!"
    sh "[whisper]mmHmmm..."
    show cut sh_oj_threesome_12 with dissolve
    "You hear [sh.name]'s moans mixed with [oj.name]'s."
    sh "Y-You two... aAaah-!"
    sh "T-that's... so hot~!"
    sh "I can't- I-I can't wait!"
    sh "Mh- AaAaahh!"
    "[sh.name] masturbates looking at you two."
    show cut sh_oj_threesome_11 with dissolve
    oj "Aaah- T-this~"
    oj "Mmhmm-! I'm gonna-"
    oj "Aahhh-"
    show cut sh_oj_threesome_13 with cum1
    oj "MmmmhmAaaaAAAAaaaAaah~!"
    $ add_desire("oj",-30)
    oj "Aaahhh~ Uhf..."
    oj "F-fuck, [p.name], your cock-!"
    oj "It's so... good..."
    scene black with dissolve
    "Losing her strenght, [oj.name] slides off of you."
    "You get up, still rock hard."
    show cut sh_oj_threesome_14 with dissolve
    oj "W-wait, you didn't cum?"
    oj "But I was trying so hard!"
    sh "[p.name]-!"
    "[sh.name] also gets up, having removed her stockings."
    sh "I can't wait- Please!"
    scene black with dissolve
    "Without a word, you pull [sh.name] closer."   
    
    image cut sh_oj_threesome_15 = Movie(play="cut sh_oj_threesome_15.webm")
    image cut sh_oj_threesome_16 = Movie(play="cut sh_oj_threesome_16.webm")
    image cut sh_oj_threesome_17 = Movie(play="cut sh_oj_threesome_17.webm")
    image cut sh_oj_threesome_18 = Movie(play="cut sh_oj_threesome_18.webm")
    image cut sh_oj_threesome_19 = Movie(play="cut sh_oj_threesome_19.webm")
    image cut sh_oj_threesome_20 = Movie(play="cut sh_oj_threesome_20.webm")

    show cut sh_oj_threesome_15 with dissolve
    sh "Aaah~ Y-Yees!"
    "You lean her against the lockers, fucking her from behind."
    sh "Aaah~ Mmhmmm-!"
    pt "[sh.name]'s pussy is soaking wet!"
    pt "I guess that's expected, she was already touching helself..."
    sh "Mmmhh- Aah-! T-that's it!"
    sh "Taking your cock inside me..."
    sh "It makes me so happy!"
    show cut sh_oj_threesome_17 with dissolve
    oj "W-wait [p.name], I wasn't finished!"
    oj "Geez~"
    oj "How are you even able to move like that after the way we fucked just now!?"
    sh "AAahh~ MMhmmmm~"
    "[sh.name] continues moaning, as if ignoring [oj.name]."
    oj "D-damn it, I wanted to make him cum too!"
    show cut sh_oj_threesome_16 with dissolve
    "Despite [oj.name]'s protests, you keep fucking [sh.name]'s pussy."
    sh "Aah~ Mmh-!"
    pt "She lets out moans every time I thrust."
    pt "And her cute butt in front of me like that-"
    pt "Fuck it, I'm gonna go harder!"
    show cut sh_oj_threesome_19 with dissolve
    "You start fucking her as hard as you can."
    sh "AAahh! [p.name]!"
    sh "Soo~ H-hard- Ah!"
    sh "It's- So good!"
    sh "It's filling me up, I- Mhmmm!"
    sh "I love it [heartEmoji]"
    oj "..."
    show cut sh_oj_threesome_20 with dissolve
    "You look towards [oj.name], and catch her masturbating."
    oj "D-Don't look at me like that!"
    oj "What am I supposed to do- A-Aah~"
    oj "Seeing you fuck [sh.name] like that-"
    oj "It's only natural, okay!?"
    show cut sh_oj_threesome_18 with dissolve
    sh "Aaahh~ [p.name]-!"
    sh "I feel so- Mmhmm-!"
    sh "If you keep like that I'm gonna-"
    "You feel [sh.name]'s pussy tightening around your cock."
    pt "Yeah, she's about to cum alright."
    sh "Aahh~ Mmhmmm-!"
    "Hitting as deep as you can inside her, you give it one final thrust."
    show cut sh_oj_threesome_21 with cum1
    sh "Oooh-! MmmmhmAaaaAAAAaaaAaah~!"
    $ add_desire("sh",-30)
    sh "Aaah~ Umm..."
    sh "So~ Good~"
    sh "I-I..."
    sh "I needed that..."
    scene black with dissolve
    "[sh.name]'s legs give in, and she slides onto the floor."    
    show cut sh_oj_threesome_22 with dissolve
    oj "You better not have come inside her!"
    "[oj.name] stares at you."
    sh "I-I don't think he did... Aah..."
    p "No, but I'm right on the edge."
    p "I can't hold it any longer."
    oj "Good! Just give me a second and I'll-"
    p "Actually, I want to finish with both of you."
    p "Come here."



    scene black with dissolve
    "You tell [oj.name] and [sh.name] to lie beside each other."
    p "That's it, now raise one leg."
    sh "Oh, I see!"
    oj "L-Like that!? Is this even gonna work?"
    p "Don't ask me, I'm not thinking straight."    
    image cut sh_oj_threesome_23 = Movie(play="cut sh_oj_threesome_23.webm")


    show cut sh_oj_threesome_23 with dissolve
    oj "W-wait- Don't- Mmhmm-!"
    "You slide your cock between their bodies."
    p "Fuck- This feels good!"
    sh "Ahh~ I can feel it rubbing against my clit-!"
    "You grab onto their legs, and let your instincts take control."
    pt "The way her bodies are rubbing against my shaft-"
    pt "With their sweat and juices lubricating it-"
    pt "D-Damn it, I can't hold it anymore!"
    show cut sh_oj_threesome_24 with cum1
    show cut sh_oj_threesome_24 with cum2
    show cut sh_oj_threesome_25 with cum3
    "You cum between [sh.name] and [oj.name]."
    sh "[p.name]'s cum..."
    sh "So much came out!"
    oj "I-"
    oj "I didn't think this would work..."
    scene black with dissolve
    p "It felt amazing."
    "You let that out, still catching your breath."
    "After a while, you three get up and clean yourselves."
    show cut sh_oj_threesome_after with dissolve
    oj "Hey [sh.name]."
    oj "We gotta do this again, right?"
    sh "Yes..."
    sh "It felt amazing."
    oj "Fufu~"
    "Both girls stare at you with lust in their eyes."
    pt "..."
    pt "... are they never satisfied!?"
    scene black with dissolve
    "You three spend some time resting and chatting in the locker room."
    "Eventually you three get out, hoping no one else notice your absence."
    $ renpy.end_replay()
    $ pass_time(1)
    $ unlock_scene("sh_oj_threesome")
    
    scene black with dissolve

    if(timeOfDay=="noon" or timeOfDay=="evening"):
        if(got_changed==False):
            "Eventually, you got changed and went to class."
            $ got_changed =True

        if(timeOfDay=="evening" and weekday=="sat"):
            $ in_class = False
            $ got_changed = False

        jump class  
    else:
        "You end up skipping the last period of class."
        jump main_map  


label ot_sp_threesome:    
    $ start_replay()    
    $ has_seen = has_seen_scene("ot_sp_threesome")
    $ playIfNotPlaying(m_sexy)
    scene black with dissolve
    "You get both [ot.name] and [sp.name] into the locker room."
    show bg locker_boy at blurTransform
    show ot uniform c neutral at rightish
    show sp uniform c neutral at leftish
    with dissolve
    sp "Hehe~ When do we start!?"
    show sp happy with dissolve
    sp "I'm so excited!"
    show ot blush with dissolve
    ot "I-I can tell..."
    pt "[ot.name] isn't all that used to [sp.name], huh?"
    pt "She's more defensive then usual."
    pt "Let's see how long that lasts."
    p "Let's begin."
    play sound s_clothes
    scene black with dissolve
    "You three start stripping out of your clothes."
    show cut ot_sp_threesome_prep with dissolve
    sp "They look {i}amazing{/i}!"
    "[sp.name] shouts, staring at [ot.name]'s breasts."
    sp "They's so big~!"
    ot "T-Thanks, I guess?"
    ot "Um..."
    sp "You're so lucky [ot.name]!"
    sp "[p.name] must love them- I bet!"
    ot "W-Well, he likes when I use them so..."
    pt "... she's not wrong, [ot.name]'s breasts are indeed amazing."
    scene black with dissolve
    "[sp.name] turns her eyes toward you."
    sp "Oh, you're already getting hard!"
    sp "Come [ot.name]- let's do it together!"
    ot "O-Okay-!"

    image cut ot_sp_threesome_01 = Movie(play="cut ot_sp_threesome_01.webm")
    image cut ot_sp_threesome_02 = Movie(play="cut ot_sp_threesome_02.webm")
    image cut ot_sp_threesome_03 = Movie(play="cut ot_sp_threesome_03.webm")

    show cut ot_sp_threesome_01 with dissolve
    "They both begin stroking your cock."
    sp "Hehe~ Is that good?"
    p "Y-Yeah!"
    sp "That's great!"
    pt "[ot.name]'s and [sp.name]'s hands stroking my cock at the same time-"
    pt "This feels amazing!"
    ot "Oh~ It's getting even harder!"
    show cut ot_sp_threesome_03 with dissolve
    "They both synchronize their movements, stimulating the whole lenght of your cock."
    pt "Fuck- That feels better than I expected!"
    sp "[p.name]'s cock is amazing! Am I right [ot.name]?"
    ot "Y-Yes!"
    ot "I-It's so big~"
    "[sp.name] focus on the tip while [ot.name] strokes your shaft."
    sp "I can feel it pulsating~"
    ot "Umm... [sp.name]..."
    ot "Y-Your arm is rubbing against my nipple-"
    sp "Oh- Sorry!"
    show cut ot_sp_threesome_02 with dissolve
    "[sp.name] shifts her arm, still softly touching [ot.name]'s breasts."
    pt "There's no way she's not doing it on purpose."
    pt "But I'm not one to judge..."
    pt "Besides, look at this view!"
    pt "[ot.name] breasts look amazing as always, but [sp.name]'s toned body is so hot too!"
    pt "There's something about having both of them at once that just makes me-"
    sp "Oh, there's precum already!"
    sp "Are you about to cum?"
    p "Fuck- I might."
    sp "Hehe~ Let it out!"
    show cut ot_sp_threesome_04 with cum1
    show cut ot_sp_threesome_04 with cum2
    show cut ot_sp_threesome_05 with cum3
    "You cum all over them."
    ot "Oh~ S-So much came out!"
    ot "[p.name]'s cum..."
    sp "That was quicker than I expected."
    p "It's you guys fault for being so hot."
    scene black with dissolve
    "You get up, still rock hard."
    ot "O-Oh! I-It's still just as hard as before!"
    "[ot.name] and [sp.name] stare at your cock."
    sp "Hehe~ good! That means we can play a lot more!"
    show cut ot_sp_threesome_06 with dissolve
    sp "Wanna take him first [ot.name]?"
    ot "M-Me?"
    sp "Yeah! I mean-"
    sp "The handjob was my idea right?"
    sp "It's only fair."
    ot "W-Well, if you say so..."
    scene black with dissolve
    p "Come, [ot.name]"
    ot "O-Okay!"
    

    
    image cut ot_sp_threesome_07 = Movie(play="cut ot_sp_threesome_07.webm")
    image cut ot_sp_threesome_08 = Movie(play="cut ot_sp_threesome_08.webm")
    image cut ot_sp_threesome_09 = Movie(play="cut ot_sp_threesome_09.webm")
    image cut ot_sp_threesome_10 = Movie(play="cut ot_sp_threesome_10.webm")
    image cut ot_sp_threesome_11 = Movie(play="cut ot_sp_threesome_11.webm")
    image cut ot_sp_threesome_12 = Movie(play="cut ot_sp_threesome_12.webm")

    "You lay down on the bench, pulling [ot.name]'s towards you."
    show cut ot_sp_threesome_07 with dissolve
    ot "O-Oohh~ T-this-!"
    "[ot.name] lowers her body, taking your whole cock inside her."
    ot "Aah~ I-It's going all the way...!"
    ot "Mmmh~!"
    "Already moaning, she continues moving smoothly."
    pt "[ot.name]'s pussy feels amazing!"
    sp "Oh yeah! That's hot!"
    "You notice [sp.name] looking at both of you."
    show cut ot_sp_threesome_09 with dissolve
    sp "That looks so good~!"
    sp "Go on [ot.name], fuck him good!"
    ot "Umm- [sp.name]-"
    ot "Y-You're stating too much!"
    sp "What are you talking about?"
    pt "She's clearly staring at [ot.name]'s chest, isn't she?"
    show cut ot_sp_threesome_08 with dissolve
    pt "I can't blame her thought, they look so fucking hot!"
    pt "The feeling of her pussy- combined with this view of her breasts..."
    pt "It gets me so hard!"
    ot "Mmhm~ ... A-aah...!"
    "She lets out a soft moan everytime she comes down."
    ot "Mhhmm-! T-This feels so good!"
    show cut ot_sp_threesome_10 with dissolve
    "She starts riding you harder than before."
    ot "Oooh~ T-that's it! Mmhmm-!"
    ot "I-It's going so deep~!"
    pt "Fuck- this feels even better!"
    sp "Yeah, that's more like it!"
    sp "See [ot.name], [p.name]'s face is all red!"
    sp "That cock must be so hard right now~"
    show cut ot_sp_threesome_11 with dissolve
    ot "Aaah- Mmhmm~!"
    "Love juices leak out of [ot.name]'s pussy with every thrust."
    ot "Y-Yes! I-It's so hot and hard- Mmhmm!"
    pt "Fuck- Even after cumming just now-"
    pt "She's already bringing me closer to my limit!"
    pt "[ot.name]'s pussy is just on another level!"
    show cut ot_sp_threesome_12 with dissolve
    ot "Aaahh~ Mmh-!"
    pt "[ot.name]'s body is straight up amazing!"
    pt "The way she's moving her hips-"
    pt "No, I gotta hold on! I don't think I can continue if I cum right now."
    ot "Mmhh- [p.name]-!"
    "You feel [ot.name]'s pussy clenching."
    ot "O-Oh- I'm-!"
    ot "I'm gonna-!"
    show cut ot_sp_threesome_13 with cum1
    ot "Oooh-! MmmmhmAaaaAAAAaaaAaah~!"
    $ add_desire("ot",-30)
    ot "Aaahh~ So... good~"
    ot "Mmhmm..."
    "You feel [ot.name]'s legs shaking."
    pt "Such an intense orgasm!"
    scene black with dissolve
    "You stand up, with a hard and throobing cock."
    show cut ot_sp_threesome_14 with dissolve
    ot "Uhff... W-wait..."
    ot "You didn't cum?"
    p "I almost did, but I managed to hold on."
    sp "Hehe~ That means it's my turn, right?"
    "[sp.name] pulls her panties to the side, as if inviting you."
    p "You're right."
    scene black with dissolve
    p "Come here."
    sp "You bet!"
    
    image cut ot_sp_threesome_15 = Movie(play="cut ot_sp_threesome_15.webm")
    image cut ot_sp_threesome_16 = Movie(play="cut ot_sp_threesome_16.webm")
    image cut ot_sp_threesome_17 = Movie(play="cut ot_sp_threesome_17.webm")
    image cut ot_sp_threesome_18 = Movie(play="cut ot_sp_threesome_18.webm")
    image cut ot_sp_threesome_19 = Movie(play="cut ot_sp_threesome_19.webm")
    image cut ot_sp_threesome_20 = Movie(play="cut ot_sp_threesome_20.webm")

    "[ot.name] and [sp.name] switch places."
    show cut ot_sp_threesome_15 with dissolve
    sp "Ooohh yeah~! You're so fucking hard!"
    "Holding her knees, you thrust into [sp.name]."
    sp "Mmhmm~ So good!"
    pt "I gotta pace myself if I wanna last until the end of this..."
    sp "Aaahh... Mmhmm!"
    show cut ot_sp_threesome_16 with dissolve
    pt "[sp.name]'s body is so hot too..."
    pt "Her breasts are smaller than [ot.name]'s, but they look so firm and soft too."
    sp "Mmhmm-! Your cock is so good [p.name]!"
    sp "I can feel it filling me up!"
    sp "So hard and hot- Mmhmm!"
    sp "[p.name]'s amazing! Right [ot.name]?"
    show cut ot_sp_threesome_17 with dissolve
    "You turn your eyes towards [ot.name]."
    ot "Ah- Y-Yes!"
    ot "H-He's... Really amazing..."
    "[ot.name] blushes as she's saying that."
    pt "[ot.name] is so goddamn cute."
    pt "I guess I can pick up the pace."
    show cut ot_sp_threesome_18 with dissolve
    sp "Oh- [p.name]-! T-that's!"
    "You start fucking [sp.name] as hard as you can."
    sp "Oooh- Mmh-! Y-You're going so... H-hard!"
    sp "Aaaahh~ Mmhmm-!"
    "You feel [sp.name]'s pussy reacting to your movements."
    sp "So- Mmhm!"
    sp "So goood~ [heartEmoji]"
    show cut ot_sp_threesome_20 with dissolve
    ot "mmHmm..."
    ot "Y-You guys..."
    "You notice [ot.name] touching herself."
    ot "Y-You're fucking her so hard..."
    ot "That looks-"
    ot "So hot~!"
    pt "Fuck-!"
    show cut ot_sp_threesome_19 with dissolve
    "You start losing control of your body."
    pt "This feeling- I can't control myself!"
    "Without realising, you start fucking [sp.name] even harder."
    sp "Aah- Mmh- [p.name]!"
    sp "T-this- This hard!"
    sp "I-I might- I'm gonna!"
    "[sp.name]'s start to shake."
    sp "I'm gonna cum!"
    show cut ot_sp_threesome_21 with cum1
    sp "Oooh-! MmmmhmAaaaAAAAaaaAaah~!"
    $ add_desire("sp",-30)
    sp "Aaahh~ Uhf-"
    sp "Mmhmmmmm...!"
    sp "T-that-"
    sp "That felt amazing!"

    scene black with dissolve

    "You let go of [sp.name]."

    
    show cut ot_sp_threesome_22 with dissolve
    sp "Wait- you still didn't cum!?"
    ot "You didn't!?"
    p "Barely."
    p "I'm- right on the edge."
    "Both of them stare at your cock."
    sp "Oh-"
    sp "Yeah, I can tell."
    p "I wanna try something."
    ot "Oh- O-Okay!"
    scene black with dissolve
    p "[ot.name], come over here."
    p "And [sp.name]..."

    
    image cut ot_sp_threesome_23 = Movie(play="cut ot_sp_threesome_23.webm")


    "Both girls get into position."
    sp "Oh yeah, that's so hot!"
    show cut ot_sp_threesome_23 with dissolve
    ot "A-Am I doing it right?"
    "[ot.name] squeezes your cock in between her breasts, while [sp.name] licks the tip."
    sp "So much precum..."
    sp "I love the taste [heartEmoji]"
    ot "[p.name]- Your cock is burning hot!"
    pt "Fuck- The soft feeling of [ot.name]'s breasts combined with [sp.name]'s tongue-"
    pt "I can't hold on anymore!"
    ot "Oh- I-It's coming!"
    ot "[p.name]'s gonna cum~!"
    show cut ot_sp_threesome_24 with cum1
    show cut ot_sp_threesome_24 with cum2
    show cut ot_sp_threesome_25 with cum3
    "You have an intense orgasm, spraying cum all over [ot.name] and [sp.name]."
    ot "S-so much!"
    sp "Mmmmm... Y-yes..."
    sp "So much cum [heartEmoji]"
    p "Fuck, girls..."
    p "That was awesome."
    scene black with dissolve
    "Still lightheaded from the orgasm, you clean yourself and try to catch your breath."
    sp "Hey [ot.name], let me help you clean up [heartEmoji]"
    ot "T-thanks, but..."
    ot "I-I think I can do that myself..."
    sp "Ah-"
    sp "W-well... O-Okay-!"
    "[sp.name] looks slightly dissapointed."
    show cut ot_sp_threesome_after with dissolve
    sp "Still there [p.name]?"
    p "Yeah, just give me a minute."
    ot "It's rare to see [p.name] like that..."
    sp "Hehe~"
    sp "We should try this again sometime [ot.name]."
    sp "It was so good~!"
    ot "Y-Yes!"
    pt "Fuck, they're both so horny."
    pt "... I gotta work on my endurance."
    scene black with dissolve
    "You three spend some time resting and chatting in the locker room."
    "Eventually you three get out, hoping no one else notice your absence."
    $ renpy.end_replay()
    $ pass_time(1)
    $ unlock_scene("ot_sp_threesome")
    
    scene black with dissolve

    if(timeOfDay=="noon" or timeOfDay=="evening"):
        if(got_changed==False):
            "Eventually, you got changed and went to class."
            $ got_changed =True

        if(timeOfDay=="evening" and weekday=="sat"):
            $ in_class = False
            $ got_changed = False

        jump class  
    else:
        "You end up skipping the last period of class."
        jump main_map  
