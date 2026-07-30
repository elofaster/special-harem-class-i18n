


transform map_button:
    size (119,115)   
    subpixel True  
    xanchor 0.5
    yanchor 0.5
    on idle:
        easeout 0.25 size (119,115)        
    on hover:
        easein 0.15 size (130,126)


##################################################
#SCREENS
##################################################


screen MapUI:
    zorder 1
    $check_where_girl_is()

    $weekdaytext = weekday_dict[weekday]
    $timeofdaytext = timeOfDay.upper()

    add "map overlay.png" xpos 0 ypos 0

    text "[timeofdaytext]" xpos 0.0 ypos 0.00 style "map_text_style"
    text "[weekdaytext]" xpos 0.0 ypos 0.05 style "map_text_style"
    if(currentDay==69):
        text "Day [currentDay] (nice)" xpos 0.0 ypos 0.1 style "map_text_style"
    else:
        text "Day [currentDay]" xpos 0.0 ypos 0.1 style "map_text_style"
    if(getting_to_know_the_girls==False):
        if(timeOfDay!="midnight"):
            textbutton "[clockEmoji]" action Jump("map_passtime_button") xpos 0.0 ypos 0.15 text_style "map_button_style_sm_emoji"
        else:
            textbutton "[bedEmoji]" action Jump("map_passday_button") xpos 0.0 ypos 0.15 text_style "map_button_style_sm_emoji"
    else:
        if(map_screen_hint_open):
            frame:
                background "#000000d3"                
                yalign 1.0
                xalign 0.5
                vbox:
                    text "HINT: What to do in the first week?" style "status_text" size 16 xalign 0.5
                    text "• Get to know the girls in the School during the Evening break." style "hint_text" size 16 xalign 0.5
                    text "• Explore the town during the Morning and Night." style "hint_text" size 16 xalign 0.5
                    text "• Check the GIRLS menu and your PHONE's INFO app for further hints." style "hint_text" size 16 xalign 0.5            
            textbutton "X" action SetVariable("map_screen_hint_open",False) text_style "map_button_style_sm" xpos 0.735 ypos 0.85 hover_sound s_btn_hover activate_sound s_btn_click
        else:
            frame:
                background "#ff00ea"   
                xalign 0.5 yalign 1.0 
                textbutton "FIRST WEEK HINT" action SetVariable("map_screen_hint_open",True) text_style "map_button_style_sm" hover_sound s_btn_hover activate_sound s_btn_click
       

    if(can_go_on_a_date==False and (pr.affection>=4 or ot.affection>=4 or sp.affection>=4 or sh.affection>=4 or oj.affection>=4)):
        if(map_screen_hint_open):
            frame:
                background "#000000d3"                
                yalign 1.0
                xalign 0.5
                vbox:
                    text "HINT: How do I go on dates?" style "status_text" size 16 xalign 0.5
                    text "• Find Claire in her Office to unlock the dates." style "hint_text" size 16 xalign 0.5
                    text "• Wait for the next Weekend Morning." style "hint_text" size 16 xalign 0.5
                    text "• Choose \"Go on a date\" from your Apartment." style "hint_text" size 16 xalign 0.5
            textbutton "X" action SetVariable("map_screen_hint_open",False) text_style "map_button_style_sm" xpos 0.655 ypos 0.85 hover_sound s_btn_hover activate_sound s_btn_click
        else:
            frame:
                background "#ff00ea"   
                xalign 0.5 yalign 1.0 
                textbutton "HOW TO GO ON DATES" action SetVariable("map_screen_hint_open",True) text_style "map_button_style_sm" hover_sound s_btn_hover activate_sound s_btn_click
    


    #SCHOOL BUTTON
    $temp_xpos = 0.75
    $temp_ypos = 0.40
    imagebutton:
        action Jump("map_school_button")
        xpos temp_xpos
        ypos temp_ypos
        idle "map/map school_idle.png"
        hover "map/map school_hover.png"
        hover_sound s_btn_hover
        activate_sound s_btn_click
        at map_button
    if(can_see_girls==True):
        $temp_location = "school"
        $temp_offset = 0
        for girl in where_girls:
            if(temp_location in globals()["where_is_"+girl]):
                add "map/map_where_[girl].png" xpos (temp_xpos+temp_offset) ypos temp_ypos at map_button
                if(act_1):
                    $temp_offset -= 0.01
                else:
                    $temp_offset -= 0.0075


    #PARK BUTTON
    $temp_xpos = 0.65
    $temp_ypos = 0.15
    imagebutton:
        action Jump("map_park_button")
        xpos temp_xpos
        ypos temp_ypos
        idle "map/map park_idle.png"
        hover "map/map park_hover.png"
        hover_sound s_btn_hover
        activate_sound s_btn_click
        at map_button
    if(can_see_girls==True):
        $temp_location = "park"
        $temp_offset = 0
        for girl in where_girls:
            if(temp_location in globals()["where_is_"+girl]):
                add "map/map_where_[girl].png" xpos (temp_xpos+temp_offset) ypos temp_ypos  at map_button
                $temp_offset -= 0.02

    #SPORTS CENTER BUTTON
    $temp_xpos = 0.55
    $temp_ypos = 0.30
    imagebutton:
        action Jump("map_sports_button")
        xpos temp_xpos
        ypos temp_ypos
        idle "map/map sports_idle.png"
        hover "map/map sports_hover.png"
        hover_sound s_btn_hover
        activate_sound s_btn_click
        at map_button
    if(can_see_girls==True):
        $temp_location = "sports_center"
        $temp_offset = 0
        for girl in where_girls:
            if(temp_location in globals()["where_is_"+girl]):
                add "map/map_where_[girl].png" xpos (temp_xpos+temp_offset) ypos temp_ypos at map_button
                $temp_offset -= 0.02

    #BEACH BUTTON
    $temp_xpos = 0.8
    $temp_ypos = 0.70
    imagebutton:
        action Jump("map_beach_button")
        xpos temp_xpos
        ypos temp_ypos
        idle "map/map beach_idle.png"
        hover "map/map beach_hover.png"
        hover_sound s_btn_hover
        activate_sound s_btn_click
        at map_button
    if(can_see_girls==True):
        $temp_location = "beach"
        $temp_offset = 0
        for girl in where_girls:
            if(temp_location in globals()["where_is_"+girl]):
                add "map/map_where_[girl].png" xpos (temp_xpos+temp_offset) ypos temp_ypos at map_button
                $temp_offset -= 0.02

    #SHOPPING DISTRICT BUTTON
    $temp_xpos = 0.421
    $temp_ypos = 0.785
    imagebutton:
        action Jump("map_shopping_button")
        xpos temp_xpos
        ypos temp_ypos
        idle "map/map shopping_idle.png"
        hover "map/map shopping_hover.png"
        hover_sound s_btn_hover
        activate_sound s_btn_click
        at map_button
    if(can_see_girls==True):
        $temp_location = "shopping_district"
        $temp_offset = 0
        for girl in where_girls:
            if(temp_location in globals()["where_is_"+girl]):
                add "map/map_where_[girl].png" xpos (temp_xpos+temp_offset) ypos temp_ypos at map_button
                $temp_offset -= 0.02


    #APARTMENT BUILDING BUTTON
    if(unlock_apartment_building==True):
        $temp_xpos = 0.09
        $temp_ypos = 0.56
        imagebutton:
            action Jump("map_apartment_building_button")
            xpos temp_xpos
            ypos temp_ypos
            idle "map/map apartment_building_idle.png"
            hover "map/map apartment_building_hover.png"
            hover_sound s_btn_hover
            activate_sound s_btn_click
            at map_button


    #APARTMENT BUTTON
    $temp_xpos = 0.15
    $temp_ypos = 0.65
    imagebutton:
        action Jump("map_apartment_button")
        xpos temp_xpos
        ypos temp_ypos
        idle "map/map apartment_idle.png"
        hover "map/map apartment_hover.png"
        hover_sound s_btn_hover
        activate_sound s_btn_click
        at map_button
    
    if(can_see_girls==True):
        $temp_location = "apartment"
        $temp_offset = 0
        for girl in where_girls:
            if(temp_location in globals()["where_is_"+girl]):
                add "map/map_where_[girl].png" xpos (temp_xpos+temp_offset) ypos temp_ypos at map_button
                $temp_offset -= 0.02


    $temp_xpos = 0.09
    $temp_ypos = 0.56
    if(can_see_girls==True):
        $temp_location = "apartment_building"
        $temp_offset = 0
        for girl in where_girls:
            if(temp_location in globals()["where_is_"+girl]):
                add "map/map_where_[girl].png" xpos (temp_xpos+temp_offset) ypos temp_ypos at map_button
                $temp_offset -= 0.02

    if(unlock_gym==True):
        #GYM BUTTON
        $temp_xpos = 0.2
        $temp_ypos = 0.85
        imagebutton:
            action Jump("map_gym_button")
            xpos temp_xpos
            ypos temp_ypos
            idle "map/map gym_idle.png"
            hover "map/map gym_hover.png"
            hover_sound s_btn_hover
            activate_sound s_btn_click
            at map_button
        if(can_see_girls==True):
            $temp_location = "gym"
            $temp_offset = 0
            for girl in where_girls:
                if(temp_location in globals()["where_is_"+girl]):
                    add "map/map_where_[girl].png" xpos (temp_xpos+temp_offset) ypos temp_ypos at map_button
                    $temp_offset -= 0.02

    if(unlock_alley==True):
        #ALLEYWAY BYTTON
        $temp_xpos = 0.2
        $temp_ypos = 0.4
        imagebutton:
            action Jump("map_alley_button")
            xpos temp_xpos
            ypos temp_ypos
            idle "map/map alley_idle.png"
            hover "map/map alley_hover.png"
            hover_sound s_btn_hover
            activate_sound s_btn_click
            at map_button
        if(can_see_girls==True):
            $temp_location = "alleyway"
            $temp_offset = 0
            for girl in where_girls:
                if(temp_location in globals()["where_is_"+girl]):
                    add "map/map_where_[girl].png" xpos (temp_xpos+temp_offset) ypos temp_ypos at map_button
                    $temp_offset -= 0.02

    if(unlock_club==True):
        #NIGHT CLUB BUTTON
        $temp_xpos = 0.5
        $temp_ypos = 0.65
        imagebutton:
                action Jump("map_bar_button")
                xpos temp_xpos
                ypos temp_ypos
                idle "map/map bar_idle.png"
                hover "map/map bar_hover.png"
                hover_sound s_btn_hover
                activate_sound s_btn_click
                at map_button
        if(can_see_girls==True):
            $temp_location = "night_club"
            $temp_offset = 0
            for girl in where_girls:
                if(temp_location in globals()["where_is_"+girl]):
                    add "map/map_where_[girl].png" xpos (temp_xpos+temp_offset) ypos temp_ypos at map_button
                    $temp_offset -= 0.02

    if(unlock_mall==True):
        #SHOPPING MALL BUTTON
        $temp_xpos = 0.525
        $temp_ypos = 0.825
        imagebutton:
                action Jump("map_mall_button")
                xpos temp_xpos
                ypos temp_ypos
                idle "map/map shopping_mall_idle.png"
                hover "map/map shopping_mall_hover.png"
                hover_sound s_btn_hover
                activate_sound s_btn_click
                at map_button
        if(can_see_girls==True):
            $temp_location = "shopping_mall"
            $temp_offset = 0
            for girl in where_girls:
                if(temp_location in globals()["where_is_"+girl]):
                    add "map/map_where_[girl].png" xpos (temp_xpos+temp_offset) ypos temp_ypos at map_button
                    $temp_offset -= 0.02

    if(unlock_pr_home==True):
        #VIOLET HOME BUTTON
        $temp_xpos = 0.35
        $temp_ypos = 0.625
        imagebutton:
                action Jump("map_pr_home_button")
                xpos temp_xpos
                ypos temp_ypos
                idle "map/map pr_home_idle.png"
                hover "map/map pr_home_hover.png"
                hover_sound s_btn_hover
                activate_sound s_btn_click
                at map_button
        if(can_see_girls==True):
            $temp_location = "pr_home"
            $temp_offset = 0
            for girl in where_girls:
                if(temp_location in globals()["where_is_"+girl]):
                    add "map/map_where_[girl].png" xpos (temp_xpos+temp_offset) ypos temp_ypos at map_button
                    $temp_offset -= 0.02

    if(unlock_ot_home==True):
        #MOLLY HOME BUTTON
        $temp_xpos = 0.3
        $temp_ypos = 0.25
        imagebutton:
                action Jump("map_ot_home_button")
                xpos temp_xpos
                ypos temp_ypos
                idle "map/map ot_home_idle.png"
                hover "map/map ot_home_hover.png"
                hover_sound s_btn_hover
                activate_sound s_btn_click
                at map_button
        if(can_see_girls==True):
            $temp_location = "ot_home"
            $temp_offset = 0
            for girl in where_girls:
                if(temp_location in globals()["where_is_"+girl]):
                    add "map/map_where_[girl].png" xpos (temp_xpos+temp_offset) ypos temp_ypos at map_button
                    $temp_offset -= 0.02

    if(unlock_sp_home==True):
        #AMY HOME BUTTON
        $temp_xpos = 0.775
        $temp_ypos = 0.22
        imagebutton:
                action Jump("map_sp_home_button")
                xpos temp_xpos
                ypos temp_ypos
                idle "map/map sp_home_idle.png"
                hover "map/map sp_home_hover.png"
                hover_sound s_btn_hover
                activate_sound s_btn_click
                at map_button
        if(can_see_girls==True):
            $temp_location = "sp_home"
            $temp_offset = 0
            for girl in where_girls:
                if(temp_location in globals()["where_is_"+girl]):
                    add "map/map_where_[girl].png" xpos (temp_xpos+temp_offset) ypos temp_ypos at map_button
                    $temp_offset -= 0.02

    if(unlock_sh_home==True):
        #LILY HOME BUTTON
        $temp_xpos = 0.85
        $temp_ypos = 0.25
        imagebutton:
                action Jump("map_sh_home_button")
                xpos temp_xpos
                ypos temp_ypos
                idle "map/map sh_home_idle.png"
                hover "map/map sh_home_hover.png"
                hover_sound s_btn_hover
                activate_sound s_btn_click
                at map_button
        if(can_see_girls==True):
            $temp_location = "sh_home"
            $temp_offset = 0
            for girl in where_girls:
                if(temp_location in globals()["where_is_"+girl]):
                    add "map/map_where_[girl].png" xpos (temp_xpos+temp_offset) ypos temp_ypos at map_button
                    $temp_offset -= 0.02

    if(unlock_oj_home==True):
        #ELIZABETH HOME BUTTON
        $temp_xpos = 0.65
        $temp_ypos = 0.75
        imagebutton:
                action Jump("map_oj_home_button")
                xpos temp_xpos
                ypos temp_ypos
                idle "map/map oj_home_idle.png"
                hover "map/map oj_home_hover.png"
                hover_sound s_btn_hover
                activate_sound s_btn_click
                at map_button
        if(can_see_girls==True):
            $temp_location = "oj_home"
            $temp_offset = 0
            for girl in where_girls:
                if(temp_location in globals()["where_is_"+girl]):
                    add "map/map_where_[girl].png" xpos (temp_xpos+temp_offset) ypos temp_ypos at map_button
                    $temp_offset -= 0.02

    if(unlock_sex_shop == True):
        #SEX SHOP BUTTON
        $temp_xpos = 0.12
        $temp_ypos = 0.3
        imagebutton:
                action Jump("map_sex_shop_button")
                xpos temp_xpos
                ypos temp_ypos
                idle "map/map sex_shop_idle.png"
                hover "map/map sex_shop_hover.png"
                hover_sound s_btn_hover
                activate_sound s_btn_click
                at map_button
        if(can_see_girls==True):
            $temp_location = "sex_shop"
            $temp_offset = 0
            for girl in where_girls:
                if(temp_location in globals()["where_is_"+girl]):
                    add "map/map_where_[girl].png" xpos (temp_xpos+temp_offset) ypos temp_ypos at map_button
                    $temp_offset -= 0.02

screen SportsCenterUI:
    zorder 1
    $ check_where_girl_is()

    $ weekdaytext = weekday_dict[weekday]
    $ timeofdaytext = timeOfDay.upper()
    $ timeofdaytext = timeOfDay.upper()
    
    add "textbox.png" xpos 0 ypos 0.8
    add "map overlay.png" xpos 0 ypos 0

    text "[timeofdaytext]" xpos 0.0 ypos 0.00 style "map_text_style"
    text "[weekdaytext]" xpos 0.0 ypos 0.05 style "map_text_style"
    text "Day [currentDay]" xpos 0.0 ypos 0.1 style "map_text_style"

    
    #BASKETBALL COURT BUTTON
    $temp_xpos = 0.2
    $temp_ypos = 0.80
    imagebutton:
        action Jump("sports_basket_button")
        xpos temp_xpos
        ypos temp_ypos
        idle "map/map basket_idle.png"
        hover "map/map basket_hover.png"
        hover_sound s_btn_hover
        activate_sound s_btn_click
    if(can_see_girls==True):
        $temp_location = "basketball_court"
        $temp_offset = 0
        for girl in where_girls:
            if(temp_location in globals()["where_is_"+girl]):
                add "map/map_where_[girl].png" xpos (temp_xpos+temp_offset) ypos temp_ypos
                $temp_offset -= 0.02
        
    #TENNIS COURT BUTTON
    $temp_xpos = 0.3
    $temp_ypos = 0.80
    imagebutton:
        action Jump("sports_tennis_button")
        xpos temp_xpos
        ypos temp_ypos
        idle "map/map tennis_idle.png"
        hover "map/map tennis_hover.png"
        hover_sound s_btn_hover
        activate_sound s_btn_click
    if(can_see_girls==True):
        $temp_location = "tennis_court"
        $temp_offset = 0
        for girl in where_girls:
            if(temp_location in globals()["where_is_"+girl]):
                add "map/map_where_[girl].png" xpos (temp_xpos+temp_offset) ypos temp_ypos
                $temp_offset -= 0.02
    
    #RUNNING FIELD BUTTON
    $temp_xpos = 0.4
    $temp_ypos = 0.80
    imagebutton:
        action Jump("sports_running_button")
        xpos temp_xpos
        ypos temp_ypos
        idle "map/map running_idle.png"
        hover "map/map running_hover.png"
        hover_sound s_btn_hover
        activate_sound s_btn_click
    if(can_see_girls==True):
        $temp_location = "running_field"
        $temp_offset = 0
        for girl in where_girls:
            if(temp_location in globals()["where_is_"+girl]):
                add "map/map_where_[girl].png" xpos (temp_xpos+temp_offset) ypos temp_ypos
                $temp_offset -= 0.02

    #SWIMMING POOL BUTTON
    $temp_xpos = 0.5
    $temp_ypos = 0.80
    imagebutton:
        action Jump("sports_pool_button")
        xpos temp_xpos
        ypos temp_ypos
        idle "map/map pool_idle.png"
        hover "map/map pool_hover.png"
        hover_sound s_btn_hover
        activate_sound s_btn_click
    if(can_see_girls==True):
        $temp_location = "swimming_pool"
        $temp_offset = 0
        for girl in where_girls:
            if(temp_location in globals()["where_is_"+girl]):
                add "map/map_where_[girl].png" xpos (temp_xpos+temp_offset) ypos temp_ypos
                $temp_offset -= 0.02

    #SHOWERS POOL BUTTON
    $temp_xpos = 0.6
    $temp_ypos = 0.80
    imagebutton:
        action Jump("sports_showers_button")
        xpos temp_xpos
        ypos temp_ypos
        idle "map/map showers_idle.png"
        hover "map/map showers_hover.png"
        hover_sound s_btn_hover
        activate_sound s_btn_click
    if(can_see_girls==True):
        $temp_location = "showers"
        $temp_offset = 0
        for girl in where_girls:
            if(temp_location in globals()["where_is_"+girl]):
                add "map/map_where_[girl].png" xpos (temp_xpos+temp_offset) ypos temp_ypos
                $temp_offset -= 0.02

    #BACK TO TOWN BUTTON
    $temp_xpos = 0.7
    $temp_ypos = 0.80
    imagebutton:
        action Jump("sports_town_button")
        xpos temp_xpos
        ypos temp_ypos
        idle "map/map town_idle.png"
        hover "map/map town_hover.png"
        hover_sound s_btn_hover
        activate_sound s_btn_click

screen ShoppingDistrictUI:
    zorder 1
    $check_where_girl_is()

    $weekdaytext = weekday_dict[weekday]
    $timeofdaytext = timeOfDay.upper()
    $timeofdaytext = timeOfDay.upper()
    
    add "textbox.png" xpos 0 ypos 0.8
    add "map overlay.png" xpos 0 ypos 0

    text "[timeofdaytext]" xpos 0.0 ypos 0.00 style "map_text_style"
    text "[weekdaytext]" xpos 0.0 ypos 0.05 style "map_text_style"
    text "Day [currentDay]" xpos 0.0 ypos 0.1 style "map_text_style"

    #CLOTHING STORE BUTTON
    $temp_xpos = 0.25
    $temp_ypos = 0.80
    imagebutton:
        action Jump("shopping_clothing_button")
        xpos temp_xpos
        ypos temp_ypos
        idle "map/map clothing_idle.png"
        hover "map/map clothing_hover.png"
        hover_sound s_btn_hover
        activate_sound s_btn_click
    if(can_see_girls==True):
        $temp_location = "clothing_store"
        $temp_offset = 0
        for girl in where_girls:
            if(temp_location in globals()["where_is_"+girl]):
                add "map/map_where_[girl].png" xpos (temp_xpos+temp_offset) ypos temp_ypos
                $temp_offset -= 0.02
        
    #FAST FOOD BUTTON
    $temp_xpos = 0.35
    $temp_ypos = 0.80
    imagebutton:
        action Jump("shopping_fastfood_button")
        xpos temp_xpos
        ypos temp_ypos
        idle "map/map fastfood_idle.png"
        hover "map/map fastfood_hover.png"
        hover_sound s_btn_hover
        activate_sound s_btn_click
    if(can_see_girls==True):
        $temp_location = "fast_food"
        $temp_offset = 0
        for girl in where_girls:
            if(temp_location in globals()["where_is_"+girl]):
                add "map/map_where_[girl].png" xpos (temp_xpos+temp_offset) ypos temp_ypos
                $temp_offset -= 0.02

    #MAID CAFE BUTTON
    $temp_xpos = 0.45
    $temp_ypos = 0.80
    imagebutton:
        action Jump("shopping_maidcafe_button")
        xpos temp_xpos
        ypos temp_ypos
        idle "map/map maidcafe_idle.png"
        hover "map/map maidcafe_hover.png"
        hover_sound s_btn_hover
        activate_sound s_btn_click
    if(can_see_girls==True):
        $temp_location = "maid_cafe"
        $temp_offset = 0
        for girl in where_girls:
            if(temp_location in globals()["where_is_"+girl]):
                add "map/map_where_[girl].png" xpos (temp_xpos+temp_offset) ypos temp_ypos
                $temp_offset -= 0.02

    #BOOKSTORE BUTTON
    $temp_xpos = 0.55
    $temp_ypos = 0.80
    imagebutton:
        action Jump("shopping_bookstore_button")
        xpos temp_xpos
        ypos temp_ypos
        idle "map/map bookstore_idle.png"
        hover "map/map bookstore_hover.png"
        hover_sound s_btn_hover
        activate_sound s_btn_click
    if(can_see_girls==True):
        $temp_location = "bookstore"
        $temp_offset = 0
        for girl in where_girls:
            if(temp_location in globals()["where_is_"+girl]):
                add "map/map_where_[girl].png" xpos (temp_xpos+temp_offset) ypos temp_ypos
                $temp_offset -= 0.02

    #BACK TO TOWN BUTTON
    $temp_xpos = 0.65
    $temp_ypos = 0.80
    imagebutton:
        action Jump("shopping_town_button")
        xpos temp_xpos
        ypos temp_ypos
        idle "map/map town_idle.png"
        hover "map/map town_hover.png"
        hover_sound s_btn_hover
        activate_sound s_btn_click


screen MyRoomUI:
    zorder 1
    $check_where_girl_is()

    $weekdaytext = weekday_dict[weekday]
    $timeofdaytext = timeOfDay.upper()
    $timeofdaytext = timeOfDay.upper()
    
    add "textbox.png" xpos 0 ypos 0.8
    add "map overlay.png" xpos 0 ypos 0

    text "[timeofdaytext]" xpos 0.0 ypos 0.00 style "map_text_style"
    text "[weekdaytext]" xpos 0.0 ypos 0.05 style "map_text_style"
    text "Day [currentDay]" xpos 0.0 ypos 0.1 style "map_text_style"
    vbox:
        xpos 0.0 
        ypos 0.15
        if(getting_to_know_the_girls==False):
            if(timeOfDay!="midnight"):
                textbutton "[clockEmoji]" action Jump("myroom_passtime_button") text_style "map_button_style_sm_emoji"
            else:
                textbutton "[bedEmoji]" action Jump("myroom_passday_button")  text_style "map_button_style_sm_emoji"
        else:
            null height  15
        if (has_date_pending() and weekday!='sat' and weekday!='sun' and can_go_on_a_date==True and timeOfDay=='morning'):            
            frame:
                padding(0,0)
                background "gui/fast_forward.png"
                textbutton "[fastForwardEmoji] Skip to next date" action Jump("skip_to_next_date") text_style "map_button_style_sm" text_size 16
        

        if (getting_to_know_the_girls == True and currentDay>=3 and timeOfDay == 'morning' ):
            frame:
                padding(0,0)
                background "gui/fast_forward.png"
                textbutton "[fastForwardEmoji] Skip to next class" action Jump("skip_to_next_class") text_style "map_button_style_sm" text_size 16

    $offset_x = 0
    if unlock_apartment_building:
        $offset_x = 0.05

    if unlock_apartment_building:
        #HALLWAYS BUTTON
        $temp_xpos = 0.20+offset_x
        $temp_ypos = 0.80
        imagebutton:
            action Jump("myroom_hallway_button")
            xpos temp_xpos
            ypos temp_ypos
            idle "map/map hallways_idle.png"
            hover "map/map hallways_hover.png"
            hover_sound s_btn_hover
            activate_sound s_btn_click
        if(can_see_girls==True):
            $temp_location = "apartment_hallway"
            $temp_offset = 0
            for girl in where_girls:
                if(temp_location in globals()["where_is_"+girl]):
                    add "map/map_where_[girl].png" xpos (temp_xpos+temp_offset) ypos temp_ypos
                    $temp_offset -= 0.02

    #SPEND TIME BUTTON
    $temp_xpos = 0.30+offset_x
    $temp_ypos = 0.80
    imagebutton:
        action Jump("myroom_spend_time_button")
        xpos temp_xpos
        ypos temp_ypos
        idle "map/map pc_idle.png"
        hover "map/map pc_hover.png"
        hover_sound s_btn_hover
        activate_sound s_btn_click
    if(can_see_girls==True):
        $temp_location = "computer"
        $temp_offset = 0
        for girl in where_girls:
            if(temp_location in globals()["where_is_"+girl]):
                add "map/map_where_[girl].png" xpos (temp_xpos+temp_offset) ypos temp_ypos
                $temp_offset -= 0.02

    
    #OPTIONS BUTTON
    $temp_xpos = 0.40+offset_x
    $temp_ypos = 0.80
    imagebutton:
        action Jump("myroom_options_button")
        xpos temp_xpos
        ypos temp_ypos
        idle "map/map options_idle.png"
        hover "map/map options_hover.png"
        hover_sound s_btn_hover
        activate_sound s_btn_click


    #CHEATCODE BUTTON
    $temp_xpos = 0.50+offset_x
    $temp_ypos = 0.80
    imagebutton:
        action Jump("myroom_cheatcode_button")
        xpos temp_xpos
        ypos temp_ypos
        idle "map/map cheatcode_idle.png"
        hover "map/map cheatcode_hover.png"
        hover_sound s_btn_hover
        activate_sound s_btn_click
    add "map/subscribestar_indicator.png" xpos temp_xpos ypos temp_ypos

        
    #PROMOCODE BUTTON
    $temp_xpos = 0.60+offset_x
    $temp_ypos = 0.80
    imagebutton:
        action Jump("myroom_promocode_button")
        xpos temp_xpos
        ypos temp_ypos
        idle "map/map promocode_idle.png"
        hover "map/map promocode_hover.png"
        hover_sound s_btn_hover
        activate_sound s_btn_click

        
    


    
        
        

screen SchoolUI:
    zorder 1
    $check_where_girl_is()

    $weekdaytext = weekday_dict[weekday]
    $timeofdaytext = timeOfDay.upper()
    $timeofdaytext = timeOfDay.upper()
    
    add "textbox.png" xpos 0 ypos 0.8
    add "map overlay.png" xpos 0 ypos 0

    text "[timeofdaytext]" xpos 0.0 ypos 0.00 style "map_text_style"
    text "[weekdaytext]" xpos 0.0 ypos 0.05 style "map_text_style"
    text "Day [currentDay]" xpos 0.0 ypos 0.1 style "map_text_style"

    #LOCKER BUTTON
    $temp_xpos = 0.2
    $temp_ypos = 0.80
    imagebutton:
        action Jump("school_lockers_button")
        xpos temp_xpos
        ypos temp_ypos
        idle "map/map lockers_idle.png"
        hover "map/map lockers_hover.png"
        hover_sound s_btn_hover
        activate_sound s_btn_click
    if(can_see_girls==True):
        $temp_location = "lockers"
        $temp_offset = 0
        for girl in where_girls:
            if(temp_location in globals()["where_is_"+girl]):
                add "map/map_where_[girl].png" xpos (temp_xpos+temp_offset) ypos temp_ypos
                $temp_offset -= 0.02
        
    #ROOFTOP BUTTON
    $temp_xpos = 0.3
    $temp_ypos = 0.80
    imagebutton:
        action Jump("school_rooftop_button")
        xpos temp_xpos
        ypos temp_ypos
        idle "map/map rooftop_idle.png"
        hover "map/map rooftop_hover.png"
        hover_sound s_btn_hover
        activate_sound s_btn_click
    if(can_see_girls==True):
        $temp_location = "rooftop"
        $temp_offset = 0
        for girl in where_girls:
            if(temp_location in globals()["where_is_"+girl]):
                add "map/map_where_[girl].png" xpos (temp_xpos+temp_offset) ypos temp_ypos
                $temp_offset -= 0.02
    if(ot.affection==-1 and getting_to_know_the_girls==True and timeOfDay=="evening"):
        add "map/map_where_ot.png" xpos (temp_xpos) ypos temp_ypos


    #CAFETERIA BUTTON
    $temp_xpos = 0.4
    $temp_ypos = 0.80
    imagebutton:
        action Jump("school_cafeteria_button")
        xpos temp_xpos
        ypos temp_ypos
        idle "map/map cafeteria_idle.png"
        hover "map/map cafeteria_hover.png"
        hover_sound s_btn_hover
        activate_sound s_btn_click
    if(can_see_girls==True):
        $temp_location = "cafeteria"
        $temp_offset = 0
        for girl in where_girls:
            if(temp_location in globals()["where_is_"+girl]):
                add "map/map_where_[girl].png" xpos (temp_xpos+temp_offset) ypos temp_ypos
                $temp_offset -= 0.02
    if(sp.affection==-1 and getting_to_know_the_girls==True and timeOfDay=="evening"):
        add "map/map_where_sp.png" xpos (temp_xpos) ypos temp_ypos
    if(sh.affection==-1 and getting_to_know_the_girls==True and timeOfDay=="evening"):
        add "map/map_where_sh.png" xpos (temp_xpos-0.02) ypos temp_ypos

    #LIBRARY BUTTON
    $temp_xpos = 0.5
    $temp_ypos = 0.80
    imagebutton:
        action Jump("school_library_button")
        xpos temp_xpos
        ypos temp_ypos
        idle "map/map library_idle.png"
        hover "map/map library_hover.png"
        hover_sound s_btn_hover
        activate_sound s_btn_click
    if(can_see_girls==True):
        $temp_location = "library"
        $temp_offset = 0
        for girl in where_girls:
            if(temp_location in globals()["where_is_"+girl]):
                add "map/map_where_[girl].png" xpos (temp_xpos+temp_offset) ypos temp_ypos
                $temp_offset -= 0.02
    if(pr.affection==-1 and getting_to_know_the_girls==True and timeOfDay=="evening"):
        add "map/map_where_pr.png" xpos (temp_xpos) ypos temp_ypos

    #OFFICE BUTTON
    $temp_xpos = 0.6
    $temp_ypos = 0.80
    imagebutton:
        action Jump("school_office_button")
        xpos temp_xpos
        ypos temp_ypos
        idle "map/map office_idle.png"
        hover "map/map office_hover.png"
        hover_sound s_btn_hover
        activate_sound s_btn_click
    if(can_see_girls==True):
        $temp_location = "office"
        $temp_offset = 0
        for girl in where_girls:
            if(temp_location in globals()["where_is_"+girl]):
                add "map/map_where_[girl].png" xpos (temp_xpos+temp_offset) ypos temp_ypos
                $temp_offset -= 0.02
    if(getting_to_know_the_girls==False and pr.affection>=0 and ot.affection>=0 and sp.affection>=0 and sh.affection>=0 and oj.affection>=0 and t.affection==0  and timeOfDay=="night"):
        add "map/map_where_t.png" xpos (temp_xpos) ypos temp_ypos

    #FRONT GATE BUTTON
    $temp_xpos = 0.7
    $temp_ypos = 0.80
    imagebutton:
        action Jump("school_frontgate_button")
        xpos temp_xpos
        ypos temp_ypos
        idle "map/map frontgate_idle.png"
        hover "map/map frontgate_hover.png"
        hover_sound s_btn_hover
        activate_sound s_btn_click
    if(can_see_girls==True):
        $temp_location = "front_gate"
        $temp_offset = 0
        for girl in where_girls:
            if(temp_location in globals()["where_is_"+girl]):
                add "map/map_where_[girl].png" xpos (temp_xpos+temp_offset) ypos temp_ypos
                $temp_offset -= 0.02
    if(oj.affection==-1 and getting_to_know_the_girls==True and timeOfDay=="evening"):
        add "map/map_where_oj.png" xpos (temp_xpos) ypos temp_ypos


##################################################
#LABELS
##################################################


label map_school_button:
    hide screen MapUI
    if (weekday=="sun" or timeOfDay=="midnight"):
        jump front_gate
    else:
        jump hallway

label map_park_button:
    hide screen MapUI
    jump park

label map_sports_button:
    hide screen MapUI
    jump sports_center

label map_beach_button:
    hide screen MapUI
    jump beach

label map_shopping_button:
    hide screen MapUI
    jump shopping_district

label map_apartment_button:
    hide screen MapUI
    if(currentDay>=21 and timeOfDay=="night" and met_rachel==False and p.cha>=4 and (renpy.random.random()>0.25 or fakeLuck==True)):
        jump r_rachel_talk
    else:
        jump my_room

    
label map_apartment_building_button:
    hide screen MapUI
    jump apartment_building

label map_alley_button:
    hide screen MapUI
    jump alley

label map_bar_button:
    hide screen MapUI
    if(timeOfDay=="morning" or timeOfDay== "noon" or timeOfDay== "evening"):
        #scene black with dissolve
        pt "I think they're only open at night."
        jump main_map
    jump nightclub


label map_mall_button:
    hide screen MapUI
    if(timeOfDay=="morning"):
        pt "I don't think they're open this early."
        jump main_map
    if(timeOfDay=="midnight"):
        pt "I don't think they're open this late."
        jump main_map
    jump shopping_mall

    
label map_gym_button:
    hide screen MapUI
    if(timeOfDay=="night" or timeOfDay== "midnight"):
        #scene black with dissolve
        pt "I don't think they're really open right now..."
        jump main_map
    jump training_gym



label map_pr_home_button:
    hide screen MapUI
    jump pr_home

    
label map_ot_home_button:
    hide screen MapUI
    jump ot_home

    
label map_sp_home_button:
    hide screen MapUI
    jump sp_home

    
label map_sh_home_button:
    hide screen MapUI
    jump sh_home


label map_oj_home_button:
    hide screen MapUI
    jump oj_home


label map_sex_shop_button:
    hide screen MapUI
    if(timeOfDay!="midnight"):
        #scene black with dissolve
        pt "It's only open at midnight."
        jump main_map

    if(went_sex_shop):
        pt "I've already gone there this week."
        pt "Once more might be too much..."
        jump main_map

    jump sex_shop
    

label map_passtime_button:
    if(timeOfDay!="midnight"):
        $pass_time(1)
        hide screen MapUI
        jump main_map
    else:
        "You can't do that"
        hide screen MapUI
        jump main_map

label map_passday_button:
    hide screen MapUI
    jump go_to_sleep

label sports_basket_button:
    hide screen SportsCenterUI
    jump gym

label sports_tennis_button:
    hide screen SportsCenterUI
    jump tennis

label sports_running_button:
    hide screen SportsCenterUI
    jump track

label sports_pool_button:
    hide screen SportsCenterUI
    jump swimming_pool
    
label sports_showers_button:
    hide screen SportsCenterUI
    jump showers

label sports_town_button:
    hide screen SportsCenterUI
    jump main_map

label shopping_clothing_button:
    hide screen ShoppingDistrictUI
    jump clothing_store

label shopping_fastfood_button:
    hide screen ShoppingDistrictUI
    jump fastfood

label shopping_maidcafe_button:
    hide screen ShoppingDistrictUI
    jump maid_cafe

label shopping_bookstore_button:
    hide screen ShoppingDistrictUI
    jump bookstore

label shopping_town_button:
    hide screen ShoppingDistrictUI
    jump main_map

label school_lockers_button:
    if(getting_to_know_the_girls==False and t.affection<1):
        hide screen SchoolUI
        "Actually, I need to talk with [t.name] first."
        jump hallway
    
    hide screen SchoolUI
    jump lockers

label school_rooftop_button:
    if(getting_to_know_the_girls==False and t.affection<1):
        hide screen SchoolUI
        "Actually, I need to talk with [t.name] first."
        jump hallway
    
    hide screen SchoolUI
    jump rooftop

label school_cafeteria_button:
    if(getting_to_know_the_girls==False and t.affection<1):
        hide screen SchoolUI
        "Actually, I need to talk with [t.name] first."
        jump hallway
    
    hide screen SchoolUI
    jump cafeteria

label school_library_button:
    if(getting_to_know_the_girls==False and t.affection<1):
        hide screen SchoolUI
        "Actually, I need to talk with [t.name] first."
        jump hallway
    
    hide screen SchoolUI
    jump library

label school_office_button:    
    hide screen SchoolUI
    jump office

label school_frontgate_button:
    if(getting_to_know_the_girls==False and t.affection<1):
        hide screen SchoolUI
        "Actually, I need to talk with [t.name] first."
        jump hallway
    
    hide screen SchoolUI
    jump front_gate


    
label myroom_town_button:
    hide screen MyRoomUI
    jump main_map

label myroom_hallway_button:
    hide screen MyRoomUI
    jump apartment_hallway

label myroom_options_button:
    hide screen MyRoomUI
    jump options
    
label myroom_spend_time_button:
    hide screen MyRoomUI
    if(getting_to_know_the_girls==True and (timeOfDay=="noon" or timeOfDay=="evening")):
        pt "Actually, it's almost time for class."
        pt "I should focus on school first, and the girls."
        jump my_room
    jump using_computer

label myroom_cheatcode_button:
    hide screen MyRoomUI
    jump insertCheatCode

label myroom_promocode_button:
    hide screen MyRoomUI
    jump insertPromoCode

    

label myroom_passtime_button:
    if(timeOfDay!="midnight"):
        $ pass_time(1)
        hide screen MyRoomUI
        jump my_room
    else:
        "You can't do that"
        hide screen MyRoomUI
        jump my_room

label myroom_passday_button:
    hide screen MyRoomUI
    jump go_to_sleep

##################################################
#STYLES
##################################################

transform mapbutton_zoom:
        zoom 0.1

style map_text_style:
    bold True
    idle_color "#fff"
    size 30
    outlines [ (3, "#000", absolute(0), absolute(0)) ]

style map_button_style:
    bold True
    idle_color "#fff"
    hover_color "#999"
    size 36
    outlines [ (5, "#000", absolute(0), absolute(0)) ]
    hover_sound s_btn_hover
    activate_sound s_btn_click

style map_button_style_sm:
    bold True
    idle_color "#fff"
    hover_color "#999"
    size 20
    outlines [ (2, "#000", absolute(0), absolute(0)) ]
    hover_sound s_btn_hover
    activate_sound s_btn_click

style map_button_style_label:
    bold True
    idle_color "#fff"
    hover_color "#999"
    size 8
    outlines [ (1, "#000", absolute(0), absolute(0)) ]
    hover_sound s_btn_hover
    activate_sound s_btn_click
    xalign 0.5
    yalign 0.5

style map_button_style_sm_emoji:
    idle_color "#fff"
    hover_color "#999"
    size 36
    outlines [ (2, "#000", absolute(0), absolute(0)) ]
    hover_sound s_btn_hover
    activate_sound s_btn_click
    
style map_button_style_sm:
    variant "touch"
    bold True
    idle_color "#fff"
    hover_color "#999"
    size 30
    outlines [ (2, "#000", absolute(0), absolute(0)) ]
    hover_sound s_btn_hover
    activate_sound s_btn_click

style map_button_style_sm_emoji:
    variant "touch"
    idle_color "#fff"
    hover_color "#999"
    size 48
    outlines [ (2, "#000", absolute(0), absolute(0)) ]
    hover_sound s_btn_hover
    activate_sound s_btn_click