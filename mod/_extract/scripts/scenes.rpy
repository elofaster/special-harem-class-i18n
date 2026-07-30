####################################################
#                INTRO
####################################################

label first_intro:    
    call content_warning from _call_content_warning_1
    show screen TopUI 
    stop music
    scene black with dissolve
    "...and, at last, high school is over."
    "After years of hardship, students are now starting their adult life."
    "Some start going to college, some are getting ready for their first jobs."
    "And, of course, you are not one of them."
    scene bg room_day with vpunch
    play music m_funky
    p "WHAT DO YOU MEAN NO COLLEGE ACCEPTED ME?"
    "After doing your best, you weren't accepted in any college you applied for."
    pt "Fuck."
    pt "How the hell does this happen? I wasn't a total failure in school!"
    pt "I've even got some good grades!"
    pt "... from time to time."
    pt "Thank god I've got some savings."
    pt "I was really counting on getting into college though..."
    "You stare at your small, nearly empty apartment."
    pt "Well, at least rent is cheap here."
    pt "I can probably afford some months before I figure something out."
    pt "I should probably start looking for a job or something..."
    stop music fadeout 2.0
    scene black with dissolve
    "You spend some time searching the internet, until an ad pops up."
    window hide
    show cut site_1 with dissolve
    play music m_calm_1
    pause
    pt "Too smart for school but too dumb for college?"
    pt "That's... weirdly specific."
    pt "Targeted ads have gone too far!"
    show cut site_2 with dissolve
    "You check out their website."
    pt "So it's a course for people who finished high school but aren't into college yet..."
    pt "It looks professional. Maybe it's worth a shot?"
    pt "I just need to check out how much it costs..."
    "You scroll down their website"
    show cut site_3 with dissolve
    play music m_funky
    pause
    p "WAIT, IT'S FREE??"
    p "They even said they'll provide uniforms and everything else..."
    p "I sure hope this thing is not a scam."
    show cut site_4 with dissolve
    "You find their application form."
    pt "I need to fill out my name, address and some details..."
    pt "Well, they aren't asking for credit card information, so it's probably safe, right?"
    pt "So..."
    pt "Name: [p.name]"
    pt "Gender..."
    stop music
    show cut site_5
    pause 0.1
    show cut site_4
    pause 1
    pt "Wait-"
    pt "Did it send already!?"
    pt "But I haven't even pressed the button yet..."
    pt "Great. And it won't let me apply again."
    p "Fuck."
    pt "Let's just hope it got through, in some way."
    hide cut with dissolve
    play music m_calm_2
    scene bg room_evening with dissolve

    "You spend some more time looking for alternatives, but the program was the only thing you could find."

    scene bg room_night with dissolve

    p "Well, tomorrow I'll keep looking."
    pt "I should probably get some sleep."

    scene black with dissolve

    "You fall asleep instantly."
    "You have no dreams, just some uninterrupted heavy sleep."

    scene bg room_day with dissolve

    pt "..."
    pt "I've slept in..."
    pt "I need to check my phone..."

    "As you reach for your phone, you notice a text."
    "YOU'VE BEEN SELECTED FOR THE PROGRAM!"
    "YOUR FIRST CLASS IS MONDAY, 12:00 PM, AT THE FOLLOWING ADDRESS..."
    play music m_funky
    p "Wait... I GOT IN!!?" with vpunch
    p "AND IT'S TODAY!??" with vpunch
    p "D-damn it- What time is it..."
    "You check the time on your phone"
    p "11:00!??" with vpunch
    p "Fuck fuck fuck, I need to get ready fast!"

    scene black with dissolve

    "After the quickest shower and clothes change of your life, you end up arriving on time."

    scene bg school_day with dissolve

    pt "So it's in a proper school building..."
    pt "It's actually starting to look pretty legit."

    "Near the front gate there's a small sign:"
    "PROGRAM STUDENTS, PLEASE DIRECT YOURSELVES TO CLASS 3-2"

    pt "Ok, I'll get there quick..."

    jump introduceToClass

label introduceToClass:
    play music m_calm_1
    scene bg hallway with dissolve
    "You enter the building, and find yourself in the hallway just outside the classroom."
    pt "Oh, I can actually hear some people talking on the other side."
    pt "It's probably the other guys who got selected."
    pt "I'm a bit nervous, but at least it doesn't look like a scam..."
    pt "Well, let's see who my classmates are."
    play sound s_sliding_door
    "You open the classroom door"
    window hide
    show cut enter_room_all with dissolve
    play music m_happy
    pause
    pt "Wait, it's all girls?"
    window hide
    show cut enter_room_1 with dissolve
    pause
    window hide
    show cut enter_room_2 with dissolve
    pause
    window hide
    show cut enter_room_3 with dissolve
    pause
    show cut enter_room_all with dissolve
    pt "And they're all beautiful!"
    pt "This course thing is starting to become one of my best decisions so far!"
    scene bg class with dissolve
    "You shuffle around and quietly sit at the back."
    "You take a glance at the girls in the room."
    show bg at blurTransform
    show sp casual f neutral  at leftish  with dissolve
    show sh casual f neutral  at rightish  with dissolve
    pt "Those two are chatting by the window. They look like they already know each other."
    pt "The red-haired one is probably taller than me!"
    pt "And the other one looks cute as well!"

    hide sp
    hide sh
    with dissolve

    show pr casual f neutral at leftish  with dissolve
    show ot casual f neutral  at rightish  with dissolve

    pt "And the other two talking are beautiful as well!"
    pt "The more serious one has a great body!"
    pt "And look at the boobs of the other one!"

    hide pr
    hide ot
    with dissolve

    show oj casual f neutral  with dissolve
    pt "The last one looks a bit snobbish though."
    pt "Probably rich and spoiled."
    pt "But still pretty!"
    hide oj with dissolve

    pt "Not gonna lie, this might be troublesome."
    pt "How can I pay attention with all those beautiful ladies next to me?"
    stop music
    play sound s_sliding_door
    "As this thought crosses your mind, you hear the door slide open."
    jump teacher_entering_room

label teacher_entering_room:
    scene bg class
    "The sounds of steps fills the classroom, as a woman makes her way to the teacher's desk"
    pt "... could this be the teacher?"
    play music m_sexy
    show cut teacher_intro_1 with dissolve
    "She wears a tight skirt over a pantyhose, emphasizing her figure."
    show cut teacher_intro_2 with dissolve
    "Her blouse is slightly open, giving a subtle glance of the fancy bra she's wearing under it."
    show cut teacher_intro_3 with dissolve
    "And she's smiling, confidently, as she reaches the front of the classroom."
    pt "So this is how I'll pay attention."
    play music m_calm_1
    show cut teacher_intro_4 with dissolve
    t "Good morning students!"
    t "My name is [t.name], and I'll be your teacher for the remainder of this course."
    t "Let us all sit down while I explain everything, shall we?"

    scene bg class_casual_day with dissolve

    "Everyone quickly gets to their place."
    pt "Oh, they're all sitting in the front row?"
    pt "That's gonna make me stick out even more..."
    show t uniform f angry with dissolve
    "[t.name]\'s eyes find you instantly, and for a second her expression changes."
    hide t with dissolve
    pt "Have I done something wrong already?"
    "She quickly goes back to her previous elegant expression."

    show cut teacher_intro_4 with dissolve
    t "Great, now with everyone in their places, let's begin."
    t "You've all been selected as the first class for this special pre-college program."
    t "This is a special course designed to help you bridge the gap between high school and college."
    t "As such, we try to keep it as close to your previous experience in school as we can."
    t "You can think of this as an extra time of high school."
    t "We've got permission to use this building from monday to saturday, so that's when we'll be having classes."
    t "We start class at noon, and remain in class until night. That way students can remain in their morning or nightly routines."
    t "On Saturday we only have one period, so you'll be free by the evening."
    t "Attendance is highly recommended, but not required. I'm counting on all of you to do a good job."
    t "We also provide uniforms for each one of you, so be sure to get changed before classes start."
    t "And that's mostly it! If you have any questions, feel free to direct them to me."
    t "And with that out of the way, why don't we introduce ourselves?"
    t "Why don't you start?"

    "She points to the serious girl from before."

    scene bg class_casual_day with dissolve
    show bg at blurTransform

    show pr casual f neutral with dissolve
    pr "I'm [pr.name], pleasure to meet you all."
    hide pr with dissolve

    t "Next one is..."

    show ot casual f neutral  with dissolve
    ot "Oh, I'm [ot.name]! N-nice to meet you!"
    hide ot with dissolve

    show sp casual f neutral  with dissolve
    sp "And I'm [sp.name]! Let's all be friends!"
    hide sp with dissolve

    show sh casual f neutral  with dissolve
    sh "Um.. and I'm [sh.name]... N-nice meeting all of you."
    hide sh with dissolve

    show oj casual f neutral  with dissolve
    oj "I'm [oj.name]. Greetings."
    hide oj with dissolve

    show t uniform f angry with dissolve
    t "And the one in the back..."

    menu:
        "Answer energetically":
            p "Oh, I'm [p.name]! Nice to meet you all!"
        "Answer friendly":
            p "Oh, I'm [p.name]! Let's all be good friends!"
        "Answer quietly":
            p "Oh, I'm [p.name]."
    hide t with dissolve

    show cut teacher_intro_4 with dissolve
    t "Great."
    t "Now that we're all introduced, let me show you the lockers so you can get changed into your uniforms!"

    scene bg class_casual_day with dissolve

    "She gestures to the hallway, and you and the other students follow her."

    play sound s_sliding_door
    scene bg hallway_day with dissolve
    show bg at blurTransform

    show t uniform f serious with dissolve
    t "The locker room is down the hallway, you will find your uniforms prepared for you in your lockers."
    hide t with dissolve
    show sp casual f happy  with dissolve
    sp "Hope we have cool uniforms!"
    hide sp with dissolve
    show oj casual f serious  with dissolve
    oj "I'm not wearing anything if it's not pretty."
    hide oj with dissolve
    scene bg hallway_day with dissolve
    "The students all enter the female locker room, but as you move to the male's, [t.name] stops you."

    stop music
    play sound s_thud
    show bg at blurTransform
    show t uniform c angry with vpunch
    play music m_tense_2
    t "Stop right there!"
    show t handhip with dissolve
    t "We actually haven't prepared a uniform for you today."
    show t front with dissolve
    t "Sorry for the inconvenience, everything will be sorted by tomorrow."
    show t neutral with dissolve
    t "While you're waiting, why don't you get to know the building better?"
    t "We're a bit short staffed, but the whole building is functional."
    play music m_calm_2
    menu:
        "Can I at least see the locker room?":
            play sound s_thud
            show t scolding with vpunch
            t "No!"
            show t blush with dissolve
            t "I m-mean, there's nothing special in the locker room!"
            show t handhip with dissolve
            t "I'm sure your time is better spent getting to know the rest of the building."
            pt "Ok, that was weird. She's definitely a bit suspicious, but I'll play along."
            p "Ok, I'll take a look around."
        "Ok, I'll take a look around.":
            p "Ok, I'll take a look around."


    hide t with dissolve
    "You walk around the building."
    play sound s_sliding_door
    scene bg library with dissolve
    pt "Hm, so they have a school library."
    pt "Will probably be helpful."
    scene bg hallway_day with dissolve
    pt "And up the stairs..."
    play sound s_sliding_door
    scene bg rooftop_day with dissolve
    pt "Yeah, that's the rooftop."
    pt "It's actually quite calming."
    scene bg hallway_day with dissolve
    pt "Down again..."
    scene bg cafeteria with dissolve
    pt "It's a cafeteria."
    pt "It seems closed, but the vending machines are working."
    scene bg hallway_day with dissolve
    pt "Well, it's a school building all right."
    pt "I'll head back to class."

    play sound s_sliding_door
    scene bg class_empy_day with dissolve
    "As you enter the class, you notice that the other students have returned already."
    play music m_calm_1
    show bg at blurTransform
    show sp uniform f neutral with dissolve
    sp "Hey! It's [p.name], right?"
    show sp happy with dissolve
    sp "Nice to meet ya!"
    show sp serious with dissolve
    sp "Sorry to be a bother, but have you seen the teacher?"
    show sp angry with dissolve
    sp "We haven't seen her since we've changed."
    show sp angry at leftish with dissolve
    show pr uniform f serious at rightish with dissolve
    pr "Yes, she hasn't returned yet, and since you're the last one to be back we thought you might know where she is."
    pt "Oh, the uniforms! They look great! I'll definitely enjoy my time here."
    pt "But back to the task at hand."
    hide sp
    show pr neutral at center 
    with dissolve
    pr "Do you know where she might be?"
    menu:
        "I don't know, but I'll look":
            p "Hm, I don't know where she is, but I'll try to find her."
            p "I've actually got to know the building a bit better, I'm sure I'll find her in no time!"
            show pr surprised with dissolve
            pr "That's actually pretty useful."
            show pr happy with dissolve
            pr "Thanks for the help!"
    hide pr with dissolve
    pt "I actually have an idea on where she might be."
    stop music
    play sound s_sliding_door
    "You open the door and head down the hallway."
    jump teacher_mast_peeking

label teacher_mast_peeking:
    play music m_tense_2
    scene bg hallway_day  with dissolve
    "As you pass by the locker rooms, you hear a faint but odd sound."
    pt "Is she in there?"
    pt "But what would she be doing in the locker room?"
    pt "Well, she was a bit weird earlier, who knows."
    "You crouch by the door, and start listening carefully."
    t "Mmm... Ah..."
    pt "This sounds lewd! What the hell could she be doing?"
    "You glide the door open so that you can peek through the opening."
    "As you do so..."
    play music m_sexy

    scene black with dissolve

    image mast 1 = Movie(play="mast_1.webm")
    image mast 2 = Movie(play="mast_2.webm")
    image mast 3 = Movie(play="mast_3.webm")
    image mast 4 = Movie(play="mast_4.webm")
    image mast 5 = Movie(play="mast_5.webm")
    image mast 6 = Movie(play="mast_6.webm")
    image mast 7 = Movie(play="mast_7.webm")
    image mast 8 = Movie(play="mast_8.webm")

    show mast 1 with dissolve
    t "Aaaah... mmm...."
    pt "WOW, SHE'S MASTURBATING!"
    pt "We're in the middle of class! The fuck does she think she's doing!?"
    t "Ahh... those girls... mm..."
    "She glances to the side, looking at her phone."
    pt "Is she looking at porn?"
    show mast 2 with dissolve
    t "Mmmhm... I shouldn't be doing this... but I can't take it..."
    t "They're... Oh.. They're just too cute!"
    pt "She's getting even hornier? How does such a lewd person even become a teacher?"
    pt "She's definitely not qualified to teach here!"
    "You look down at yourself, now with an erection."
    pt "Not that I'm complaining."
    t "I just... can't resist..."
    show mast 3 with dissolve
    pt "She's really going at it!"
    pt "I hope no one else comes here, this is getting really good!"
    t "Those girls... Ahh... In those cute uniforms..."
    t "Sitting right there, in front of me... Aaaah.... I just wanna..."
    t "Hmmmm... Aaahh...."
    show mast 4 with dissolve
    t "Ohh... It feels too good... aahh!"
    pt "Those girls... does she mean the other students?"
    pt "She's masturbating to the other students! Oh god, she's a giant pervert!"
    pt "Wait, so what does she have on her phone?"
    t "Mmm.. I'm almost there... This is amazing!"
    show mast 5 with dissolve
    t "And it'll be like this every day! Ahh... This is heaven!"
    t "I just love cute girls in cute uniforms! Let me see them! Let me see you all.."
    t "Let me see you take off your uniforms! Let me see your precious panties!"
    t "Let me play with you!!! AAHH!"
    t "I'M COMING!!! AAAAHHHHHHHH"
    show mast 6 with dissolve
    pause 2.65
    show mast 7 with dissolve
    stop music fadeout 5.0
    t "Ahhhh... Uhf...."
    t "Oh god, that felt good..."
    t "I can't believe I'll have them every day..."
    show mast 8 with dissolve
    t "I'm the luckiest person in the world."
    t "But I have to hold back... I couldn't last even one class without masturbating..."
    t "I gotta be more careful from now on, if anyone finds out I'm screwed."
    t "But those panties under those skirts under those uniforms... who can resist?"
    scene bg hallway_day with dissolve
    hide mast 8 with dissolve

    $ renpy.end_replay()
    $ unlock_scene("teacher_mast_peeking")

    pt "She's got a point, it really is hard to resist."
    pt "And speaking about hard..."
    "You look down at your raging erection."
    pt "I should go to the bathroom before returning to class, the others are definitely gonna notice this."
    pt "I should be quick, I don't want her to find out I was peeking on her."
    pt "Wait, where is she?"
    play sound s_thud
    show bg at blurTransform
    show t uniform c surprised with vpunch
    t "..."
    p "..."
    p "Uh.. hello?"
    play music m_tense_2
    show t serious with dissolve
    t "What are you doing here?"
    p "I'm.. Hm... It's that..."
    show t serious_advert with dissolve
    t "You saw everything didn't you?"
    p "Everything? I don't know what you mean... I was just passing by..."
    show t angry with dissolve
    t "So why the boner?"
    p "That's...."
    p "Uh..."
    p "..."
    p "Yeah, I saw everything."
    show t facepalm with dissolve
    t "For fuck's sake, caught on the first day..."
    t "I'm a disaster, I shouldn't have done this..."
    p "Um.."
    play sound s_thud
    show t scolding with vpunch
    t "And you're no help! You see a lady masturbating and start peeping?"
    play sound s_thud
    show t scolding with vpunch
    t "You're a creep! That's what you are! Never heard of privacy??"
    p "Hey, you're the one masturbating in school!"
    show t smug with dissolve
    t "Hohoho, so you can talk back?"
    p "I mean..."
    play sound s_thud
    show t scolding with vpunch
    t "Come into the room now!!"
    jump teacher_locker_deal

label teacher_locker_deal:
    play sound s_sliding_door
    scene bg locker_boy with fade
    show bg at blurTransform
    show t uniform c serious with dissolve
    t "So, listen to me."
    show t angry with dissolve
    t "I need you to keep everything you saw as a secret."
    p "And why would I do that?"
    p "You clearly aren't qualified to be teaching!"
    play sound s_thud
    show t scolding with vpunch
    t "And you clearly weren't supposed to be here!"
    p "What?"
    play sound s_thud
    show t scolding with vpunch
    t "I accept only girls!"
    play sound s_thud
    show t scolding with vpunch
    t "I don't know how your application got in, but it wasn't me!"
    show t angry with dissolve
    t "There wasn't supposed to be a guy in my course!"
    menu:
        "What are you talking about?":
            p "What are you talking about?"
        "Why would you do that?":
            p "Why would you do that?"
    show t serious_advert with dissolve
    "..."
    p "You're a pervert, aren't you?"
    play music m_calm_2
    play sound s_thud
    show t scolding with vpunch
    t "Guess what? So are you!"
    p "Me?"
    play sound s_thud
    show t scolding with vpunch
    t "Yes! You went wandering without permission, and started spying on me!"
    play sound s_thud
    show t scolding with vpunch
    t "If you start talking about this I'll call you out too!"
    menu:
        "So what?":
            p "So what?"
            p "What do I have to lose? The course was free, you have nothing on me!"
        "You were the one masturbating":
            p "Do I need to remind you that you were the one masturbating to your students just now?"
            p "I have nothing to do with this!"
    show t serious_advert with dissolve
    "..."
    show t serious with dissolve
    t "You're right."
    show t c with dissolve
    t "Hear me out."
    show t angry with dissolve
    t "I'm not gonna say it again."
    p "Ok, I'm listening."
    show t smug with dissolve
    stop music
    t "What if we work together?"
    pause 2
    play music m_calm_2
    p "What do you mean!?"
    play sound s_thud
    show t scolding with vpunch
    t "I said I wasn't going to repeat it!"
    show t serious with dissolve
    t "See, I'm here for the girls."
    t "And I'm sure you would like to have a chance with them too."
    show t serious_advert with dissolve
    t "All I'm saying is... what if we work together?"
    show t serious with dissolve
    t "Wouldn't you be satisfied?"
    menu:
        "You can't just decide that":
            p "You can't just..."
        "That's seriously fucked up":
            p "That's seriously fuck-"
    play sound s_thud
    show t scolding with vpunch
    t "Come on! I know you're a pervert too!"
    play music m_funky
    show t smug with dissolve
    t "I saw you drooling over the girls!"
    t "Not to mention what you just saw!"
    show t sexy with dissolve
    t "What I'm giving you is a huge blessing!"
    p "You can't be serious, right?"
    show t angry with dissolve
    t "Try me."
    p "Ok, let me get things straight."
    p "You started this program and chose only girls."
    show t serious with dissolve
    t "Yes."
    p "So you could spy and masturbate to them?"
    show t angry with dissolve
    t "Precisely."
    p "And if I shut up you'll 'help' me, somehow?"
    show t serious_advert with dissolve
    t "Yes."
    stop music fadeout 1.0
    menu:
        "I don't believe you":
            p "I don't believe you!"
            play music m_funky
            play sound s_thud
            show t scolding with vpunch            
            t "COME ON! YOU'RE A GUY!"
            play sound s_thud
            show t scolding with vpunch
            t "YOU SHOULD BE JUMPING AT THE FIRST OPPORTUNITY HERE!"
            play sound s_thud
            show t scolding with vpunch
            t "STOP PLAYING NICE, WHAT MORE COULD YOU WANT??"
        "With one condition":
            p "Ok, for now let's say I believe you."
            p "I just have one condition."
            show t angry with dissolve
            t "What condition?"
    "..."
    p "Boobs."
    play music m_sexy
    show t surprised with dissolve
    t "What??"
    p "If you're really serious about it, show me your boobs."
    show t serious_advert with dissolve
    t "... aren't you asking too much now?"
    p "Too much? You just left your students unattended, snuck around to the boy's locker room, and were masturbating to them!"
    p "Weren't you calling me pervert?"
    p "We're on the same boat here, then!"
    p "Show me your boobs!"
    show t serious with dissolve
    t "..."
    t "Fine."
    show t undress_1 with dissolve
    t "Here."
    p "You're still wearing a bra."
    show t scold_bra with dissolve
    t "What? Isn't this enough for you!?"
    p "I still see no boobs."
    show t undress_1 with dissolve
    t "..."
    show t undress_2 with dissolve
    pause 2
    show t undress_1 with dissolve
    show t scold_bra with dissolve
    t "Ok, that's enough!"
    p "It sure is."
    show t angry with dissolve
    t "Pervert!"
    p "So are you."
    show t facepalm with dissolve
    play music m_calm_2 fadeout 1.0
    t "..."
    show t neutral with dissolve
    t "So you'll keep quiet now?"
    p "I'm a man of my word."
    show t serious with dissolve
    t "You'll also get close to the girls for me, right?"
    p "Of cours-"
    p "Wait, what?"
    show t serious_advert with dissolve
    t "I'll need you to help me out with the girls."
    t "Wasn't that what we just agreed on?"
    p "I mean..."
    p "I don't see why I need to help YOU out..."
    play sound s_thud
    show t scolding with vpunch
    t "That's an extra for the boobs!"
    show t serious with dissolve
    t "And it's not like you'll dislike it anyways."
    show t neutral with dissolve
    t "I just need you to get close to the girls, that's all."
    t "Weren't you gonna try that anyways?"
    p "Well, yeah, but-"
    show t serious_advert with dissolve
    t "I also want you to show me their nudes."
    pause 1
    p "Pervert!"
    show t crossarms with dissolve
    t "Yes, we are."
    show t with dissolve
    t "I'll be heading out, I've taken too long already."
    show t f angry with dissolve
    t "Be subtle about it, we don't want anyone finding out."
    show t smug with dissolve
    t "Also, see me after class, pervert."
    jump intro_rest_of_day

label intro_rest_of_day:
    stop music fadeout 1.0
    scene black with dissolve
    "You wait a moment and come back to class"
    play sound s_sliding_door
    scene bg class_day with dissolve
    "As you arrive, [t.name] starts class."
    pt "Ignoring whatever happened just now, this really feels like school."
    scene bg class_evening with dissolve
    "Class continues past evening, and as the sun starts to set it comes to an end."
    play music m_calm_2
    scene bg class_empy_night with dissolve
    show bg at blurTransform
    show t uniform f serious with dissolve
    t "And it seems we're done!"
    show t front with dissolve
    t "Class ends right now, but the building will be open until a bit later."
    show t neutral with dissolve
    t "So if any of you needs to stay, either to study in the library or talk with me, feel free to do so."
    show t front with dissolve
    t "Anyway, see you all tomorrow! And welcome to the course!"
    scene black with dissolve
    scene bg class_empy_night with dissolve
    show bg at blurTransform
    show t uniform f angry with dissolve
    "As students begin to leave, [t.name] glances at you."
    hide t with dissolve
    pt "Yeah, I know, come see her after class."
    pt "Let's get this over with."
    scene black with dissolve
    scene bg office_night_t with dissolve
    p "Ok, I'm here."
    show bg at blurTransform
    show t uniform f neutral with dissolve
    t "Finally. Let's get started."
    show t c handhip with dissolve
    t "I'll need help with the girls, and you'll help me."
    p "What do you mean help? I'm not following you there."
    play music m_funky
    show t angry with dissolve
    t "Can we drop the pretense and just be open here?"
    show t smug with dissolve
    t "Aren't we two perverts after all?"
    p "Yes, we are, I got the concept."
    show t with dissolve
    t "Glad that's settled. What I mean is that it's hard for me to get close to the girls."
    show t crossarms with dissolve
    t "You know, being their teacher and also being a woman."
    show t serious_advert with dissolve
    t "I don't know their preferences, and that makes stuff a bit weird."
    show t serious with dissolve
    t "And you're a guy, right? That makes it a lot easier, and fortunately less suspicious."
    show t crossarms with dissolve
    t "So, for now, I just want you to get close to the girls."
    show t handhip with dissolve
    t "It's not like you weren't gonna try this anyways, I see the way you look at them."
    p "Ok, but what about the nudes thing?"
    play music m_calm_2
    show t sexy with dissolve
    t "If they like you they'll surely be lewd with you. All I want is for you to share some with me."
    show t serious_advert with dissolve
    t "Since I can't just ask them out and stuff like that..."
    p "This is sounding like a fetish thing..."
    show t scolding with vpunch
    t "AND WHAT IF IT IS?"
    show t scolding with vpunch
    t "You pick NOW to start judging?"
    p "It's not like I wasn't judging you before, you know."
    show t facepalm with dissolve
    t "Yeah, I get it."
    show t serious with dissolve
    t "But what do you say?"
    p "I'll get close to them, as you said."
    p "They are all very pretty, and I'd like to know them better too."
    p "I just can't guarantee anything, I don't even know if they'll like me."
    show t sexy with dissolve
    t "Of course they will, you're good looking, of course they'll be interested."
    show t handhip with dissolve
    t "And it's not like I won't be helping you either."
    show t sexy with dissolve
    t "It takes a woman to know a woman, after all."
    show t smug with dissolve
    t "And boy, do I want to know them."
    stop music
    p "..."
    p "You drop out of character really quickly, do you know that?"
    play music m_funky
    show t angry with dissolve
    t "I literally asked us to drop the pretense. I don't know why you're surprised."
    show t serious_advert with dissolve
    t "You caught me masturbating on the first day, what type of person do you expect me to really be?"
    p "Good point there."
    p "So, what's the game plan?"
    show t serious with dissolve
    t "For now, you can just try to get to know them during the evening break."
    show t handhip with dissolve
    t "You'll all be still in school, it's the perfect time for small talk."
    show t serious with dissolve
    t "Once you get to know each other we can go from there."
    p "Sounds like a plan."
    p "And what about my reward?"
    show t angry with dissolve
    t "I'm not showing you my boobs again, you're still paying for the first time."
    p "Does that imply there will be a second time?"
    show t facepalm with dissolve
    t "You're very stingy, you know that?"
    show t serious_advert with dissolve
    t "But ok, I'll give you something once you get close to the girls, is that ok?"
    p "More than ok, in fact."
    p "So, do I start tomorrow?"
    show t serious with dissolve
    t "Yeah, it's best if you do. I'd like for you to focus on talking with each one of them at least once this week."
    show t neutral with dissolve
    t "Do you think you can do that?"
    p "Yeah, it should be fine."
    show t serious with dissolve
    t "And remember, class starts at noon."
    show t handhip with dissolve
    t "You may wander around during the morning, but try not to get too lost."
    show t serious with dissolve
    t "Focus on the school for the moment."
    p "Ok, got it. Should I be going then?"
    show t neutral with dissolve
    t "Yeah, you're free to go. I have some paperwork to do still."
    show t handhip with dissolve
    t "And your uniform should arrive tomorrow, please change before class."
    p "Do you have an uniform fetish?"
    show t angry with dissolve
    t "Yes."
    pause 1
    p "I don't know what I expected."
    stop music fadeout 4.0  
    scene black with dissolve
    "You go back to your apartment"
    scene bg room_night with dissolve
    pt "Lots of stuff happened today, huh?"
    show cut enter_room_all with dissolve
    pt "The girls were all beautiful, and now I'll get closer to them."
    pt "This is an opportunity of a lifetime."
    show cut teacher_intro_4 with dissolve
    pt "And [t.name] too, that pervert!"
    pt "She's pretty hot as well."
    pt "I wonder if I can get close to her as well."
    scene bg room_night with dissolve
    pt "I can tell this is going to be fun."
    pt "But now, sleep!"

    "You go to sleep early."
    
    $ renpy.notify("Unlocked the Character Status menu on the top right!")
    
    if(persistent.content_femdom):
        jump t_dream
    else:
        scene black with dissolve
        "..."
        $ renpy.notify("A scene has been filtered due to content settings")
        "...."
        "....."
        $ unlock_scene("t_dream")
        $girls_menu = True
        $ renpy.notify("Unlocked scenes will be available on the girls page (check the menu)")

        jump go_to_sleep

####################################################
#                BEGIN ACT 2
####################################################

label save_before_act_2:
    stop music fadeout 4.0
    scene black with dissolve
    show cut dv_tent_1 with dissolve
    dv "You are about to start the second act of the story."
    dv "You will meet new characters, and will unlock new content not previously available."
    dv "However, as a consequence of this choice, {color=#ffff00}some scenes will not be available for a while{/color}."
    dv "This includes the {color=#ffff00}group scenes{/color} that happen in the school."
    dv "Make sure you've explored and seen all the scenes you wish before continuing."
    dv "Do you want to continue?"
    menu:
        "Yes, Begin Act 2!":
            dv "I see, you are decided then."
            dv "Even so, I advise you to make a separate {color=#ffff00}save{/color} for this occasion."
            dv "You can do it right..."
            dv "{color=#ffff00}Now"
            dv "..."
            dv "Did you {color=#ffff00}save{/color} your game?"
            menu:
                "Yes":
                    dv "Good."
                "No":
                    dv "No?"
                    dv "I'll give you one last chance."
                    dv "Please create a new {color=#ffff00}save{/color} right now."
                    dv "..."
                    dv "Good."          
            
            dv "Do you still want to continue to Act 2?"
            menu:
                "Like I said, Begin Act 2!":
                    dv "Sure thing."
                    dv "Remember, if you want to go back to Act 1, just reload the save you've created here."
                    dv "See you on the other side."
                    scene black with dissolve
                    jump begin_act_2
                "Not yet":
                    dv "I see you've changed your mind."
                    dv "Act 2 will be delayed this time."
                    dv "Come back here another day to start it."
                    scene black with dissolve
                    $ refuse_act_2 = True
                    jump office

                    
        "Not yet, I still have stuff to do.":
            dv "I see."
            dv "Act 2 will be delayed this time."
            dv "Come back here another day to start it."
            scene black with dissolve
            $ refuse_act_2 = True
            jump office

label begin_act_2:
    play music m_calm_2
    "You enter the office."
    scene bg office_night_t with dissolve
    pt "[t.name] is here."
    show bg at blurTransform
    show t uniform f facepalm with dissolve
    t "Uuuuhhhh... Come on, really?"
    t "I can't believe she's doing this..."
    t "Aaaahhh, this is gonna be {i}exhaustiiiiiiing{/i}..."
    pt "She's muttering to herself."
    pt "For some reason she looks more troubled than usual."
    p "[t.name]? Is everything alright?"
    show t c surprised with vpunch
    t "Eh!?"
    show t blush with dissolve
    t "Oh, it's just you."
    p "Yeah, it's me."
    p "Were you expecting someone else?"
    show t facepalm with dissolve
    t "No, no..."
    t "I'm just- Well-"
    "She takes a big breath."
    stop music fadeout 4.0
    show t serious_advert with dissolve
    t "Well- Things are probably about to change around here."
    p "Wait- Change?"
    p "What do you mean?"    
    play music m_tense_2
    show t serious with dissolve
    t "I just got a message from [vn.name]."
    p "And that would be...?"
    t "My boss."
    stop music
    p "Wait-"
    play music m_funky
    p "You have a boss???" with vpunch
    show t angry with dissolve
    t "Eh?"
    show t scolding with vpunch
    t "OF COURSE I HAVE A BOSS!"
    show t serious_advert with dissolve
    t "And a really annoying one, to boot."
    show t angry with dissolve
    t "Did you seriously think I was running this whole thing by myself?"
    p "Well..."
    p "... yeah?"
    p "I mean- you're always working during the evening..."
    p "And you seem exhausted all the time..."
    p "I thought this was a one-woman operation."
    show t serious_advert with dissolve
    t "Heh- I wish."
    t "It wouldn't be such a pain in the ass if that were the case."
    p "..."
    p "So... [vn.name]?"
    play music m_tense_2
    show t serious with dissolve
    t "Yes, my boss."
    t "She just called, and she wants to come here."
    t "See \"how I'm handling everything\"..."
    show t facepalm with dissolve
    t "Such a patronizing bitc-"
    "She stop herself mid-sentence."
    show t serious_advert with dissolve
    t "Eh- It's not like cursing her will amount to anything."
    p "So... She's gonna visit the building?"
    p "So what? I mean- we're not doing anything wrong here."
    show t angry with dissolve
    t "..."
    t "You know that I know about the stuff you do in the lockers, right?"
    p "Eeeeh... A-about that-"
    show t serious_advert with dissolve
    t "And the stuff we do in this office as well, if you remember."
    p "Yeah, yeah, I get it."
    p "But I mean-"
    p "It's just one day, right? We can tone that down if-"
    show t serious with dissolve
    t "That's the thing."
    t "If I know anything about [vn.name], this isn't gonna be a one time thing."
    show t angry with dissolve
    t "The woman is a control freak."
    t "The initial deal was for her to provide the funds, while I take care of the school work."
    show t serious with dissolve
    t "But if she's willing to come here-"
    show t facepalm with dissolve
    t "*sigh*... She's gonna fuck everything up."
    t "I feel it."
    show t angry with dissolve
    t "She's gonna change {i}everything{/i}. She's not gonna let go of my ass."
    show t serious_advert with dissolve
    t "Get ready for some annoying new rules."
    t "... at least."
    p "Well... that is bad."
    show t angry with dissolve
    t "Horrific."
    p "Yeah, yeah-"
    p "But there's no use getting anxious about something we don't even know it's gonna happen."
    p "When will she come here?"
    show t serious_advert with dissolve
    t "This Saturday."
    p "Uh- This close, huh?"
    t "Yep."
    t "Also-"
    show t serious with dissolve
    t "You can't talk about this to the girls."
    p "Oh? Why not?"
    t "[vn.name] specifically asked to make it a surprise."
    p "I see..."
    p "So why are you telling {i}me{/i} about it?"
    show t serious_advert with dissolve
    t "Ummm... Emotional support, maybe?"
    t "I don't know- I just wanted to bitch about the bitch."
    show t serious with dissolve
    t "Besides, I don't want you trying anything suspicious while she's here."
    p "Don't worry about it."
    p "So..."
    p "What do we do now?"
    show t neutral with dissolve
    t "For now, you can just go home and do whatever you use to do."
    show t serious_advert with dissolve
    t "We're gonna see what's gonna happen on Saturday."
    p "Well, okay."
    p "I'll be going then."
    show t handhip with dissolve
    t "Yeah yeah, have a nice trip home."
    p "You're not going home?"
    show t facepalm with dissolve
    t "No... *sigh*"
    t "There's still some stuff that I need to finish today..."
    p "Shame, I would walk you home if you wanted to."
    show t crossarms with dissolve
    t "Are you coming on to me, [p.name]?"
    p "I'm just being polite."
    show t neutral with dissolve
    t "I'll take that offer some other day."
    show t facepalm with dissolve
    t "But for now... *sigh*"
    t "... work."

    scene black with dissolve
    "You leave [t.name]'s office, and head home."
    scene bg room_midnight with dissolve
    p "[vn.name]..."
    p "So [t.name] actually does have a boss, huh?"
    p "And apparently she doesn't like her so much."
    p "Things are about to change..."
    p "..."
    "You go to sleep, slightly anxious about what's about to happen."
    $ act_2_wait_for_saturday = True    
    jump go_to_sleep

    

label act_2_saturday:
    $ act_2_wait_for_saturday = False
    play music m_tense_2

    pt "Today is the day [t.name]'s boss is gonna show up."
    pt "Gotta make sure I arrive on time today."
    scene black with dissolve

    "You spend your morning at home, take a shower, and leave at the usual time."

    scene bg school_day with dissolve
    pt "Here we are."
    pt "And on time, to boot."
    pt "I wonder if the girls have arrived already."
    stop music fadeout 4.0

    scene black with dissolve

    "You go to the lockers to get changed."
    
    scene bg locker_boy with dissolve

    pt "Good. None of the girls tried to meet me here today."
    pt "It would be really bad if Claire's boss found us in the lockers."
    pt "I can't do anything suspicious today."
    play sound s_clothes
    scene black with dissolve
    "You get changed, and go to the classroom."

    scene bg class_empy_day with dissolve

    pt "So..."
    play music m_calm_2
    show bg at blurTransform
    show pr uniform f neutral at left with dissolve
    show ot uniform f neutral at leftish with dissolve
    show sp uniform f neutral at center with dissolve
    show sh uniform f neutral at rightish with dissolve
    show oj uniform f neutral at right with dissolve
    

    pt "Looks like everyone is here."
    show sp happy with dissolve
    sp "Yo, [p.name]!"
    p "Hey everyone."
    show pr serious with dissolve
    pr "You look tense."
    pr "Is something wrong?"
    p "No, everything is alright."
    p "I'm just waiting for-"

    scene bg class_empy_day at blurTransform
    show t uniform f serious at rightish
    with dissolve

    t "Good morning, students."
    t "Could everyone get to their seats, please?"

    scene black with dissolve

    "You and the girls go to sit down."
    pt "I don't wanna look suspicious..."
    pt "Best to sit at the back."

    scene bg class_day with dissolve

    "Everyone gets to their places."

    show bg at blurTransform
    show t uniform f serious with dissolve
    t "So..."
    t "Before we start, I'd like to introduce you to someone."
    pt "There it is."
    show t serious_advert with dissolve
    t "Students... meet [vn.name] and [jd.name]."
    stop music
    pt "Wait... who's supposed to be [jd.name]?"
    scene black with dissolve
    play sound s_sliding_door
    "Two people enter the room."
    play music m_tense_2
    scene cut vn_jd_intro_1 with dissolve
    vn "Good morning, students."
    vn "Nice to meet you."
    vn "I am [vn.name]."
    vn "I am the founder of this little course experiment we're doing."
    vn "[t.name] tells me you are all showing great progress, that's why I decided to visit."
    scene cut vn_jd_intro_2 with dissolve
    pt "So that's [vn.name], huh?"
    pt "She's surprisingly hot!"
    pt "[t.name] didn't tell me she was gonna be hot!"
    scene cut vn_jd_intro_3 with dissolve
    pt "And who's that right beside her?"
    pt "... and she's using our uniform?"
    pt "What is going on!?"
    scene cut vn_jd_intro_1 with dissolve
    vn "Before we start, I'd like to know your names."
    show bg class_board_day at blurTransform
    show vn uniform f neutral at rightish2
    with dissolve
    vn "Why don't we start with you?"
    show pr uniform c neutral at leftish with dissolve
    pr "I'm [pr.name]."
    show vn happy with dissolve
    vn "Nice to meet you, [pr.name]."
    show pr happy with dissolve
    pr "Nice to meet you too, miss [vn.name]."
    hide pr
    show vn neutral
    with dissolve
    vn "And you the next one would be..."
    show ot uniform c blush at leftish with dissolve
    ot "I-I'm [ot.name]!"
    show vn happy with dissolve
    vn "Lovely, [ot.name]."
    hide ot
    show vn neutral
    with dissolve
    vn "And you two...?"
    show sp uniform c neutral at left 
    show sh uniform c neutral at center
    with dissolve
    sp "I'm [sp.name]!"
    sp "And this is [sh.name]!"
    show sh blush with dissolve
    sh "H-Hello."
    show vn happy with dissolve
    vn "Nice to meet you both, [sp.name] and [sh.name]."
    vn "You two seem like you're good friends, am I right?"
    show sp happy with dissolve
    sp "Yes, ma'am!"
    vn "That's great."
    hide sp
    hide sh
    show vn neutral
    with dissolve
    vn "And next one should be..."
    show vn happy with dissolve
    vn "Oh my, is that miss [oj.name]?"
    show oj uniform c blush at leftish with dissolve
    oj "Yes, hello miss [vn.name]."
    pt "Wait- does she know [oj.name]?"
    show vn neutral with dissolve
    vn "How are your parents doing? Still overseas?"
    show oj angry with dissolve
    oj "Yes..."
    show vn happy with dissolve
    vn "So I assume you stayed behind for the course?"
    oj "Yeeess..."
    pt "Oh, I can tell by her voice that she doesn't like her."
    vn "We can talk more later."
    hide oj
    show vn neutral
    with dissolve
    vn "And then the one in the back..."
    show vn serious with dissolve
    stop music fadeout 4.0
    vn "..."
    show vn angry at center with dissolve
    vn "[t.name]...?"
    show t uniform f angry at leftish2 with dissolve
    t "Yes?"
    play music m_tense_1
    vn "Why is there a man in this class?"
    t "What do you mean?"
    vn "Haven't I been clear?" 
    vn "WHY IS THERE A MAN IN THIS CLASS?" with vpunch
    show t serious with dissolve
    t "First off- no need to yell."
    t "Second, didn't you know about him? He's been here since day one."
    show vn surprised with dissolve
    vn "No, I haven't heard about him."
    vn "Wasn't this supposed to be an all-girls course?"
    show t serious_advert with dissolve
    t "Yeah, but then on the first day he showed up."
    t "I looked at the paperwork, and his name was there the whole time."
    t "I thought it was you messing with me so I didn't-"
    stop music
    t "..."
    t "... wait."
    play music m_funky
    show vn at rightish
    show t scolding at leftish 
    with vpunch
    t "SO IT WASN'T YOU WHO PUT HIS NAME THERE?"
    show vn angry with vpunch
    vn "OF COURSE NOT! WHY WOULD I DO SUCH A THING?"    
    show t angry with vpunch
    t "I DON'T KNOW, TO FUCK WITH ME? YOU ALWAYS DO THAT!"
    vn "ALWAYS DO THAT!? YOU GOTTA BE KIDDING ME RIGHT?" with vpunch
    vn "I'D NEVER DO SUCH A THING."
    show t scolding with vpunch 
    t "OH YEAH!? SO WHAT ABOUT THAT TIME IN COLLEGE WITH THE SCIENCE GIRL!?"
    show vn serious with vpunch
    vn "W-WELL, THAT WAS DIFFERENT-!"
    t "SO HOW ABOUT THAT TIME IN HIGH SCHOOL WHERE YOU HID ALL OF MY PANTI-" with vpunch
    show vn angry with vpunch
    vn "THAT WAS DIFFERENT TOO-!"
    "The two begin a shouting match."
    pt "I can't even understand what they're saying at this point."
    show jd uniform f surprised at right
    jd "Um... aunt [vn.name]?" with dissolve
    show vn surprised with dissolve
    vn "Oh... sorry sweetie."
    show vn angry with dissolve
    vn "It's just that {i}someone{/i} here always finds a way to get into my nerves."
    show t angry with dissolve
    t "Bite me."
    pt "That was... something."
    pt "They do seem to have a pretty convoluted past..."
    hide t
    hide jd
    show vn neutral at center 
    with dissolve
    vn "Sorry everyone- I'd like to ask you all to ignore that."
    vn "Hopefully this is the last time you will have to see this type of misbehavior from [t.name]."
    show t uniform f angry at leftish with dissolve
    pt "[t.name] must be seething."
    hide t with dissolve
    stop music fadeout 4.0
    vn "So... [p.name], right?"
    p "Y-Yes."
    vn "Could you come up here?"
    p "Y-yes..."
    "You approach her."
    play music m_tense_1
    show vn c neutral with dissolve
    vn "How did you get into this course?"
    menu:
        "I saw the ad":
            pass
        "I don't remember":
            p "I don't remember..."
            show vn angry with dissolve
            vn "What do you mean you don't remember!?"
            vn "Can you please put a bit more effort into this?"
            p "S-Sorry-"
            p "Let me think..."
            "You do your best to remember."
            pt "Oh- yes."
    
    p "I saw an ad on a website."
    p "Clicked it, it brought me to your site."
    p "Then I clicked to sign up, and that's about it."
    show vn serious with dissolve
    vn "Did you lie about your gender to get into the course?"
    p "N-No...?"
    p "I mean- if I remember right..."
    p "I think I just typed my name, and the form kinda sent itself."
    p "I wasn't sure I was gonna be called until the day of."
    show vn surprised with dissolve
    vn "Is that so..."
    vn "And his paperwork?"
    show t uniform c serious at left with dissolve
    t "It's all above board."
    t "Nothing abnormal."
    t "I wasn't the one to approve him, so..."
    show t angry with dissolve
    t "... that's why I thought it was your doing."
    vn "I see..."
    hide t with dissolve
    vn "Well, that is indeed strange."
    show vn neutral with dissolve
    vn "So, in that case."
    vn "[p.name]."
    p "Yes...?"
    stop music
    vn "Return your uniform, and get out of here."
    p "What- what!?"
    vn "You're expelled."
    vn "Or should I say- you weren't supposed to be here to begin with."
    vn "Grab your belongings, return your uniform, and get {i}out{/i}."
    play music m_tense_2
    p "Wha- Wait, are you for real?"
    vn "Yes, it's what's right, isn't it?"
    vn "You aren't supposed to be here."
    vn "You are here."
    vn "Then you should get out."
    show vn angry with dissolve
    vn "Are you having trouble following this simple logic?"
    p "Wait- I mean..."
    show vn at rightish2
    show t uniform c scolding at leftish2
    with vpunch
    t "Wait wait wait-!"
    show t angry with dissolve
    t "You can't {i}expel{/i} [p.name]!"
    show vn neutral with dissolve
    vn "Of course I can."
    t "No, I mean-"
    t "Come here-"
    show t at leftish 
    show vn at rightish    
    with dissolve
    "They get close to each other and start whispering."
    show t serious with dissolve
    t "[whisper]Come on Ness- Look at the other students..."
    show vn angry with dissolve
    vn "[whisper]I specifically told you not to call me that-!"
    show t angry with dissolve
    t "[whisper]Whatever- just look at them."
    hide t
    hide vn
    show bg class_empy_day
    with dissolve
    show pr uniform f sad at left with dissolve
    show ot uniform f surprised at leftish with dissolve
    show sp uniform f sad at center with dissolve
    show sh uniform f sad at rightish with dissolve
    show oj uniform f angry at right with dissolve
    vn "..."
    scene bg class_board_day at blurTransform
    show t uniform c serious at leftish
    show vn uniform c surprised at rightish
    with dissolve
    t "[whisper]See the look on their faces?"
    t "[whisper]They've all become friends at this point, you can't just come here and send one of their friends away."
    t "[whisper]You may be the one good with money, but {b}I{/b} am the one good at {b}teaching{/b}."
    t "[whisper]If you send [p.name] away, then it's all downhill from here. I guarantee it."
    show vn serious with dissolve
    vn "Hm..."
    show t serious_advert with dissolve
    t "[whisper]Besides, [p.name] is a good student. He's been very helpful since the beginning."
    t "[whisper]So give him a chance, okay?"
    show vn angry with dissolve
    vn "Fine..."
    hide t with dissolve    
    "[t.name] steps away."
    show vn neutral at center
    with dissolve
    vn "[t.name] brought some good points, so I won't be expelling [p.name]."
    "You can hear the girls letting out sighs of relief."
    pt "Thanks [t.name]..."
    show vn angry with dissolve
    vn "But I'll be keeping an eye on you!"
    vn "You still weren't supposed to be here."
    vn "So, know your place."
    p "...Ok? I guess."
    vn "Hmpf."
    show vn serious with dissolve
    vn "Now go back to your seat at the back."
    p "Yes..."
    scene black with dissolve
    "You return to your seat."
    pt "[t.name] said things could change..."
    pt "But I wasn't expecting to almost be expelled on the first day!"
    scene bg class_board_day at blurTransform
    show vn uniform f neutral at center
    with dissolve
    vn "So... now that we've introduced ourselves-"
    show vn angry with dissolve
    vn "Even if I still don't approve of some of you..."
    pt "... of course."
    show vn neutral with dissolve
    vn "I'd like to introduce you all to [jd.name]."
    pt "Oh, so we're finally gonna get into that."
    vn "Come [jd.name]- Introduce yourself."
    scene bg class_board_day with dissolve
    "[vn.name] steps to the side, and the new girl steps forward."
    show bg at blurTransform
    show jd uniform f neutral with dissolve
    jd "Hello."
    jd "My name is [jd.name], and I'll be studying with you from now on."
    jd "I hope we can become good friends."
    "She does a polite gesture in the girl's direction."
    pt "Well- she is kinda cute."
    pt "Hopefully she won't-"
    show jd angry with dissolve
    "She coldly glares at you, before stepping back."
    hide jd with dissolve    
    pt "... of course she {i}already{/i} dislikes me."
    show vn uniform f neutral with dissolve
    vn "[jd.name] will be taking classes with you from now on."
    vn "Please take good care of her."
    vn "You may sit down now, sweetie."
    show jd uniform f neutral at rightish with dissolve
    jd "Yes ma'am."
    hide jd with dissolve
    "[jd.name] comes down and sits close to the girls."
    vn "I think this will be all."
    play music m_calm_2
    vn "[t.name], if you could start the class..."
    hide vn with dissolve
    show t uniform f angry with dissolve
    t "[whisper]...finally."
    show t neutral with dissolve
    t "So... let's pick up from where we left off last time."
    t "[jd.name]- If you have any questions, feel free to ask."
    jd "Yes!"

    scene black with dissolve
    "Class starts."
    "Apart from [vn.name] watching from the side, it feels like a completely normal class."
    pt "I bet [t.name] is not happy with [vn.name] judging her work..."

    scene bg class_evening at blurTransform with dissolve
    show t uniform f handhip with dissolve
    t "... and this should be all for today."
    t "Class dismissed."
    scene black with dissolve
    pt "Apart from the mess at the beginning, this does felt like a regular day."
    pt "Well- Gotta get my stuff and head home..."
    show vn uniform c angry with dissolve
    "You notice [vn.name] staring at you."
    vn "[p.name], I want you to stay after the class."
    vn "Me and [t.name] want to talk to you."
    pt "... great."
    pt "I guess I'll be waiting for her today..."
    scene black with dissolve
    show bg hallway_evening with dissolve
    "The girls get ready to leave school."
    "You wait on the hallway."

    "[ot.name] and [pr.name] approach you."

    show bg at blurTransform
    show ot uniform c neutral at leftish with dissolve
    ot "... [p.name]?"
    show pr uniform c neutral at rightish with dissolve
    pr "Aren't you going home?"

    p "Well- [vn.name] wants to talk to me..."
    show pr serious with dissolve
    pr "That makes sense."
    show ot surprised with dissolve
    ot "D-Don't get expelled, okay?"
    p "I'll try my best."
    show pr neutral with dissolve
    pr "We'll get going then..."
    hide ot
    hide pr 
    with dissolve

    
    "[sp.name] and [sh.name] pass by."

    show sp uniform c serious at leftish
    show sh uniform c neutral at rightish 
    with dissolve
    sp "You're staying then?"
    p "Yep- [vn.name] asked me to wait for them."
    show sh sad with dissolve
    sh "Sorry we can't stay here and wait with you..."
    p "No worries, I can handle that myself."
    show sp happy with dissolve
    sp "See [sh.name]? I told you- [p.name] can handle it!"
    show sh serious with dissolve
    sh "But even so..."
    p "You guys don't need to worry."
    p "See you guys later."
    show sh neutral with dissolve
    sh "Okay then..."
    show sp neutral with dissolve
    sp "See ya!"
    hide sh
    hide sp
    with dissolve

    pt "Seems I've got everyone worried."
    pt "Well- I did almost got {i}expelled{/i}..."

    show oj uniform c blush with dissolve
    oj "[p.name]..."
    oj "Be careful around [vn.name]."
    p "I'll be."
    p "You guys know each other...?"
    show oj angry with dissolve
    oj "She's a business acquaintance of my parents."
    oj "... and a very annoying one."
    oj "I've never liked her."
    p "Oh, so that's how you know each other."
    show oj blush with dissolve
    oj "Yes... Unfortunately."
    show oj serious with dissolve
    oj "Be careful."
    hide oj with dissolve
    "[oj.name] leaves."

    pt "Well- Now I guess it's just me-"
    stop music fadeout 4.0
    show jd uniform c serious with dissolve
    pt "..."
    pt "... of course."
    pt "Well- this may be the appropriate time for some small talk."
    play music m_calm_1
    p "Hello, [jd.name]."
    p "What do you think about your first day of class?"
    stop music
    show jd angry with vpunch
    jd "I don't like you."
    pt "..."
    pt "I don't know what I expected."
    play music m_calm_2
    p "I-is that so?"
    p "I don't know- I feel like we might end up becoming friends."
    jd "I don't think so."
    pt "Cold..."
    pt "This is gonna be hard."
    p "So... you're leaving as well?"
    jd "No. I'm waiting for aunt [vn.name]."
    p "I see..."
    pt "Aunt, right? I remember her saying that back there as well."
    p "Oh, so you and [vn.name] are related?"
    show jd serious with dissolve
    jd "It's none of your business."
    pt "..."
    pt "... this is gonna be a long wait."
    scene black with dissolve
    "You stand in the hallway with [jd.name], in silence."
    pt "... this is awkward."
    
    show bg hallway_night at blurTransform with dissolve
    "After some time, [vn.name] and [t.name] leave their office."    
    show vn uniform c angry with dissolve
    vn "[p.name]."
    p "... yes?"
    vn "I've discussed it with [t.name]."
    vn "I will allow you on the course."
    p "Oh- O-Okay."
    play music m_tense_2
    vn "But..."
    pt "Of course there's a but."
    vn "Do {i}anything{/i} funny, and I'll kick you out."
    vn "I know what men like you are capable of."
    vn "Try {i}anything{/i}, {i}anything at all{/i}-"
    show vn neutral with dissolve
    vn "And you're out."
    vn "Do you understand?"
    pt "Damn it... I guess the school isn't gonna be a safe place anymore."
    pt "That is- annoying."
    p "Yes, I understand."
    show vn angry with dissolve
    vn "Also- I'll be keeping an eye on you."
    vn "Don't you think you can fool me."
    vn "And speaking of that..."
    vn "[jd.name]."
    show vn at leftish
    show jd uniform c surprised at rightish
    with dissolve
    jd "Y-Yes-?"
    vn "I want you to keep an eye on [p.name] as well."
    vn "Wherever he goes, I want you to follow."
    vn "Can you do that?"
    show jd angry with vpunch
    jd "Yes ma'am!"
    jd "He won't do anything weird while I'm here!"
    pt "Wha- That's absurd!"
    pt "Fuck it- why are they treating me like I'm a villain?"
    pt "I mean- I might be a bit of a pervert- but still!"
    show vn neutral with dissolve
    vn "So that's settled."
    vn "I'll come in everyday as well- so if [p.name] misbehaves..."
    show vn angry with dissolve
    "She glares at you."
    vn "I want you to tell me immediately, [jd.name]."
    show jd neutral with vpunch
    jd "Yes ma'am!"
    pt "... damn it."
    scene black with dissolve
    "[vn.name] and [jd.name] leave the school."
    show bg hallway_night at blurTransform with dissolve
    "You and [t.name] are left alone in the hallway."
    play music m_calm_2
    show t uniform c handhip with dissolve
    t "...a bitch and a control freak, right?"
    p "..."
    p "*sigh*, yeah."
    show t smug with dissolve
    t "Told ya."
    p "Uhhhh..."
    p "Today is the worst."
    show t serious_advert with dissolve
    t "Well- Get ready for more."
    t "It's gonna be like this every day."
    show t facepalm with dissolve
    t "... I don't know how long I can take it too."
    p "... yeah."
    show t crossarms with dissolve
    t "So... that walk home you offered before."
    t "Is that still up?"
    pt "Oh."
    p "Well, sure."
    p "We've got a lot to talk about anyway."
    t "Great. Now help me close the building."
    scene black with dissolve
    "You help [t.name] to close the school."
    scene bg school_night with dissolve
    "*clank*"
    show bg at blurTransform
    show t uniform c crossarms with dissolve
    t "There, now it's just this gate."
    t "Thanks for the help."
    p "Don't worry about it."
    show t neutral with dissolve
    t "My bus stop is that way."
    t "Shall we go?"
    p "Oh? Bus?"
    p "I thought you'd drive back home."
    p "Or take a cab, or something like that."
    show t angry with dissolve
    t "Ha! I wish."
    t "Do you know how stingy [vn.name] is with the budget!?"
    show t facepalm with dissolve
    t "I can barely pay my rent, much less afford a car."
    pt "... I know how that is."
    show t serious_advert with dissolve
    t "Let's go."
    scene black with dissolve
    "You and [t.name] walk to the nearest bus stop."
    scene bg town_night with dissolve
    p "So... you and [vn.name]?"
    p "You seem pretty close."
    show bg at blurTransform
    show t uniform c serious at rightish with dissolve 
    t "Well... we kinda are, but kinda aren't."
    t "We're technically best friends? I think?"
    show t angry with dissolve
    t "We {i}were{/i} best friends at some point, at least."    
    show t serious_advert with dissolve
    t "Our relationship got... complicated over time."
    p "I see..."
    p "Sucks when that happens."
    show t neutral with dissolve
    t "Well- I can deal with that."
    pt "..."
    pt "Okay- I'm too curious not to ask."
    p "So... you two were friends or-"
    p "You know..."
    p "... {i}f r i e n d s{/i}?"
    play music m_funky
    show t facepalm with dissolve
    t "I knew it."
    t "Of course you'd ask that right away."
    p "Ha! Did I guess right?"
    show t serious_advert with dissolve
    t "Nope."
    t "She's as straight as they come."
    t "If I ever had the opportunity to tap that round, juicy ass..."
    t "Believe me, I would!"
    p "I believe that."
    stop music fadeout 4.0
    show t neutral with dissolve
    t "Oh- There comes my bus!"
    "You see the bus arriving in the distance."
    p "Oh, hey- That's my bus as well!"
    show t surprised with dissolve
    t "Wait- Seriously?"
    p "Yep."
    show t serious_advert with dissolve
    t "Huh- What a coincidence."
    scene black with dissolve
    "You both get into the bus."
    play music m_calm_2
    scene bg bus_night with dissolve
    p "There's two seats back there."
    t "Yeah- I see them."
    "You two sit beside each other."
    show bg at blurTransform
    show t uniform c serious at rightish with dissolve 
    t "This reminds me..."
    t "How the hell did you get into the course!?"
    t "I thought it was [vn.name]'s doing- but now I'm confused."
    p "It's just like I said to [vn.name]."
    p "I found the site."
    p "Clicked the link."
    p "Then I went to fill in the form-"
    p "And it glitched out and sent itself."
    p "And I think that's it."
    show t angry with dissolve
    t "Huh... so it's a glitch on the website."
    t "Those programmer nerds..."
    t "{i}Someone{/i} is gotta get fired once [vn.name] gets through them."
    p "Well- I'm glad I'm not that guy."
    show t neutral with dissolve
    t "Me either."
    show t crossarms with dissolve
    t "We'll have to continue this another day- my stop is the very next one."
    pt "Wait... But this should be..."
    stop music fadeout 4.0
    p "Hmm... [t.name]."
    t "What?"
    p "This is my stop as well."
    show t serious with dissolve
    t "You're kidding, right?"
    p "Nope, my apartment should be riiiiight over there."
    play music m_funky
    show t surprised with dissolve
    t "Wha- T-That can't be, right?"
    p "Why the surprise?"
    t "J-Just wait a second!"
    scene black with dissolve
    "You two get out of the bus."
    t "Your apartment..."
    "She says that while walking around the block."
    show bg apartment_building_night
    show t uniform c surprised at rightish
    with vpunch
    t "It's not THIS one, is it!?"
    pt "Ohh..."
    p "..."
    p "... it is."
    show t facepalm with dissolve
    t "... fuck it, I guess we're neighbors then."
    p "Wait- is that yours-"
    show t serious_advert with dissolve
    t "Yep. I live here as well."
    p "Oooooohhhh..."
    p "That's a strange coincidence."
    show t scolding with vpunch
    t "BUT THIS ISN'T THE ADDRESS ON YOUR FORM!"
    t "WHY WOULD YOU LIE ABOUT THAT!?"
    p "B-But I didn't fill in the address."
    p "Like I said- it glitched out as soon as I typed my name."
    show t facepalm with dissolve
    t "Damn programmer nerds..."
    show t serious_advert with dissolve
    t "So... what apartment?"
    p "Mine? 301."
    t "..."
    t "202."
    t "At least we aren't on the same floor."
    show t facepalm with dissolve
    t "*sigh* come on in then."
    p "Well, I kinda have to."
    p "I live here."
    t "J-Just..."
    show t serious_advert with dissolve
    t "Eh- Just come in."
    scene black with dissolve
    "You go up the elevator, and stop in front of [t.name]'s apartment."
    scene bg apartment_hallway_night at blurTransform
    show t uniform c serious at rightish
    with dissolve
    t "Here it is."
    t "So... I guess that's it then."
    show t serious_advert with dissolve
    t "Neighbor."
    p "Yeah."
    show t facepalm with dissolve
    t "Normally I'd invite you in- but I'm tired {i}as fuck{/i}."
    show t serious_advert with dissolve
    t "And you live upstairs, so what's even the point."
    pt "Oh- she would actually invite me in?"
    pt "I'm honestly surprised."
    show t handhip with dissolve
    t "So- Rest well this weekend."
    t "Monday's gonna be a bitch."
    p "Uhh... Don't remind me of it."
    p "I'll get going then."
    p "See you another time, neighbor."
    show t neutral with dissolve
    "[t.name] lets out a chuckle."
    pt "[t.name] is..."
    pt "More gentler than usual today."
    $ increase_affection("t",1)
    stop music fadeout 4.0
    scene black with dissolve
    "You get to your apartment."
    scene bg room_midnight with dissolve
    pt "..."
    pt "Today was a fucking long day."
    show bg at blurTransform
    show vn uniform f neutral at leftish with dissolve
    pt "First- [vn.name] tried to expel me."
    pt "Which just came out of nowhere."
    show jd uniform f neutral at center with dissolve
    pt "And then there's [jd.name]."
    pt "Not only she doesn't like me already, [vn.name] put her to keep watch on me."
    pt "Which is gonna be annoying..."
    show t uniform f neutral at rightish with dissolve
    pt "But at least I found out that me and [t.name] live in the same building."
    pt "I don't know why, but she seems to be getting softer with me."
    pt "... maybe something will come from that."
    hide vn
    hide jd
    hide t
    with dissolve
    pt "Besides that..."
    show pr uniform f neutral at left with dissolve
    show ot uniform f neutral at leftish with dissolve
    show sp uniform f neutral at center with dissolve
    show sh uniform f neutral at rightish with dissolve
    show oj uniform f neutral at right with dissolve
    pt "The girls got worried about me getting expelled."
    pt "That was honestly really cute of them."
    pt "I guess they really {i}do{/i} like me, huh?"
    scene bg room_midnight with dissolve
    pt "Either way..."
    pt "Things will change in school."
    pt "I'm kinda dreading Monday..."
    pt "But I'm kinda curious as well."
    pt "What will change from now on?"
    pt "... only one way to figure it out."
    pt "..."
    pt "But for now- sleep."
    pt "Because i {i}fucking{/i} need it."

    $ act_1 = False
    $ act_2 = True
    $ unlock_apartment_building = True
    
    $ pass_time(3)    

    jump go_to_sleep

####################################################
#               GAME LOOP
####################################################

label go_to_sleep:
    
    $ renpy.choice_for_skipping()
    $ renpy.free_memory() 
    $ renpy.force_autosave(take_screenshot=True, block=True)   
    scene black with dissolve



    #Violet Nudes
    if(pr.affection==3):
        jump pr_send_nude_1
    if(pr.affection==5):
        jump pr_send_nude_2
    if(pr.affection==7):
        jump pr_send_nude_3

    #Molly Nudes
    
    if(ot.affection==3):
        jump ot_send_nude_1
    if(ot.affection==5):
        jump ot_send_nude_2
    if(ot.affection==7):
        jump ot_send_nude_3

    
    #Amy Nudes

    if(sp.affection==3):
        jump sp_send_nude_1
    if(sp.affection==5):
        jump sp_send_nude_2
    if(sp.affection==7):
        jump sp_send_nude_3

    #Lily Nudes

    if(sh.affection==3):
        jump sh_send_nude_1
    if(sh.affection==5):
        jump sh_send_nude_2
    if(sh.affection==7):
        jump sh_send_nude_3

        
    #Elizabeth Nudes

    if(oj.affection==3):
        jump oj_send_nude_1
    if(oj.affection==5):
        jump oj_send_nude_2
    if(oj.affection==7):
        jump oj_send_nude_3


    #Side Girl Nudes
    if(sm.affection==2):
        jump sm_nude
    if(md.affection==2):
        jump md_nude


    
    #Jaiden Nudes
    if(jd.affection==3):
        jump jd_send_nude_1
    if(jd.affection==7):
        jump jd_send_nude_2



    ##DESIRE STUFF
    
    #Unlock desire
    if(has_unlocked_desire==False and (pr.affection>=9 or ot.affection>=9 or sp.affection>= 9 or sh.affection>=9 or oj.affection>=9)):
        call unlocking_desire from _call_unlocking_desire

    #Add desire
    $ add_desire_when_sleep()

    if(unlock_influence == False and (pr.affection>=10 or ot.affection>=10 or sp.affection>= 10 or sh.affection>=10 or oj.affection>=10) ):
        call unlocking_influence from _call_unlocking_influence

    #Pent Up Nude
    if(pr_days_pent_up>=14):
        jump pr_pentup_visit
    if(ot_days_pent_up>=14):
        jump ot_pentup_visit
    if(sp_days_pent_up>=14):
        jump sp_pentup_visit
    if(sh_days_pent_up>=14):
        jump sh_pentup_visit
    if(oj_days_pent_up>=14):
        jump oj_pentup_visit


    #Desire nude
    if(renpy.random.random()<=0.50 or fakeLuck):
        $ girls_with_high_desire = get_girls_with_desire(100)

        if(len(girls_with_high_desire)>0):
            python:
                girls_to_remove = []

                for girl in girls_with_high_desire:
                    if(has_seen_scene(girl+"_send_nude_4")):
                        girls_to_remove.append(girl)

                for girl in girls_to_remove:
                    girls_with_high_desire.remove(girl)

            if(len(girls_with_high_desire)==0 and renpy.random.random()<=0.1):
                $ girls_with_high_desire = get_girls_with_desire(100)

            if(len(girls_with_high_desire)>0):
                $ desire_nude_who = renpy.random.choice(girls_with_high_desire)
            
                if(desire_nude_who=="pr"):
                    jump pr_send_nude_4
                if(desire_nude_who=="ot"):
                    jump ot_send_nude_4
                if(desire_nude_who=="sp"):
                    jump sp_send_nude_4
                if(desire_nude_who=="sh"):
                    jump sh_send_nude_4
                if(desire_nude_who=="oj"):
                    jump oj_send_nude_4

    


    p "..."
    p "ZzZzZzZz"
    jump awake_from_sleep
        

label awake_from_sleep:
    $ currentTime = 0
    $ currentDay+=1
    $ update_time()
    $ updateDailyVariables()
    if(weekday=="mon"):
        $ updateWeeklyVariables()
    scene black with dissolve
    p "Finally awake!"
    jump my_room

####################################################
#                LOCATION SCENES
####################################################

label gym_basketball:
    "You walk around the courtyard."
    "There's people playing."
    if is_girl_in_location("sp","basketball_court"):
        jump sp_basketball

    else:
        if(timeOfDay=="morning" or timeOfDay=="noon" or timeOfDay=="evening"):
            show cut gym_explore with dissolve
            pt "The girls looks good with those basketball uniforms..."
            pt "But do they really need to use their shorts so... short?"
            pt "Well, not that I'm complaining!"            
            if(xray==True):
                "Your eyes start to feel weird again."
                show cut gym_explore_x with cum1
                pt "Whoa!"
                pt "I can't believe my eyes!"
                pt "They are amazing!"
                show cut gym_explore with cum1
                pt "Oh, it faded away."
                pt "What a shame..."

        #CHARISMA EVENT
        if(p.cha>0 or fakeCharisma==True) and timeOfDay!="night":
            if(timeOfDay=="morning"):
                scene bg gym_day with dissolve
            elif(timeOfDay=="noon"):
                scene bg gym_day with dissolve
            elif(timeOfDay=="evening"):
                scene bg gym_evening with dissolve
            elif(timeOfDay=="night"):
                scene bg gym_night with dissolve
            jump basket_charisma_event

        
        show black with dissolve
        pause 0.5
        hide cut
        hide black with dissolve
        "Nothing interesting happened"
        $pass_time(1)
        jump sports_center

label walk_in_the_park:

    "You start jogging around the park."
    if is_girl_in_location("pr","park"):
        "There's fewer people here than you expected."
        jump pr_jogging
    elif is_girl_in_location("sp","park"):
        "There's some people around in the weekends."
        jump sp_park
    else:
        "There's other people jogging like you."
        if(timeOfDay=="morning" or timeOfDay=="noon"):

            if ((met_ar==False or renpy.random.random()<=0.3) or fakeLuck):
                jump r_aryn_park_talk

            show cut park_explore_day with dissolve
            pt "There's actually quite a lot of good looking girls around here."
            pt "And those leggings sure help a lot..."           
            if(xray==True):
                "Your eyes start to feel weird again."
                show cut park_explore_day_x with cum1
                pt "Whoa!"
                pt "I can't believe my eyes!"
                pt "They are amazing!"
                show cut park_explore_day with cum1
                pt "Oh, it faded away."
                pt "What a shame..."
        elif(timeOfDay=="evening"):
            if ((met_ar==False or renpy.random.random()<=0.3) or fakeLuck):
                jump r_aryn_park_talk

            show cut park_explore_evening with dissolve            
            pt "There's actually quite a lot of good looking girls around here."
            pt "And those leggings sure help a lot..."            
            if(xray==True):
                "Your eyes start to feel weird again."
                show cut park_explore_evening_x with cum1
                pt "Whoa!"
                pt "I can't believe my eyes!"
                pt "They are amazing!"
                show cut park_explore_evening with cum1
                pt "Oh, it faded away."
                pt "What a shame..."
        pt "I'm glad I took the time to come here!"
        show black with dissolve
        pause 0.5
        hide cut
        hide black with dissolve

        #CHARISMA EVENT
        if(p.cha>0 or fakeCharisma==True) and timeOfDay!="night":
            if(timeOfDay=="morning"):
                scene bg park_day with dissolve
            elif(timeOfDay=="noon"):
                scene bg park_day with dissolve
            elif(timeOfDay=="evening"):
                scene bg park_evening with dissolve
            elif(timeOfDay=="night"):
                scene bg park_night with dissolve
            jump park_charisma_event
        
        "Nothing interesting happened"
        $pass_time(1)
        jump main_map

label tennis_walk:
    "You walk around."
    "There's people playing in the courts."
    if is_girl_in_location("oj","tennis_court"):
        if(oj_days_pent_up<7):
            jump oj_tennis
        else:
            jump oj_md_lesbian
    else:
        if(timeOfDay=="morning" or timeOfDay=="noon" or timeOfDay=="evening"):
            if(timeOfDay=="morning" or timeOfDay=="noon"):
                show cut tennis_explore_day with dissolve
            if(timeOfDay=="evening"):
                show cut tennis_explore_evening with dissolve
            pt "They seems actually quite good."
            pt "The way they move their bodies... their skirt seems too small for this!"
            pt "And wearing all-white panties even. This is a lucky day."
            if(xray==True):
                "Your eyes start to feel weird again."
                if(timeOfDay=="morning" or timeOfDay=="noon"):
                    show cut tennis_explore_day_x with cum1
                if(timeOfDay=="evening"):
                    show cut tennis_explore_evening_x with cum1
                pt "Whoa!"
                pt "I can't believe my eyes!"
                pt "They are amazing!"
                if(timeOfDay=="morning" or timeOfDay=="noon"):
                    show cut tennis_explore_day with cum1
                if(timeOfDay=="evening"):
                    show cut tennis_explore_evening with cum1
                pt "Oh, it faded away."
                pt "What a shame..."
        show black with dissolve
        hide cut
        hide black with dissolve

        #CHARISMA EVENT
        if(p.cha>0 or fakeCharisma==True) and timeOfDay!="night":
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
            jump tennis_charisma_event

        "Nothing interesting happened"
        $pass_time(1)
        jump sports_center

label track_walk:
    "You walk around"
    "There's people practicing."
    if is_girl_in_location("sh","running_field"):
        jump sh_running
    else:
        if(timeOfDay=="morning" or timeOfDay=="noon"):
            show cut track_explore_day with dissolve
        elif(timeOfDay=="evening"):
            show cut track_explore_evening with dissolve
        pt "There are girls stretching and girls running around the track."
        pt "Their track uniforms are tiny! It's basically a bikini!"
        pt "I approve!"
        if(xray==True):
                "Your eyes start to feel weird again."
                if(timeOfDay=="morning" or timeOfDay=="noon"):
                    show cut track_explore_day_x with cum1
                if(timeOfDay=="evening"):
                    show cut track_explore_evening_x with cum1
                pt "Whoa!"
                pt "I can't believe my eyes!"
                pt "They are amazing!"
                if(timeOfDay=="morning" or timeOfDay=="noon"):
                    show cut track_explore_day with cum1
                if(timeOfDay=="evening"):
                    show cut track_explore_evening with cum1
                pt "Oh, it faded away."
                pt "What a shame..."

        if(timeOfDay=="evening"):
            jump r_isabelle_talk
        
        show black with dissolve
        pause 0.5
        hide cut
        hide black with dissolve
        "Nothing interesting happened"
        $pass_time(1)
        jump sports_center

label pool_walk:
    "You walk around the pool."
    "There's people stretching and swimming."
    if is_girl_in_location("ot","swimming_pool"):
        jump ot_swimming
    else:
        if (timeOfDay=="morning" or timeOfDay=="noon") and (renpy.random.random()<=0.3 or fakeLuck) and met_ar==True:
                jump r_aryn_pool_talk
        show cut pool_explore with dissolve
        "There's a group of girls stretching and doing exercises by the pool"
        pt "Wow, they're so hot!"
        pt "Look at those asses and legs!"

        if(xray==True):
                "Your eyes start to feel weird again."
                show cut pool_explore_x with cum1
                pt "Whoa!"
                pt "I can't believe my eyes!"
                pt "They are amazing!"
                show cut pool_explore with cum1
                pt "Oh, it faded away."
                pt "What a shame..."
            
        
        #CHARISMA EVENT
        if(p.cha>0 or fakeCharisma==True) and timeOfDay!="night":
            scene bg swimming_pool with dissolve
            jump pool_charisma_event

        show black with dissolve
        pause 0.5
        hide cut
        hide black with dissolve
        "Nothing interesting happened"
        $pass_time(1)
        jump sports_center

label class_sit:
    if(act_2):
        if(jd.affection>=4):
            scene bg class_day_act2_jd with dissolve
        else:
            scene bg class_day_act2 with dissolve
    else:
        scene bg class_day with dissolve

    pt "I should pick somewhere to sit."

    if jd.affection>=4:
        pt "Oh. [jd.name] has already sat down."
    menu:
        "Behind {color=[pr_color]}[pr.name]":
            if(will_jd_cockblock("sit_behind")==True):
                $ who_cockblock = "pr"
                jump jd_cockblock_class
            jump pr_sit_behind
        "Behind {color=[ot_color]}[ot.name]":
            if(will_jd_cockblock("sit_behind")==True):
                $ who_cockblock = "ot"
                jump jd_cockblock_class
            jump ot_sit_behind
        "Behind {color=[sp_color]}[sp.name]":
            if(will_jd_cockblock("sit_behind")==True):
                $ who_cockblock = "sp"
                jump jd_cockblock_class
            jump sp_sit_behind
        "Behind {color=[sh_color]}[sh.name]":
            if(will_jd_cockblock("sit_behind")==True):
                $ who_cockblock = "sh"
                jump jd_cockblock_class
            jump sh_sit_behind
        "Behind {color=[oj_color]}[oj.name]":
            if(will_jd_cockblock("sit_behind")==True):
                $ who_cockblock = "oj"
                jump jd_cockblock_class
            jump oj_sit_behind
        "Beside {color=[jd_color]}[jd.name]" if jd.affection>=4:
            jump jd_sit_beside
        "Sit at the back":
            pt "I'll just sit in the back today."
    
    
    scene black with dissolve

    if(act_2):
        if(jd.affection>=4):
            scene bg class_day_act2_jd with dissolve
        else:
            scene bg class_day_act2 with dissolve
    else:
        scene bg class_day with dissolve


    jump class_lesson
    
label class_lesson:
    "[t.name] starts the lesson."

    if(act_2 and (renpy.random.random()<=0.05 or fakeLuck)):
        if(timeOfDay=="evening"):
            show cut t_vn_class_fight_evening with dissolve
        else:
            show cut t_vn_class_fight_day with dissolve
        "At some point, she and [vn.name] get into a fight."
        "You're not even really sure what they're fighting about..."
    else:

        $ class_subject = WeightedChoice([
                                    ("English", 0.125),
                                    ("Biology", 0.125),
                                    ("Chemistry", 0.125),
                                    ("Geography", 0.125),
                                    ("Sexual Education, for some reason", 0.125),
                                    ("... something? You're not really sure", 0.125),
                                    ("english", 0.125),
                                    ("math", 0.125)
                                    ])

        "This period she's teaching [class_subject]."
        "You try your best to pay attention and take notes."

    show black with dissolve

    "Eventually the period ends."  

    $ pass_time(1)

    if(timeOfDay=="evening"):
        $ in_class = True;

    if(weekday=="sat"):
        $ in_class = False
        $ got_changed = False
    
    if(weekday=="fri" and getting_to_know_the_girls==False and timeOfDay=="night"):
        $ got_changed = False

    jump hallway

label class_pe_start:
    stop music fadeout 4.0
    scene black with dissolve
    "You wait in the class until [t.name] arrives."
    show cut pe_start_1 with dissolve
    play music m_funky
    t "Good morning students!"
    pt "Wait... why is she wearing that?"
    t "Since it's Friday, we'll start the day with Physical Education."
    t "You will find your P.E. uniforms in your lockers."
    t "Please go change and meet me at the school grounds."
    pt "Well... It sure is an excuse to make the girls wear different uniforms."
    pt "That pervert definitely has an uniform fetish!"
    t "Come now, I'll be waiting for you outside."
    show bg class with dissolve
    "The other students leave the classroom and head to the girl's lockers."
    p "I see you're starting to get creative."
    show t pe c sexy with dissolve
    t "Fufu, it was a good idea, wasn't it?"
    show t serious with dissolve
    t "But in all seriousness, physical education is indeed in the curriculum."
    show t handhip with dissolve
    t "It's still important for you all to take care of your bodies."
    show t smug with dissolve
    t "Especially because we have one pervert student that doesn't do any sports."
    p "Hey! I go to the Sports Center all the time!"
    show t serious with dissolve
    t "And do you practice something there?"
    show t angry with dissolve
    t "Besides voyeurism, that is."
    p "..."
    p "I'll go change now."
    show t neutral with dissolve
    t "We'll wait for you."
    scene black with dissolve
    stop music fadeout 4.0
    "You leave the class and head to the locker room."
    scene bg locker_boy with dissolve
    pt "She didn't need to call me out like that."
    "You hear sounds coming from the girl's lockers."
    if(found_peeping_hole==True):
        menu:
            "Spy on the girls":
                play music m_sexy
                pt "Well, since we're here..."
                scene black with dissolve
                "You crouch near the wall where the hole is."
                if(will_jd_cockblock()==True):
                    pt "Wait..."
                    pt "I can't see anything!"
                    pt "Did someone cover the other side of the hole!?"
                    pt "Damn it- that sucks!"
                    pt "Might as well just go and change..."
                else:
                    pt "I can see them!"
                    show cut all_changing_pe with dissolve
                    pt "WOW!"
                    pt "They look amazing in those uniforms!"
                    pt "Wait... T-they're not wearing panties!?"
                    pt "Oh god, I need to watch out for that."
                    pt "I can't afford to get an erection in class!"
                    if(has_pic("pic pr_ot_sp_sh_oj_changing_pe") == False):
                        pt "If I'm fast I can take a picture with my phone..."
                        pt "Should I take a picture?"
                        menu:
                            "Yes":
                                $unlock_pic("pic pr_ot_sp_sh_oj_changing_pe")
                                play sound s_pic                        
                                hide black
                                show black
                                show pic pr_ot_sp_sh_oj_changing_pe with pic_flash
                                pause
                                pt "Yes!"
                                pt "Looks like they didn't notice it."
                                pt "Now I need to act natural."
                            "No":
                                pt "Better not risk it."
                    scene bg locker_boy with dissolve
                    pt "I sure hope the uniform's pants aren't too loose..."
                    stop music fadeout 4.0
            "Just change":
                pt "I should leave them and just change for now."
    else:
        pt "I wish I could check on the girls changing..."
        pt "Maybe I should come early one of these days and try to figure something out."
        pt "Either way, let's change."
    scene black with dissolve
    "You change into your P.E. uniform."
    scene bg locker_boy with dissolve
    pt "Ok, time to go!"
    scene bg hallway_day with dissolve
    pt "Seems like the girls left the lockers already."
    pt "That... gives me an idea."
    pt "Their panties might be in their locker room..."  
    
    $ stolen_panties_today = False 

    if(will_jd_cockblock()==True):
        show bg at blurTransform
        show jd pe f angry with vpunch
        jd "Hey!"
        pt "Fuck, it's [jd.name]."
        show jd c with dissolve
        jd "You were taking too long."
        jd "[t.name] is waiting for you."
        p "Okay, okay, I'm going."
        pt "I guess I can't break into the lockers for now..."
        jump class_pe_stretch
    else:
        menu:
            "Enter the Girl's Locker room":
                pt "There we go!"
                scene black with dissolve
                "You enter the girl's locker room."
                jump class_pe_locker
            "Go straight to class":
                pt "That might not be the best time..."
                pt "They're already waiting for me."
                jump class_pe_stretch

label class_pe_locker:
    play music m_tense_2
    scene bg locker_girl with dissolve
    pt "Here I am!"
    pt "The girl's locker room..."
    pt "I might find something in their lockers..."
    pt "I don't have much time though."
    pt "What locker should I open?"
    menu:
        "[pr.name]'s Locker":
            $who_panties = "pr"
        "[ot.name]'s Locker":
            $who_panties = "ot"
        "[sp.name]'s Locker":
            $who_panties = "sp"
        "[sh.name]'s Locker":
            $who_panties = "sh"
        "[oj.name]'s Locker":
            $who_panties = "oj"
        "[jd.name]'s Locker" if (jd.affection>=6):
            $ who_panties = "jd"
    scene black with dissolve
    $ who_panties_name = globals()[who_panties].name
    "You check [who_panties_name]'s locker."
    scene black with dissolve

    if(who_panties=="pr"):
        show cut panties_pr with dissolve
        pt "[pr.name]'s panties!"
        pt "Such cute striped panties."
        pt "And she was just wearing them!"

    if(who_panties=="ot"):
        show cut panties_ot with dissolve
        pt "[ot.name]'s panties!"
        pt "Fancier than I thought they would be."
        pt "And she was just wearing them!"

    if(who_panties=="sp"):
        show cut panties_sp with dissolve
        pt "[sp.name]'s panties!"
        pt "Striped panties!"
        pt "And she was just wearing them!"

    if(who_panties=="sh"):
        show cut panties_sh with dissolve
        pt "[sh.name]'s panties!"
        pt "Such cute white panties."
        pt "And she was just wearing them!"

    if(who_panties=="oj"):
        show cut panties_oj with dissolve
        pt "[oj.name]'s panties!"
        pt "Such fancy panties."
        pt "And she was just wearing them!"
    
    if(who_panties=="jd"):
        show cut panties_jd with dissolve
        pt "[jd.name]'s panties!"
        pt "Black sporty panties..."
        pt "It fits [jd.name] so much!"


    $ steal_panties_flag = "steal_panties_"+who_panties
    
    $ has_panties_flag = "has_panties_"+who_panties
    pt "Should I... take them for me?"
    menu:
        "Steal [who_panties_name]'s panties":
            pt "I can't believe I'm doing this."
            $ stolen_panties_today = True
            $ globals()[steal_panties_flag] = True
            $ globals()[has_panties_flag] = True
            scene black with dissolve
            "You hurry to the boy's locker room."
            scene bg locker_boy with dissolve
            pt "Ok, I think it's safe to stash them here."
            pt "Then I can go back and pick them later."
            stop music fadeout 4.0
            scene black with dissolve
            pt "You go back to the hallway."
            scene bg hallway_day with dissolve
            $ unlock_achievement("a_panties_steal")
            pt "Ok, now the panties are safe."
            pt "I've taken too long already, I should go straight to class."
            pt "Hope I'm able to keep it together during class!"
        "Leave it here":
            pt "It's best just to leave it."
            if(globals()[has_panties_flag]==True):
                pt "I have one just like that anyway."
            pt "I've done enough already."
            scene black with dissolve
            "You leave the panties there and go back to the hallway."
            scene bg hallway_day with dissolve 
            pt "I've taken too long already, I should go straight to class."
            pt "Hope I'm able to keep it together during class!"

    jump class_pe_stretch

label class_pe_stretch:
    stop music fadeout 4.0
    scene black with dissolve
    "You head to the back of the building."
    "As you arrive, you see the others waiting for you."
    play music m_calm_1
    if(jd.affection>=6):
        show cut pe_start_2_jd with dissolve
    else:
        show cut pe_start_2 with dissolve    

    if(will_jd_cockblock()):
        t "Oh, there you are."
        t "Let's begin."
    else:
        t "[p.name]! What took you so long!?"
        p "Hm.. sorry! I had to..."
        t "No matter. We've waited long enough."
        t "Now that you're all here, let's begin."
        pt "Uh, seems like I ended up taking too long."
        if(jd.affection<6):
            show cut pe_start_2_zoom with dissolve
            pt "But look at them! They are so hot in those uniforms!"
            pt "I bet [t.name] picked those short shorts on purpose!"
            pt "God, they look so good."
        else:
            show cut pe_start_2_zoom_jd with dissolve
            pt "But look at them! They are so hot in those uniforms!"
            pt "I bet [t.name] picked those short shorts on purpose!"
            pt "[jd.name] still uses longer shorts though..."
            pt "God, they all look so good."

        show cut pe_start_3 with dissolve
        t "We'll start out with some light stretching."
        t "You should be familiar with this already."
    scene black with dissolve
    "Everyone finds a place to do the stretching."
    scene bg school_pe with dissolve
    if(will_jd_cockblock()):
        play music m_funky
        p "..."
        show bg at blurTransform
        show jd pe c serious 
        with dissolve
        jd "..."
        "[jd.name] stand between you and the other girls."
        jd "What you're looking at?"
        p "*sigh*"
        p "Nothing, nothing."
        show jd angry with dissolve
        jd "Hm."
        pt "I guess I can't stare at the girls too..."
        pt "Uh, this is getting annoying."

    else:
        
        pt "Ok, I can do some stretches at least."
        pt "Though the girls do look very nice in those shorts..."
        pt "Should I take a peek at any of them?"
        menu:
            "Look at [pr.name]":
                image cut pe_strech_pr = Movie(play="cut pe_strech_pr.webm")
                show cut pe_strech_pr with dissolve
                "You glance at [pr.name] while doing your stretches."
                pt "Oh wow! Look at her!"
                pt "Her ass looks so good in those shorts!"
                pt "And the way she moves..."
                pt "I have to watch out or else I might get an erection!"
                pt "I can't stare too much though..."
            "Look at [ot.name]":
                image cut pe_strech_ot = Movie(play="cut pe_strech_ot.webm")
                show cut pe_strech_ot with dissolve
                "You glance at [ot.name] while doing your stretches."
                pt "Oh wow! Look at her!"
                pt "Her ass looks so good in those shorts!"
                pt "And the way she moves..."
                pt "I have to watch out or else I might get an erection!"
                pt "I can't stare too much though..."
            "Look at [sp.name]":
                image cut pe_strech_sp = Movie(play="cut pe_strech_sp.webm")
                show cut pe_strech_sp with dissolve
                pt "Oh wow! Look at her!"
                pt "Her ass looks so good in those shorts!"
                pt "And the way she moves..."
                pt "I have to watch out or else I might get an erection!"            
            "Look at [sh.name]":
                image cut pe_strech_sh = Movie(play="cut pe_strech_sh.webm")
                show cut pe_strech_sh with dissolve
                pt "Oh wow! Look at her!"
                pt "Her ass looks so good in those shorts!"
                pt "And the way she moves..."
                pt "I have to watch out or else I might get an erection!"
                pt "I can't stare too much though..."            
            "Look at [oj.name]":
                image cut pe_strech_oj = Movie(play="cut pe_strech_oj.webm")
                show cut pe_strech_oj with dissolve
                "You glance at [oj.name] while doing your stretches."
                pt "Oh wow! Look at her!"
                pt "Her ass looks so good in those shorts!"
                pt "And the way she moves..."
                pt "I have to watch out or else I might get an erection!"
                pt "I can't stare too much though..."
            "Look at [jd.name]" if jd.affection>=6:
                image cut pe_strech_jd = Movie(play="cut pe_strech_jd.webm")
                show cut pe_strech_jd with dissolve
                "You glance at [jd.name] while doing your stretches."
                pt "Oh wow! Look at her!"
                pt "Her ass still looks good, even with the longer shorts..."
                pt "And the way she moves..."
                pt "I have to watch out or else I might get an erection!"
                pt "I can't stare too much though..."
            "Just do your stretches":
                pt "I need to focus."
    
    
    scene bg school_pe with dissolve
    pt "Ok, stretches done."
    "Once you're all done [t.name] calls you all."
    show cut pe_start_3 with dissolve
    t "Now that you're all warmed up let's do some exercises."

    scene black with dissolve
    "You and the other students go through the physical education class."
    show cut pe_happening_1 with dissolve 
    pause
    scene black with dissolve
    show cut pe_happening_2 with dissolve 
    pause
    scene black with dissolve
    show cut pe_happening_3 with dissolve 
    pause
    if(jd.affection>=6):
        scene black with dissolve
        show cut pe_happening_4_jd with dissolve
        pause

    scene black with dissolve
    $ unlock_achievement("a_pe_class")
    "The class ended up taking the better part of the first period."
    "After you clean up, you return to the regular classes."
    jump class_pe_sit_behind

label class_pe_sit_behind:
    if(act_2):
        scene bg class_evening_act2_jd with dissolve
    else:
        scene bg class_evening with dissolve
    pt "Now back at class."
    if(stolen_panties_today==True):
        pt "Wait a second..."
        pt "If I've stolen [who_panties_name]'s panties..."
        pt "Then she's not wearing anything right now!"
        if(who_panties=="jd"):
            pt "Should I use this opportunity and sit beside her?"
        else:
            pt "Should I use this opportunity and sit behind her?"

        menu:
            "Yes":                
                scene black with dissolve
                "You sit down near her."

                if(who_panties=="pr"):
                    if(pr.desire<50):
                        show cut covering_butt_pr with dissolve
                        pt "She's covering her skirt!"
                        pt "Of course she would be embarrassed about this."
                        pt "Especially while using a skirt like this."
                        pt "Crap, do I look too creepy sitting behind her right now?"
                        pt "Does she know that it was I who stole them?"
                        pt "I can't be staring too much..."
                    else:
                        show cut sit_pr_commando_1 with dissolve
                        pt "I can see everything!"
                        pt "She's not covering herself at all..."
                        pt "[pr.name]'s bare ass..."
                        pt "Fuck, that's so hot!"

                if(who_panties=="ot"):
                    if(ot.desire<50):
                        show cut covering_butt_ot with dissolve    
                        pt "She's covering her skirt!"
                        pt "Of course she would be embarrassed about this."
                        pt "Especially while using a skirt like this."
                        pt "Crap, do I look too creepy sitting behind her right now?"
                        pt "Does she know that it was I who stole them?"
                        pt "I can't be staring too much..."   
                    else:
                        show cut sit_ot_commando_1 with dissolve
                        pt "I can see everything!"
                        pt "She's not covering herself at all..."
                        pt "[ot.name]'s bare ass..."
                        pt "Fuck, that's so hot!"                
                if(who_panties=="sp"):
                    if(sp.desire<50):
                        show cut covering_butt_sp with dissolve 
                        pt "She's covering her skirt!"
                        pt "Of course she would be embarrassed about this."
                        pt "Especially while using a skirt like this."
                        pt "Crap, do I look too creepy sitting behind her right now?"
                        pt "Does she know that it was I who stole them?"
                        pt "I can't be staring too much..."      
                    else:
                        show cut sit_sp_commando_1 with dissolve
                        pt "I can see everything!"
                        pt "She's not covering herself at all..."
                        pt "[sp.name]'s bare ass..."
                        pt "Fuck, that's so hot!"
                if(who_panties=="sh"):
                    if(sh.desire<50):
                        show cut covering_butt_sh with dissolve 
                        pt "She's covering her skirt!"
                        pt "Of course she would be embarrassed about this."
                        pt "Especially while using a skirt like this."
                        pt "Crap, do I look too creepy sitting behind her right now?"
                        pt "Does she know that it was I who stole them?"
                        pt "I can't be staring too much..."    
                    else:
                        show cut sit_sh_commando_1 with dissolve
                        pt "She's wearing just the pantyhose!"
                        pt "She's not covering herself at all..."
                        pt "[sh.name]'s cute ass..."
                        pt "Fuck, that's so hot!"  
                if(who_panties=="oj"):
                    if(oj.desire<50):
                        show cut covering_butt_oj with dissolve 
                        pt "She's covering her skirt!"
                        pt "Of course she would be embarrassed about this."
                        pt "Especially while using a skirt like this."
                        pt "Crap, do I look too creepy sitting behind her right now?"
                        pt "Does she know that it was I who stole them?"
                        pt "I can't be staring too much..."    
                    else:
                        show cut sit_oj_commando_1 with dissolve
                        pt "I can see everything!"
                        pt "She's not covering herself at all..."
                        pt "[oj.name]'s bare ass..."
                        pt "Fuck, that's so hot!"  
                if(who_panties=="jd"):
                    show cut jd_sit_body with dissolve
                    pt "[jd.name] uses pants, so I can't really tell."
                    pt "But imagining she's not wearing anything under that..."
                    show cut jd_sit_blush with dissolve
                    jd "W-what? S-Something wrong?"
                    p "N-Nothing!"
                    pt "She's blushing!"
                    pt "I better stop looking."

               
            "No":
                pt "Better leave her alone."
        
        if(act_2):
            scene bg class_evening_act2_jd with dissolve
        else:
            scene bg class_evening with dissolve
    
    $ pass_time(1)
    jump class_lesson

label check_stolen_panties:
    pt "Ok, time to check on those panties."
    menu:
        "[pr.name]'s panties" if(has_panties_pr):
            show cut panties_pr with dissolve
        "[ot.name]'s panties" if(has_panties_ot):
            show cut panties_ot with dissolve
        "[sp.name]'s panties" if(has_panties_sp):
            show cut panties_sp with dissolve
        "[sh.name]'s panties" if(has_panties_sh):
            show cut panties_sh with dissolve
        "[oj.name]'s panties" if(has_panties_oj):
            show cut panties_oj with dissolve
        "[jd.name]'s panties" if(has_panties_jd):
            show cut panties_jd with dissolve
        "Nevermind":
            scene black with dissolve
            scene bg locker_boy with dissolve
            jump locker_choice_menu

    pt "Such cute panties..."
    hide cut with dissolve
    jump locker_choice_menu

label walk_in_the_beach:

    "You take a look around the beach."

    if is_girl_in_location("sp","beach") and is_girl_in_location("sh","beach"):
        jump sp_sh_beach
    elif is_girl_in_location("oj","beach"):
        jump oj_beach
    elif is_girl_in_location("jd","beach"):
        jump jd_beach_talk
    elif weekday=='fri' and timeOfDay=="noon" and has_seen_scene("r_mikan_sex"):
        jump r_mikan_beach

    else:
        if(timeOfDay=="morning" or timeOfDay=="noon"):
            show cut beach_explore_day with dissolve
            "A group of girls are playing at the beach."
            pt "Gotta love all those girls in bikinis."
            pt "They're all really hot."

            if(xray==True):
                "Your eyes start to feel weird again."
                show cut beach_explore_day_x with cum1
                pt "Whoa!"
                pt "I can't believe my eyes!"
                pt "They are amazing!"
                show cut beach_explore_day with cum1
                pt "Oh, it faded away."
                pt "What a shame..."       
        elif(timeOfDay=="evening"):

            if(met_ar==True and (renpy.random.random()<=0.50 or fakeLuck)):
                jump r_aryn_beach_talk

            show cut beach_explore_evening with dissolve
            "A group of girls are playing at the beach."
            pt "Gotta love all those girls in bikinis."
            pt "They're all really hot."

            if(xray==True):
                "Your eyes start to feel weird again."
                show cut beach_explore_evening_x with cum1
                pt "Whoa!"
                pt "I can't believe my eyes!"
                pt "They are amazing!"
                show cut beach_explore_evening with cum1
                pt "Oh, it faded away."
                pt "What a shame..."
        elif(timeOfDay=="night"):
            $ girlthere = WeightedChoice([
                                ("yes", 0.5),
                                ("no", 0.5)
                                ])
            if(fakeLuck==True or seen_beach_girl_times>=1):
                $ girlthere = "yes"
            
            if(girlthere=="no"):
                "You spend some time on the beach, but it is indeed deserted."
                pt "No idea why I thought something might happen."
            elif(girlthere=="yes"):
                jump r_find_girl_in_beach
        elif(timeOfDay=="midnight"):
            $ girlthere = WeightedChoice([
                                ("yes", 0.5),
                                ("no", 0.5)
                                ])
            if(fakeLuck==True or seen_beach_girl_times>=1):
                $ girlthere = "yes"
            
            if(girlthere=="no"):
                "You spend some time on the beach, but it is indeed deserted."
                pt "No idea why I thought something might happen."
            elif(girlthere=="yes"):
                jump r_find_girl_in_beach

        hide cut with dissolve

        #CHARISMA EVENT
        if(p.cha>0 or fakeCharisma==True) and timeOfDay!="night"and timeOfDay!="midnight":
            jump beach_charisma_event
    
        "Nothing interesting happened."
        

        if(timeOfDay!="midnight"):
            $pass_time(1)
            jump main_map
        else:
            scene black with dissolve
            "You return to your apartment and go to sleep."
            jump go_to_sleep

label using_computer:
    if is_girl_in_location("ot","computer"):
        jump ot_streaming
    elif is_girl_in_location("t","computer"):
        jump t_streaming
    elif(timeOfDay!="midnight"):
        scene black with dissolve
        $pass_time(1)
        "You pass the time on the computer"
        jump my_room
    else:
        "It's too late, and there's nothing interesting to do"
        jump my_room

label clothing_store_peek:
    "You take a look from behind the changing room's curtains."
    show cut changing_1 with dissolve
    play music m_sexy
    pt "There's someone there!"
    pt "I can see her panties!"
    show cut changing_2 with dissolve
    pt "Oh wow, she's taking her jacket off!"
    show cut changing_3 with dissolve    
    pt "She's wearing a matching bra!"
    pt "Her boobs look so good from this angle."
    pt "She doesn't seem to notice me."
    show cut changing_4 with dissolve
    pt "Oh wow, she turned around!"
    show cut changing_5 with dissolve
    pt "What a nice ass!"
    pt "Does she really not notice me? She's giving me quite a show!"
    show cut changing_6 with dissolve
    pt "Such a great ass!"
    pt "I can see everything!"
    if(has_pic("pic other_changing_girl") == False):
        pt "If I'm fast I can take a picture with my phone..."
        pt "Should I take a picture?"
        menu:
            "Yes":
                $unlock_pic("pic other_changing_girl")
                play sound s_pic
                scene black
                show pic other_changing_girl with pic_flash
                pause
                pt "Yes!"
                pt "I've got a photo of her!"
                pt "Now let's see what she'll do..."
            "No":
                pt "Better not risk it."
    show cut changing_7 with dissolve
    pt "There we go again!"
    pt "I think she's putting on new clothes?"
    show cut changing_8 with dissolve
    pt "Those are some cute shorts."
    show cut changing_9 with dissolve
    pt "And a new shirt?"
    show cut changing_10 with dissolve
    pt "Well, that's a totally different style."
    pt "Her ass still looks great though!"
    show cut changing_11 with dissolve
    pt "Heh, she knows what she's got!"
    pt "I should really get out of here before she notices me."
    stop music
    scene black with dissolve
    "You go to another part of the store until she leaves."
    scene bg clothing_store with dissolve
    pt "Well, that was great!"
    pt "Totally worth my time."
    pt "Glad I didn't get caught!"
    $unlock_achievement("a_changing_spy")

    scene black with dissolve
    "You leave the store eventually. "

    $pass_time(1)
    jump shopping_district

label gym_train:
    pt "Let's not waste any time..."
    scene black with dissolve
    "You train for some time."

    image cut r_gym_practicing = Movie(play="cut r_gym_practicing.webm")
    image cut r_gym_running = Movie(play="cut r_gym_running.webm")
    image cut r_gym_stretching = Movie(play="cut r_gym_stretching.webm")

    $ gym_girl_doing_what = WeightedChoice([
                                ("practicing", 0.3),
                                ("running", 0.3),
                                ("stretching", 0.3)
                                ])
    pt "Let's see if that girl is here today..."
    if(gym_girl_doing_what=="practicing"):
        show cut r_gym_practicing with dissolve
        pt "She seems to be practicing some kinda dance, or whatever."
        pt "Not gonna lie, I could stare all day."
        pt "..."
        if(has_pic("pic other_gym_girl") == False):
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
    if(gym_girl_doing_what=="running"):
        show cut r_gym_running with dissolve
        pt "Wow, she's got a great ass!"
        pt "At least training here I'm able to check those hot girls in tight pants."
        pt "I can't stare too much though, I don't want to look like a creep."
        pt "But such a tight ass!"
    if(gym_girl_doing_what=="stretching"):
        show cut r_gym_stretching with dissolve
        pt "She seems to be doing some stretches..."
        pt "Can't complain though..."
        pt "She's quite fit!"    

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
    
    
    $went_gym = True

    if(p.cha>=3 or fakeCharisma==True):
        pt "Should I go and talk to her?"
        menu:
            "Yes":
                show bg at blurTransform
                show r gym_girl_talk with dissolve
                gymgirl "Hey..."
                gymgirl "Wanna help me out today too?"

                menu:
                    "Anal Sex":
                        gymgirl "Let's go to the back room..."
                        jump r_gym_sex
                    "Nevermind":
                        pt "I actually can't right now."
                        pt "Maybe next time?"
            "No":
                pt "Let's leave her alone."
    
    "You finish your training."
    pt "It's actually starting to get easier."
    scene black with dissolve
    "You return to town."

    $pass_time(1)
    jump main_map

label bar_pickup:

    $ went_bar = True
    $ who_bar = WeightedChoice([
                                ("bargirl", 0.45),
                                ("serenity", 0.45),
                                ("noone", 0.1)
                                ])

    if(fakeLuck==True and who_bar == "noone"):
        $who_bar="bargirl"

    if(who_bar=="serenity"):
        jump r_serenity_talk
    if(who_bar=="bargirl"):
        show cut r_bargirl_1 with dissolve
        pt "Oh, that girl is here today."
        show cut r_bargirl_2 with dissolve
        bargirl "Hey, if it isn't Cool Guy!"
        bargirl "You're up to do something fun tonight?"
        menu:
            "Yes":
                p "Of course."
                show cut r_bargirl_win with dissolve
                bargirl "Great! Follow me!"
                jump r_bar_sex
            "No":
                bargirl "Haha, understandable!"
                bargirl "You know where to find me if you change your mind!"
                if(timeOfDay=="night"):
                    $pass_time(1)
                    jump main_map
                elif(timeOfDay=="midnight"):
                    jump go_to_sleep
    if(who_bar=="noone"):
        show bg bar with dissolve
        pt "Huh, no one here today."
        if(timeOfDay=="night"):
            $pass_time(1)
            jump main_map
        elif(timeOfDay=="midnight"):
            jump go_to_sleep
        

####################################################
#                CHARISMA EVENT
####################################################

label beach_charisma_event:
    stop music fadeout 4.0
    show bg at blurTransform

    if(p.cha<=1 and fakeCharisma==False):
        show r beach_girl_1 with dissolve
        "You notice one of the girls looking at you."
        "She makes eye contact from time to time."
        pt "Wow, she's cute."
        pt "But I don't think I have enough to win her over."
        pt "Better pretend I didn't see anything."
    elif(p.cha<=2 and fakeCharisma==False):
        show r beach_girl_2 with dissolve
        "One of the girls is looking at you with a flirty expression."
        pt "Is she looking at me?"
        pt "She's really cute."
        pt "And with nice tits too."
        pt "But I don't think I should talk to her yet."
    elif(p.cha>=3 or fakeCharisma==True):
        show r beach_girl_3 with dissolve
        "One of the girls stands alone looking at you."
        pt "It's her again. What could she want with me?"
        "She looks into your eyes."
        pause 1            
        show r beach_girl_4 with dissolve
        pause 0.5            
        show r beach_girl_3 with dissolve
        play music m_sexy
        pt "DID SHE JUST FLASH HER BOOBS?"
        pt "Those were some nice tits."
        if(p.cha>=3 or fakeCharisma==True):
            menu:
                pt "Should I go talk to her?"
                "Talk to her":
                    "You go and talk to her"
                    show r beach_girl_talk with dissolve
                    p "Hey."
                    beachgirl "Hi handsome."
                    beachgirl "I've been trying to get your attention for some time."
                    beachgirl "Whenever I see you, for some reason, I just get really horny."
                    beachgirl "Why don't we have some fun, just the two of us?"

                    menu:
                        "Ask for Titjob" if (p.cha>=3 or fakeCharisma==True):
                            p "Sure!"
                            p "See, I've been staring at your tits for a while."
                            p "Show me what you can do with them!"
                            beachgirl "You won't regret it!"

                            jump r_beach_tj
                            
                        "Ask for sex"  if (p.cha>=4  or fakeCharisma==True):
                            p "Bend over right there and I'll show you some fun."
                            beachgirl "Sure thing, handsome."
                            jump r_beach_sex



                        "Never mind":
                            pt "It seems I can't right now..."
                            pt "Maybe another time?"
                            beachgirl "What a shame..."
                            beachgirl "If you get in the mood sometime, you know where to find me."
                            hide r with dissolve
                            "You leave her alone."
                "Leave her alone":
                    pt "No, better leave her alone."
        

    scene black with dissolve

    if(timeOfDay=="morning"):
        scene bg beach_day with dissolve
    elif(timeOfDay=="noon"):
        scene bg beach_day with dissolve
    elif(timeOfDay=="evening"):
        scene bg beach_evening with dissolve
    pt "Oh well, nothing else to do here."
    pt "Better go back to town."
    $pass_time(1)
    jump main_map

label pool_charisma_event:
    stop music fadeout 4.0
    show bg at blurTransform

    if(p.cha<=1 and fakeCharisma==False):
        show r pool_girl_1 with dissolve
        "You notice one of the girls looking at you."
        "She makes eye contact from time to time."
        pt "Wow, she's hot with that swimsuit."
        pt "But I don't think I have enough to win her over."
        pt "Better pretend I didn't see anything."
    elif(p.cha<=2 and fakeCharisma==False):
        show r pool_girl_2 with dissolve
        "One of the girls is looking at you with a flirty expression."
        pt "Is she looking at me?"
        pt "She's really cute."
        pt "And with a nice body too."
        pt "But I don't think I should talk to her yet."
    elif(p.cha>=3  or fakeCharisma==True):
        show r pool_girl_3 with dissolve
        "One of the girls stands alone looking at you."
        pt "It's her again. What is she thinking?"
        "She looks into your eyes."
        pause 1            
        show r pool_girl_4 with dissolve
        pause 0.5            
        show r pool_girl_3 with dissolve
        play music m_sexy
        pt "WOW, SHE JUST LOWERED HER SWIMSUIT!"
        pt "I wasn't expecting that!"
        if(p.cha>=3  or fakeCharisma==True):
            menu:
                pt "Should I go talk to her?"
                "Talk to her":
                    "You go and talk to her"
                    show r pool_girl_talk with dissolve
                    p "Hey."
                    poolgirl "Heeeeeyy~!"
                    poolgirl "You finally looked my way ♥!"
                    poolgirl "See, with you here I'm starting to get wet in more places than one..."
                    poolgirl "Do you want to help me get to the showers? We can take as long as we want ♥."

                    menu:
                        "Ask for Thighjob" if(p.cha>=3  or fakeCharisma==True):
                            p "Sure!"
                            p "See, you have such a nice body that I end up getting hard."
                            p "Can you help me out with that?"
                            poolgirl "I can do more than help ♥!"

                            jump r_pool_tj
                            
                        "Ask for sex"  if(p.cha>=4  or fakeCharisma==True):
                            p "Ready for a shower fuck?"
                            poolgirl "Yeeeeees!"

                            jump r_pool_sex

                        "Nevermind":
                            pt "Hm, Isn't that too risky?"
                            pt "Maybe another time?"
                            poolgirl "Humpf, you're no fun!"
                            poolgirl "You know where to find me if you change your mind."
                            hide r with dissolve
                            "You leave her alone."
                "Leave her alone":
                    pt "No, better leave her alone."
        else:
            pt "Was that really for me?"
            pt "Hm... Maybe it would be too creepy if I went out to her."
            pt "Better do nothing."
        

    scene black with dissolve

    scene bg swimming_pool with dissolve

    pt "Oh well, nothing else to do here."
    pt "Better go back."
    $pass_time(1)
    jump sports_center

label basket_charisma_event:
    stop music fadeout 4.0
    show bg at blurTransform

    if(p.cha<=1 and fakeCharisma==False):
        show r basket_girl_1 with dissolve
        "You notice one of the girls looking at you."
        "She makes eye contact from time to time."
        pt "Wow, those uniforms sure are something."
        pt "But I don't think I have enough to win her over."
        pt "Better pretend I didn't see anything."
    elif(p.cha<=2 and fakeCharisma==False):
        show r basket_girl_2 with dissolve
        "One of the girls is looking at with a playful expression."
        pt "Is she messing with me?"
        pt "Well, she's indeed very cute."
        pt "But I don't think I should talk to her yet."
    elif(p.cha>=3  or fakeCharisma==True):
        show r basket_girl_3 with dissolve
        "One of the girls stands alone looking at you."
        pt "It's her again. What is she thinking?"
        "She looks into your eyes."
        pause 1            
        show r basket_girl_4 with dissolve
        pause 0.5            
        show r basket_girl_3 with dissolve
        play music m_sexy
        pt "WOW, SHE JUST FLASHED HER BOOBS!"
        pt "I wasn't expecting that!"
        if(p.cha>=3  or fakeCharisma==True):
            menu:
                pt "Should I go talk to her?"
                "Talk to her":
                    "You go and talk to her"
                    show r basket_girl_talk with dissolve
                    p "Hey."
                    basketgirl "Heyo!"
                    basketgirl "I see you come here from time to time..."
                    basketgirl "Wanna do something fun?"
                    basketgirl "And by fun I mean sex stuff!"

                    menu:   
                        "Ask for sex"  if (p.cha>=3  or fakeCharisma==True):
                            p "Of course!"
                            basketgirl "Yay!"

                            jump r_basket_sex
                        "Never mind":
                            pt "Hm, maybe not right now."
                            basketgirl "Oh, okay!"
                            basketgirl "You know where to find me!"
                            hide r with dissolve
                            "You leave her alone."
                "Leave her alone":
                    pt "No, better leave her alone."
        else:
            pt "Was that really for me?"
            pt "Hm... Maybe it would be too creepy if I went out to her."
            pt "Better do nothing."
        

    scene black with dissolve

    if(timeOfDay=="morning"):
        scene bg gym_day with dissolve
    elif(timeOfDay=="noon"):
        scene bg gym_day with dissolve
    elif(timeOfDay=="evening"):
        scene bg gym_evening with dissolve
    elif(timeOfDay=="night"):
        scene bg gym_night with dissolve

    pt "Oh well, nothing else to do here."
    pt "Better go back."
    $pass_time(1)
    jump sports_center

label park_charisma_event:
    stop music fadeout 4.0
    show bg at blurTransform

    if(p.cha<=1 and fakeCharisma==False):
        show r park_girl_1 with dissolve
        "You notice one of the girls looking at you."
        "She makes eye contact from time to time."
        pt "The girls sure do look good with those leggings."
        pt "But I don't think I have enough to win her over."
        pt "Better pretend I didn't see anything."
    elif(p.cha<=2 and fakeCharisma==False):
        show r park_girl_2 with dissolve
        "One of the girls is looking at with a naughty expression."
        pt "Could she be interested me?"
        pt "Well, she is pretty."
        pt "But I don't think I should talk to her yet."
    elif(p.cha>=3  or fakeCharisma==True):
        show r park_girl_3 with dissolve
        "One of the girls stands alone looking at you."
        pt "It's her again. What is she up to?"
        "She looks into your eyes."
        pause 1            
        show r park_girl_4 with dissolve
        pause 0.5            
        show r park_girl_3 with dissolve
        play music m_sexy
        pt "Is she crazy!? "
        pt "Flashing her boobs in a public place like that!"
        if(p.cha>=3  or fakeCharisma==True):
            menu:
                pt "Should I go talk to her?"
                "Talk to her":
                    "You go and talk to her"
                    show r park_girl_talk with dissolve
                    p "Hey."
                    parkgirl "Hey there friend."
                    parkgirl "I see you looking at my ass whenever you are here..."
                    parkgirl "And from those pants it looks like you have a pretty big dick."
                    parkgirl "Wanna go over that way so we can put it to use?"

                    menu:   
                        "Ask for a deepthroat"  if (p.cha>=3  or fakeCharisma==True):
                            p "Sure."
                            p "How about you suck my dick?"
                            parkgirl "Of course!"

                            jump r_park_blow
                        "Nevermind":
                            pt "Hm, maybe not right now."
                            parkgirl "Oh, okay!"
                            parkgirl "You know where to find me!"
                            hide r with dissolve
                            "You leave her alone."
                "Leave her alone":
                    pt "No, better leave her alone."
        else:
            pt "Was that really for me?"
            pt "Hm... Maybe it would be too creepy if I went out to her."
            pt "Better do nothing."
        

    scene black with dissolve

    if(timeOfDay=="morning"):
        scene bg park_day with dissolve
    elif(timeOfDay=="noon"):
        scene bg park_day with dissolve
    elif(timeOfDay=="evening"):
        scene bg park_evening with dissolve
    elif(timeOfDay=="night"):
        scene bg park_night with dissolve

    pt "Oh well, nothing else to do here."
    pt "Better go back."
    $ pass_time(1)
    jump main_map

label tennis_charisma_event:
    stop music fadeout 4.0
    show bg at blurTransform

    if(p.cha<=1 and fakeCharisma==False):
        show r tennis_girl_2 with dissolve
        "You notice one of the girls looking at you."
        "She makes eye contact from time to time."
        pt "The girls sure do look good with those uniforms."
        pt "But I don't think I have enough to win her over."
        pt "Better pretend I didn't see anything."
    elif(p.cha<=2 and fakeCharisma==False):
        show r tennis_girl_2 with dissolve
        "One of the girls is looking at with a curious expression."
        pt "Could she be interested me?"
        pt "Well, she is pretty."
        pt "But I don't think I should talk to her yet."
    elif(p.cha>=3  or fakeCharisma==True):
        show r tennis_girl_3 with dissolve
        "One of the girls stands alone looking at you."
        pt "It's her again. What is she up to?"
        "She shifts around, adverting her gaze."
        pause 1            
        show r tennis_girl_4 with dissolve
        pause 0.5            
        show r tennis_girl_3 with dissolve
        play music m_sexy
        pt "Is she crazy!? "
        pt "Flashing her panties in a place like this!"
        if(p.cha>=4  or fakeCharisma==True):
            menu:
                pt "Should I go talk to her?"
                "Talk to her":
                    "You go and talk to her"
                    show r tennis_girl_talk with dissolve
                    p "Hey."
                    tennisgirl "H-Hey..."
                    tennisgirl "I saw you looking at our panties all the time..."
                    tennisgirl "A-And maybe you'd wanna go... y'know..."
                    tennisgirl "A bit further?"

                    menu:   
                        "Have Sex"  if (p.cha>=3  or fakeCharisma==True):
                            p "Of course!"
                            tennisgirl "I-I'm glad..."
                            tennisgirl "There's this corner no one goes here..."

                            jump r_tennis_sex
                        "Nevermind":
                            pt "Hm, maybe not right now."
                            tennisgirl "Oh, okay!"
                            tennisgirl "Y-You know where to find me!"
                            hide r with dissolve
                            "You leave her alone."
                "Leave her alone":
                    pt "No, better leave her alone."
        else:
            pt "Was that really for me?"
            pt "Hm... Maybe it would be too creepy if I went out to her."
            pt "Better do nothing."
        

    scene black with dissolve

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

    
    
    pt "Oh well, nothing else to do here."
    pt "Better go back."
    $ pass_time(1)
    jump main_map


####################################################
#                MISC
####################################################


label end_version:
    "Sorry! This content isn't available in this version!"
    "Check out my SubscribeStar for the latest version!"
    jump main_map

label discover_peeping_hole:
    stop music
    pt "Well, since I'm early might as well change."
    "As you enter the lockers, you see an odd scene."
    play music m_funky
    show cut t_peeping_1 with dissolve
    pt "..."
    pt "The fuck is she doing now!?"
    show cut t_peeping_2 with dissolve
    "You come closer, trying to make no sound."
    pt "She might be really focused to not notice me entering."
    pt "She looks so defenseless with her ass out like that..."
    pt "Makes me want to prank her, but I should refrain myself."
    show cut t_peeping_3 with dissolve
    "You come even closer, and see her with her face glued to the wall."
    pt "Let me just appreciate this for a second."
    pause 2
    pt "Ok, that's enough."
    p "So, what's so interesting about this wall?"
    play sound s_thud
    stop music
    scene bg locker_boy
    show bg at blurTransform
    show t uniform c surprised with vpunch
    t "[p.name]!?"
    p "Finally noticed me, huh?"
    play sound s_thud
    play music m_calm_1
    show t scolding with vpunch
    t "What do you think you're doing?"
    p "Me? I was just going to change!"
    p "I want to know what the fuck YOU were doing!"
    show t serious_advert with dissolve
    t "M-me? I wasn't doing anything..."
    p "So you won't mind if I take a look at this wall, right?"
    show t surprised with dissolve
    t "W-wait!"
    show cut locker_hole with dissolve
    "You take a look behind the lockers, near the fire extinguisher."
    p "Oooh, so there's a hole in the wall! That explains it!"
    p "Wait a minute..."
    hide cut with dissolve
    p "This goes to the girl's locker room!?"
    $unlock_achievement("a_locker_hole")
    show t serious_advert with dissolve
    t "Y-yeah, where else would it go..."
    p "So you were spying on the girls again!"
    p "That's why you didn't want me in the locker room on the first day, right?"
    show t angry with dissolve
    t "So what? What are you gonna do now?"
    p "Well, I'm gonna start using it, of course."
    show t smug with dissolve
    t "You're becoming quite a pervert, do you know that?"
    p "Well, since I'm already getting closer to the girls, it would be a waste not to enjoy this, right?"
    p "Besides, I really need to change into my uniform."
    "You start hearing noises from the other side of the wall."
    show t serious with dissolve
    stop music
    t "They're here!"
    play music m_funky
    hide t with dissolve
    "[t.name] squeezes herself by the wall."
    show cut t_peeping_3 with dissolve
    p "Wait, let me take a look too!"
    t "Hey! I might be counting on you, but It's still first come first serve!"
    t "And ooooh boy, do I want to come first!"
    "[t.name] continues to look through the hole"
    p "Pervert teacher!"
    scene bg locker_boy with dissolve
    pt "Well, might as well change, right?"
    pt "It's not like she's looking this way..."
    pt "Heck, next time I need to arrive first!"

    scene black with dissolve
    stop music fadeout 2.0
    "You change into your uniform and go outside."

    $renpy.notify("You can now spy through the hole in the locker room!")
    $found_peeping_hole = True
    $pass_time(1)
    $got_changed = True
    jump hallway

label lockers_peek:
    scene bg locker_boy  with dissolve
    pt "I wonder if there's someone there..."
    pt "One look shouldn't hurt, right?"
    scene black with dissolve
    pause 1
    if(will_jd_cockblock()==True and jd.affection<6):
        pt "Wait..."
        pt "I can't see anything!"
        pt "Did someone cover the other side of the hole!?"
        pt "Damn it- that sucks!"
        pt "Might as well just go and change..."        
        jump hallway


    $ whosInThere = WeightedChoice([
                                ("noone", 0.2),
                                ("ot", 0.16),
                                ("sh", 0.16),
                                ("sp", 0.16),
                                ("pr", 0.16),
                                ("oj", 0.16)
                                ])
    
    
    if(fakeLuck==True):
        $ whosInThere = WeightedChoice([
                                ("ot", 0.2),
                                ("sh", 0.2),
                                ("sp", 0.2),
                                ("pr", 0.2),
                                ("oj", 0.2)
                                ])

    if(jd.affection>=6):
        $ whosInThere = WeightedChoice([
                                ("jd", 0.16),
                                ("ot", 0.16),
                                ("sh", 0.16),
                                ("sp", 0.16),
                                ("pr", 0.16),
                                ("oj", 0.16)
                                ])

    $ girls_with_high_desire = get_girls_with_desire(95)

    if(len(girls_with_high_desire)>=1):
        $ whosInThere = renpy.random.choice(girls_with_high_desire)
        
    if whosInThere == 'ot':
        jump ot_locker_changing
    elif whosInThere == 'sh':
        jump sh_locker_changing
    elif whosInThere == 'sp':
        jump sp_locker_changing
    elif whosInThere == 'pr':
        jump pr_locker_changing
    elif whosInThere == 'oj':
        jump oj_locker_changing
    elif whosInThere == 'jd':
        jump jd_locker_changing
    elif whosInThere == 'noone':
        pt "Hm, I can't see anyone!"

    scene bg locker_boy with dissolve

    if whosInThere == 'noone':
        pt "What a shame..."
    else:
        pt "Wow, that was great!"
        pt "I need to thank that pervert teacher one of those days."

        pt "I'll just change real quick!"
    jump hallway

label showers_peeking:
    if(timeOfDay=="evening"):
        scene black with dissolve
        "As you open the door..."        
        stop music 
        play sound s_thud
        show cut r_shower_creep_1 with vpunch
        pause 2
        showergirl "..."
        $unlock_achievement("a_shower_accident")
        if(p.cha>=2 or fakeCharisma==True):
            play music m_sexy            
            show cut r_shower_creep_3 with dissolve
            showergirl "Hi handsome.  "
            pt "Ow wow, she's gorgeous!"
            pt "And she seems to be interested in me."
            p "Wow, what an amazing body you have here."
            showergirl "It is, isn't it?"
            showergirl "It's just me in the showers right now..."
            showergirl "You're down to fuck?"            
            $ unlock_achievement("a_shower_surprise")
            menu:
                "Yes":
                    p "Lean on that wall right now."
                    showergirl "Fufu, sure thing..."
                    jump r_shower_sex
                "No":
                    p "I better not to, sorry."
                    showergirl "What a shame..."

            
        else:
            play music m_funky
            pt "Fuck."
            play sound s_thud
            show cut r_shower_creep_2 with vpunch
            showergirl "AAAAAAAHHHHHH!!!!"
            play sound s_thud
            scene black with vpunch
            "You close the door and leave."
            pt "Fuck fuck fuck, I need to get out of here."
            pt "This wasn't a good idea at all!"
    else:
        scene bg showers_inside with dissolve
        stop music
        pt "Great, I'm in!"
        pt "There's a shower running."
        pt "Everything working as planned!"

        $ whosInThere = WeightedChoice([
                                        ("petite", 0.5),
                                        ("thicc", 0.5)
                                        ])


        image cut shower_petite = Movie(play="cut shower_petite.webm")
        image cut shower_thicc = Movie(play="cut shower_thicc.webm")

        play music m_sexy
        if(whosInThere=="petite"):
            show cut shower_petite with dissolve
            pt "Hey, she's cute!"
            pt "What a nice, petite body!"
            pt "She's short, but her breasts have just the perfect shape!"
            pt "Her ass is cute too!"
            if(has_pic("pic other_shower_girl_petite") == False):
                pt "If I'm fast I can take a picture with my phone..."
                pt "Should I take a picture?"
                menu:
                    "Yes":
                        $unlock_pic("pic other_shower_girl_petite")
                        play sound s_pic
                        scene black
                        show pic other_shower_girl_petite with pic_flash
                        pause
                        pt "Yes!"
                        pt "I've got a photo of her!"
                        show cut shower_petite with dissolve
                    "No":
                        pt "Better not risk it."
            
        if(whosInThere=="thicc"):
            show cut shower_thicc with dissolve
            pt "WOW!"
            pt "Look at that body!"
            pt "What a nice ass! And great boobs!"
            pt "I can't believe what I'm seeing!"
            if(has_pic("pic other_shower_girl_thicc") == False):
                pt "If I'm fast I can take a picture with my phone..."
                pt "Should I take a picture?"
                menu:
                    "Yes":
                        $unlock_pic("pic other_shower_girl_thicc")
                        play sound s_pic
                        scene black
                        show pic other_shower_girl_thicc with pic_flash
                        pause
                        pt "Yes!"
                        pt "I've got a photo of her!"
                        show cut shower_thicc with dissolve
                    "No":
                        pt "Better not risk it."

        pt "..."
        pt "Dang, I wish I could watch for longer."
        scene black with dissolve
        scene bg showers_inside with dissolve
        $unlock_achievement("a_shower_spy")

        pt "Well, that was great!"
        pt "Now I should get out of here before I get caught!"

    scene black with dissolve
    "You get out of the showers without anyone noticing."
    $ pass_time(1)
    jump sports_center

label unlocking_desire:
    stop music fadeout 4.0
    pt "Hm..."
    pt "I feel..."
    pt "A bit weird..."
    play music m_tense_2
    dv "Seems like you're closer to your objective now."
    pt "Wait... what's that!?"
    show cut dv_tent_1 with dissolve
    dv "You seem to have gotten closer to at least one of your classmates."
    dv "Congratulations."
    p "Wait... the Diviner!?"
    p "What are you doing here?"
    p "How did I even get here!?"
    dv "Do not worry, you're not really here."
    dv "What you see now is just a dream."
    pt "Oh... that would make sense."
    dv "From now on, you will be able to engage in further acts with your classmates."
    dv "Provided you finish their dates first, that is."
    p "Wait- What does that mean?"
    dv "That means that you are now responsible for their {color=#f0f}desire{/color}."
    p "I still don't understand."
    dv "Do not worry, you will do so in time."
    dv "All you need to know is that the time you spent with each girl will be more meaningful from now on."
    dv "Now I shall go, it seems like you're already waking up."
    p "Wait- I still have some quest-"
    stop music
    scene bg room_midnight
    p "-ions..."
    pt "..."
    pt "Seems like I was really asleep then."
    pt "What a weird dream..."
    pt "... whatever, back to sleep."

    scene black with dissolve

    play sound "sound/choice_positive.wav"
    $ unlock_desire = True
    $ has_unlocked_desire = True
    show desire_tutorial_screen with dissolve
    pause
    scene black with dissolve
    return


label unlocking_influence:
    stop music fadeout 4.0
    pt "Hm..."
    pt "I feel..."
    pt "A bit weird..."
    play music m_tense_2
    dv "One of them has fallen for you, I see."
    pt "Wait... why is this happening again?"
    show cut dv_tent_1 with dissolve
    dv "You seem to have gotten even closer to at least one of your classmates."
    dv "Congratulations, again."
    p "Oh, it's you again."
    p "This must be another dream."
    dv "You're half right."
    dv "I'm here to provide assistance from now on."
    p "What do you mean?"
    dv "You might have noticed that a girl's desire will go up and down depending on what you do, right?"
    p "Yeah, I noticed."
    dv "I might be able to influence that from now on."
    dv "To put in simpler words, I can change their desire for you."
    dv "Provided their affection is already maximum, that is."
    dv "Find me in my tent, and I'll show you how."
    p "Oh... okay."
    p "That might be useful."
    dv "It sure will."
    dv "Now I should go."
    p "Wait- I still have some quest-"
    stop music
    scene bg room_midnight
    p "-ions..."
    pt "..."
    pt "I woke up again."
    pt "D-damn it!"
    pt "I should get back to sleep..."

    scene black with dissolve

    play sound "sound/choice_positive.wav"
    $ unlock_influence = True
    $ renpy.notify("You can now change the girls desire at the Diviner!")
    return

label content_warning:

    $ persistent.content_filter_warning = True
    scene black with dissolve
    show filter_tutorial_screen with dissolve

    $ renpy.pause(2.0, hard=True)
    pause

    hide filter_tutorial_screen with dissolve

    return