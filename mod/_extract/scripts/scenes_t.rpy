
label t_locker_handjob:

    $ start_replay()

    
    image cut t_handjob_1 = Movie(play="cut t_handjob_1.webm")
    image cut t_handjob_2 = Movie(play="cut t_handjob_2.webm")


    window hide
    show cut t_handjob_1 with dissolve
    show cut t_handjob_2 with dissolve
    pause
    show cut t_handjob_3 with cum1
    show cut t_handjob_3 with cum2
    show cut t_handjob_3 with cum3
    pause
    window hide
    $ renpy.end_replay()
    $ unlock_scene("t_locker_handjob")    
    $increase_affection("t",1)
    jump main_map

label t_office_handjob:

    $ start_replay()
    $ has_seen = has_seen_scene("t_office_handjob")
    scene black with dissolve
    $ playIfNotPlaying(m_sexy)
    
    image cut t_office_handjob_1 = Movie(play="cut t_office_handjob_1.webm")
    image cut t_office_handjob_2 = Movie(play="cut t_office_handjob_2.webm")
    image cut t_office_handjob_3 = Movie(play="cut t_office_handjob_3.webm")
    image cut t_office_handjob_4 = Movie(play="cut t_office_handjob_4.webm")
    "[t.name] takes off your pants."
    show cut t_office_handjob_1 with dissolve
    if(has_seen==False):
        t "Fufu, that's actually a pretty nice cock you've got there."
        t "Can't say I'm not surprised."
    else:
        t "Fufu- There's your nice cock."
    t "I'll start moving now..."
    p "W-wait!"
    p "Take out your boobs too!"
    show cut t_office_handjob_2 with dissolve
    t "What do you have with my boobs that you want to see them that much?"
    t "You've seen them already right? Or am I just that irresistible?"
    p "T-that feels good!"
    show cut t_office_handjob_3 with dissolve
    t "It does, doesn't it? I still know how to do this stuff."
    if(has_seen==False):
        t "Even though I haven't been with a guy in ages."
    else:
        t "Even though you're the only guy I've been with in ages."
    t "Fufu, you're getting redder by the second."
    t "How does my hand feel?"
    p "It feels amazi-"
    show cut t_office_handjob_4 with dissolve
    t "I'm sorry, what were you saying?"
    p "T-this feels amazing!"
    t "I'm sure it does."
    t "So... you're about to cum already?"
    p "I'm... I'm almost there!"
    t "Don't hold back! Let me see you cumming!"
    p "I'm-"
    show cut t_office_handjob_5 with cum1
    show cut t_office_handjob_5 with cum2
    show cut t_office_handjob_5 with cum3
    p "Oooh... I came..."
    p "W-what's with that smug face...?"
    t "You thought I would let you cum on my face, didn't you?"
    p "I- I mean..."
    t "Fufu, you're still just a boy after all."
    t "That's all you get for now."
    t "Did you like your reward?"
    p "Y-yes."
    t "Good."
    t "Now help me clean this mess, there should be some tissues on the table."
    scene black with dissolve
    "You help [t.name] to clean it up."
    scene bg office_night with dissolve
    show bg at blurTransform
    show t uniform c smug with dissolve
    t "And that takes care of that!"
    t "You can go now, I still have some work to do."
    scene black with dissolve
    "Still a bit dizzy from the orgasm, you leave the office."
    pt "T-that pervert teacher..."
    pt "Sure knows how to give a handjob!"
    $ renpy.end_replay()
    if(t.affection<6): 
        $ unlock_scene("t_office_handjob")
        $ increase_affection("t",1)
    $ pass_time(1)
    jump front_gate

label t_office_blowjob:
    $ start_replay()
    $ has_seen = has_seen_scene("t_office_blowjob")
    scene black with dissolve
    $ playIfNotPlaying(m_sexy)
    
    image cut t_blowjob_1 = Movie(play="cut t_blowjob_1.webm")
    image cut t_blowjob_2 = Movie(play="cut t_blowjob_2.webm")
    image cut t_blowjob_3 = Movie(play="cut t_blowjob_3.webm")
    image cut t_blowjob_4 = Movie(play="cut t_blowjob_4.webm")
    "You remove your pants."
    show cut t_blowjob_1 with dissolve
    if(has_seen==False):
        t "Fufu, you do indeed have a nice cock."
    else:
        t "Fufu, there's that nice cock again."
    t "A pervert brat like you shouldn't be allowed to have this."
    p "Well, what you're gonna do abou-"
    show cut t_blowjob_2 with dissolve
    "She suddenly starts sucking."
    pt "Fuck! She caught me by surprise!"
    t "*Shllp*... Mmmmm..."
    t "It... *shllp* thasthes ghood thoo..."
    pt "It feels so soft and warm..."
    pt "And the way she moves her tongue... it's a different sensation each time!"
    p "Fuck, this feels good!"
    t "Fhhu Fhhuu... *shllp* *shllp*"
    t "*shllp* I've jhust ghot shtarted..."
    "She takes off her glasses and starts going deeper."
    show cut t_blowjob_3 with dissolve
    t "*shllp*... *gulp*..."
    pt "Fuck! She's got me all the way in!"
    pt "Her throat... feels too good!"
    t "*shllp* Mhm... *shllp*"
    pt "And the lewd sound she makes..."
    pt "I won't be able to last long!"
    show cut t_blowjob_4 with dissolve
    t "*shllp* *shllp* *shllp* *shllp*"
    pt "Fuck! She's going too fast!"
    pt "If she keeps this up... I might..."
    t "*shllp* mmHhhmmm.... *shllp* *shllp*"
    pt "I-I'm gonna cum!"
    show cut t_blowjob_5 with cum1
    show cut t_blowjob_5 with cum2
    show cut t_blowjob_5 with cum3
    t "*shllp* Mhhmm?"
    pt "Fuck... I came in her mouth..."
    t "*shhhhhhllp*"
    pt "She's sucking everything!"
    show cut t_blowjob_6 with dissolve
    t "Yhou khnow..."
    show cut t_blowjob_7 with dissolve
    t "*gulp*"
    if(has_seen==False):
        t "You know... If you're gonna cum like that you gotta at least tell me first."
        t "Not every girl will be able to handle all this cum by surprise."
        p "Uh... I'm sorry..."
    else:
        t "You know... I kinda get it last time, but-"
        t "You gotta start saying when you're about to cum, you know?"
        t "I almost choked down here."
        p "Uh... I'm sorry..."
    show cut t_blowjob_8 with dissolve
    t "No, you're not."
    t "Look at how much you came..."
    t "Fufu, you really can't handle my skills."

    scene black with dissolve
    "You help [t.name] to clean it up."
    scene bg office_night with dissolve
    show bg at blurTransform
    show t uniform c smug with dissolve
    t "Fufu, you get really cute when you cum, did you know that?"
    p "Well, I-"
    show t sexy with dissolve
    t "No need to answer it."
    show t serious with dissolve
    t "You can go now, I actually need to work tonight still."
    scene black with dissolve
    "You leave [t.name]'s office."
    pt "Fuck... she sucks too well!"
    pt "I should've last a bit more..."

    $ renpy.end_replay()
    if(t.affection<6):     
        $ unlock_scene("t_office_blowjob")
        $increase_affection("t",1)
    $pass_time(1)
    jump front_gate

label t_office_titjob:
    $start_replay()    
    $ has_seen = has_seen_scene("t_office_titjob")
    scene black with dissolve
    $playIfNotPlaying(m_sexy)
    "You lay on the floor."
    "[t.name] unbuttons her shirt and lays in between your legs."
    
    image cut t_office_titjob_1 = Movie(play="cut t_office_titjob_1.webm")
    image cut t_office_titjob_2 = Movie(play="cut t_office_titjob_2.webm")
    image cut t_office_titjob_3 = Movie(play="cut t_office_titjob_3.webm")
    image cut t_office_titjob_4 = Movie(play="cut t_office_titjob_4.webm")
    show cut t_office_titjob_1 with dissolve
    t "You know what, I think I deserve this."
    pt "Her breasts! She's squeezing my cock between them!"
    if(has_seen==True):
        pt "I'm always amazed by her breasts."
        pt "She really knows how to use them."
    t "I mean... you deserve this, that is."
    t "How do my boobs feel?"
    t "They're quite soft, aren't they?"
    "The softness of her breasts combined with the slight squeeze makes you go hard instantly."
    p "Y-yeah..."
    t "I'm gonna start moving now, brace yourself."
    t "It would be a shame if you came too early."
    show cut t_office_titjob_2 with dissolve
    "She starts moving her breasts."
    pt "This feels amazing!"
    t "Fufu, I can feel you getting harder and harder."
    t "Aren't my boobs the best?"
    t "Fufu, no need to answer, I can see it in your face."
    t "Don't you dare to cum yet..."
    p "I'm not gonna c- "
    show cut t_office_titjob_3 with dissolve
    t "*slurpp*"
    pt "Fuck, she's started sucking too!"
    t "*shlrp* Mmhmmm..."
    pt "The feeling of being in her mouth, plus her breasts on my shaft..."
    pt "Fuck, I can't give in!"
    t "Oohpp... Yoush gonnha?"
    show cut t_office_titjob_4 with dissolve
    "She suddenly starts moving really fast."
    pt "Fuck!"
    t "You're gonna to cum, right?"
    t "I can tell by how much precum you were letting out..."
    t "See, your dick is all lubed up!"
    t "All with my saliva and your precum..."
    t "That's quite hot isn't it?"
    pt "I can't take it anymore..."
    p "[t.name]... I'm gonna cum!"
    t "Do it! Do it now! Spray it all over!"
    show cut t_office_titjob_5 with cum1
    show cut t_office_titjob_5 with cum2
    show cut t_office_titjob_6 with cum3
    p "Oooohhh..."
    t "Fufu, you came all over my face..."
    t "Do you like that? Cumming all over me?"
    p "Y-yeah..."
    t "Good. Because..."
    t "I..."
    t "Like..."
    t "That..."
    t "Too... [heartEmoji]"

    scene black with dissolve
    "You recover from your orgasm and help [t.name] to clean up."
    scene bg office_night with dissolve
    show bg at blurTransform
    show t uniform c smug with dissolve
    t "Fufu, wasn't that fun?"
    p "Y-yeah!"
    show t crossarms with dissolve
    t "Much better than talking about some unimportant nonsense anyway..."
    show t serious with dissolve
    t "You can go now, I actually need to work tonight still."
    scene black with dissolve
    "You leave [t.name]'s office."
    pt "Fuck... that was straight up amazing!"
    pt "Her breasts... all over my cock!"
    pt "And her face all covered in my cum!"
    pt "That pervert... is amazing!"

    $ renpy.end_replay()    
    if(t.affection<6):    
        $ unlock_scene("t_office_titjob") 
        $increase_affection("t",1)
    $pass_time(1)
    jump front_gate

label t_office_sex:
    $start_replay()
    
    $ has_seen = has_seen_scene("t_office_sex")
    scene black with dissolve
    $playIfNotPlaying(m_sexy)

    "[t.name] shifts her clothes and sits on top of you."
    
    image cut t_office_cowgirl_1 = Movie(play="cut t_office_cowgirl_1.webm")
    image cut t_office_cowgirl_2 = Movie(play="cut t_office_cowgirl_2.webm")
    image cut t_office_cowgirl_3 = Movie(play="cut t_office_cowgirl_3.webm")
    image cut t_office_cowgirl_4 = Movie(play="cut t_office_cowgirl_4.webm")
    image cut t_office_cowgirl_5 = Movie(play="cut t_office_cowgirl_5.webm")
    image cut t_office_cowgirl_6 = Movie(play="cut t_office_cowgirl_6.webm")
    image cut t_office_cowgirl_7 = Movie(play="cut t_office_cowgirl_7.webm")
    image cut t_office_cowgirl_8 = Movie(play="cut t_office_cowgirl_8.webm")
    image cut t_office_cowgirl_10 = Movie(play="cut t_office_cowgirl_10.webm")

    show cut t_office_cowgirl_1 with dissolve
    t "Now, you stay there still until I'm satisfied."
    pt "Fuck, she's basically naked!"
    pt "Her breasts are out in the open, and I can feel her butt pressing against my dick."
    pt "A-and her pussy!"
    t "Fufu, are you enjoying the view?"
    t "I have a pretty impressive body, don't I?"
    if(has_seen==False):
        t "I'm sure you've been dreaming about a moment like this."
        t "So I'm gonna enjoy this as much as I can."
    else:
        t "You got the best of me last time..."
        t "But tonight it's gonna be different!"
        t "So I'm gonna enjoy this as much as I can."
    pause 3
    pt "Is she gonna just stay there?"
    pt "I-I... I wanna put it in!"
    "You start moving-"
    play sound s_thud
    show cut t_office_cowgirl_1 with vpunch
    t "Nuh-uh!"
    t "You aren't allowed to move."
    t "If you were, this wouldn't be a punishment, would it?"
    t "I'm not gonna give you what you want, [p.name]."
    p "Hey, cut it out!"
    play sound s_thud
    show cut t_office_cowgirl_1 with vpunch
    "You try to struggle, but she puts her entire weight into you."
    t "As I said, no moving!"
    t "You're not allowed!"
    pt "Fuck!"
    pt "This is ridiculous!"
    pt "She's still way lighter and weaker than me though."
    pt "If I really want I can overpower her and fuck her right now."
    pt "But I'm still interested to see how far this goes."
    pt "What should I do?"

    if(persistent.content_femdom == False):
        $renpy.notify("An option has been filtered due to content settings.")
    menu:
        "Overpower her":
            jump t_office_sex_alt
        "Stay still" if persistent.content_femdom :
            pt "..."
    t "So you CAN follow orders after all, huh?"
    t "That's a first."
    t "I can stay like this for hours..."
    t "But I can feel your cock getting hotter and hotter down there."
    t "You're already throbbing."
    t "I wonder if just looking at me is enough to make you cum."
    p "D-don't be ridiculous!"
    t "Oh, look who's learning to talk back."
    t "So what? Do you want me to do anything else?"
    t "Isn't this good enough for the likes of you?"
    pt "Fuck her!"
    pt "I wanna put it in!"
    t "Oh, I can see it just from your face."
    t "But I still need to hear it."
    "Her tone gets more dominant."
    t "Say it."
    pt "She's just toying with me!"
    menu:
        "Overpower her":
            jump t_office_sex_alt
        "Say it":
            p "I-I wanna put it in."
    t "What's that? I didn't hear it."
    p "I wanna put it in!"
    t "Oh, so that's what you want!"
    t "You'll need to say it properly then."
    p "I-"
    t "Beg for it."
    pt "Fuck. I don't know if this turns me on or off."
    menu:
        "Overpower her":
            jump t_office_sex_alt
        "Beg for it":
            p "Please let me put it in."
    t "Please who?"
    pt "Fuck her."
    p "Please, let me put it in, [t.name]."
    t "With pleasure."
    play sound s_thud
    show cut t_office_cowgirl_2 with vpunch
    "Without warning, she bounces on top of you and slides your cock inside her."
    p "Fuck!"
    pt "Fuck, I'm inside her!"
    pt "The sudden rush of sensations almost made me cum then and there!"
    t "Fufu, you look so defenseless..."
    pt "Her pussy feels so good!"
    pt "It's warm, wet, and surprisingly tight!"
    pt "If I let myself go I might cum at any moment!"
    t "Are you happy with my pussy?"
    t "Honestly, I expected you to have came already."
    t "You're impressing me, kid."
    t "Not that it matters, anyway."
    t "Do you want me to start moving?"
    "You nod."
    t "Fufu, of course you do."
    t "Say it then."
    pt "This is starting to get old..."
    pt "But still arousing in a weird way?"
    menu:
        "Overpower her":
            jump t_office_sex_alt
        "Ask her to move":
            p "Please, [t.name], I want you to start moving."
    t "That's what I want to hear."
    t "Here, I'll begin."
    show cut t_office_cowgirl_3 with dissolve
    pt "Fuck, this feels too good!"
    pt "She's moving slowly, but feels like I'm popping in and out!"
    pt "This feels too good!"
    t "Mhmm... do you like that?"
    t "Fufu, of course you like it, it's my pussy after all!"
    t "The thing you've been lusting over for quite some time..."
    t "I feel pretty great, don't I?"
    t "Ahh... I love how your head rubs against my clit!"
    show cut t_office_cowgirl_4 with dissolve
    "She continues moving slowly, with the tip going in and out."
    pt "Her pussy looks so good with her legs spread like that!"
    pt "And the way her boobs softly bounce with each movement..."
    t "Umm... I gotta say..."
    t "Aahh..."
    t "Your cock feels pretty great too..."
    t "I-I'l start moving a bit faster..."
    t "But that's for me, not for you!"
    show cut t_office_cowgirl_5 with dissolve
    "She starts moving faster."
    t "Mhhmm...."
    pt "She's starting to moan already."
    pt "The increased speed is only making me harder."
    pt "And the way her boobs bounce around... this is so hot!"
    t "Aaah... Your cock... shouldn't feel this good..."
    t "Ahhh... Fuck..."
    show cut t_office_cowgirl_6 with dissolve
    pt "She's sweating and moaning pretty loud already."
    pt "Holy fuck, she's hot."
    pt "And her pussy feels amazing!"
    pt "I really want to go faster, but-"
    t "Fuck it! You know what!?"
    t "I don't care anymore!"
    p "Hm... [t.name]?"
    show cut t_office_cowgirl_7 with dissolve
    "She suddenly increases the speed."
    p "Ah... wait... fuck!"
    "The unexpected change of speed instantly brings you closer to the edge."
    t "Oooohh..! That's what I'm talking about!"
    t "Aaah... this big cock... all the way inside me!"
    t "T-this... Mmmhhmmm.. T-this is heaven!"
    pt "Fuck! Her wet pussy is swallowing me whole!"
    pt "I'm going all the way into the deepest parts of her!"
    pt "I- I might cum at any time!"
    p "[t.name], I-"
    show cut t_office_cowgirl_8 with dissolve
    t "No!"
    t "Ahh... You need to hold it a little longer..."
    t "Mmhhhmm, this feels too good!"
    t "I want us to cum together!"
    t "So... Aahh... You aren't allowed... Until I say so!"
    t "Fuck!"
    show cut t_office_cowgirl_7 with dissolve
    p "[t.name], I'm almost..."
    t "Just a bit more!"
    t "I'm almost there too!"
    t "Aaah.... Umm.. Aaaahhh!"
    t "Your cock... is too perfect..."
    t "Makes me want to ride it forever!"
    t "Hhhhmmmmmmmmm!"
    t "N-Now! Cum now!"
    t "Cum with me!!"
    show cut t_office_cowgirl_9 with cum1
    show cut t_office_cowgirl_9 with cum2
    show cut t_office_cowgirl_9 with cum3
    t "aaaaaAAAAAAAAAAHHHHHhhhhh!"
    pt "Fuuck!"
    t "Aaaahhh!"
    pt "She's twitching with my cock in her deepest parts."
    t "F-fuck...."
    show cut t_office_cowgirl_10 with dissolve
    "She slides out of your cock and sits on top of it."
    t "Fuck... this was intense..."
    p "It was amazing!"
    t "Shut up...! T-this was supposed to be punishment for you!"
    t "B-but I wasn't able to contain myself..."
    if(has_seen==True):
        t "... again..."
    t "Why do you have such a nice cock, anyways!?"
    t "Fuck... no matter..."
    t "Ooof, I can feel the cum deep inside me still..."
    scene black with dissolve
    "You clean yourselves up and get dressed again."
    $ renpy.end_replay()
    if(t.affection<6):
        "[t.name] stays silent."   
        $ unlock_scene("t_office_sex")    
        $increase_affection("t",1)
        $pass_time(1)
        jump t_claim_conclusion
    pt "Fuck, that was good!"    
    $pass_time(1)
    jump front_gate

label t_office_sex_alt:
    image cut t_office_table_1 = Movie(play="cut t_office_table_1.webm")
    image cut t_office_table_2 = Movie(play="cut t_office_table_2.webm")
    image cut t_office_table_3 = Movie(play="cut t_office_table_3.webm")
    image cut t_office_table_4 = Movie(play="cut t_office_table_4.webm")
    image cut t_office_table_5 = Movie(play="cut t_office_table_5.webm")
    image cut t_office_table_6 = Movie(play="cut t_office_table_6.webm")
    image cut t_office_table_8 = Movie(play="cut t_office_table_8.webm")
    p "I don't need to take this anymore!"
    play sound s_thud
    scene black with vpunch
    t "W-wait, what are you doing!?"
    "You pick [t.name] up and throw her into an empty table."
    pt "Time to fuck her!"    
    play sound s_thud
    show cut t_office_table_1 with vpunch
    "You lay her down and start moving."
    t "Aaaah...!"
    t "W-wait, you weren't... uhmm... supposed to do that!"
    t "T-this was supposed to be punishment! You can't take control like that!"
    show cut t_office_table_2 with dissolve
    pt "Fuck, [t.name]'s pussy feel too good!"
    pt "And she's already so wet!"
    t "H-hey! A-are you even listening!?"
    t "Y-you... Mhhmm... Shouldn't be doing this..."
    show cut t_office_table_3 with dissolve
    "You pick up the pace."
    t "Fuck... Your cock... shouldn't be this good..."
    pt "Yeah, she's definitely enjoying this."
    pt "All that dom talk is gone now."
    t "Hmmm... Aaah..."
    show cut t_office_table_4 with dissolve
    pt "[t.name]'s body is amazing!"
    pt "The way her boobs move when I thrust... is so erotic!"
    t "Mmh... your cock feels amazing!"
    t "G-go faster! I want to feel you more!"
    show cut t_office_table_3 with dissolve
    p "Oh, so you're the one asking right now?"
    t "P-please... fuck me more! Fuck me hard!"
    t "I want to feel your cum deep inside me!"
    show cut t_office_table_5 with dissolve
    pt "Fuck, I can't control myself anymore!"
    t "Aaah... Y-yes! Fuck me hard!"
    t "Oooohh, this feels too good!"
    t "K-keep going! Aaaah... Mhhhmm..."
    show cut t_office_table_6 with dissolve
    pt "Her pussy is getting tighter and tighter!"
    pt "I'm at my limit!"
    t "I-I'm gonna cum! Cum with me!"    
    show cut t_office_table_7 with cum1
    show cut t_office_table_7 with cum2
    show cut t_office_table_7 with cum3
    t "aaaaAAAAAAAAAaaahhhhh!"
    t "Uuuhhhf... Mmmhm... "
    t "Mmh... t-this... was great..."
    show cut t_office_table_8 with dissolve
    "Cum overflows as you pull out."
    t "You came too much..."
    t "Aah... I can feel it inside me!"    
    scene black with dissolve
    "You clean yourselves up and get dressed again."

    $ renpy.end_replay()
    if(t.affection<6):
        "[t.name] stays silent."   
        $ unlock_scene("t_office_sex")    
        $increase_affection("t",1)
        $pass_time(1)
        jump t_claim_conclusion
    pt "Fuck, that was good!"    
    $pass_time(1)
    jump front_gate

label t_showers_voyeur:
    $ start_replay()
    $ has_seen = has_seen_scene("t_showers_voyeur")
    $ playIfNotPlaying(m_calm_2)
    scene bg showers_evening with dissolve
    "You take a walk near the woman's showers."
    pt "There doesn't seem to be a lot of people around."
    pt "Maybe I can take a peek-"
    stop music
    t "Look at what we have here."
    pt "Wait-  Is that [t.name]'s voice?"
    play music m_funky
    show cut t_showers_prep with dissolve
    if(has_seen==False):
        t "A pervert near the woman's showers."
        t "I wonder what he could be doing?"
        pt "It really is her!"
        p "Sssssh-! People might hear you!"
        t "Fufu, don't worry, there's hardly anyone here at this time."
        pt "It's amusing seeing [t.name] dressed casually like that."
        pt "She's always in teacher outfit during the week."
        pt "I wonder what she's doing here today..."
        scene bg showers_evening at blurTransform with dissolve
        p "So- What are {i}you{/i} doing here?"
        show t casual c smug with dissolve
        t "Same thing as you, you pervert."
        p "And that would be..."
        show t angry with dissolve
        t "Spying on some hot showering ladies, of course!"
        t "Isn't that what you were trying to do?"
        p "I-I mean- I could be doing {i}something{/i} else!"
        show t neutral with dissolve
        t "As if. I can see the pervertness in your eyes."
        t "There's no use trying to lie to me."
        pt "Damn-"
        pt "Seems like she knows me a bit too well."
        show t smug with dissolve
        t "So..."
        t "Wanna try and take a peek?"
        pt "Oh- I wasn't expecting that-"
        p "Yeah-"
        p "But why are you even asking me this?"
        show t neutral with dissolve
        t "We perverts need to help each other, don't you agree?"
        show t sexy with dissolve
        t "Besides- It's kinda hotter this way."
        show t serious with dissolve
        t "I'll go in first to see if it's clear."
        hide t with dissolve
        "[t.name] enters the shower room."
        pt "Oh yeah- She's a girl too."
        pt "She can just enter the showers without looking suspicious."
        pt "Huh, I kinda envy that-"
        show t casual c smug with dissolve
        t "It's all clear. Come in."
        scene black with dissolve
        "You enter the showers."
    else:
        t "Look who's back at it again."
        p "[t.name]!"
        t "Trying to sneak into the showers again?"
        p "Well..."
        p "Yeah."
        p "And you?"
        t "Same thing."
        t "Wanna go together again?"
        p "Of course."
        t "Great."        
        t "I'll go in first to see if it's clear."
        scene black with dissolve
        "After [t.name] checks it out, you both enter the showers."
    

    image cut r_showers_voyeur = Movie(play="cut r_showers_voyeur.webm")

    play music m_shower
    scene bg showers_inside with dissolve
    "There's a shower running."
    show t casual c neutral at rightish with dissolve
    "[t.name] starts whispering."
    t "[whisper] There's only one stall taken..."
    show t sexy with dissolve
    t "[whisper] It's the perfect setup for some peeking!"
    pt "Damn-"
    pt "[t.name] was right, this stuff is hotter with company."
    show t neutral with dissolve
    t "[whisper] I'll take this side, you take the other one."
    scene black with dissolve
    show cut t_showers_01 with dissolve
    "She crouches under the stall's door."
    pt "She's doing this so naturally..."
    pt "I guess this isn't the first time she's doing this."
    scene black with dissolve
    "You crouch by the stall's door."
    show cut t_showers_02 with dissolve
    t "[whisper] You're in luck today."
    p "[whisper] What do you mean?"
    t "[whisper] Just take a look."
    scene black with dissolve
    "You turn you gaze to the showering girl."
    show cut r_showers_voyeur with dissolve
    pt "Wow!"
    pt "She's really hot!"
    t "[whisper] Pretty hot, isn't it?"
    t "[whisper] Her breasts are huge!"
    p "[whisper] Yeah-"
    p "[whisper] Look at that ass!"
    t "[whisper] Amazing- right?"
    t "[whisper] And her pussy..."
    t "[whisper] I wish I could squeeze my face between her thighs..."
    "You and [t.name] are in the same wavelength."
    pt "Damn- I can't avoid getting a boner."
    pt "Is [t.name] getting wet as well?"
    pt "Either way-"
    stop music
    play sound s_close_shower
    show cut t_showers_03 with vpunch
    t "...!"
    play music m_funky
    pt "Fuck, she's getting out of the shower!" with vpunch
    t "H-here!" with vpunch
    scene black with dissolve
    "[t.name] points to an empty shower stall."
    "You two hurry and hide there."
    show cut t_showers_04 with dissolve
    t "[whisper] F-Fuck!"
    t "[whisper] We almost got caught!"
    p "[whisper] Do you think she noticed us?"
    t "[whisper]I don't think so... She would have probably screamed if she did."
    p "[whisper] Why do you think that?"
    t "[whisper] Well- there was this one time-"
    t "[whisper] I mean- It's none of your business!" with vpunch
    scene black with dissolve
    "You hear wet steps slowly getting away from you."
    "..."
    t "[whisper] Seems like she's gone..."
    show cut t_showers_05 with dissolve
    t "That was pretty hot, wasn't it?"
    p "Fuck yea."
    t "Fufu, that's nice."
    $ unlock_scene("t_showers_voyeur")
    $ unlock_achievement("a_t_showers_voyeur")

    if(t.affection>=6):
        play music m_sexy
        t "So..."
        t "Wanna do something about that boner?"
        pt "So she noticed..."
        menu:
            "Have Sex":
                p "I guess that wouldn't hurt."
                t "Fufu..."
                t "Let's do it then."
                jump t_shower_sex
            "Decline":
                p "Y'know..."
                p "I don't think so."
                p "It's kinda risky doing it in the showers."
                t "Hmpf, boring."
                t "Let's get going then."
                scene black with dissolve
                "You and [t.name] leave the showers and go each on their own way."
                $ pass_time(1)
                jump sports_center
    else:
        t "Anyway- Let's get out of here before someone else comes in."
        scene black with dissolve
        "You and [t.name] leave the showers and go each on their own way."
        pt "Damn-"
        pt "She really is a huge pervert, isn't she?"
        pt "At least she's willing to bring me along."
        pt "That was really hot."

    
    $ pass_time(1)
    jump sports_center

label t_shower_sex:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)

    image cut t_showers_11 = Movie(play="cut t_showers_11.webm")
    image cut t_showers_12 = Movie(play="cut t_showers_12.webm")
    image cut t_showers_13 = Movie(play="cut t_showers_13.webm")
    scene black with dissolve
    t "Doing it in the shower is always {i}fun..."
    play sound s_clothes
    show cut t_showers_06 with dissolve
    "[t.name] starts taking off her clothes."
    t "Take it all off- We don't want them to get wet."
    p "O-Okay..."
    play sound s_clothes
    show cut t_showers_07 with dissolve
    "You also start undressing."
    pt "Damn-"
    pt "Sometimes I forget how hot [t.name] is."
    pt "Her body is just amazing!"
    play sound s_clothes
    show cut t_showers_08 with dissolve
    pt "And to be able to casually see her undress like that..."
    pt "We are getting closer bit by bit, huh?"
    pt "Guess that's what happens when two perverts hit off..."
    play sound s_clothes
    show cut t_showers_09 with dissolve
    pt "[t.name]'s breasts..."
    pt "I don't think I'll ever get tired of seeing them."
    pt "Such a perfect, round shape..."
    play sound s_clothes
    show cut t_showers_10 with dissolve
    t "Done."
    t "Ready for some nice shower sex?"
    p "I was born ready."
    t "Fufu~ That's the spirit."
    scene black with dissolve
    "Now naked, you two turn on the shower."
    t "That's gonna drown out the noise..."
    t "Wait- What are you doing!?"
    show cut t_showers_11 with vpunch
    "You jump on [t.name], fucking her from behind."
    t "F-Fuck!"
    t "Y-You- Mmhhm... So hard- S-So sudden!"
    pt "Her pussy accepted me with no resistance..."
    pt "She must have been wet all this time!"
    t "Mmmhm... Y-yes..."
    t "F-Fuck- T-That's good!"
    show cut t_showers_12 with dissolve
    t "Mmmhmm- Y-Your cock-!"
    t "It's so big~"
    t "I-It's... Mmmhm... It's filling me up!"
    "The lewd sounds of your fucking echo through the shower room."
    t "Oooh- Mmmmhm... Y-Yes~"
    show cut t_showers_13 with dissolve
    "You fuck her hard, while pressing from behind."
    pt "[t.name]'s pussy..."
    pt "It keeps tightening every time I thurst..."
    pt "And it's so wet!"
    pt "Fuck, her pussy feels too good!"
    show cut t_showers_12 with dissolve
    t "Mmmhmm-"
    t "[p.name]'s cock... is the best!"
    t "F-fuck!"
    t "That- If you keep fucking me like that-"
    t "I-I'm gonna cum!"
    "Hearing that, you start thrusting deeper."
    t "OoooOooh- T-This is it!"
    t "It feels so goooooood~"
    pt "F-Fuck- I'm about to go!"
    menu:
        "Cum Inside":
            show cut t_showers_16 with cum1
            show cut t_showers_16 with cum2
            show cut t_showers_16 with cum3
            t "Mmmmmhmm- AaaaAAAAAaaaAAAhhhh~!"
            "Her pussy spasms, as she lets out a loud moan."
            t "Uhff... Aah..."
            t "T-That-"
            t "That was really, {i}really{/i} good."
            t "And your cum..."
            t "It's all over my insides..."
        "Cum Outside":
            show cut t_showers_14 with cum1
            show cut t_showers_14 with cum2
            show cut t_showers_15 with cum3            
            t "Mmmmmhmm- AaaaAAAAAaaaAAAhhhh~!"
            "She lets out a loud moan."
            t "Uhff... Aah..."
            t "T-That-"
            t "That was really, {i}really{/i} good."
            t "You came all over me..."
            t "That-"
            t "That's really hot..."

    scene black with dissolve
    "After making sure no one else is there, you two exit the showers."
    show cut t_showers_prep with dissolve
    t "Fufu~ That was really good."
    t "Let's try this again sometime, ok?"
    scene black with dissolve
    "You and [t.name] end up going your separate ways."
    "You return to the sports center."

    
    $ renpy.end_replay()
    $ unlock_scene("t_showers_sex")
    $ unlock_achievement("a_t_showers_sex")
    $ pass_time(1)
    jump sports_center

label t_beach_voyeur:
    $ start_replay()
    
    $ has_seen = has_seen_scene("t_beach_voyeur")

    stop music fadeout 4.0
    scene black with dissolve
    if(has_seen==False):
        "You walk towards the beach."
        pt "I wonder what I'll find there today-"
        pt "Wait..."
        show cut t_beach_prep_1 with dissolve
        pt "There's someone between the bushes..."
        play music m_funky
        pt "Is that [t.name]!?"
        pt "What is she doing here?"
    else:
        "You walk around the beach."
        pt "I wonder if she's here today-"
        pt "Wait..."
        show cut t_beach_prep_1 with dissolve
        pt "... is that her?"
        play music m_funky
        pt "Yes it is!"
        pt "She's taking pictures again!"
    show cut t_beach_prep_2 with dissolve
    "You pass through the bushes to get closer."    
    if(has_seen==False):
        pt "Is that a camera that she's holding?"
        pt "Could she be taking pictures of the girls in the beach!?" with vpunch
        pt "Damn-"
        pt "She's such a pervert."
    "As you get closer to her..."
    show cut t_beach_prep_3 with vpunch
    t "Who's there!?"
    show cut t_beach_prep_4 with dissolve
    t "Oh- It's just you."
    pt "Ouch."
    p "Hey [t.name]."
    if(has_seen==False):
        p "What are you doing here?"
        t "What do you think?"
        p "I don't know- Maybe taking pictures of the girls in the beach?"
        show cut t_beach_prep_5 with dissolve
        t "Exactly."
        pt "Of course."
        pt "She's such a giant pervert..."
        p "You know this isn't exactly... right, right?"
        show cut t_beach_prep_3 with vpunch
        t "Pft, you're not one to talk!"
        t "I bet your phone must be full of pictures of random girls too."
        pt "She..."
        pt "She's not wrong..."
    else:
        p "Taking pictures of random girls again, I see?"
        show cut t_beach_prep_5 with dissolve
        t "Fufu, you know me well."
    show cut t_beach_prep_5 with dissolve
    t "By the way..."
    play music m_sexy
    t "Wanna see?"
    p "W-What?"
    t "The pictures I've taken."
    t "Wanna see them?"
    t "I've got some pretty hot ones today."
    p "Oh- Well..."
    p "Sure, why not?"
    scene black with dissolve
    "She hands you her camera."
    "You take a look through the gallery."
    show cut r_beach_photo_1 with dissolve
    p "Wow, what a nice ass."
    t "It is, isn't it?"
    t "That red bikini was so hot..."
    t "Shame I've only got her lying down."
    show cut r_beach_photo_2 with dissolve
    t "This one was pretty good too."
    p "That swimsuit really does some work..."
    p "She's got a pretty nice ass too."
    t "Check the other one then."
    show cut r_beach_photo_3 with dissolve
    p "Damn-"
    p "Okay, now {i}that{/i} is an ass!"
    t "Fufu, you like it, don't you?"
    p "Yeah, of course."
    show cut r_beach_photo_4 with dissolve
    p "This one is pretty cute."
    t "Yeah, shame I couldn't get her in a better angle."
    scene black with dissolve
    pt "Damn- This stuff is kinda hot-"
    pt "I've ended up getting a boner!"
    show cut t_beach_prep_5 with dissolve
    t "So... what do you think?"
    p "Those look pretty hot."
    t "They do, don't they?"
    
    $ unlock_scene("t_beach_voyeur")
    $ unlock_achievement("a_t_beach_voyeur")

    if(t.affection>=3):
        t "Wanna do something about this boner of yours?"
        p "Damn- So you noticed."
        t "Kinda hard not to."
        t "I'm in a good mood today."
        t "Want some help with that?"
        menu:
            "Let her help":
                t "Fufu..."
                t "Lay down."
                jump t_beach_handjob
            "Refuse":
                p "I don't think this is the best place for it."
                t "Pft. Shame."
                p "I'll head out then."
                p "Keep... doing what you're doing."
                t "I will."
                scene black with dissolve
                "You leave [t.name] to her business."
                pt "Damn- She really has no shame, does she?"
                pt "Either way, I'm not one to talk."
                "You end up going back to town."
    else:
        pt "She really is a complete pervert..."
        pt "But I really don't wanna get caught in that."
        p "I'll head out then."
        p "Keep... doing what you're doing."
        t "I will."
        pt "Damn- She really has no shame, does she?"
        pt "Either way, I'm not one to talk."
        "You end up going back to town."
    

    $ pass_time(1)
    jump main_map

label t_beach_handjob:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)
    scene black with dissolve
    "You lay down on the rocks, while [t.name] takes off your pants."

    
    image cut t_beach_handjob_1 = Movie(play="cut t_beach_handjob_1.webm")
    image cut t_beach_handjob_2 = Movie(play="cut t_beach_handjob_2.webm")
    image cut t_beach_handjob_3 = Movie(play="cut t_beach_handjob_3.webm")
    image cut t_beach_handjob_4 = Movie(play="cut t_beach_handjob_4.webm")

    show cut t_beach_handjob_1 with dissolve
    t "Fufu... there's your big cock."
    t "You really got this hard just from seeing some pictures?"
    "She slowly strokes your cock while saying that."
    p "Well- I wasn't {i}just{/i} because of that..."
    t "Looks like we have a voyeur in our hands, then."
    p "A-As if you're one to judge...!"
    show cut t_beach_handjob_2 with dissolve
    pt "Damn-"
    pt "[t.name]'s handjob is really good!"
    pt "The way she strokes my cock, her fingers against my shaft..."
    pt "It feels great!"
    t "Enjoying my help?"
    p "Y-yeah!"
    t "That's cute."
    play sound s_clothes
    show cut t_beach_handjob_3 with dissolve
    t "Here- I'll give you a better view."
    "She says that while shifting her bikini and increasing the speed."
    p "F-Fuck!"
    pt "[t.name]'s breasts... so close to my cock..."
    pt "She's using both hands too..."
    show cut t_beach_handjob_4 with dissolve
    t "You're blushing already..."
    t "Could you be close to cumming?"
    p "I- I think-"
    p "I'm almost there!"
    t "I knew it."
    t "Your cock is so sincere..."
    t "It starts throbbing and leaking right when you're about to cum."
    t "Let me guess-"
    t "You're gonna cum..."
    t "Now!"
    "She gives one final, long stroke, and-"
    show cut t_beach_handjob_5 with cum1
    show cut t_beach_handjob_5 with cum2
    show cut t_beach_handjob_6 with cum3
    p "F-Fuck~"
    t "Fufu~ I knew it..."
    t "Your thick, hot cum~"
    t "I love it [heartEmoji]"
    scene black with dissolve
    "You do your best to clean up."
    show cut t_beach_prep_5 with dissolve
    t "So... was that good or not?"
    p "That-"
    p "... was really good."
    t "Of course it was."
    scene black with dissolve
    "After some time, you return to town, going on your separate ways."


    $ renpy.end_replay()
    $ unlock_scene("t_beach_handjob")
    $ unlock_achievement("a_t_beach_handjob")
    $ pass_time(1)
    jump main_map

label t_home_talk:
    if(t.affection==7):
        pt "Well, it's worth a shot."
        play sound s_knock
        "You knock on [t.name]'s door."
        pt "..."
        pt "... well, guess she's not-"
        stop music
        t "Who's there!?" with vpunch
        "You hear her speak from the other side of the door."
        pt "Oh- there she is."
        play music m_calm_2
        p "It's [p.name]!"
        t "[p.name]? What do you want?"
        p "Just wanted to check in on you."
        p "Since, y'know, we're neighbors."
        t "Hm. Yeah, makes sense."
        p "..."
        p "Won't you open the door?"
        t "JUST GIVE ME A SECOND!" with vpunch
        "She screams from the other side of the door."
        p "Could it be that you were sleeping?"
        play sound s_thud
        show black
        "She slams the door open."
        play music m_funky
        play sound s_thud
        show cut t_room_sunday with vpunch
        t "SO WHAT!?"
        pt "Oh-"
        pt "She's not wearing pants!"
        pt "And is her hair down? It's the first time I've seen it like that..."
        t "It's fucking SUNDAY, can't a girl at least {i}sleep{/i} in peace!?" with vpunch
        p "S-Sorry about that..."
        t "You better be."       
        pt "She doesn't seem to be bothered being seen like that."
        pt "Or maybe she didn't realize it?"
        p "You know I can see your panties, right?"
        t "SO WHAT?" with vpunch
        t "You've seen much more than that already."
        t "Are my {i}panties{/i} bothering you now?"
        p "N-No- I just wanted you to know."
        t "Hmpf."
        t "So, what do you want?"
        p "Well- I just wanted to check in on you."
        p "Like- see how you're doing. Check if you need anything."
        p "Isn't that the neighborly thing to do?"
        t "Hmpf. No, I don't think I need anything."
        scene bg t_room_day with dissolve
        "You take a look at [t.name]'s apartment."
        pt "It's almost the same as mine, just..."
        pt "...{i}waaaay{/i} messier."
        p "You're sure?"
        p "I can help you clean if you want-"
        show cut t_room_sunday with vpunch
        t "I CAN HANDLE THAT MYSELF!"
        t "I just haven't had the time, okay!?"
        t "Besides- why do {i}you{/i} care?"
        p "Well- Y'know- Now that we know we're neighbors..."
        stop music fadeout 4.0
        show t_room_sunday_horny with dissolve
        t "Oooooohhhh~"
        t "I see it now..."
        "She says that with a devious smile."
        play music m_sexy
        t "You're here for some casual fucking, aren't you?"
        p "I mean- I'm {i}not{/i}, but-"
        t "Say no more."
        jump t_home_sex
    else:
        play sound s_knock
        "You knock on [t.name]'s door."
        t "[p.name]?"
        t "Come in."
        scene black with dissolve
        "You enter her apartment."
        jump t_choice_room

label t_home_sex:
    $ start_replay()
    $ playIfNotPlaying(m_sexy)

    play sound s_thud
    scene black with vpunch
    "[t.name] pushes you onto her bed."
    play sound s_clothes
    show cut t_home_sex_prep with dissolve
    "She shifts her clothes to the side."
    t "You actually came in a really good time."
    t "I was just starting to get horny..."
    pt "Fuck- [t.name]'s body stuns me every time!"
    pt "She's so hot..."
    t "What are you waiting for, get your cock out."
    
    play sound s_clothes
    scene black with dissolve
    "You take off your clothes."
    pt "There's so many loose stuff in her bed."
    pt "Clothing, panties, purses..."
    p "It's hard to lie down-"

    image cut t_home_sex_01 = Movie(play="cut t_home_sex_01.webm")
    image cut t_home_sex_02 = Movie(play="cut t_home_sex_02.webm")
    image cut t_home_sex_03 = Movie(play="cut t_home_sex_03.webm")
    image cut t_home_sex_04 = Movie(play="cut t_home_sex_04.webm")
    image cut t_home_sex_05 = Movie(play="cut t_home_sex_05.webm")
    image cut t_home_sex_06 = Movie(play="cut t_home_sex_06.webm")
    image cut t_home_sex_07 = Movie(play="cut t_home_sex_07.webm")
    image cut t_home_sex_08 = Movie(play="cut t_home_sex_08.webm")
    image cut t_home_sex_09 = Movie(play="cut t_home_sex_09.webm")

    play sound s_thud
    show cut t_home_sex_01 with vpunch
    t "Seriously? That's bothering you right {i}now{/i}?"
    "She shouts, while getting on top of you."
    pt "D-Damn it! She went all the way in one go!"
    pt "And she's so wet!"
    pt "I guess she wasn't kidding when she said I came at the right time..."
    t "Hm!? Won't you say anything?"
    p "F-Fuck, your pussy feels good!"
    t "That's more like it..."
    show cut t_home_sex_02 with dissolve
    "She bounces her body on top of you."
    pt "She's sliding me in all the way to the base-!"
    pt "[t.name] knows what she's doing..."
    pt "Her ass is something else!"
    p "Damn it, that's good!"
    t "Of course it is!"
    show cut t_home_sex_03 with dissolve
    t "Your cock- Mmhmm..."
    t "I can feel it on my deepest parts..."
    t "Mmhm- Yes..."
    t "I'm glad you came here today [heartEmoji]"
    t "Mmh- Aaahh... "
    t "T-time to stop playing around-!"
    show cut t_home_sex_04 with dissolve
    "She begins moving faster."
    pt "Fuck-!"
    pt "She's going from tip to base!"
    pt "The way her wet pussy slides over me-"
    pt "This feels amazing!"
    t "Ooohh~"
    t "F-fuck it, so big..."
    show cut t_home_sex_05 with dissolve
    t "Mmmhmmm-!"
    t "Aaah- AaaaAAahh~!"
    t "MMmmmmm!"
    pt "She moans every time she moves!"
    t "Fuck [p.name]- You're not supposed to feel that good!"
    t "Such a nice cock- Mmhm!"
    t "Y-You don't deserve it!"
    show cut t_home_sex_06 with dissolve
    pt "She's breathing heavily already..."
    pt "Every time she takes a breath her breasts bounce around..."
    pt "That's so sexy!"
    pt "To have such round breasts so close to me..."
    pt "I can't avoid getting even harder!"
    t "Oh fuck- Is it getting {i}bigger{/i}?"
    t "Screw this- I can't take it anymore!"
    show cut t_home_sex_07 with dissolve
    "She starts moving even faster!"
    pt "F-Fuck!"
    pt "She's going way too fast!"
    pt "I almost came!"
    t "Oooohhhh Y-Yeeeeessss~!"
    t "Yeah- That's it!"
    t "This cock-! Mmmhmmm-!"
    t "Y-Yeah- It's perfect!"
    show cut t_home_sex_08 with dissolve
    pt "Her breasts!"
    pt "The way that they bounce is so erotic!"
    pt "Damn it- I'm almost losing it!"
    pt "If she keeps this up I might end up losing control-!"
    show cut t_home_sex_09 with dissolve
    t "Mmmhmm-! AaaAaahh-!"
    t "Mmh-! Mmmhhh-!"
    pt "[t.name] is moaning so hard!"
    pt "The way she moves her body-"
    p "Fuck- [t.name]-!"
    p "I'm about to-!"
    t "D-Do it!"
    t "Do it inside! I wanna feel it!"
    show cut t_home_sex_10 with cum1
    show cut t_home_sex_10 with cum2
    show cut t_home_sex_10 with cum3
    t "MMmh- AaaAAAAAAaaAAAhhhh-!"
    "You release everything inside [t.name]."
    t "Oooh- Fuck it."
    t "That was {i}too{/i} good..."
    t "Uhf... Aaahh..."
    t "So much cum..."
    scene black with dissolve
    "You and [t.name] clean yourselves and rest for a bit."
    $ renpy.end_replay()



    scene bg t_room_day at blurTransform
    show t home c sexy
    with dissolve
    t "So... satisfied?"
    p "More than satisfied, actually."
    t "Fufu, of course."

    if(t.affection==7):
        show t neutral with dissolve
        t "If you're looking for casual sex..."
        t "Well, you can't do much better than me."
        show t smug with dissolve
        t "And it's pretty convenient that we live so close, right?"
        stop music
        p "Well, yeah, but I didn't come here looking for sex."
        show t surprised with dissolve
        t "Uh?"
        show t blush with dissolve
        t "What?"
        p "Yeah- I told you!"
        p "I just wanted to check in on you."
        p "You work so hard, and now all of that [vn.name] stuff..."
        p "I get worried."
        t "Wait..."
        t "That coming from you..."
        play music m_funky
        show t surprised with vpunch
        t "...!"
        pt "She looks surprised."
        t "W-Would you look at the time-!" with vpunch
        t "Eh- I-I mean-!"
        pt "Is [t.name]... flustered?"
        t "I need you to get out of here!" with vpunch
        play sound s_thud
        scene black with vpunch
        "She pushes you out of her apartment."    
        scene bg apartment_hallway_day at blurTransform
        show t home f scolding
        with vpunch
        t "A-And don't come unless it's for sex!"
        t "J-Just sex! Okay!?" with vpunch
        t "N-Nothing more!" with vpunch
        p "W-Well- O-okay!?"
        t "Good!" with vpunch
        play sound s_thud
        scene bg apartment_hallway_day with vpunch
        "She slams the door."
        pt "I've never seen [t.name] so flustered before..."
        pt "And I mean- sex is nice- but I was just worried about her..."
        $ increase_affection("t",1)
    else:
        t "Come back if want more casual fucking."
    scene black with dissolve
    "You go back to your apartment."

    $ unlock_scene("t_home_sex")
    $ pass_time(1)
    jump my_room

label t_walk_home:
    scene black with dissolve
    stop music fadeout 4.0
    if(t.affection == 8):
        jump t_walk_home_first

    
    "You decide to wait for [t.name] once more."  
    play music m_calm_2
    scene bg hallway_night at blurTransform with dissolve 
    show t uniform f neutral with dissolve
    t "[p.name]?"
    show t c handhip with dissolve
    t "I guess we're going home together again, huh?"
    p "If you don't mind."
    t "No, I enjoy your company."  
    scene black with dissolve

    "Back at her place..."

    show cut t_afterwork_01 with dissolve
    t "So... Want some beer?"
    scene black with dissolve
    show cut t_afterwork_04 with dissolve
    "You and [t.name] spend the night chatting and laughing together."
    scene black with dissolve
    "Later..."
    play music m_sexy
    show cut t_afterwork_10 with dissolve
    t "Hey..."
    t "I'm pretty horny this time too."
    show cut t_afterwork_11 with dissolve    
    t "Hm, what do you say?"
    t "Let's fuck?"

    menu:
        "Yes":
            p "You don't even need to ask."
            t "Fufu~"
            jump t_afterwork_sex
        "No":
            p "Maybe not today?"
            t "Not feeling like it?"
            t "That's a shame really."
            t "But that's okay."
            scene black with dissolve
            jump t_sleep


label t_walk_home_first:   
    pt "Hmm..."
    pt "Since we're neighbors, maybe [t.name] could go home together."
    "You decide to wait for her."

    play music m_calm_2

    scene bg hallway_night at blurTransform with dissolve 
    show t uniform f surprised with dissolve
    t "[p.name]?"
    t "Why are you still here?"
    p "Yo."
    p "Let's go home together."
    p "... or is that a problem?"
    show t neutral with dissolve
    t "No, your company would be nice."
    t "Let me close up everything then."

    scene black with dissolve

    "You help [t.name] to close up the building and go home."
    "You make small talk during the trip."
 
    scene bg apartment_hallway_night at blurTransform with dissolve

    show t uniform c neutral with dissolve
    t "And here we are."
    show t serious_advert with dissolve
    t "Seriously, I still can't wrap my head around the idea of us being neighbors."
    p "I wasn't expecting it either."
    p "It was a huge surprise that time I walked you home."
    t "Yeah..."
    show t handhip with dissolve
    t "Can't say it's not convenient though."
    show t neutral with dissolve
    t "So..."
    stop music
    t "Wanna come in?"
    pt "...!"
    pt "So she's inviting me in this time!"
    p "Well, sure!"
    play music m_calm_2
    show t handhip with dissolve
    t "Good."
    t "I should have some beer in the fridge..."
    scene black with dissolve
    "You enter [t.name]'s apartment."
    scene bg t_room_night  at blurTransform
    show t uniform c neutral at rightish 
    with dissolve
    t "Come in, get yourself comfortable."
    play sound s_switch
    show bg t_room_night_light
    "She flicks on the lights."
    t "I'm gonna go to the bathroom, so just sit wherever."
    t "I'll be back in a second."
    p "Okay."
    scene bg t_room_night_light with dissolve
    "You come into her apartment."
    pt "[t.name]'s place..."
    pt "It's pretty much like mine- but way messier."
    pt "I don't think she cares much for tidying up her place..."
    pt "Well- I guess everyone has a side like that."
    scene black with dissolve
    play sound s_clothes
    "You sit by the side of her bed."
    pt "There's clothes thrown around everywhere..."
    pt "..."
    pt ".."
    pt "."
    pt "I think I even saw some panties-"
    show cut t_afterwork_01 with dissolve
    t "Oh yeah- I got myself a beer."
    "[t.name] walks in from the other room."
    t "You want something?"
    p "N-No, thanks-"
    pt "D-damn, I wasn't expecting to see her with her hair down!"
    pt "And did she take off her bra too?"
    show cut t_afterwork_02 with dissolve
    t "What's with your face?"
    t "Saw something you weren't expecting?"
    pt "Of course she noticed me staring at her..."
    p "Just looking. No harm in looking, right?"
    t "I guess not."
    "She lets out a small chuckle."
    pt "She sounds flirtatious, but friendly at the same time."
    scene black with dissolve
    "She sits down near you."
    show cut t_afterwork_03 with dissolve
    t "So... How's life?"
    t "With this whole [vn.name] thing we're barely talking with each other at school."
    t "Let's fix that tonight, what do you think?"
    "She says that while raising her beer can, in a toast-like gesture."
    p "Sure, let's talk."
    scene black with dissolve
    "You and [t.name] start chatting about random things."
    pt "I guess I didn't notice it until now..."
    pt "But [t.name] and I ended up developing some weird kind of friendship."
    pt "I guess that's what happens when two perverts spend this much time together..."
    "After some time..."
    play music m_funky
    show cut t_afterwork_04 with dissolve
    t "... and then a huge gust of wind came up and blew away her skirt!"
    t "The whole class saw her butt-naked! Hahahaha!"
    t "I'll never regret stealing her panties that day! Hahaha!"
    show cut t_afterwork_05 with dissolve
    t "I don't think I've seen [vn.name] blush so hard since then..."
    t "*sigh*"
    t "We used to play those kind of pranks all the time in high school."
    t "Those were some good times..."    
    show cut t_afterwork_05_alt with dissolve
    t "Shame she ended up such a bitch after graduation! Hahaha~"
    stop music fadeout 4.0
    show cut t_afterwork_05 with dissolve
    t "It's not like we ever stopped being friends..."
    t "... but those things are never the same as an adult."
    play music m_calm_1 fadein 4.0
    t "That's why I wanted to make the course as much like high school as possible."
    t "I would fuck a thousand guys just to get {i}one more year{/i} of that..."
    t "Those days... were special..."
    show cut t_afterwork_05_alt with dissolve
    t "I still had my fair share of trouble during that time, but-"
    t "... I don't know, something inside me still wants to relive those days..."
    "[t.name] falls silent for a second."
    show cut t_afterwork_06 with dissolve
    t "... damn! Look at me getting sentimental..."
    t "It must be the beer hahaha~"
    pt "I think I understand what she means."
    p "But it's not like you're dead- I mean, look at you!"
    p "You're amazingly hot!"
    t "*Pfft*, of course you'd say that."
    p "Well..."
    play music m_sexy
    show cut t_afterwork_07 with dissolve
    p "..."
    show cut t_afterwork_08 with dissolve
    p "..."
    "You glance at [t.name]'s exposed breasts and panties."
    show cut t_afterwork_06 with dissolve
    p "It's not hard to think about it in a situation like this..."
    show cut t_afterwork_09 with dissolve
    t "Oh-!"
    show cut t_afterwork_10 with dissolve
    t "Here I am pouring my heart to you..."
    "[t.name] moves towards you seductively."
    t "... And you thinking about sex? How shameful fufu..."
    "You notice a boner developing in your crotch."
    p "You say it like it's a problem..."
    p "And I know it's not."
    show cut t_afterwork_11 with dissolve
    t "Fufu... of course..."
    t "I didn't invite you in just to {i}talk{/i}, you know?"
    p "Yeah, I know."

    $ increase_affection("t",1)
    jump t_afterwork_sex


label t_afterwork_sex:

    $ start_replay()    
    $ has_seen = has_seen_scene("t_afterwork_sex")
    scene black with dissolve
    "[t.name] reaches out for your crotch."
    t "Let's get this guy out, shall we?"
    
    image cut t_afterwork_sex_01 = Movie(play="cut t_afterwork_sex_01.webm")
    image cut t_afterwork_sex_02 = Movie(play="cut t_afterwork_sex_02.webm")
    image cut t_afterwork_sex_03 = Movie(play="cut t_afterwork_sex_03.webm")
    image cut t_afterwork_sex_04 = Movie(play="cut t_afterwork_sex_04.webm")
    image cut t_afterwork_sex_05 = Movie(play="cut t_afterwork_sex_05.webm")
    image cut t_afterwork_sex_06 = Movie(play="cut t_afterwork_sex_06.webm")
    image cut t_afterwork_sex_07 = Movie(play="cut t_afterwork_sex_07.webm")
    image cut t_afterwork_sex_08 = Movie(play="cut t_afterwork_sex_08.webm")
    image cut t_afterwork_sex_09 = Movie(play="cut t_afterwork_sex_09.webm")

    play sound s_clothes
    show cut t_afterwork_sex_01 with dissolve
    "She takes off your pants, and firmly hold your cock in her hand."
    t "Fufu... I'll never get tired of this cock."
    t "Did I ever say you have a {i}really nice{/i} cock?"
    p "A few times, in fact."
    t "Oh yeah? So you were counting?"
    p "Maybe- Who knows?"
    t "Fufu~"
    show cut t_afterwork_sex_02 with dissolve
    "[t.name] reaches out for your cock and starts giving you a blowjob."
    pt "F-fuck!"
    pt "I forgot how good [t.name]'s blowjob feels-!"
    t "*slrp* *slrp* Hmmm..."
    "She skillfully moves her tongue around your head, sucking your cock at the same time."
    show cut t_afterwork_sex_03 with dissolve
    t "Fufu~ Had to get a taste before moving to the main course."
    t "The girls are so lucky for having you..."
    "[t.name]'s breasts fell off her shirt from the blowjob."
    pt "D-damn, those boobs!"
    pt "For some reason they look even hotter today!"
    t "Stay still- Let me do all the work this time..."
    scene black with dissolve
    "[t.name] turns around and rides on top of you."
    show cut t_afterwork_sex_04 with dissolve
    t "Hmmmm~ It feels even better inside me!"
    "[t.name] bounces on top of your cock."
    pt "F-fuck, I can feel her pussy squeezing my cock!"
    pt "And her ass, right in front of me like that..."
    pt "This feels so good!"
    t "Hhmmm- AaaAAahh..."
    t "Fufu~ Look at me, moaning already..."
    show cut t_afterwork_sex_05 with dissolve
    t "This is your fault, you know?"
    t "For having such a big cock- Mmhmm-!"
    "She keeps moving her hips, bringing your dick even deeper into her."
    t "So big... Mmmhmmm-!"
    show cut t_afterwork_sex_06 with dissolve
    "[t.name]'s wet pussy slides around your cock, sending a wave of pleasure with every movement."
    pt "[t.name]'s pussy is no joke!"
    pt "I guess she really knows what she's doing!"
    "You can feel her pussy tightening around your cock."
    t "More... I want more!"
    p "W-wait-!"
    play sound s_thud
    show cut t_afterwork_sex_07 with vpunch
    "[t.name] starts moving faster and faster."
    t "Fuck! T-that's it! Mmmhmm-!"
    t "You dick is out of this world [p.name]!"
    t "F-fuck-! I can't control my hips- AaaaH!"
    "The sudden rush of pleasure makes you even harder than before."
    show cut t_afterwork_sex_08 with dissolve
    "*splat* *splat* *splat*"
    pt "She's so wet- Her pussy is making all sorts of lewd sounds!"
    pt "D-damn, I can feel the pressure from my dick hitting her walls-"
    pt "It's like she's pumping the cum out of my dick herself!"
    pt "I can't last too much like this-"
    show cut t_afterwork_sex_09 with dissolve
    t "Fufu~ Gonna cum already?"
    pt "Of course she noticed-"
    t "Me too, you now?"
    t "Now let's finish this properly!"
    show cut t_afterwork_sex_08 with dissolve
    "She picks up the speed, pushing you both beyond your limits."
    p "[t.name]- I'm gonna-"
    t "Me too! Go ahead and cuuummm~"
    show cut t_afterwork_sex_10 with cum1
    show cut t_afterwork_sex_10 with cum2
    show cut t_afterwork_sex_10 with cum3
    t "Mmmmh- AAaaaaAAAAAAAaaaahhhh~!"
    t "Oh~ YeeeeEEEEEEsssss~!"
    t "That's what I was missing..."
    t "So... much... cum..."

    scene black with dissolve

    "You and [t.name] end up laying in bed together."
    
    $ renpy.end_replay()
    $ unlock_scene("t_afterwork_sex")
    #$ unlock_achievement("a_t_streaming")
    $ pass_time(1)
    jump t_sleep


label t_date_sex:

    $ start_replay()    
    $ has_seen = has_seen_scene("t_date_sex")
    scene black with dissolve
    "[t.name] reaches out for your crotch."
    t "Let me guess, you're hard already~?"
    
    image cut t_date_sex_01 = Movie(play="cut t_date_sex_01.webm")
    image cut t_date_sex_02 = Movie(play="cut t_date_sex_02.webm")
    image cut t_date_sex_03 = Movie(play="cut t_date_sex_03.webm")
    image cut t_date_sex_04 = Movie(play="cut t_date_sex_04.webm")
    image cut t_date_sex_05 = Movie(play="cut t_date_sex_05.webm")
    image cut t_date_sex_06 = Movie(play="cut t_date_sex_06.webm")
    image cut t_date_sex_07 = Movie(play="cut t_date_sex_07.webm")
    image cut t_date_sex_08 = Movie(play="cut t_date_sex_08.webm")
    image cut t_date_sex_09 = Movie(play="cut t_date_sex_09.webm")


    image cut t_date_sex_12 = Movie(play="cut t_date_sex_12.webm")
    image cut t_date_sex_13 = Movie(play="cut t_date_sex_13.webm")
    image cut t_date_sex_14 = Movie(play="cut t_date_sex_14.webm")
    image cut t_date_sex_15 = Movie(play="cut t_date_sex_15.webm")
    image cut t_date_sex_16 = Movie(play="cut t_date_sex_16.webm")
    image cut t_date_sex_17 = Movie(play="cut t_date_sex_17.webm")
    image cut t_date_sex_18 = Movie(play="cut t_date_sex_18.webm")
    image cut t_date_sex_19 = Movie(play="cut t_date_sex_19.webm")
    image cut t_date_sex_20 = Movie(play="cut t_date_sex_20.webm")

    

    scene black with dissolve

    "[t.name] unzips your pants and pulls your cock out."

    show cut t_date_sex_01 with dissolve
    "She starts by caressing the tip."
    t "You know, I had a lot of fun today..."
    t "I want to give you a reward [heartEmoji]"
    t "So sit back and enjoy..."
    "She skillfully plays with your cock while she talks."
    pt "Fuck- She's just too good with her hands."
    pt "I can't believe I'm already this hard."
    show cut t_date_sex_02 with dissolve
    pt "..."
    pt "... the view helps, I guess."
    pt "[t.name]'s breasts... hidden behind this fancy lingerie."
    pt "Damn, [t.name] is just too sexy!"
    t "Oh~? Are you enjoying the view?"
    show cut t_date_sex_03 with dissolve
    "[t.name] continues teasing you."
    t "I can feel precum already..."
    "Your precum lubricates her hand, enhancing the feeling."
    pt "Fuck- She barely started it and I'm already feeling this good-"
    pt "I wouldn't expect less from [t.name]."
    scene black with dissolve
    t "Your cock..."
    t "I can't resist [heartEmoji]"
    show cut t_date_sex_04 with dissolve
    "[t.name] starts licking your shaft."
    pt "Fuck- This feeling...!"
    pt "It's totally different from her hands, but still-!"
    t "*lick* *lick*"
    pt "Every time she goes from the tip to the base I feel a rush of pleasure."
    t "Mhhmm... The taste of a man's {i}thing{/i}..."
    t "*lick*"
    show cut t_date_sex_06 with dissolve
    "Her breasts jiggle every time she moves up and down."
    pt "Her breasts, her entire body..."
    pt "[t.name] is just too sexy!"
    pt "I want to squeeze those boobs so fucking bad!"
    show cut t_date_sex_05 with dissolve
    "Your cock is now drenched in her saliva."
    t "Hmmm..."
    "You hear [t.name] moaning softly."
    pt "I bet she's getting wet just from teasing me."
    pt "[t.name] is just too erotic..."
    "She continues teasing your cock with her mouth."
    pt "Fuck- I want to put it in-"
    scene black with dissolve
    "As if reading your mind, [t.name] stops playing around."
    t "I won't hold back now, so hang in there okay?"
    p "What do you-"
    show cut t_date_sex_07 with vpunch
    "She instantly goes for a full deep throat."
    pt "F-fuck-!"
    t "*slrp* *gulp* Mh~"
    pt "That was so sudden!"
    pt "I almost came!"
    pt "But fuck- her blowjob feels amazing!"
    show cut t_date_sex_08 with dissolve
    "Her breasts popped out of her bra."
    pt "D-Damn, [t.name]'s bare breasts-!"
    pt "She's going too hard with the blowjob, at this rate I-"
    pt "I gotta endure!"    
    show cut t_date_sex_09 with dissolve
    pt "But seeing [t.name] like that..."
    t "*gulp* *slrp*"
    pt "I can feel her taking my cock deep inside her throat!"
    pt "She's not even using her hands-"
    pt "[t.name] is just so-"
    pt "Fuck it, I'm gonna cum!"
    p "[t.name], I'm-"
    "You let [t.name] know before cumming."
    t "mHmmm~!"
    show cut t_date_sex_10 with cum1
    show cut t_date_sex_10 with cum2
    show cut t_date_sex_10 with cum3
    t "Mmmmhmmm~ [heartEmoji]"
    "You cum in [t.name]'s throat."
    "Cum overflows from her mouth."
    t "Mmhmm... *slrp*"
    show cut t_date_sex_11 with dissolve
    "She lets go of your cock."
    t "Hmmm... so much cum..."
    t "*gulp*"
    "She swallows the remaining cum."
    t "You lasted more than I expected [heartEmoji]"
    t "And you're so hard still..."
    t "I love that cock of yours, [p.name]."
    pt "Seeing her talk like that, it feels like she's teasing me."
    p "Sorry [t.name], I won't hold back now."
    t "I don't want you to [heartEmoji]"
    scene black with dissolve
    "You pick [t.name] up and throw her on the bed."
    show cut t_date_sex_12 with dissolve
    t "Oooh~ mmHhmm-! Y-Yeah~!"
    "You get on top of [t.name], fucking her hard."
    t "Mmh- Fuck! Your cock- Mmmhmm~!"
    "She moans every time you thrust inside her."
    t "T-this... This is so gooood~"
    show cut t_date_sex_13 with dissolve
    pt "Her pussy feels amazing!"
    pt "To fuck [t.name] like this..."
    pt "That's too good to be true."
    pt "Her sexy body, at the grasp of my hands..."
    "Without realizing, you start to thrust harder."
    show cut t_date_sex_14 with dissolve
    t "Mmh- F-fuck, yes! Harder!"
    "[t.name] yells amidst her moans."
    t "T-this-! Mmhmm- AaaaAahhh!"
    t "I've been waiting for this- Mmhmm-!"
    pt "She's louder than usual today..."
    pt "But I guess we don't need to worry about people hearing us this time."
    scene black with dissolve
    "You pick up [t.name] again, putting her on all fours."
    t "Wait- Are you gonna-"
    show cut t_date_sex_15 with vpunch
    "Without hesitation, you start fucking [t.name] from behind."
    t "Oh- F-Fuuuck~!"
    t "Y-Yes! MmmhHHhmmmm~!"
    t "Your cock-! It's-"
    t "I can feel it so deeeeeeeeep~!"
    "[t.name]'s juices start dripping from her pussy."
    pt "I've never seen her wet like this!"
    show cut t_date_sex_16 with dissolve
    "You thrust with your hips, and pull [t.name] by her arms."
    "The combination of the motions increases your speed and strength."
    t "F-ffuuckk! So goooooodd~~"
    "[t.name] somehow moans even harder than before."
    "Every time you thrust, [t.name]'s ass slaps against your body."
    pt "Fuck- It's as if her body was made for sex."    
    show cut t_date_sex_17 with dissolve
    "You can feel your cock hitting the deepest point inside [t.name]."
    pt "This just feels too good!"
    pt "I can feel [t.name]'s pussy accepting me completely..."
    pt "And the way her tits bounce when I thrust-"
    pt "Fuck it- I can't think straight anymore!"
    scene black with dissolve
    t "Ah- [p.name]-! Mmhmmm-!"

    show cut t_date_sex_20 with vpunch
    "You let go of her arms and pull her by the hips."
    t "Aaah- mmHhhmm-! F-fuckk~~~"
    "Her arms give in from the pleasure."
    t "F-Fuck- [p.name]- T-this fast is~"
    "Even more juices leak out from her pussy."
    show cut t_date_sex_18 with dissolve
    t "I-It's so fucking gooooodd~!"
    "[t.name] moans, struggling to talk due to the pleasure."
    t "Mmhmm- AaAaahh-"
    t "T-This- I've never-"
    t "Mhhhmmmmm...!"
    pt "I can tell."
    pt "She's close to her limit."
    pt "Let's see how far she can take it!"
    show cut t_date_sex_19 with vpunch
    "You pick up the speed for one final time."
    t "Aaaah- Mmmhmmmmm~!"
    "You can't think or control your hips anymore."
    "Everything is now pure instinct and lust."
    t "Aaah- [p.name]- Mmmhmmmmm~!"
    t "I'm gonna- I'm-"
    "As if reacting to her body, you go over the edge."

    menu:
        "Cum Inside":
            show cut t_date_sex_21c with cum1
            show cut t_date_sex_21c with cum2
            show cut t_date_sex_21c with cum3
            t "MmmhH- AaaAAaAaAAAAahhhh~!"
            "You cum deep inside her."
            t "Aaah... Uhf..."
            show cut t_date_sex_22 with dissolve
            t "Mh- aaAahhh..."
            t "[p.name]'s cum... filling me up..."
            t "I'm- Aaahh..."
            t "I-I need to rest... Mmhhmm...."
        "Cum Outside":
            show cut t_date_sex_21a with cum1
            show cut t_date_sex_21a with cum2
            show cut t_date_sex_21b with cum3
            t "MmmhH- AaaAAaAaAAAAahhhh~!"
            "You managed to pull it out at the last second."
            t "Aaah... Uhf..."
            show cut t_date_sex_22 with dissolve
            t "Mh- aaAahhh..."
            t "[p.name]'s cum... all over me..."
            t "I'm- Aaahh..."
            t "I-I need to rest... Mmhhmm...."

    scene black with dissolve

    "After resting for a moment, you clean yourselves up."
    t "Fuck it [p.name]- I almost passed out."
    t "I didn't know you could go this hard."
    t "I love it [heartEmoji]"
    
    $ renpy.end_replay()
    $ unlock_scene("t_date_sex")
    $ pass_time(1)

    "Before the night ends, you decide to return home."

    show bg apartment_hallway_night at blurTransform
    show t date c sexy
    with dissolve
    t "Thanks for everything, [p.name]."
    "She says that, with lust still in her eyes."
    t "See you tomorrow at class?"
    p "Of course."
    t "Good [heartEmoji]"
    t "Good night."
    scene bg apartment_hallway_night with dissolve
    "[t.name] goes back to her apartment."
    pt "Well, I guess it's time for me to go too."
    scene black with dissolve
    "You get back to your apartment."


    jump go_to_sleep


label t_sleep:
    play music m_calm_2

    "As night comes around..."
    show cut t_sleeping with dissolve
    p "... do you always sleep naked?"
    t "Yeah, I do."
    t "Are you complaining? Fufu."
    p "Of course not."

    scene black with dissolve


    $ currentTime = 0
    $ currentDay+=1
    $ update_time()
    $ updateDailyVariables()
    $ add_desire_when_sleep()
    if(weekday=="mon"):
        $ updateWeeklyVariables()
    scene black with dissolve
    "You fall asleep with [t.name] in your arms."
    "... and a slight boner."
    jump t_wake_up
    

label t_wake_up:
    "..."
    $ temp_rand = renpy.random.random()
    if(temp_rand<0.4):
        jump t_morning_bath
    elif(temp_rand<0.8):
        jump t_morning_bj
    else:
        "In the morning..."
        jump t_finish_morning


label t_morning_bj:
    $ start_replay()    
    $ has_seen = has_seen_scene("t_morning_bj")
    scene black with dissolve
    stop music fadeout 4.0
    pt "...."
    pt "Uhh...."
    pt "Something... Feels odd..."
    if(has_seen==False):
        pt "My dick..."
    else:
        pt "Could it be that she's doing that again?"
    "Still half awake, you try to open your eyes."
    
    image cut t_awake_bj_01 = Movie(play="cut t_awake_bj_01.webm")
    image cut t_awake_bj_02 = Movie(play="cut t_awake_bj_02.webm")

    play music m_sexy
    show cut t_awake_bj_01 with Dissolve(5)
    "You wake up to find [t.name] sucking on your cock."
    t "*gulp* *slrp* *slrp*"
    if(has_seen==False):
        pt "F-fuck- I didn't think she would-!"
    else:
        pt "I knew it!"
    t "*slrp* *slrp*"
    pt "D-damn-! Being woken up just like this-"
    show cut t_awake_bj_02 with dissolve
    "As if realizing you've woken up, [t.name] picks up the speed."
    p "Hm- F-fuck!"
    "You let out a groan."
    t "*slrp* Oh~ Shyour awshake?"
    "[t.name] mumbles, between sucking and moaning."
    t "I'llsh finish- *slrp* Mmhmm-!"
    p "D-damn!"
    "Barely awake, you can't hold back."
    show cut t_awake_bj_03 with cum1
    show cut t_awake_bj_03 with cum2
    show cut t_awake_bj_03 with cum3
    t "...mmmhhhmmmmm..."
    "[t.name] deepthroats you right before you finish."
    pt "Fuck- This feels so good!"
    show cut t_awake_bj_04 with dissolve
    t "*gulp*"
    t "Wow, that was a lot of cum [heartEmoji]"
    t "Good morning sunshine."
    "She says with a vicious smile."
    t "Did you like my morning gift? Fufu~"
    p "S-shut up..."
    "You protest, jokingly."
    scene black with dissolve
    "You roll in bed."
    t "Oh? Did that little thing put you out for the day?"
    p "Just give me a second to get ready..."

    stop music fadeout 4.0

    "You both get ready after some time."

    $ renpy.end_replay()
    $ unlock_scene("t_morning_bj")
    #$ unlock_achievement("a_t_morning_bj")
    jump t_finish_morning

label t_morning_bath:
    play music m_shower
    p "..."
    p "...?"
    scene bg t_room_day with Dissolve(3)
    "You wake up with sounds coming from the other room."
    pt "Is [t.name] taking a shower?"
    pt "Hmm..."
    menu:
        "Go to the Bathroom":
            pt "Maybe I should take a peek at what's happening there..."
        "Wait for [t.name] to finish":
            pt "Maybe going there isn't the best idea..."
            pt "Even though [t.name] wouldn't mind something like that."
            pt "Better not risk it."
            scene black with dissolve
            "After a while you both get ready for the day."
            jump t_finish_morning

    scene black with dissolve
    "You get up, and go to the bathroom."
    pt "Seems unlocked."
    play sound s_sliding_door
    show white with Dissolve(1)
    "You slowly open the bathroom door."
    show cut t_bath_prep1 with Dissolve(3)
    pt "Yeah, [t.name] is taking a shower."
    "You can see her figure through the glass, slightly obscured by steam."
    show cut t_bath_prep2 with dissolve
    pt "... damn, [t.name]'s body is something else."
    pt "Seeing her all naked, taking a shower like that."
    pt "Somehow I've instantly got a boner."
    "You watch her bathing for a couple of seconds."
    t "Oh, [p.name]?"
    stop music
    play sound s_close_shower
    show cut t_bath_prep3 with dissolve
    "She stops the shower."
    play music m_sexy
    t "Finally awake?"
    "She knows you've been looking at her, but she doesn't seem to mind."
    p "Just woke up, in fact."
    t "I see..."
    t "Is that still morning wood?"
    "She chuckles, as she glaces at your crotch."
    pt "That is... something else..."
    t "Either way..."
    t "Wanna come in?"
    menu:
        "Yes":
            p "Yeah, just a second."
            jump t_morning_bath_sex
        "No":
            p "I'll get in once you're finished."
            t "Oh? You're sure?"
            t "Didn't think you'd refuse..."
            t "I'll be finished in a minute."
            scene black with dissolve
            "After a while you both get ready for the day."
            jump t_finish_morning

label t_morning_bath_sex:
    $ start_replay()    
    $ has_seen = has_seen_scene("t_morning_bath_sex")
    $ playIfNotPlaying(m_sexy)
    scene black with dissolve
    "You step into the hot shower with [t.name]."
    "You hold her by the hips, and bend her over facing the wall."
    t "Oh- So that's how it's gonna be~"
    
    image cut t_bath_01 = Movie(play="cut t_bath_01.webm")
    image cut t_bath_02 = Movie(play="cut t_bath_02.webm")
    image cut t_bath_03 = Movie(play="cut t_bath_03.webm")
    image cut t_bath_04 = Movie(play="cut t_bath_04.webm")
    image cut t_bath_05 = Movie(play="cut t_bath_05.webm")
    image cut t_bath_06 = Movie(play="cut t_bath_06.webm")

    show cut t_bath_01 with dissolve
    "You start fucking [t.name] from behind."
    t "Mmhmm- Aaah!"
    t "Y-You don't waste time, don't you?"
    "Her voice falters as you pound her."
    pt "I can't help it..."
    pt "[t.name] is so hot!"
    pt "I mean- Look at that ass!"
    show cut t_bath_02 with dissolve
    "*splat* *splat* *splat*"
    "Hot water sprays around as you thrust into [t.name]."
    t "F-fuck- I-It's wasn't supposed to feel this good!"
    t "Mmhmm- AaaAaahh!"
    "You feel the warmth of [t.name]'s pussy, even hotter than the shower."
    show cut t_bath_03 with dissolve
    "Her breasts bounce wildly with each of your thrusts."
    pt "Something about being in the shower makes it more erotic than usual..."
    pt "But damn, [t.name]'s body is unbelievable!"
    pt "I can barely control myself!"
    show cut t_bath_04 with dissolve
    "You raise [t.name]'s leg and begin thrusting even faster."
    t "Mmmh- [p.name]- AaaaAhh!"
    t "D-don't just grab me like that- Aaah!"
    "Her moaning just makes you harder."
    pt "F-fuck, this beautiful view of her body..." 
    show cut t_bath_05 with dissolve
    t "Mmhm- AaaAah- Mmmhm!"
    "[t.name] moans as you thrust."
    t "Damn- F-fuck! Y-Your cock feels so good!"
    t "T-tha's unfair! Mmhm-!"
    t "H-How can you have such a cock!?"
    "[t.name] mumbles between grunts and moans."
    show cut t_bath_06 with dissolve    
    "*splat* *splat* *splat*"
    "The wet, lewd sounds echo though the bathroom."
    pt "I can't tell if that's the shower, or if [t.name] is {i}that{/i} wet."
    t "MMh- aaAaah-"
    t "[p.name]! I-I can't take it!"
    t "I'm almost-"
    p "Me too!"
    show cut t_bath_07 with cum1
    show cut t_bath_07 with cum2
    show cut t_bath_07 with cum3
    t "Mmmh- aaaAaaaAAAaahhhh~"
    "Her exaggerated moan echoes though the bathroom."
    t "F-fuck..."
    t "I think the neighbors heard this one..."


    scene black with dissolve
    "After resting for a moment, you and [t.name] finish your shower."
    "You both get dressed afterwards."
    
    $ renpy.end_replay()
    $ unlock_scene("t_morning_bath_sex")
    #$ unlock_achievement("a_t_morning_bath_sex")
    jump t_finish_morning


label t_finish_morning:
    play music m_calm_2
    scene bg t_room_day at blurTransform
    if(weekday=="sun"):
        show t casual c smug
    else:
        show t uniform c smug

    with dissolve
    t "So..."
    t "Let's start the day, shall we?"
    scene black with dissolve
    "You and [t.name] leave her home, as a new day begins."
    jump main_map

label t_streaming:

    $ start_replay()
    scene black with dissolve
    pt "I'm actually kinda horny."
    pt "I think today I'm in the mood for some camgirls."
    pt "There's this website I've heard about..."
    pt "Wait."
    pt "This person seems familiar."

    image cut t_streaming_5 = Movie(play="cut t_streaming_5.webm")
    image cut t_streaming_11 = Movie(play="cut t_streaming_11.webm")
    image cut t_streaming_12 = Movie(play="cut t_streaming_12.webm")
    image cut t_streaming_13 = Movie(play="cut t_streaming_13.webm")
    image cut t_streaming_14 = Movie(play="cut t_streaming_14.webm")
    image cut t_streaming_15 = Movie(play="cut t_streaming_15.webm")
    image cut t_streaming_16 = Movie(play="cut t_streaming_16.webm")
    image cut t_streaming_17 = Movie(play="cut t_streaming_17.webm")


    window hide
    play music m_sexy
    show cut t_streaming_1 with dissolve
    t "Hey my cuties! How's everyone's night?"
    pt "That's [t.name]!!!"
    pt "That pervert also does this kind of stuff?"
    pt "I don't even know why I'm surprised..."
    t "I've got a new costume to show off for all you today ♥"
    t "You guys like bunnygirls, right?"
    "Some users start replying in chat."
    t "I'm actually really wanting to show it all to you guys..."
    t "But someone needs to-"
    "Someone instantly paid 100 coins."
    t "Oh wow! That was fast ♥"
    t "Let me give you guys a better look..."
    show cut t_streaming_2 with dissolve
    t "What do you guys think?"
    t "I look pretty hot, don't I?"
    "There's more people in chat right now."
    "BigCockus27" "SHOW ME UR BOOBS!!!"
    t "Oh, you guys want to see my boobs?"
    show cut t_streaming_3 with dissolve
    t "I really wanna show them to you..."
    t "But I'll need to reach my goal fist..."
    t "Can you guys do that for me? ♥"
    "Some more donations start rolling in."
    show cut t_streaming_4 with dissolve
    t "Come on guys... we're almost there ♥"
    "NotAWeirdo99" "Show the boobs already!"
    "AlexBrant121200" "YEAH! Get naked too!"
    t "Come now guys, everything has its time and place."
    t "And the place is right here, and the time is when we reach our goal."
    "Someone else donates more coins, reaching the goal."
    t "See guys, that wasn't that hard ♥"
    t "Now... I'll give what you guys want..."
    t "Ready?"
    pause 1
    show cut t_streaming_5 with dissolve
    pause 1.9   
    show cut t_streaming_5s with dissolve
    t "Wasn't that worth the wait? ♥"
    pt "Wow... It's not the first time I see them, but [t.name] got some great tits!"
    pt "The guys in chat seems to agree..."
    "4v4ng3r" "UR SO HOT!!"
    "Jonny34R" "I WANNA SUCK ON THOSE TITTIES"
    t "Thank you so much guys ♥"
    show cut t_streaming_6 with dissolve
    t "But I've got another place that needs attention..."
    t "Can you guys help me reach the next goal? ♥"
    "Almost instantly, someone named BigTitRichGF donates a whole bunch of coins."
    t "Thanks BigTitRichGF! ♥"
    t "Wow, that was a lot! That's worth a whole show!"
    t "You guys have to thank BigTitRichGF, everything from now on is thanks to him!"
    t "I won't keep you guys waiting..."
    show cut t_streaming_7 with dissolve
    pause 1
    t "What do you guys think of my pussy? ♥"
    "HardPP69" "I'll fuck that hard!"
    "NotAPony" "The best pussy on this site!"
    t "Thank you guys ♥"
    show cut t_streaming_8 with dissolve
    t "But maybe you want to see my ass too?"
    "The chat gets out of control."
    pt "Wow, [t.name]'s ass!"
    t "Come on guys..."
    show cut t_streaming_9 with dissolve
    t "Maybe it's better for you like this?"
    t "Or maybe..."
    show cut t_streaming_10 with dissolve
    t "You guys prefer if I show it like this?"
    "ARandomDude" "LET'S SEE IT IN ACTION!"
    "ElectroCorn11" "Yeah! Masturbate for us!"
    t "There's no helping you guys, is there?"
    t "Sure, let me just change the camera ♥"
    scene black with dissolve
    pause 1
    show cut t_streaming_11 with dissolve
    t "Hmm... I'm already wet ♥"
    "XtremeHRD" "Wow, I can't believe it!"
    "SimpSimpGo" "You're amazing!"
    t "Thank you guys ♥"
    t "Knowing you are all watching me..."
    t "It feels so good!"
    t "So why don't we..."
    show cut t_streaming_12 with dissolve
    t "...go a little bit faster?"
    "You can now hear her wet sounds and her soft moaning."
    t "Hmmm... Ahh..."
    t "This feels so good!"
    t "Being watched like this... feels amazing!"
    show cut t_streaming_13 with dissolve
    t "I... can't control myself!"
    t "I want you all to watch... Me fingering my pussy..."
    t "I want to feel your eyes on me!" 
    t "I can only think... if one of them are watching..."
    show cut t_streaming_14 with dissolve
    t "Ohhhh!! If one of them are watching... It would be amazing!"
    t "Hhhhmmm.... Aaaah.... I want them to see me!"
    t "I want them to see the pervert teacher they have!"
    t "I want to- I want to...."
    t "Oooohh! I'm almost there..."
    t "I'M COMING!!!"
    show cut t_streaming_15 with dissolve
    pause 2.26
    show cut t_streaming_16 with dissolve
    t "Ohhh... Mhmm..."
    t "Oh god that felt good."
    t "Hmm... and the chat?"
    "People in the chat have gone crazy, she received multiple donations."
    t "Ok guys... Ah..."
    show cut t_streaming_17 with dissolve
    t "That is all for today..."
    t "I hope you guys had as much fun as me ♥"
    t "Mhm... I'm spent..."
    t "S-see you next time..."
    scene black with dissolve
    "[t.name] closes the stream."
    pt "That giant, gorgeous pervert!"
    pt "This was amazing!"
    pt "How am I supposed to sleep after this?"

    "After taking care of a boner, you come back to bed."


    window hide
    $ renpy.end_replay()
    $ unlock_scene("t_streaming")
    $ unlock_achievement("a_t_streaming")
    $ pass_time(1)
    jump my_room

label t_dream:

    $start_replay()

    scene black with dissolve
    "..."
    "......"
    "........."

    image cut t_dream_1 = Movie(play="cut t_dream_1.webm")
    image cut t_dream_2 = Movie(play="cut t_dream_2.webm")
    image cut t_dream_3 = Movie(play="cut t_dream_3.webm")

    "You feel a strange sensation in your groin."
    pt "Uh... It feels good..."
    play music m_sexy
    pt "W-what's going on..?"
    show cut t_dream_1 with dissolve
    p "!!!"
    p "W-wait, it's C-[t.name]!"
    t "What's the matter? Are you going to cum already?"
    p "It's not that... w-wait, how did I end up here?"
    p "I can't move!"
    t "That's right, stand still right there."
    t "Let me do all the work..."
    t "Your face is all red, do you know that?"
    t "I wanna see you cum [p.name]."
    p "Wait, I'm-"
    show cut t_dream_2 with dissolve
    t "No talking!"
    t "Don't you see I'm doing something important over here?"
    t "You're going to lay still and cum for me, is that clear?"
    p "Ok..."
    t "No talking!"
    "You nod."
    t "That's better!"
    t "Just enjoy what I'm doing for you."
    pause 5
    t "That's right, just like this."
    t "Why don't we move on to something more stimulating?"
    show cut t_dream_3 with dissolve
    t "You know, I really can't wait to taste this cock."
    t "But there's something we need to do before that..."
    pause 2
    t "I need you to beg for it."
    t "You can use your voice now..."
    t "Beg for me to swallow this cock whole!"

    menu:
        "Defy her":
            p "It's you who's gonna need to beg now!"
            "As you start to move onto her..."
        "Beg for it":
            p "Please put my cock in your mouth!"
            t "That's right..."
            "As her mouth reaches close to your cock..."
    stop music
    scene bg room_midnight
    pause 2
    p "FUCK, WAS THAT JUST A DREAM!?"
    p "Fuck fuck fuck fuck."
    p "I'll have her pay for that! That pervert teacher will pay!"

    "Gone from horny to furious, you try to go back to sleep."
    scene black with dissolve
    p "Fucking pervert..."
    pause 2

    
    $ renpy.end_replay()
    $ unlock_scene("t_dream")
    $girls_menu = True
    $ renpy.notify("Unlocked scenes will be available on the girls page (check the menu)")

    jump go_to_sleep

label t_table:


    $start_replay()

    "You notice a weird sound coming from the classroom."
    pt "Wait... is this what I think it is?"
    "You crouch by the door, and slide it slightly open."

    image cut t_table_1 = Movie(play="cut t_table_1.webm")
    image cut t_table_2 = Movie(play="cut t_table_2.webm")
    image cut t_table_3 = Movie(play="cut t_table_3.webm")
    image cut t_table_4 = Movie(play="cut t_table_4.webm")
    image cut t_table_5 = Movie(play="cut t_table_5.webm")
    image cut t_table_6 = Movie(play="cut t_table_6.webm")
    image cut t_table_7 = Movie(play="cut t_table_7.webm")

    play music m_sexy
    show cut t_table_1 with dissolve
    t "Hmm... Ah...."
    pt "As I imagined, it's [t.name] masturbating again!"
    pt "This time she waited until everyone got out, at least."
    pt "But hell... that pervert has a really nice ass!"
    pt "Is she... humping the classroom's desk?"
    show cut t_table_2 with dissolve
    t "Ohh, yes..."
    t "This makes me feel ... like a student again!"
    t "Mhhmmm, so good!"
    show cut t_table_3 with dissolve
    t "Hhmm... and those girls... were here just now..."
    t "They can't even imagine what I'm doing in their desks!"
    t "Mhhhmm! And they're gonna sit here..."
    t "Aaahh! They won't even know!"
    show cut t_table_4 with dissolve
    t "I-I... can't contain myself!"
    t "Ahh... This is too lewd!!"
    t "I-I... I love this!! Mhhhhmmm!"
    t "I'm gonna..."
    t "I'm gonna cummmmmm!!!"
    t "Mmmmhhhhhhmmmmmm!"
    show cut t_table_5 with dissolve
    pause 3.76
    show cut t_table_6 with dissolve
    t "Ahf.. Ah... This feels soooo good..."
    t "Uhf... I'm out of breath..."
    t "Wow... that was intense!"
    show cut t_table_7 with dissolve
    t "I won't even clean my juices! They won't know, but I'll know!"
    t "I need to control myself next class..."
    t "This is gonna be so hot!"
    t "Hmhm.. I just love my job!"
    t "I love those girls!"
    t "I love this all!"
    
    scene bg hallway_night with dissolve

    pt "And I love seeing all of this, [t.name]."
    pt "God, she's a hopeless pervert!"
    pt "Some day I'll have to teach her a lesson!"
    pt "..."
    pt "Heh, 'teach' her a 'lesson'..."

    scene black with dissolve

    "You get out of the school grounds without [t.name] noticing you."
    
    $ renpy.end_replay()
    $ unlock_scene("t_table")    
    $ unlock_achievement("a_t_table")
    $ pass_time(1)
    jump front_gate

label t_got_girls:
    play music m_calm_2
    t "So, how's your luck with the girls?"
    p "Quite good actually."
    p "I've had a chat with all of them, and they're all quite nice."
    p "I think we've got something here."
    show t sexy with dissolve
    t "I told you they would be interested in you!"
    show t crossarms with dissolve
    play music m_funky
    t "So... any lewd talk yet?"
    p "You really don't waste time, do you?"
    show t serious_advert with dissolve
    t "You know how it is."
    p "Yeah, I'm aware."
    p "But no, I just got to know them."
    p "I don't think we're there yet."
    show t neutral with dissolve
    t "I see..."
    show t crossarms with dissolve
    t "Maybe you should try to find them outside of school."
    show t serious with dissolve
    t "Actually..."
    hide t with dissolve
    t "One second."
    "Claire rummages around her table, and comes back with a piece of paper."
    show t uniform c neutral with dissolve
    t "Here, have this."
    p "... and this is what, exactly?"
    show t angry with dissolve
    t "Can't you read? It's a schedule."
    show t serious with dissolve
    t "I've asked them to fill in their schedule on the application form."
    show t smug with dissolve
    t "With this you should be able to know where they go when out of class."
    p "I'm getting some serious stalker vibes from this."
    play sound s_thud
    show t scolding with vpunch
    t "Come on! It's not their address or anything!"
    show t sexy with dissolve
    t "Besides, I think they'll all be pretty happy to bump into you."
    p "How can you be so sure?"
    show t smug with dissolve
    t "Let's call that a woman's intuition."
    p "I don't know, it seems more like a pervert's wishful thinking..."
    show t angry with dissolve
    t "What did you say!?"
    p "N-Nothing!"
    show t serious with dissolve
    t "Hmpf..."
    menu:
        "Ask for a reward":
            play music m_sexy
            p "So..."
            p "Where's my reward?"
            show t angry with dissolve
            t "What are you talking about? I just gave it to you."
            show t sexy with dissolve
            t "Or were you thinking about something else?"
            p "Well... you know how it is..."
            show t smug with dissolve
            t "I sure do."
            show t serious with dissolve
            t "But I'm sorry to disappoint you, you still haven't given me anything worthy of a reward."
            show t serious_advert with dissolve
            t "I'll accept what you've done until now as payment for me showing my boobs."
            show t serious with dissolve
            t "But you'll only get a reward if you bring me something lewd. Got that?"
            p "Yep, get something lewd, show it to you."
            pt "Well... it was worth a shot."
    pt "And speaking of worth a shot..."
    menu:
        "Try to hit on [t.name]":
            p "..."
            p "So... [t.name]..."
            p "How are you doing?"
            show t angry with dissolve
            play music m_funky
            t "Don't even try to pull that on me. Get out already, I've got work to do."
            p "You could at least play along for the funsies."
            scene bg office_night_t with dissolve
            "[t.name] goes back to her desk."
            t "Working. No time for this. Get out."
            t "Come back when you've got something good."
            p "You're no fun..."
    scene black with dissolve
    $ increase_affection("t",1,"You can now walk freely around town and skip class!")
    "You're closer to [t.name]!"
    stop music fadeout 4.0
    pt "Well... at least I'm on the right track."
    pt "This schedule thing might help me out big time."
    $ renpy.notify("You can now see the girls on the map!")
    $ can_see_girls = True
    pt "Time to get going."
    jump main_map 

label t_claim_girlfriend:
    stop music fadeout 4.0
    $ whatGirl_id = close_to_girl[close_to_girl_lenght_previous]
    $ whatGirl = globals()[whatGirl_id]
    $ whatGirl_first = globals()[close_to_girl[0]]
    #"The girl is [whatGirl.name]"
    #"She's your GF number [close_to_girl_lenght]"
    if(close_to_girl_lenght>=1 and t.affection==1):

        jump t_claim_first
    elif(close_to_girl_lenght>=2 and t.affection==2):

        #Bugfix:
        $ unlock_scene("t_office_handjob")
        jump t_claim_second

    elif(close_to_girl_lenght>=3 and t.affection==3):

        jump t_claim_third

    
    elif(close_to_girl_lenght>=4 and t.affection==4):

        jump t_claim_fourth

    
    elif(close_to_girl_lenght>=5 and t.affection==5):

        jump t_claim_fifth

    else:
        dev "Hey! This is as far as you can go with Claire in this version!"
        dev "Check Patreon for the latest version!"
        dev "There's probably more stuff for you to find out, check the GIRLS and INFO menu for hints!"
        jump hallway

label t_claim_first:
    t "So, any updates?"
    p "Well, in fact I do."
    play music m_sexy
    p "I've got a picture from [whatGirl.name]."
    show t smug with dissolve
    t "Oh, that's great!"
    show t c smug with dissolve
    t "So, where is it? Let me see!"
    pt "I don't know about that."
    pt "[whatGirl.name] sent the picture to me, and I don't want to break her trust."
    pt "I may have agreed to it before getting to know [whatGirl.name], but now things have changed."
    pt "[t.name] is not gonna like it..."
    menu:
        "Refuse":
            p "No."            
            show t angry with dissolve
            play music m_tense_2
            t "The hell do you mean 'no'!?"
            p "I don't want to show it to you."
            if(whatGirl==pr):
                p "[whatGirl.name] is really cute and dedicated."
                p "And she's really fun to be around with!"
            if(whatGirl==ot):
                p "[whatGirl.name] is really cute and fun and precious."
                p "And I really like to spend time with her!"
            if(whatGirl==sh):
                p "[whatGirl.name] is really cute and fun and precious."
                p "And I really like to spend time with her!"
            if(whatGirl==sp):
                p "[whatGirl.name] is really cute and fun and precious."
                p "And I really like to spend time with her!"
            if(whatGirl==oj):
                p "[whatGirl.name] is really cute and fun and precious."
                p "And I really like to spend time with her!"
            p "And I'm starting to like her already."
            p "We even have a date coming up!"
            p "I can't do this to her..."
            p "And I don't want to ruin my chances just because of you!"        
            show t angry with dissolve
            t "..."
            t "So you fell in love with her?"
            menu:
                "Yes":
                    p "Yes."
                "I like her":
                    p "Not yet, but I like her already."
            show t serious with dissolve
            t "Well..."
            pause 2
            play music m_calm_1
            show t serious_advert with dissolve
            t "It can't be helped then."
            show t facepalm with dissolve
            t "God, you're a guy, and a pervert still, but you can still say these things with a straight face, huh?"
            show t neutral with dissolve
            t "Way to prove me wrong, kid."
            p "I also don't want you to keep perv-"
            show t serious with dissolve
            t "Yeah, I know. I'll stop perving out over her."
            show t serious_advert with dissolve
            t "I may be a pervert, but I'm not... you know, THAT pervert."
            show t crossarms with dissolve
            t "But hey, if you two have something going on, best of luck to you."
            show t handhip with dissolve
            t "Let me know if there's something I can do to help."
            show t serious_advert with dissolve
            t "[whatGirl.name] is surely a lucky girl..."
            pt "That was... smoother than I expected, huh?"
            pt "Looks like [t.name] has a soft side to her."
            pt "I wasn't expecting this from a pervert like her."   
            show t serious with dissolve
            t "So..."
            play music m_sexy
            show t crossarms with dissolve
            t "Do you still want your reward?"
            pt "And there it is."
            p "What do you mean?"
            show t serious_advert with dissolve
            t "I've told you I'd give you a reward once you've got something lewd."
            show t blush with dissolve
            t "I-I can't just break a promise like that!"
            show t serious_advert with dissolve
            t "So, do you still want it?"
        "Show it":
            pt "Well, I had agreed to do it before..."
            pt "It's not like she's naked in the picture either."
            p "Here."
            "You show the picture to [t.name]."
            show t neutral with dissolve
            t "Let's see..."
            image show_nude = "cut [whatGirl_id]_nude_1.jpg"
            show black
            show show_nude 
            with dissolve
            pause
            hide black
            hide show_nude 
            show t sexy 
            with dissolve
            t "Oh, this is niiiiiice."
            show t smug with dissolve
            t "She's got quite a body huh?"
            p "She sure does."
            show t sexy with dissolve
            t "[whatGirl.name] must be really into you if she's willing to send you that."
            show t crossarms with dissolve
            t "Seems like you're actually good at your job."
            p "Why, you thought I wouldn't do it?"
            show t serious_advert with dissolve
            t "Not gonna lie, I was kinda gambling on that one."
            show t crossarms with dissolve
            t "But now..."
            show t smug with dissolve
            t "Are you ready for your reward?"
            pt "And there we go."
    
    $ close_to_girl_lenght_previous+=1  
    menu:
        "Yes":
            p "If you put it like that I can't exactly refuse, you know."
            show t sexy with dissolve
            t "Fufu, that's the idea."
            t "Sit down."
            jump t_office_handjob
        "No":
            stop music
            p "Not really."
            show t angry with dissolve
            t "Hmpf."
            show t serious with dissolve
            t "Well, it's your choice."
            t "Now, I have to go back to work."
            t "You can leave already."    
            $increase_affection("t",1)
            $unlock_scene("t_office_handjob")   
            $pass_time   
            jump front_gate

label t_claim_second:
    t "So, any updates?"
    p "Well, yes."
    play music m_sexy
    p "I've got a picture from [whatGirl.name]."
    show t smug with dissolve
    t "Oh, that's great!"
    show t c handhip with dissolve
    t "So you're going to show it to me this time?"
    pt "I don't know..."
    pt "I feel this is just like it was before..."
    pt "[whatGirl.name] sent it to me and it would be a dick move to spread it around."
    menu:
        "Refuse":
            p "I don't think I should do this."
            stop music
            show t angry with dissolve
            t "..."
            play music m_tense_2
            show t serious with dissolve
            t "Ok, seriously, you've got to help me understand."
            show t angry with dissolve
            t "Weren't you in love with [whatGirl_first.name] or something?"
            p "I mean, yeah, but turns out [whatGirl.name] is also-"
            play sound s_thud
            show t scolding with vpunch
            t "Aren't you getting too cocky?"
            show t angry with dissolve
            t "Going after multiple girls like that."
            pt "Oh, I think this time I got her mad."
            pt "But seriously, what's the problem of me liking [whatGirl.name] too?"
            pt "I gotta be firm on this."
            stop music
            p "And what would you know about that?"
            p "You've literally set this up so you could be with multiple girls."
            p "So why is that a problem when I do it!?"
            play music m_funky
            show t surprised with dissolve
            t "I mean, it's not really, but-"
            p "I just like [whatGirl.name] too, ok? Can't you just accept that like you did last time?"
            show t serious_advert with dissolve
            t "Well... I can..."
            show t blush with dissolve
            t "I'm not gonna get between you..."
            show t serious_advert with dissolve
            t "I'm just..."
            p "Just what!?"
            t "..."
            stop music
            show t angry with dissolve
            t "Busy."
            t "Busy with work."
            pt "What? I got the feeling she was about to say something else..."
            play music m_sexy
            show t serious with dissolve
            t "Yeah, I'm just busy, so just drop your pants and let us get this over already."
            p "Oh, we're still doing this?"
            play sound s_thud
            show t scolding with vpunch
            t "Just drop them already!"
            show t serious_advert with dissolve
            t "I don't have all night, you know?"
        "Show it":
            pt "I can't really go back on my word now."
            pt "It's not like she's showing her face or anything."
            pt "It should be safe, right?"
            p "Here."
            "You show the picture to [t.name]."
            show t neutral with dissolve
            t "Let's see..."
            image show_nude = "cut [whatGirl_id]_nude_1.jpg"
            show black
            show show_nude 
            with dissolve
            pause
            hide black
            hide show_nude 
            show t sexy 
            with dissolve
            t "Would you look at that!"
            show t smug with dissolve
            t "I wouldn't guess she was that daring."
            show t crossarms with dissolve
            t "Now [whatGirl.name] too is interested in you, huh?"
            show t serious with dissolve
            t "This was a lot easier that it was supposed to..."
            pt "Strange, this time [t.name] seems a bit annoyed."
            p "Isn't that a good thing?"
            show t serious_advert with dissolve
            t "W-well, it is."
            show t angry with dissolve
            t "Just don't get too cocky."
            pt "She's definitely annoyed."
            show t sexy with dissolve
            t "And speaking about cock..."
            pt "There we go."
            pt "She just turns on a dime in times like this, huh?"
            show t smug with dissolve
            t "Are you ready for your reward?"
    
    $ close_to_girl_lenght_previous +=1

    menu:
        "Accept":
            p "Well, if you insist."
            show t sexy with dissolve
            t "Finally."
            jump t_office_blowjob
        "Refuse":
            stop music
            p "I don't know, I don't this this is the right time."
            show t angry with dissolve
            t "Hmpf."
            show t serious with dissolve
            t "Well, it's your choice."
            t "Now, I have to go back to work."
            t "You can leave already."    
            $increase_affection("t",1)
            $unlock_scene("t_office_blowjob")   
            $pass_time   
            jump front_gate

label t_claim_third:
    t "So, any updates?"
    p "Well, yes."
    play music m_sexy
    p "I've got a picture from [whatGirl.name]."
    show t smug with dissolve
    t "Oh, that's great!"
    show t c handhip with dissolve
    t "Let me see."
    pt "I'm still on the fence about this."
    pt "[whatGirl.name] trusted me enough to send this picture right?"
    pt "Should I really go on showing it to other people?"
    show t serious with dissolve
    t "Are you gonna show me or what?"
    menu:
        "Refuse":
            p "Hey, [t.name]."
            p "I don't think I'm gonna show this one."
            stop music
            show t angry with dissolve
            t "..."
            t "Ok buddy, we need to talk."
            play music m_tense_2
            show t serious with dissolve
            t "I can understand you being protective of one girl."
            show t angry with dissolve
            t "Heck, even of two."
            show t serious with dissolve
            t "But you can't just care that much for three girls at the same time."
            p "I mean... why not? I like them all."
            play sound s_thud
            show t scolding with vpunch
            t "THAT'S THE PROBLEM, IDIOT!"
            play sound s_thud
            show t scolding with vpunch
            t "You're a guy! You aren't SUPPOSED to care!"
            p "What should I do then!?"
            p "Force myself to NOT like them?"
            show t angry with dissolve
            t "Yeah, maybe!"
            p "The fuck am I supposed to do that!?"
            t "..."
            play music m_calm_1
            show t serious with dissolve
            t "Fuck."
            t "Can't you just..."
            show t serious_advert with dissolve
            t "Be a dick, or something?"
            p "What, are you jealous?"
            show t angry with dissolve
            t "Of you? As if."
            show t serious_advert with dissolve
            t "I'm just a bit stressed, that's all."
            show t facepalm with dissolve
            t "Just..."
            show t serious_advert with dissolve
            t "Just drop your pants already, would you?"
            show t serious with dissolve
            t "Let's get this over with."
        "Show it":
            pt "Or is this really such big a deal?"
            pt "I mean, she didn't SAY I couldn't show it, right?"
            pt "How different is this from she posting a sexy pic on social media anyway?"
            show t angry with dissolve
            t "Hey, Earth to [p.name]."
            t "I just asked you a question."
            p "Oh, sorry."
            p "Here it is."
            "You show the picture to [t.name]."
            show t neutral with dissolve
            t "Good..."
            image show_nude = "cut [whatGirl_id]_nude_1.jpg"
            show black
            show show_nude 
            with dissolve
            pause
            hide black
            hide show_nude 
            show t sexy 
            with dissolve
            t "Oh, that is sexy!"
            show t serious with dissolve
            t "This must mean..."
            play music m_tense_2
            show t serious_advert with dissolve
            t "Another girl fell for you, huh?"
            p "I mean... wasn't this exactly what you wanted?"
            p "With the whole deal and everything."
            show t angry with dissolve
            t "Where is all that sass coming from?"
            p "I wasn't trying to be sassy, that was a serious question."
            show t facepalm with dissolve
            t "You know what? I'm not really in the mood for discussing this right now."
            play music m_sexy
            show t serious_advert with dissolve
            t "Just drop your pants already, would you?"
            show t serious with dissolve
            t "Let's get this over with."
    
    $close_to_girl_lenght_previous +=1
    menu:
        "Accept":
            p "I mean... sure."
            show t smug with dissolve
            t "Lay down."
            jump t_office_titjob
        "Refuse":
            stop music
            p "I don't know, I don't this this is the right time."
            show t angry with dissolve
            t "Hmpf."
            show t serious with dissolve
            t "Well, it's your choice."
            t "Now, I have to go back to work."
            t "You can leave already."    
            $increase_affection("t",1)
            $unlock_scene("t_office_titjob")
            $pass_time   
            jump front_gate

label t_claim_fourth:
    t "..."
    show t serious_advert with dissolve
    t "Let me guess, you got another picture?"
    p "Yeah."
    play music m_tense_2
    show t angry with dissolve
    t "From another girl, right?"
    p "Y-yeah..."
    pt "Why do I feel she's getting angry?"
    p "I've got a picture from [whatGirl.name]."
    show t serious with dissolve
    t "Show it."
    pt "It's just like the previous times."
    pt "But this time [t.name] seems to be in a bad mood."
    pt "Should I still do it?"
    show t angry with dissolve
    t "So?"
    menu:
        "Refuse":
            p "I don't think I-"
            play sound s_thud
            show t c scolding with vpunch
            t "SO WHY DO YOU EVEN COME HERE!?"
            play sound s_thud
            show t c scolding with vpunch
            t "IS THIS FUN FOR YOU!?"
            play sound s_thud
            show t c scolding with vpunch
            t "DO YOU GET OFF ON THIS!?"
            p "Hey, calm down!"
            p "The fuck is wrong with you?"
            p "Wasn't this the whole thing the deal?"
            show t angry with dissolve
            t "Don't try to play me."
            p "Play you!?"
            p "You were the one that asked me to get close to the girls!"
            p "You were the one who said we could work together!"
            p "Y-yeah, you also asked me to show you their nudes, but how can I do that if I like them already!?"
            show t serious with dissolve
            t "So you're the only one that can get upset with this?"
            show t angry with dissolve
            t "Am I not allowed to get mad when you don't do your part properly!?"
            p "Come on [t.name], this can't possibly be about the nudes!"
            p "If it was you would be making a fuss back when I told you about [whatGirl_first.name]!"
            play sound s_thud
            show t c scolding with vpunch
            t "SO WHAT IF IT ISN'T!?"
            play sound s_thud
            show t c scolding with vpunch
            t "CAN'T I JUST BE ANGRY!?"
            play sound s_thud
            show t c scolding with vpunch
            t "WHO THE FUCK DO YOU THINK YOU ARE!?"
            play sound s_thud
            show t c scolding with vpunch
            t "YOU COME INTO MY OFFICE, BRAG THAT EVERYONE LOVES YOU NOW, AND I'M SUPPOSED TO DO WHAT!?"
            p "Well, not everyone, I still haven't got close t-"
            play sound s_thud
            show t c scolding with vpunch
            t "THAT'S BESIDE THE POINT, IDIOT!"
            show t angry with dissolve
            t "Just..."
            stop music fadeout 4.0
            show t serious with dissolve
            t "Just get out, will you?"
            show t serious_advert with dissolve
            t "I'm not exactly in the best mood, okay?"
            t "Just get out, we can talk later."
            pt "[t.name] isn't making any sense."
            pt "She's mad at me, but it's not because of the nudes thing."
            pt "She's been cool with it the other times."
            pt "Heck, she even offered a titjob last time!"
            pt "There's no way she could have got this mad in the meantime."
           
        "Show it":
            p "Ok, here it is."
            "You show the picture to [t.name]."
            show t c serious with dissolve
            t "Hmpf."
            image show_nude = "cut [whatGirl_id]_nude_1.jpg"
            show black
            show show_nude 
            with dissolve
            pause
            hide black
            hide show_nude 
            show t blush 
            with dissolve
            t "So, [whatGirl.name] fell for you too..."
            p "Wasn't that... the whole point?"
            show t angry with dissolve
            t "Of course it was!"
            show t serious with dissolve
            t "Good for you, you fucking bastard."
            p "Wait, what!?"
            pt "Why is she calling me names all of a sudden?"
            pt "She calls me a pervert all the time, but this felt serious."
            pt "She's... angry?"
            p "The fuck's wrong with you?"
            p "Why are you acting this way out of nowhere?"
            show t angry with dissolve
            t "Because I felt like it."
            t "Isn't this good enough for you?"
            p "[t.name], I'm not getting you."
            p "Didn't I just do what you asked? Why are you mad with me?"
            play sound s_thud
            show t c scolding with vpunch
            t "YOU WEREN'T SUPPOSED TO BE THIS GOOD, IDIOT!"            
            play sound s_thud
            show t c scolding with vpunch
            t "HOW THE FUCK CAN EVERY SINGLE GIRL FALL FOR YOU!?"
            p "Well, not everyone, I still haven't got close t-"
            play sound s_thud
            show t c scolding with vpunch
            t "THAT'S BESIDE THE POINT, IDIOT!"
            show t angry with dissolve
            t "Just..."
            stop music fadeout 4.0
            show t serious with dissolve
            t "Just get out, will you?"
            show t serious_advert with dissolve
            t "I'm not exactly in the best mood, okay?"
            t "Just get out, we can talk later."
            pt "[t.name] isn't making any sense."
            pt "She's mad at me, but all I've done was according to her."
            pt "She wasn't this mad last time, right?"
            pt "Heck, she even offered me a titjob!"
            pt "There's no way she could have got this mad in the meantime."
   
            
    p "Okay, okay..."
    menu:
        "Ask for a reward":
            p "But..."
            p "How about my reward?"
            play sound s_thud
            show t c scolding with vpunch
            t "GET"
            play sound s_thud
            show t c scolding with vpunch
            t "THE FUCK"
            play sound s_thud
            show t c scolding with vpunch
            t "OUT!!!"
            scene black with dissolve
            "[t.name] pushes you outside her office and slams the door."
            pt "That might have been a bad move on my part."
        "Just leave":
            p "I'm leaving now."
            scene black with dissolve
            pt "I still don't know what's gotten into her."
            pt "Maybe it's not about me, but about the girls instead?"
            pt "I don't know, gotta figure this out later."
    
    $close_to_girl_lenght_previous +=1        
    $increase_affection("t",1, "You and Claire got... closer? Maybe?")
    $pass_time(1)
    jump front_gate

label t_claim_fifth:
    t "..."
    play music m_tense_2
    show t angry with dissolve
    t "Let me guess, now [whatGirl.name] is into you too?"
    p "Y-yes."
    t "And you will show me her picture?"
    menu:
        "No":
            p "N-no, I won't..."
            show t facepalm with dissolve
           
        "Yes":
            p "H-here it is..."
            "You show the picture to [t.name]."
            show t f serious with dissolve
            t "Hmpf."
            image show_nude = "cut [whatGirl_id]_nude_1.jpg"
            show black
            show show_nude 
            with dissolve
            pause
            hide black
            hide show_nude 
            show t facepalm 
            with dissolve
    
    t "Just as I feared."
    show t serious with dissolve
    t "You finally done it."
    show t angry with dissolve
    t "Now everyone loves you! Isn't that FUN?"
    "Her tone suddenly became aggressive."
    p "Hey [t.name], I don't get why you're so mad."
    p "Maybe if we could talk-"
    show t c with dissolve
    "[t.name] gets really close to you."
    p "Um... [t.name]?"
    play sound s_thud
    scene black with vpunch
    p "Ahk!"
    "[t.name] pushes you, and you fall on the floor."
    p "The hell is this [t.name]!?"
    t "Punishment."
    p "W-what!?"
    pt "I feel like this 'punishment' is gonna be a sex thing."
    pt "Should I stay down or should I get up and get this over with?"

    
    $close_to_girl_lenght_previous +=1     
    
    menu:
        "Stay down":
            pt "Let's see how far this takes me."
            jump t_office_sex

        "Get up":
            scene bg office_night with dissolve
            "You get up."
            p "I don't think this is funny, [t.name]."
   
  
    
    
    $ unlock_scene("t_office_sex")     
    $increase_affection("t",1, "You and Claire got closer.")
    $pass_time(1)
    jump t_claim_conclusion

label t_claim_conclusion:
    scene bg office_night
    show bg at blurTransform
    show t uniform f serious_advert 
    with dissolve
    stop music
    t "I-I guess that didn't go as I expected..."
    p "You think!?"
    p "Seriously, [t.name], can't we just talk?"
    p "You're mad with me but won't tell me why, yet you still offer sex whenever."
    p "You said it's not about the nudes thing, so what is it?"
    p "You weren't mad at the beginning, so what gives?"
    play music m_calm_2
    show t blush with dissolve
    t "I-..."
    show t serious_advert with dissolve
    t "Hmpf, I don't know how to explain this."
    show t serious with dissolve
    t "Not in a way that a brat like you would understand, that is."
    pt "Guess she's finally opening up, in a roundabout way."
    menu:
        "Are you jealous of me?":
            p "Could it be that you're jealous of me?"
            play sound s_thud
            show t scolding with vpunch
            t "Of course not, you dingus!"
        "What is it?":
            p "So what is it?"
            show t blush with dissolve
            t "I don't know how to say it..."
    show t serious_advert with dissolve
    t "I kinda..."
    t "... envy the girls a little bit."
    p "What?"
    p "But you were ok when they started-"
    play sound s_thud
    show t c scolding with vpunch
    t "I'm not *jealous* of them, you idiot."    
    show t serious_advert with dissolve
    t "I like perving over them, but it's not like I've claimed them or anything."
    show t blush with dissolve
    t "In fact... I actually envy them."
    p "I still don't get it."
    show t angry with dissolve
    t "Seriously, you're really *that* dense?"
    show t serious with dissolve
    t "Do I really have to say all the words?"
    menu:
        "Yes, please?":
            p "That would actually help a lot, because I'm still in the dark."
            show t facepalm with dissolve
            t "Fuck, I don't deserve this."
            show t serious_advert with dissolve
            t "It started when you and [whatGirl_first.name] got closer."
            p "But you didn't get angry that time."
            show t serious with dissolve
            t "No, I didn't."
            show t neutral with dissolve
            t "In fact I was quite happy for her."
            show t serious_advert with dissolve
            t "I mean... when I saw how much you cared for her, that is."
            show t serious with dissolve
            t "It's not exactly easy to find a decent guy these days, especially for girls your age."
            show t blush with dissolve
            t "And apart for being a pervert, you're actually a pretty decent guy."
            show t serious_advert with dissolve
            t "I could tell that you actually cared for her."
            p "Ok, but why did this bother you?"
            show t serious with dissolve
            t "It didn't at first."
            show t angry with dissolve
            t "But then you started getting closer to the other girls too."
            show t smug with dissolve
            t "And I thought to myself: 'See, he's as bad as any other guy'"
            show t sexy with dissolve
            t "He's already bored of her, he will throw her away any moment now."
            show t surprised with dissolve
            t "But then you didn't!"
            show t serious_advert with dissolve
            t "Not only that, but you seemed to care for all the girls the same way you cared about [whatGirl_first.name]."
            show t blush with dissolve
            t "And that... got to me."
            show t serious_advert with dissolve
            t "See, I also was a teen once."
            show t angry with dissolve
            t "And I didn't have... the best experiences with guys back then."
            show t facepalm with dissolve
            t "Fuck, I've let myself get fooled so many times..."
            t "I was so naive back then."
            show t blush with dissolve
            t "But then... I started to get frustrated."
            show t angry with dissolve
            t "Like... why were you so nice with them? Couldn't you be a dick at least once in a while?"
            
        "Give me the summary":
            p "I'd settle for the quick version."
            show t serious_advert with dissolve
            t "See, it's not exactly easy to find a decent guy these days, especially at your age."
            show t blush with dissolve
            t "And apart for being a pervert, you're actually a pretty decent guy."
            show t serious_advert with dissolve
            t "I thought you were gonna be a dick and throw the girls away, but you actually cared about them."
            show t serious with dissolve
            t "And I... didn't have the best experiences when I was your age."
            show t blush with dissolve
            t "So I got frustrated."

    show t serious_advert with dissolve
    t "Then I realized that... I wanted to have had what you're having right now."
    show t serious with dissolve
    t "And if I had found a guy like you back then, maybe I would've had it."
    show t angry with dissolve
    t "And that thought made me very, very angry."
    pt "So it seems she's been through some stuff."
    pt "And started getting frustrated when she saw the girls having what she didn't."
    pt "But still, that doesn't explain why she would get mad at me, specifically."
    p "I understand [t.name], but still..."
    p "Why did you get mad at me for it? I didn't do anything wrong..."
    play sound s_thud
    show t scolding with vpunch
    t "OH, I DON'T KNOW! MAYBE BECAUSE WHEN I WAS HAVING A CRISIS YOU BARGED INTO MY OFFICE TO GLOAT!"
    play sound s_thud
    show t scolding with vpunch
    t "'LOOK AT ME, I'M HAVING SO MUCH FUN WITH MY FIVE GIRLFRIENDS AND MY GIANT COCK!'"
    p "Hey, I never said that!"
    show t angry with dissolve
    t "Yeah, but that's how it felt like."
    show t facepalm with dissolve
    t "Uhf..."
    show t serious_advert with dissolve
    t "Sorry for being unreasonable."
    show t serious with dissolve
    t "This is something I needed to work through by myself."
    show t serious_advert with dissolve
    t "It was wrong of me to take it all on you."
    show t blush with dissolve
    t "S-sorry for that."
    p "Hey, it's ok."
    p "It was not... *that* big a deal."
    p "And since we could talk this through... I'm assuming we're ok now?"
    show t crossarms with dissolve
    t "Yeah, I think so."
    p "Good to know."
    p "But I'm still curious..."
    p "Why the sex stuff then? If you were so mad at me?"
    show t serious_advert with dissolve
    t "Well... I was angry, but there's nothing wrong with having a small taste, right?"
    t "I mean... you do have a really nice cock."
    pt "So her horniness was stronger then her anger."
    pt "I forgot who I was talking to..."
    p "So we're cool now?"
    show t neutral with dissolve
    t "Yes, we're cool."
    show t crossarms with dissolve
    t "I'll still help you out with the girls, and I'll still be here if you need anything."
    show t serious_advert with dissolve
    t "I ended up getting invested in you guys..."
    p "So that's it then?"
    show t neutral with dissolve
    t "Yeah, that's all."
    t "You should go already, it's already later than usual."
    show t crossarms with dissolve
    t "See you tomorrow."
    scene black with dissolve
    pt "I'm glad she's not mad anymore."
    pt "And she's now kinda rooting for me and the girls? Did I get that right?"
    pt "Either way, I don't get why that's so big a deal."
    pt "Maybe this is one of those stuff that will make more sense when I get older."
    pt "Wait..."
    pt "How old is she!?"
    "You leave the school grounds."
    jump front_gate

label t_get_date_location:
    stop music
    p "Actually, I kinda need your help."
    play music m_calm_2
    show t uniform f smug with dissolve
    t "Oh, so you've finally made some progress?"
    p "Yeah, you could say that."
    p "So, I've got a date with one of the girls coming up..."
    show t c sexy with dissolve
    t "That's good!"
    p "Yeah, it is, but I have no idea where to take her."
    p "Maybe you know somewhere?"
    p "Like, you're a girl too right?"
    show t angry with dissolve
    t "I'm a woman, yes."
    show t crossarms with dissolve
    t "Let's see..."
    show t neutral with dissolve
    t "If it's a first date, then it should be somewhere public."
    show t handhip with dissolve
    t "You'd also want it to be something more casual."
    show t neutral with dissolve
    t "And it should be somewhere your date would like too."
    show t crossarms with dissolve
    t "Can you think of somewhere like that?"
    stop music
    p "No."
    play music m_funky
    show t facepalm with dissolve
    t "God, you're hopeless."
    show t angry with dissolve
    t "Here, come over to my desk."
    show black with dissolve
    "[t.name] sits down at her computer and starts showing you places around town."
    show bg aquarium zorder 2 with dissolve 
    pause 0.5
    scene black with dissolve
    show bg pr_date_1_1 with dissolve
    pause 0.5
    scene black with dissolve
    show bg nature_park_day with dissolve
    pause 0.5
    scene black with dissolve
    show bg shrine_day with dissolve
    pause 0.5
    scene black with dissolve
    show bg lighthouse_day with dissolve
    pause 0.5
    scene black with dissolve
    if(timeOfDay=="morning"):
        scene bg office_day with dissolve
    elif(timeOfDay=="noon"):
        scene bg office_day with dissolve
    elif(timeOfDay=="evening"):
        scene bg office_evening with dissolve
    elif(timeOfDay=="night"):
        scene bg office_night with dissolve
    elif(timeOfDay=="midnight"):
        scene bg office_night with dissolve
    show t uniform c neutral with dissolve
    t "Places like that, you know?"
    p "Whoa, I didn't know there were these places in town!"
    show t smug with dissolve
    t "Maybe you should get out more."
    p "That's... fair."
    p "Either way, that actually helps a lot."
    p "Um... thanks?"
    show t sexy with dissolve
    t "Fufu, you are so green."
    show t neutral with dissolve
    t "Now go, have fun with your date."
    show t facepalm with dissolve
    t "There's still a lot of work for me to do..."
    scene black with dissolve
    pt "[t.name] actually helped a lot."
    pt "Kinda surprising, actually."
    pt "Either way, now I have an idea of where to go."
    pt "Now all I need to do is wait for the weekend!"
    $ can_go_on_a_date = True
    play sound s_btn_start
    $ renpy.notify("You can now go on dates with the girls!")
    jump hallway

label t_office_masturbation_quick:
    
    image cut t_office_masturbation = Movie(play="cut t_office_masturbation.webm")
    show cut t_office_masturbation with dissolve
    p "Hey Cl-"
    play music m_sexy
    pt "Oh. She's masturbating."
    pt "Better pretend I didn't see that and come later."
    pt "... last time I caught her masturbating was a mess."
    if(has_pic("pic cl_office_masturbation") == False):
        pt "However..."
        pt "If I'm fast I can take a picture with my phone..."
        pt "Should I take a picture?"
        menu:
            "Yes":
                $ unlock_pic("pic cl_office_masturbation")
                play sound s_pic                        
                hide black
                show black
                show pic cl_office_masturbation with pic_flash
                pause
                pt "Yes!"
                pt "Looks like she didn't notice it."
            "No":
                pt "Better not risk it."
    
    pt "Now let's get out of here."
    $ t_office_masturbation_seen = True
    jump hallway


label t_date:
    $ sceneAffection = 9
    $ pass_time(3)

    $ has_seen = False

    stop music fadeout 4.0
    scene black with dissolve

    pt "Come to think of it, I never really invited [t.name] for a date."
    pt "She should be free today, since it's Sunday."
    "You send [t.name] a text, asking her on a date."
    t "A date? With you?"
    p "Yeah. You're free today, right?"
    t "Hmmm. Yes."
    t "Give me some time to get ready."

    $ start_date(20,80,80,"t")

    play music m_calm_2
    show bg apartment_hallway_day with dissolve
    "Once [t.name] is ready, you come down to her place."
    pt "It sure is convenient that we live in the same building."
    play sound s_knock
    p "Claire, I'm here."
    t "One second."
    scene black with dissolve
    "[t.name] comes out of her apartment."
    show cut t_start_date_01 with dissolve
    t "There."
    t "I wasn't expecting you inviting me for a date."
    t "It's been a while since I've gone out, you know?"
    "You take a good look at [t.name]."
    show cut t_start_date_02 with dissolve
    pt "She looks really good in this outfit."
    pt "I'm just so used to seeing her only in her uniform."
    pt "I wouldn't be able to tell she's a huge pervert just by looking at her like this."
    show cut t_start_date_03 with dissolve
    pt "I mean- I could tell that she's really hot."
    pt "[t.name]'s body is just that erotic."
    pt "And those leggings...-"
    show cut t_start_date_01 with dissolve
    t "Admiring the view?"
    pt "Oh crap, she noticed me staring."
    pt "What should I do?"
    menu:
        "Compliment [date_hint_5]":
            p "I mean, you look beautiful."
            p "I couldn't help but to admire for a little bit."
            $ add_date_score(5)
            t "Fufu~ Thanks."
            t "I tried a little bit today, so I'm glad you noticed."
            t "Even though..."
            show cut t_start_date_horny with dissolve
            t "I don't think \"beautiful\" was really the word that you were thinking, was it?"
            t "How about \"hot\"? Or \"sexy\"?"
            p "Well..."
            p "I just wanted to be polite, this is a date after all..."
            t "I see."
        "Flirt [date_hint_10]":
            p "The view is amazing, how could I not?"
            p "You look pretty hot in those clothes."
            p "Maybe even more than usual, now that I think about it."
            $ add_date_score(10)
            show cut t_start_date_horny with dissolve
            t "Fufu~ I do, don't I?"
            t "It's been a while since I've gone on a date, so I tried a little bit."
            t "Just control yourself, okay?"
            t "It would be awkward if you get an erection out of the blue."
            p "I'll try my best."
        "Apologize [date_hint_minus_5]":
            p "Sorry."
            p "I let myself go, it won't happen again."
            show cut t_start_date_angry with dissolve
            t "..."
            t "... that's it?"
            $ add_date_score(-5)
            t "You don't need to go apologizing for every little thing."
            t "Isn't this a date?"
            t "I mean- how many times have we fucked already!?"
            t "You don't need to apologize just for looking."
            p "Oh..."
            p "I guess you're right."
            pt "I can't forget, [t.name] is a huge pervert."
            pt "I don't need to hold back when talking to her."

    
    show cut t_start_date_01 with dissolve
    t "So, where are we going?"

    scene black with dissolve

    "You take [t.name] around town."
    p "Let's start at a cafe, what do you think?"
    t "Works for me."

    play music m_street
    scene bg pr_date_1_1 with dissolve
    "You take [t.name] to a fancy cafe."
    show bg at blurTransform
    show t date c crossarms at rightish
    with dissolve
    t "Oh, this place?"
    t "Isn't this one of the places I suggested you back then?"
    t "For you to take the girls on dates, that is."
    p "Well... yes."
    p "I thought you would like it, since you recommended it."
    show t neutral with dissolve
    t "You're not wrong."
    scene black with dissolve

    stop music fadeout 4.0

    "You find a table for the two of you."
    t "Let me see what I'll order."
    t "I wonder if they still have it..."  

    play music m_calm_2

    show cut t_date_cafe with dissolve

    "[t.name] gets herself some chocolate cake and a cup of coffee."
    t "Looks like they didn't change the menu since then."
    show cut t_date_cafe_grin with dissolve
    t "Lucky~"
    pt "Looks like she's enjoying herself."
    pt "That's good."
    pt "I should get some conversation going."
    menu:
        "Ask about [vn.name] [date_hint_minus_10]":
            p "So..."
            p "How are you and [vn.name] doing?"
            show cut t_date_cafe_annoyed with dissolve
            t "Really?"
            $ add_date_score(-10)
            t "First thing you do on a date is ask about other woman?"
            t "At this rate you should ask [vn.name] on a date, see how that works out for you."
            pt "Ouch..."
            pt "Seems like I hit a sore spot there."
            pt "Even so, it's not like [t.name] to be this possessive."
            pt "Her relationship with [vn.name] is weird."
            t "You're not that good at the whole date thing, are you?"
            p "Well..."

            
        "Ask about work [date_hint_minus_5]":
            p "So..."
            p "How's work?"
            show cut t_date_cafe_annoyed with dissolve
            t "Hm..."
            t "... exhausting."
            $ add_date_score(-5)
            t "I'd honestly like to forget about it for today, okay?"
            t "It's the {i}one{/i} day I'm free of it, let's keep it that way."
            p "Oh... My bad."
            t "Yes, your bad."

        "Ask about her [date_hint_10]":
            p "Most days we only meet at school..."
            p "I don't really know that much about you apart from that."
            p "So..."
            p "How have you been?"           
            p "Have you done anything fun recently?" 
            show cut t_date_cafe_think with dissolve
            t "Hmm... apart from work..."
            t "Hard to say, actually."
            t "Since I started the classes I've done nothing but work..."
            t "Except for you, I guess."            
            show cut t_date_cafe with dissolve        
            $ add_date_score(10)
            t "I'm glad you asked me out, actually."    
            t "I wasn't really expecting it."
            t "I'm happy to have an excuse to dress up and go out."
            t "And it's been {i}ages{/i} since I went on a date..."
            show cut t_date_cafe_annoyed with dissolve
            t "... and even longer since a {i}good{/i} one."  
            show cut t_date_cafe with dissolve    
            t "But you're not a jackass, so that helps."
            p "Is that supposed to be a compliment?"
            t "It is, I guess."
            t "I just feel like I can be myself around you..."
            t "I mean- we're both perverts."
            t "There's nothing to hide there."
            show cut t_date_cafe_horny with dissolve
            t "And the sex is amazing, so you also have that going for you."
            pt "Well, I'm very happy to hear that."
            pt "That sure is an ego boost."
            
    p "I mean, there's still some stuff I want to know about you."
    show cut t_date_cafe with dissolve
    t "Hm?"
    t "Ask away."
    t "I'm an open book."
    pt "If she says so..."
    p "So, I assume you're bi, right?"
    t "Yeah. Why do you ask?"

    menu:
        "Ask her opinion on men [date_hint_minus_5]":
            p "So..."
            p "What do you think about men?"
            p "I've only seen you looking at girls, honestly."
            p "So I got curious..."
            show cut t_date_cafe_annoyed with dissolve
            $ add_date_score(-5)
            t "Men are all a bunch assholes."
            pt "Ouch. I guess she didn't like that."
            pt "Even so..."
            p "Isn't that a bit too harsh?"
            p "Like- I'm a guy too."
            show cut t_date_cafe_think with dissolve
            t "Yeah, but you're not a dick."
            t "I mean..."
            show cut t_date_cafe_sad with dissolve
            t "Sorry. I know not all men are like that, but..."
            t "..."
            "She stays silent for a moment, as if reliving a memory."
            t "... I just haven't had any luck with men, that's all."
            t "Honestly, sex is the only thing that works with them- everything else is just..."
            "She goes silent again."
            pt "It seems like this is a heavy subject to [t.name]."
            pt "Did something happen to her?"
            pt "Either way..."
            p "Hey, you don't have to answer if it's hard for you."
            p "This is a date, right?"
            p "We should both be having fun."
            p "Just forget I asked, okay?"
            t "Alright..."

        "Ask her opinion on women [date_hint_5]":           
            p "Well, I'm a guy, so I don't really know if it's any different for you..."
            p "But what do you think about women?"
            show cut t_date_cafe_horny with dissolve
            $ add_date_score(5)
            t "I think they're really hot, that's what I think."
            p "I'll agree with you there."
            p "But... is that all?"
            show cut t_date_cafe_think with dissolve
            t "Well... If I had to put it into words..."
            t "I guess I'm just more comfortable around girls."
            show cut t_date_cafe_annoyed with dissolve
            t "I mean- Women can be bitches sometimes."
            t "Case in point- [vn.name]."
            show cut t_date_cafe_think with dissolve
            t "But I feel like they {i}get me{/i}, you know?"
            show cut t_date_cafe_sad with dissolve
            t "From the experiences I had with girls, even the bad ones..."
            t "I've never really felt... {i}worthless{/i}."
            t "..."
            show cut t_date_cafe_horny with dissolve
            t "Oh, and the sex is great!"
            t "A girl's body is {i}waaaaay{/i} more fun, there's lots more to do."
            t "We should get into a threesome sometime, you and I."
            t "I can show you some tricks."
            p "I like that idea."
            pt "To talk about it so openly..."
            pt "She really is a huge pervert, huh?"
            pt "But I felt a hint of sadness for a moment there."
            pt "If I ask about it, I'll ruin the mood."
            pt "Later, then."




    scene black with dissolve
    "You and [t.name] keep chatting for a while."

    
    scene bg pr_date_1_1 at blurTransform
    show t date c neutral at rightish
    with dissolve

    t "I guess we're done here..."
    t "So, what now?"
    p "I was thinking we could just hang out for a little bit."
    p "The lighthouse isn't too far from here."
    p "We could walk there, maybe get something on the way, I don't know."    
    t "Hmmm... that works for me too."
    t "So, shall we?"

    scene black with dissolve

    "You and [t.name] take a stroll around town while headed for the Lighthouse."


    show bg street at blurTransform
    show t date c neutral at rightish
    with dissolve
    t "Honestly, I quite like this part of town."
    t "My favorite store is just around that corner."
    p "Really? What kind of store?"
    p "Let me guess... A sex shop?"
    play music m_funky
    show t date c serious_advert with vpunch
    t "N-No! A clothing store-!"
    t "I mean- Not everything I do is about sex, you know?"
    p "I know, I was just teasing you."
    t "Besides..."
    show t sexy with dissolve
    t "The sex shop that I like is on the other side of town."
    pt "Of course..."
    stop music fadeout 4.0
    scene black with dissolve
    "As you are walking, you notice something."

    play music m_sexy
    show cut gyaru_walk with dissolve
    pt "Wow!"
    pt "That girl..."
    show cut gyaru_ass with dissolve
    pt "Look at that ass!"
    pt "Fuck- She's so hot!"
    pt "I wonder if [t.name] noticed her too."
    menu:
        "Tell [t.name] [date_hint_5]":
            "You whisper to [t.name]."
            scene bg street at blurTransform
            show t date c neutral at rightish
            with dissolve
            p "[whisper]Did you see that girl?"
            show t sexy with dissolve
            t "Oooh, if I did."
            $ add_date_score(5)
            t "Such an amazing ass, don't you think?"
            p "Yeah- so hot."
            t "Oh, the {i}things{/i} that I'd do to her..."
            pt "She just won't stop lusting over women, will she?"
            pt "I'm not one to talk, though."
        "Ignore it [date_hint_0]":
            pt "Maybe I should just keep silent."
            pt "We're on a date after all."
            "Before you finish your thought, you hear [t.name] whispering to you."           
            scene bg street at blurTransform
            show t date c sexy at rightish
            with dissolve
            t "[whisper]Hey."
            t "[whisper]Did you see that girl?"
            pt "Of course she would notice her too."
            t "Look at that ass!"
            show t smug with dissolve
            t "Oh, the {i}things{/i} that I'd do..."
            p "Careful, you're almost drooling."
            show t sexy with dissolve
            t "I wouldn't mind drooling over her either..."
            pt "... I don't know what I expected."
        
    stop music fadeout 4.0
    scene black with dissolve

    "After walking for a while, you reach the lighthouse."

    
    play music m_calm_2
    scene bg lighthouse_day with dissolve
    p "Here we are."
    pt "Not a lot of people today, aside from some couples here and there."
    show bg at blurTransform
    show t date c handhip at rightish
    with dissolve
    t "Good~"
    t "I can feel the ocean breeze..."
    t "I like the view from here."
    show t neutral with dissolve
    t "No wonder why it's popular among couples~"
    t "It's quiet and relaxing. Just what I needed."
    t "Shall we find some place to sit down?"

    scene black with dissolve

    "You find a bench for you two."

    show cut t_date_lighthouse with dissolve
    pt "She seems to be in a good mood."
    show cut t_date_lighthouse_smile with dissolve
    t "Yeah, I {i}really{/i} like this place."
    p "I'm glad you like it."    
    show cut t_date_lighthouse with dissolve
    t "This also one of the places I recommended you back then."
    t "I see what you're doing here."
    t "But I can't complain, it's been a while since I've been here too."
    
    scene black with dissolve

    show cut t_date_lighthouse with dissolve
    pt "Hmm, now it's a good time to get to know a little bit more about her."
    pt "What should I ask her?"
    
    menu:
        "Ask about college [date_hint_5]":
            p "You went to college, right?"
            show cut t_date_lighthouse_stare with dissolve
            t "Well, duh."
            t "What would be the point of me teaching you guys if I myself couldn't get into one?"
            p "That's a fair point."
            p "So... how was it?"
            show cut t_date_lighthouse_thinking with dissolve
            t "Hm... I guess it was alright."
            t "I didn't really make a lot of friends back then."
            t "And it was just around the time that [vn.name] and I started to grow more distant..."
            show cut t_date_lighthouse_smile with dissolve
            $ add_date_score(5)
            t "But I also had a lot of fun."
            show cut t_date_lighthouse with dissolve
            t "I met a bunch of new people, went on a bunch of dates, did some crazy stuff."
            t "And that was when I decided to be a teacher myself."
            t "So I can't say I have any regrets."
            t "And if I do my job right, soon it will be {i}your{/i} turn."
            pt "She's right..."
            pt "Me and the girls signed up to the course to get into college, in the first place."
            pt "I guess I should be paying more attention to the classes..."

        "Ask about sex [date_hint_5]":
            p "So... when did you become such a pervert?"
            show cut t_date_lighthouse_smug with dissolve
            t "Aren't we all born like that?"
            "She giggles."
            p "I meant to say-"
            t "I know what you meant."
            show cut t_date_lighthouse_angry with dissolve
            t "I was pretty shy growing up, can you believe that?"
            t "I thought sex was this taboo thing that you don't speak about."
            t "That I had to save myself for a guy, and stuff like that."
            show cut t_date_lighthouse_sad with dissolve
            t "But life..."
            show cut t_date_lighthouse with dissolve
            t "Well, you can say that life taught me a few lessons."
            show cut t_date_lighthouse_smug with dissolve
            t "Sex is something everyone does, all the time."
            t "At home. At work. At school. Not even public places are safe from it."
            t "And once I realized I didn't have to be ashamed of it..."
            $ add_date_score(5)
            t "I think you know how it turned out."
            p "Huh..."
            p "I wasn't expecting you to get a serious answer out of that."
            show cut t_date_lighthouse_thinking with dissolve
            t "I mean..."
            t "I college helped too, if you wanna know."
            show cut t_date_lighthouse_smug with dissolve
            t "I did some {i}crazy{/i} stuff back then..."
            pt "I wonder what kind of stuff [t.name], of all people, considers crazy."
        "Ask about friends [date_hint_0]":
            p "So... do you even have any friends?"
            show cut t_date_lighthouse_angry with vpunch
            t "W-what kind of question is this!?"
            p "I mean, besides [vn.name]."
            show cut t_date_lighthouse_stare with dissolve
            t "I-I know, it's just..."
            show cut t_date_lighthouse_blush with dissolve
            "[t.name] gets flustered."
            pt "It's rare to see her like that..."
            t "It's not like I don't have friends, okay!?"
            t "It's just that I'm not that close to them..."
            t "Pretty much everyone is either overworked or busy taking care of their families..."
            t "So I don't really... hang out with them that much."
            pt "Oh, I see."
            p "So you're a loser like the rest of us after all, huh?"
            show cut t_date_lighthouse_angry with vpunch
            t "T-That's not what I said!"
            p "I'm just teasing you."
            show cut t_date_lighthouse_stare with dissolve
            t "Yeah, I know."
        
    scene black with dissolve
    "You and [t.name] spend some time, talking about your lives."
    pt "I feel like I'm finally getting to know [t.name], for real."

    play music m_funky
    show cut t_date_lighthouse_thinking with dissolve
    t "Hmm... I think I'm getting hungry."
    show cut t_date_lighthouse with dissolve
    t "Shall we go and get some lunch?"
    pt "Now that she mentions it, I think I'm getting hungry too."
    pt "Feels like we've just left the cafe though."
    pt "I guess time flies, huh?"
    pt "Actually, this might be a good opportunity..."
    menu:
        "Tease her a little bit [date_hint_5]":
            p "Eeeehh? Hungry, already?"
            p "But we just left that fancy cafe..."
            show cut t_date_lighthouse_angry with vpunch
            t "Yeah, but that place is {i}expensive{/i}!"
            t "And the portions are {i}tiny{/i}!"
            show cut t_date_lighthouse_blush with dissolve
            t "I mean- Everything there is really tasty, and I'm glad you took me there but..."
            "[t.name] mumbles to herself."
            pt "Honestly..."
            p "You look kinda cute when you act like that."
            show cut t_date_lighthouse_stare with dissolve
            t "Then get used to it!"
            t "You're the one who came up with the idea of taking me on a date."
            t "Too late to turn back now!"
            p "Relax, I'm just teasing you."
            show cut t_date_lighthouse_blush with dissolve
            $ add_date_score(5)
            t "Yeah, yeah... I know."
            t "And I fell for it..."
            pt "I sense no hostility from her."
            pt "She's lowering her guard around me, isn't she?"
            pt "That's a good sign, I guess."
        "Don't tease her [date_hint_0]":
            pt "Hmm..."
            pt "I don't feel like teasing her, actually."
            pt "Let's just go get some lunch."

    stop music fadeout 4.0
    scene black with dissolve

    "Since it's closer, you two decide to go to the shopping mall."

    play music m_calm_2
    scene bg mall with dissolve

    p "Here we are."
    
    show bg at blurTransform
    show t date c neutral at rightish
    with dissolve
    t "Huh, not a lot of people today."
    t "I thought this would be packed, since it's Sunday."
    p "Huh, you're right."
    pt "That's actually pretty good, since [t.name] kinda wants to relax today."
    pt "So, first thing to do is..."
    
    menu:
        "Go shopping [date_hint_minus_10]":
            p "Any stores you wanna go to?"
            p "We can start by-"
            show t angry with dissolve
            t "[p.name], I'm hungry."
            $ add_date_score(-10)
            t "Didn't we come here to get some food!?"
            pt "Oh, she didn't like that."
            pt "She must be really hungry then..."
            p "Eh- sorry."
            p "Let's go to the food court."
        "Go see a movie [date_hint_minus_10]":
            p "Any movies you wanna see?"
            p "There's this one that-"
            show t angry with dissolve
            t "[p.name], I'm hungry."
            $ add_date_score(-10)
            t "Didn't we come here to get some food!?"
            pt "Oh, she didn't like that."
            pt "She must be really hungry then..."
            p "Eh- sorry."
            p "Let's go to the food court."
        "Go get some food [date_hint_5]":
            p "So, to the food court then?"
            show t serious_advert with dissolve
            $ add_date_score(5)
            t "Yeah, please."
            t "I'm dying here..."

    scene black with dissolve

    "With your food in hands, you get a table."

    show cut t_date_food_smile with dissolve
    t "It looks so tasty~"
    "[t.name] decided to get a burger."
    pt "For some reason I thought [t.name] would go for something else..."
    show cut t_date_food with dissolve
    t "Hm? What?"
    pt "She noticed me staring..."
    pt "What should I say?"    
    menu:
        "Tease her about her weight [date_hint_minus_15]":
            p "You know, you'll end up putting weight if you keep eating like that..."
            $ add_date_score(-15)            
            show cut t_date_food_angry with vpunch
            t "And what of it!?"
            t "It's the {i}one{/i} day I get off from work, can't I at least eat whatever I want!?" with vpunch
            pt "Oh wow- she didn't take that well."
            p "H-Hey, it was just a joke!"
            show cut t_date_food_stare with dissolve
            t "Then it was a bad joke."
            t "Can I just eat in peace?"
            pt "I guess I shouldn't joke about that..."

        "Say it looks tasty [date_hint_5]":
            p "It really does look tasty."
            p "I should've ordered the same."
            show cut t_date_food_smile with dissolve
            $ add_date_score(5)
            "She smiles."
            t "Yeah, you should~"
            pt "She looks proud of her meal, for some reason."
    
    scene black with dissolve

    "You finish your meal, and hang out until it's evening."
    "Leaving the mall, you take a bus back home."

    play music m_street

    show bg bus at blurTransform
    show t date c neutral at rightish
    with dissolve
    p "It's kinda weird."
    t "What?"
    p "We both going home... to the same place."
    t "Hmm, it does, doesn't it?"
    pt "[t.name] doesn't seem bothered by it, though."
    pt "That's a good thing, right?"

    scene black with dissolve

    "By the time you get off the bus, the sun is setting."
    "On your way to your apartment, [t.name] notices a park."

    
    play music m_calm_2
    
    show bg t_date_park at blurTransform
    show t date c handhip at rightish
    with dissolve
    t "Hey."
    t "We still have some time until the sun comes down."
    t "Wanna kill some time here?"
    p "I guess so."
    p "It's not like we're in a hurry to get home."
    show t neutral with dissolve
    t "Exactly."

    scene black with dissolve

    "You and [t.name] find a bench and sit down."

    show cut t_date_park with dissolve

    t "[p.name]."
    p "What?"
    t "Thanks for taking me on a date."
    show cut t_date_park_smile with dissolve
    t "Today was... fun."
    p "You don't need to thank me for that."    
    show cut t_date_park with dissolve
    t "I think I do."
    show cut t_date_park_sad with dissolve
    t "It's not that often that I can go out with someone and just... talk."    
    show cut t_date_park_smile with dissolve
    t "I really needed that."
    p "I don't know what to say..."
    show cut t_date_park with dissolve
    t "You don't have to."
    t "So, anything else you wanna talk about?"
    t "Anything else you wanna know?"
    t "Because we can't talk like this in school."
    show cut t_date_park_annoyed with dissolve
    t "Especially with [vn.name] there..."
    p "Well, now that mention it..."
    
    menu:
        "Ask about romance [date_hint_15]":
            p "So, I know you're pretty open about sex and stuff."
            show cut t_date_park_horny with dissolve
            t "Yeah."
            p "But what about romance?"
            p "You don't even touch the subject."
            show cut t_date_park_sad with dissolve
            "[t.name]'s expression instantly shifts."
            t "Well, I-"
            "She hesitates for a second."
            t "I gave up on romance, long ago."
            t "It really isn't for me."
            p "Really?"
            t "Yeah..."
            t "I had a pretty bad experience back then."
            t "And since then, I just..."
            t "Gave up, I guess."
            p "Maybe you don't have to give up."
            p "If you had a bad experience in the past..."
            p "It doesn't mean you won't have a good experience in the future."
            stop music fadeout 2.0
            show cut t_date_park_surprised with dissolve
            "[t.name] looks at you, silently."
            "After a brief pause..."            
            play music m_calm_2
            show cut t_date_park_smile with dissolve
            $ add_date_score(15)
            t "You make it sound so simple."
            "She smiles."
            p "But it is!"
            show cut t_date_park with dissolve
            t "It's not."
            t "You only think that because you're still young."
            t "But I guess I {i}can{/i} be a little bit more optimistic, now that I think about it."
            show cut t_date_park_smile with dissolve
            t "Thank you."
        "Ask about her dreams [date_hint_10]":
            p "So, what about your dreams?"
            show cut t_date_park_surprised with dissolve
            t "My dreams?"
            t "Well..."
            show cut t_date_park with dissolve
            t "I guess I'm living one of them now, in a way."
            $ add_date_score(10)
            t "I always wanted to be a teacher."
            show cut t_date_park_annoyed with dissolve
            t "Maybe {i}always{/i} isn't the right word, but..."
            p "What do you mean?"
            t "Well-"            
            show cut t_date_park with dissolve
            t "I really liked school when I was a kid."
            t "The classes and exams were never really a problem for me."
            t "It was fun!"
            show cut t_date_park_sad with dissolve
            t "I mean- high school was hell, but we don't need to talk about that."            
            show cut t_date_park with dissolve
            t "I just always felt that the classroom was the right place for me."
            t "And once I realized that I could help people who were struggling..."
            t "That I could be a positive figure on someone else's life..."
            t "It just... made sense, you know?"
            p "Wow. I didn't expect that, coming from you."
            show cut t_date_park_annoyed with dissolve
            t "You know I'm not {i}just{/i} a pervert, right?"
            t "I work hard for you and the girls to get what you want."
            t "You and I have some fun along the way..."
            t "But it's not like I'm just fucking around."            
            show cut t_date_park with dissolve
            t "I want you all to be successful."
            t "Getting into college helped me out in a bunch of ways..."
            t "So you guys should get the opportunity to go too."
            t "And you also..."
            show cut t_date_park_sad with dissolve
            t "Deserve at least one year of school that isn't... bad."
            "You can feel a hint of sadness in that last sentence."
            p "[t.name], are you okay?"
            "She stays silent for a moment."

        "Ask about [vn.name] [date_hint_minus_10]":
            p "So, about [vn.name]..."
            $ add_date_score(-10)
            show cut t_date_park_angry with vpunch
            t "Really? [vn.name]?"
            t "Can you hear her name and {i}not{/i} get immediately interested!?"
            show cut t_date_park_annoyed with dissolve
            t "..."
            t "Mood killer."
            pt "[vn.name] really is a sore spot for her..."
            t "You ruined what I was about to say."
            p "Wha- How?"
            show cut t_date_park_angry with dissolve
            t "You just did."
            p "..."
            p "... now I'm curious."
            show cut t_date_park_annoyed with dissolve
            "[t.name] sighs."
            t "What I was gonna say is..."
    
    
    show cut t_date_park with dissolve
    t "You're a nice guy, [p.name]."
    t "I see how you treat the girls."
    t "Despite going out with multiple girls..."
    t "I can tell that you still care about each one of them."
    t "You're not just using them for their bodies, or talking shit about them the second they turn their backs."
    t "You {i}care{/i}."
    stop music fadeout 4.0
    show cut t_date_park_sad with dissolve
    t "... and I'm jealous of that."
    t "Maybe if it were you back then..."
    p "What do you mean?"
    t "..."
    
    play music m_tense_2
    show cut t_date_park with dissolve
    t "I guess there's no use hiding it, huh?"
    show cut t_date_park_sad with dissolve
    t "I... back in highschool..."
    t "..."
    "[t.name] hesitates."
    stop music fadeout 4.0
    show cut t_date_park with dissolve
    t "Eh, that kinda sounds pathetic in retrospect."
    t "Do you really wanna hear a sob story right now?"
    pt "It looks like [t.name] is opening herself up to me..."
    pt "But it also sounds like talking about it is painful to her."
    pt "What should I say?"
    menu:
        "I want to hear it [date_hint_15]":
            p "I wanna hear it."
            p "If it's important to you, then I wanna know."
            p "But you don't need to force yourself."
            p "I can tell that this is hard for you."
            t "..."
            t "Don't tell me I didn't warn you."
            play music m_tense_2
            show cut t_date_park_sad with dissolve
            t "..."
            t "I didn't have any friends in high school."
            t "Me and [vn.name] went to middle school together, but for high school she ended up going to a different place."
            t "I was always alone, and had no one to talk to."
            t "..."
            show cut t_date_park_annoyed with dissolve
            t "... but there was this {i}guy{/i}."
            show cut t_date_park_sad with dissolve
            t "We didn't talk much, and he wasn't all that handsome either, but..."
            t "For some reason, I ended up liking him."
            t "It was the first time I ever got interested in a guy, so I didn't know what I was doing."
            t "I asked him out one day, and we ended up dating."
            show cut t_date_park_annoyed with dissolve
            t "It was fun in the beginning, and I quickly fell in love with him."
            t "He said he loved me too, that I was the best thing that happened to him, and shit like that."
            t "But with time... he started acting strange."
            show cut t_date_park_sad with dissolve
            t "I wasn't really comfortable with sex back then, believe it or not."
            t "But he always wanted more, and I thought that since I loved him, I had to..."
            "[t.name] hesitates."
            show cut t_date_park_facepalm with dissolve
            t "Fuck, I was so stupid back then."
            "You can tell this is hard for [t.name]."
            p "I don't know what to say..."
            p "I'm sorry this happened to you."
            show cut t_date_park_sad with dissolve
            t "Thanks, [p.name]."
            show cut t_date_park_annoyed with dissolve
            t "But that's not really the worst part."
            p "What do you mean?"
            t "Well..."
            show cut t_date_park_sad with dissolve
            t "For the last year of high school, I convinced [vn.name] to come to my school."
            t "So we could spend the last year of high school together."
            t "I still didn't have many friends there, so [vn.name] agreed."
            t "Turns out she was hooking up with a guy in my school too, so that helped."
            t "But..."
            show cut t_date_park_facepalm with dissolve
            "[t.name] sighs."
            show cut t_date_park_sad with dissolve
            t "First day of school, I went to meet [vn.name] and introduce her to my boyfriend, and then..."
            show cut t_date_park_annoyed with dissolve
            t "You can tell what happened, right?"
            pt "I have a hunch..."
            p "It was... the same guy?"
            show cut t_date_park_angry with vpunch
            t "It was the same {i}fucking{/i} guy!"
            show cut t_date_park_sad with dissolve
            t "[vn.name] froze in place when she saw us."
            t "I've never seen that girl so mad in my life."
            show cut t_date_park_facepalm with dissolve
            "[t.name] sighs again."
            t "Long story short, the guy was kinda famous around town."
            show cut t_date_park_sad with dissolve
            t "Hooked up with a bunch of girls, and always dipped out when stuff got serious."
            t "Everyone who knew him could tell he was up to no good."
            show cut t_date_park_annoyed with dissolve
            t "I was so fucking stupid."
            t "He said he loved me, and I believed it with my whole heart."
            t "But the whole time we were dating, he was fucking other girls."
            t "Later we figured out he also had more \"girlfriends\" in other schools around town."
            show cut t_date_park_sad with dissolve
            t "Once I came to know everything..."
            t "I felt like shit. Dirty. Worthless."
            show cut t_date_park_annoyed with dissolve
            t "I had given him so much, but for him I was just a toy."
            t "A toy he could fuck whenever he wanted. The easiest sex he could get."
            show cut t_date_park_facepalm with dissolve
            "[t.name] sighs once more, as if to calm herself."
            t "..."
            show cut t_date_park_sad with dissolve
            t "... I got really depressed after that."
            t "My last year of high school, which was supposed to be fun just like in the movies-"
            t "It was {i}hell{/i}."
            t "If it were not for [vn.name], I don't even know if I'd be here..."
            p "That is... horrible."
            p "[t.name], I wish I could...-"
            pt "I don't even know what I'm saying."
            pt "It makes total sense why [t.name] would have a thing against guys."
            pt "Same thing for [vn.name]."
            pt "But even so... that's so fucked up."
            show cut t_date_park with dissolve
            t "Hey, you don't need to worry about it."
            t "I've gotten over it {i}ages{/i} ago."
            t "I don't like talking about it, but it doesn't hurt me nowadays."
            t "I'm fine."
            p "But even so..."
            p "That shouldn't have happened."
            p "I'm sorry you had to go through that."
            show cut t_date_park_smile with dissolve
            t "Thanks."
            show cut t_date_park_sad with dissolve
            t "The problem is..."
            t "Stuff like that isn't exactly rare."
            t "I've hooked up with more guys since then, and..."
            show cut t_date_park with dissolve
            t "I guess I got too good at spotting the signs."
            show cut t_date_park_annoyed with dissolve
            t "Married men cheating on their wives, guys trying to spike my drinks, guys promising the world and vanishing the next morning..."
            t "I've seen it all, really."
            t "That's why I gave up on dating men."
            t "And honestly, for me it's easier, since I'm bi."
            show cut t_date_park_sad with dissolve
            t "[vn.name] is straight, so she has to deal with all this bullshit every time."
            "There's a moment of silence between you two."
            stop music fadeout 4.0
            show cut t_date_park_surprised with dissolve
            "[t.name] turns towards you."
            t "That why you surprised me."
            p "Wait- me?"
            play music m_calm_2
            show cut t_date_park with dissolve
            t "Yeah."
            t "When you showed up to the first class, and saw me..."
            show cut t_date_park_horny with dissolve
            t "Well, I'm sure you remember."
            show cut t_date_park with dissolve
            t "I though you would be just one more of those guys."
            t "A pervert with no good intentions, who I could toy with for a little bit."
            t "But when you started dating the girls..."
            t "It all came crashing down, right?"
            t "There it was, a guy that, even while dating multiple girls, still {i}cared{/i} for them."
            show cut t_date_park_annoyed with dissolve
            t "I was expecting you to get bored of one of them eventually..."            
            show cut t_date_park with dissolve
            t "But you never did."
            t "You guys are still going strong, and I can see the girls are all happy being with you."
            t "You've built yourself a very nice and healthy harem, [p.name]."
            t "And I..."
            stop music
            $ add_date_score(15)
            show cut t_date_park_smile with dissolve
            t "I want in."
            pt "Wait... is she saying what I think she's saying?"
            p "I mean- It's not exactly a {i}harem{/i}..."
            play music m_funky
            show cut t_date_park_angry with vpunch
            t "You know what I meant!"
            t "Come on, do I have to spell it out!?" with vpunch
            show cut t_date_park_annoyed with dissolve
            t "I..."
            play music m_calm_2
            show cut t_date_park with dissolve
            t "I like you, [p.name]."
            p "...!" with vpunch
            "She gets you by surprise."
            pt "[t.name]... I wasn't expecting to be so straightforward."
            t "For the first time in ages, I found a guy I could like again."
            show cut t_date_park_smile with dissolve
            t "So take responsibility, okay?"
            show cut t_date_park_angry with dissolve
            t "If you turn out to be secretly an asshole, I'm gonna kill you!"
            p "I-"
            pt "I'm honestly at a loss of words."
            p "I'll do my best... I guess."
            show cut t_date_park with dissolve
            t "Good."
            show cut t_date_park_smile with dissolve
            t "Because we're already having sex left and right, so it would be a waste to see you dead."
            "She chuckles, as if laughing at her own joke."
            scene black with dissolve
            pt "..."
            pt "... it is a joke, right?"


        "I don't wanna hear it [date_hint_minus_10]":
            p "I don't need to hear it."
            p "It sounds like this is a heavy subject to you..."
            p "So you don't need to tell me anything about it."
            show cut t_date_park_sad with dissolve
            t "Hm...."
            show cut t_date_park_smile with dissolve
            t "I guess you don't really need to know that, huh?"
            "You feel the sadness in [t.name] voice."
            pt "She doesn't look angry, but..."
            $ add_date_score(-10)
            pt "I feel like I just lost something important." 
    
  
    $ end_date()

    stop music fadeout 4.00
    scene black with dissolve
    

    if(date_score>=date_sex):        
        if(t.affection<=sceneAffection): 
            $ increase_affection("t", 1)
            
        
        show bg t_date_park at blurTransform
        show t date c sexy
        with dissolve
        t "[p.name]."
        p "What is it?"
        play music m_sexy
        t "I'm kinda in the mood right now..."
        pt "There it is."
        pt "I'm surprised [t.name] didn't try anything during the date."
        show t smug with dissolve
        t "There's this place that I like, it's not far from here."
        t "Wanna go?"
        t "I have a feeling you'll like it~"
        "She says, in a teasing tone."
        pt "What should I do?"          
        menu:
            "Go with her":
                scene black with dissolve
                "You decide to go with her."
                p "Wait... a love hotel!?"
                t "Yes [heartEmoji]"
                "[t.name] gets a room for the both of you."
                scene cut t_date_sex_prep with dissolve
                t "Here we are..."
                t "This is the best way to end a date, don't you agree?"
                t "I've been holding back today, so..."
                t "Let's get started."
                jump t_date_sex
            "Refuse":
                p "Maybe another day?"
                show t blush with dissolve
                t "Oh- Really?"
                t "Well... it's your choice."
                show t neutral with dissolve
                t "Let's get home then."
                scene black with dissolve
    else:
        "You and [t.name] decide it's time to go back home."
        show bg apartment_hallway_night at blurTransform
        show t date c neutral
        with dissolve
        t "Thanks for the date [p.name]."
        t "See you tomorrow."
        scene bg apartment_hallway_night with dissolve
        "[t.name] closes the door."
        pt "..."
        pt "I thought she would invite me in."
        pt "Maybe it's something I said during the date?"
        pt "I'll have to ask her out again some other time..."
    
    
    scene black with dissolve
    
    "You go back to your apartment."
    jump my_room



label t_choice_room:
    play music m_sexy

    show t_room_sunday_horny with dissolve
    t "So, what is it?"
    menu:
        #"Spend time with [t.name] [clockEmoji]":
        #    p "Wanna just... hang out?"
        #    t "You mean, here?"
        #    t "Well, sure."
        #    scene black with dissolve
        #    "You spend some time with [t.name] in her place."
        #    "You help her clean and organize a little bit."
        #    $ add_desire("t",5)
        #    scene black with dissolve
        #    $ pass_time(1)
        #    jump main_map

        "Have sex":
            p "Well... you said to come back for sex..."
            t "Fufu, of course."
            t "Come."
            jump t_home_sex
        
        "Never mind":
            p "Well, it's nothing."
            show cut t_room_sunday with vpunch
            t "So why even bother!?"
            scene black with dissolve
            "You go back to the hallway."
            jump apartment_hallway
            
            