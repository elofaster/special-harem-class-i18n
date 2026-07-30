
screen DesireUI(who):
    zorder 10
    $heart_xpos = 0.05
    $heart_ypos = 0.1
    $bar_length = 0.1
    $bar_start = heart_ypos + bar_length

    $who_character = globals()[who];
    $desireValue = who_character.desire


    viewport at desireDropDown:
        add "desire/desireBg.png"        
        $desire_icon_to_show = "map/map_where_"+who+".png"

        

        add "desire/desireOutline.png":
            xanchor 0.515
            yanchor 0.54
            xpos heart_xpos
            ypos heart_ypos
            
        

        vbar value AnimatedValue(value=desireValue, range=100, delay = 0.5):
            xanchor 0.5
            yanchor 0.5
            id "something_bar"
            xpos heart_xpos
            ypos heart_ypos
            yminimum 0
            ymaximum 66
            xmaximum 72
            xminimum 0
            top_bar AlphaMask ("#555","desire/desireMask.png")
            bottom_bar  AlphaMask("#f0f","desire/desireMask.png")

        
        text "[who_character.name]'s\nDesire" style "desire_label_style" xanchor 0.5 xpos heart_xpos ypos 0.005

        text "[desireValue]%" xpos heart_xpos ypos heart_ypos xanchor 0.5 yanchor 0.6 style "desire_percentage_style"


style desire_percentage_style:
    bold True
    idle_color "#fff"
    size 18
    outlines [ (2, "#000", absolute(0), absolute(0)) ]

    
style desire_label_style:
    bold True
    idle_color "#fff"
    size 12
    outlines [ (2, "#000", absolute(0), absolute(0)) ]
    text_align 0.5 

transform desireDropDown:
    xpos  -0.25
    ease  0.5 xpos 0.0
