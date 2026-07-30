
screen DateUI():
    zorder 10
    $bar_end = 0.25
    $bar_length = 0.4
    $bar_start = bar_end + bar_length
    
    $marker_sex_pos = date_sex/100.0
    $marker_next_pos = date_next/100.0

    $date_icon_to_show = "date/"+date_who+"_icon.png"

    add "date/bar_bg.png" xpos 0 ypos 0.5 yalign 0.5
    add date_icon_to_show xpos 0 ypos 0.675
    vbar value AnimatedValue(value=date_score, range=100, delay = 0.5):
        xpos 0.006
        ypos bar_end
        ymaximum bar_length
        xmaximum 0.015
        xminimum 0
        bottom_bar Frame("gui/bar/bottom_yellow.png", 10, 0) 
    add "date/marker_next.png" xpos 0 ypos bar_start - bar_length*marker_next_pos ycenter 0.5
    if(date_score>=date_next):
        add "date/marker_check.png" xpos 0 ypos bar_start - bar_length*marker_next_pos ycenter 0.5
    add "date/marker_sex.png" xpos 0 ypos bar_start - bar_length*marker_sex_pos ycenter 0.5
    if(date_score>=date_sex):
        add "date/marker_check.png" xpos 0 ypos bar_start - bar_length*marker_sex_pos ycenter 0.5

