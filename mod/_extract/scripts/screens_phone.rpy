
default messages_to_show = []
default messages_open_picture = ""


transform screen_fade_in: # https://lemmasoft.renai.us/forums/viewtopic.php?t=32626  
    alpha 0  
    linear 0.5 alpha 1

transform screen_fade_out: # https://lemmasoft.renai.us/forums/viewtopic.php?t=32626  
    alpha 1 
    linear 0.5 alpha 0

init python:
    talking_to = None
    message_y_adj = ui.adjustment()

    def get_image_or_video(image):
        if(renpy.loadable(image+".jpg")):
            return image+".jpg"
        if(renpy.loadable(image+".png")):
            return image+".png"
        if(renpy.loadable(image+".webm")):
            return Movie(play=image+".webm")


    def start_messaging(character):
        global messages_to_show, talking_to
        messages_to_show = []
        talking_to = character
        renpy.hide_screen("window")
        renpy.call("phone_message_label")

    def msg(character, text="", image="",is_video=False,typing_time=0.5,is_preview=False):
        global messages_to_show
        renpy.hide_screen("window")

        if(len(messages_to_show)>0):
            wait_message = Message(character,image, is_video=False, is_typing=True)
            messages_to_show.append(wait_message)
            renpy.pause(typing_time)
            messages_to_show.remove(wait_message)
        
        new_message = Message(character, text, image, is_video=is_video, is_preview=is_preview)
        messages_to_show.append(new_message)
        message_y_adj.change(float('inf'))
        renpy.pause()

    def hide_msg():
        renpy.hide_screen("phone_message")
        renpy.transition(dissolve)
        renpy.pause()
    
    def show_msg():
        renpy.show_screen("phone_message")
        renpy.transition(dissolve)
        renpy.pause()

    def end_messaging():
        renpy.call("phone_message_end_label")
        close_pic()



transform pic_zoom:
    zoom 0.980

transform phone_bg_zoom:
    xalign 0.5
    yalign 0.5
    zoom 1.425


transform wallpaper_button_zoom:
        zoom 0.33

style phone_button_label_style:
    bold True
    idle_color "#fff"
    hover_color "#999"
    size 16
    outlines [ (absolute(1), "#0006", absolute(0), absolute(0)) ]
    hover_sound s_btn_hover
    activate_sound s_btn_click
    xalign 0.5
    yalign 0.5


screen phone_screen(interactable=True):         
    $xadj = ui.adjustment()

    add "bg phone [phone_what_screen].jpg"
    if(phone_what_screen=="home"):
        vbox:
            ypos 0.10
            xalign 0.5
            text "Day [currentDay]" xpos 0.5 xalign 0.5  size 78
            $phone_weekday_text = weekday_dict[weekday]
            text "[phone_weekday_text]" xpos 0.5 xalign 0.5 size 36        
            text "[timeOfDay]" xpos 0.5 xalign 0.5 size 30   
        text "Click to unlock" xpos 0.5 xalign 0.5 ypos 0.95 size 24
        imagebutton:
            xpos 0.3
            action [SetVariable("phone_what_screen", "main_menu")]
            idle "phone/click_screen.png"
            hover_sound s_btn_hover
            activate_sound s_btn_click

    if(phone_what_screen=="gallery"):         
        add "bg phone gallery.jpg"
        side "c b":
            area (0.3, 0, 0.4, 720)

            viewport id "phone_viewport":
                xadjustment xadj
                draggable True
                hbox:                
                    spacing 50
                    add Null(width=50)
                    for _ in reversed(pic_list):
                        if(phone_gallery_filter in _):
                            add "[_].jpg" at pic_zoom
                    add Null(width=50)
            
            bar value XScrollValue("phone_viewport")
        vbox:
            xpos 0.75
            ypos 0.2
            text "FILTER:" style "status_button_style_text"
            textbutton "Show All" action [SetVariable("phone_gallery_filter", " "), SetField(xadj, "value", 0)] style "status_button_style"
            textbutton "[t.name]" action [SetVariable("phone_gallery_filter", "cl_"), SetField(xadj, "value", 0)] style "status_button_style"
            textbutton "[pr.name]" action [SetVariable("phone_gallery_filter", "pr_"), SetField(xadj, "value", 0)] style "status_button_style"
            textbutton "[ot.name]" action [SetVariable("phone_gallery_filter", "ot_"), SetField(xadj, "value", 0)] style "status_button_style"
            textbutton "[sp.name]" action [SetVariable("phone_gallery_filter", "sp_")], SetField(xadj, "value", 0) style "status_button_style"
            textbutton "[sh.name]" action [SetVariable("phone_gallery_filter", "sh_")], SetField(xadj, "value", 0) style "status_button_style"
            textbutton "[oj.name]" action [SetVariable("phone_gallery_filter", "oj_")], SetField(xadj, "value", 0) style "status_button_style"
            textbutton "[md.name]" action [SetVariable("phone_gallery_filter", "md_")], SetField(xadj, "value", 0) style "status_button_style"
            textbutton "[sm.name]" action [SetVariable("phone_gallery_filter", "sm_")], SetField(xadj, "value", 0) style "status_button_style"
            if(act_2):
                textbutton "[jd.name]" action [SetVariable("phone_gallery_filter", "jd_")], SetField(xadj, "value", 0) style "status_button_style"
                textbutton "[vn.name]" action [SetVariable("phone_gallery_filter", "vn_")], SetField(xadj, "value", 0) style "status_button_style"
            textbutton "Other" action [SetVariable("phone_gallery_filter", "other_")], SetField(xadj, "value", 0) style "status_button_style"            
            textbutton "Only Promos" action [SetVariable("phone_gallery_filter", "promo")], SetField(xadj, "value", 0) style "status_button_style"
        textbutton " ◀ Back" action  [SetVariable("phone_what_screen", "main_menu")]  style "status_button_style" xpos 0.3 ypos 0.01 text_size 18
    if(phone_what_screen == "main_menu"):
        if(phone_what_wallpaper!=""):
            add "[phone_what_wallpaper].jpg" at phone_bg_zoom
        else:
            add "bg phone gallery.jpg"
        add "phone main_menu_overlay.png"
        hbox:
            xalign 0.5
            ypos 2
            $phone_weekday_text = weekday_dict[weekday]
            text "Day [currentDay], [phone_weekday_text], [timeOfDay]" size 18
        hbox:
            xalign 0.5
            ypos 0.805
            spacing 30
            vbox:
                spacing 5
                imagebutton:
                    if(interactable):
                        action [SetVariable("phone_what_screen", "gallery")]
                    idle "phone/icon_gallery.png"
                    hover "phone/icon_gallery_hover.png"
                    hover_sound s_btn_hover
                    activate_sound s_btn_click
                text "Photos" xanchor 0.5 xpos 0.5 style "phone_button_label_style"
            vbox:
                spacing 5
                xalign 0.5
                imagebutton:
                    if(interactable):
                        action [SetVariable("phone_what_screen", "info"),fix_achievements()]
                    idle "phone/icon_info.png"
                    hover "phone/icon_info_hover.png"
                    xpos 0.5
                    xanchor 0.5
                    hover_sound s_btn_hover
                    activate_sound s_btn_click
                text "Achievements" xanchor 0.5 xpos 0.5 style "phone_button_label_style"
            vbox:
                spacing 5
                imagebutton:                    
                    if(interactable):
                        action [SetVariable("phone_what_screen", "wallpaper"),fix_achievements()]
                    idle "phone/icon_wallpaper.png"
                    hover "phone/icon_wallpaper_hover.png"
                    hover_sound s_btn_hover
                    activate_sound s_btn_click
                text "Wallpaper" xanchor 0.5 xpos 0.5 style "phone_button_label_style"
            #vbox:
                #spacing 5
                #imagebutton:
                #    if(interactable):
                #        action [SetVariable("phone_what_screen", "vip"),fix_achievements()]
                #    else:
                #        action Null()
                #    idle "phone/icon_vip.png"
                #    hover "phone/icon_vip_hover.png"
                #    hover_sound s_btn_hover
                #    activate_sound s_btn_click
                #text "VIP" xanchor 0.5 xpos 0.5 style "phone_button_label_style"
    if(phone_what_screen=="info"):
        vbox:
            xpos 0.375
            ypos 4
            $ charisma_bubble = ""
            $ bubble_range = 5
            for _ in range(bubble_range):
                if(_<p.cha):
                    $charisma_bubble += "{color=#ff0}" + charismaEmoji + "{/color}"
                else:
                    $charisma_bubble += "{color=#555}" + charismaEmoji + "{/color}"
            text "Charisma: [charisma_bubble]" style "status_text"
            text "Hint:" style "status_text"
            if(p.cha==0):
                text "Keep playing until you meet\nsomeone." style "hint_text"
            if(p.cha==1):
                if(went_dv==True):
                    text "Wait until next week." style "hint_text"
                elif(q_charisma_1_to_2==True):
                    text "Go to the Clothing Store\nat night." style "hint_text"
                elif(q_charisma_1_to_2==False):
                    text "Talk to the Diviner." style "hint_text"
            if(p.cha==2):
                if(went_dv==True):
                    text "Wait until next week." style "hint_text"
                elif(q_charisma_2_to_3==True):
                    text "Keep going to the gym." style "hint_text"    
                elif(q_charisma_2_to_3==False):
                    text "Talk to the Diviner." style "hint_text" 
            if(p.cha==3):
                if(went_dv==True):
                    text "Wait until next week." style "hint_text"
                elif(q_charisma_3_to_4==True):
                    text "Pick up a girl at the bar." style "hint_text"   
                elif(q_charisma_3_to_4==False):
                    text "Talk to the Diviner." style "hint_text"
            if(p.cha==4):
                if(act_2==False):
                    text "Available in Act 2.\nFollow Claire's hints to unlock." style "hint_text"
                else:
                    if(q_charisma_4_to_5==True):
                        text "Visit the sex shop." style "hint_text"
                    else:
                        text "Talk to the Diviner." style "hint_text"
            if(p.cha==5):
                text "You have maximum charisma!" style "hint_text"
            

        vbox:
            ypos 0.16
            xmaximum 0.4
            spacing 5
            xpos 0.3
            text "ACHIEVEMENTS" xalign 0.5 style "status_header_text" size 24

            #==========================================
            #          ACHIEVEMENTS
            #==========================================
            side "c r":
                area (0.0, 0.0, 1.0, 0.83)

                viewport id "vp":
                    draggable True
                    vbox:
                        spacing 5


                        #UNLOCKED LOOP
                        for a in achievement_list:
                            if(globals()[a.flag]==True or cheat_achievement_unlock == True):
                                frame:
                                    style "ach_frame_style"
                                    hbox:
                                        add "ach/"+a.flag+".png" yalign 0.5
                                        text " "
                                        vbox:
                                            yalign 0.5
                                            spacing 1
                                            text a.title style "ach_title_text"
                                            text a.desc style "ach_desc_text"
                        
                        #LOCKED LOOP
                        for a in achievement_list:
                            if(globals()[a.flag]==False and cheat_achievement_unlock == False):
                                frame:
                                    style "ach_frame_locked_style"
                                    hbox:
                                        add "ach/locked.png" yalign 0.5
                                        text " "
                                        vbox:
                                            yalign 0.5
                                            spacing 1
                                            text "???" style "ach_title_locked_text"
                                            text a.hint style "ach_desc_locked_text"

                vbar value YScrollValue("vp")        
        textbutton " ◀ Back" action  [SetVariable("phone_what_screen", "main_menu")]  style "status_button_style" xpos 0.3 ypos 0.01 text_size 18
    
    if(phone_what_screen=="wallpaper"):
        
        
        text "Select Wallpaper" xalign 0.5 style "status_header_text" size 24
        side "c r":
            area (0.35, 50, 0.35, 670)
            viewport id "phone_wallpaper_viewport":
                hbox:
                    spacing 20
                    box_wrap True
                    $wallpaper_name = ""
                    for wallpaper_name in reversed(pic_list):
                        $path = wallpaper_name + ".jpg"
                        $path_no_jpg = wallpaper_name
                        imagebutton:
                            idle path at wallpaper_button_zoom
                            action [SetVariable("phone_what_wallpaper",path_no_jpg),[SetVariable("phone_what_screen", "main_menu")]]
                            hover_sound s_btn_hover
                            activate_sound s_btn_click
                            bottom_padding 50
            vbar value YScrollValue("phone_wallpaper_viewport") xminimum 30
                
        
        textbutton " ◀ Back" action  [SetVariable("phone_what_screen", "main_menu")]  style "status_button_style" xpos 0.3 ypos 0.01 text_size 18

    if(phone_what_screen=="vip"):
 
        
        text "Patreon credits will go here \nin the next update :)" xalign 0.5 ypos 0.4 style "status_header_text" size 24
        textbutton " ◀ Back" action  [SetVariable("phone_what_screen", "main_menu")]  style "status_button_style" xpos 0.3 ypos 0.01 text_size 18

    #vbox:
    #    xalign 0.0
    #    ypos 0.2
    #    textbutton "Home" action [SetVariable("phone_what_screen", "home")] style "status_button_style"
    #    textbutton "Main Menu" action [SetVariable("phone_what_screen", "main_menu")] style "status_button_style"
    #    textbutton "Phone Gallery" action [SetVariable("phone_what_screen", "gallery")] style "status_button_style"
    
    

    if(interactable):
        textbutton "X" action Return() xalign 1.0 yalign 0.0  text_style "map_button_style"


label phone_screen_label:
    show bg phone off zorder 1 with CropMove(0.125, mode="slideup", startcrop=(0.0, 0.0, 0.0, 1.0), startpos=(0.0, 0.0), endcrop=(0.0, 0.0, 1.0, 1.0), endpos=(0.0, 0.0), topnew=True)
    pause 0.25
    $phone_what_screen = "main_menu"
    $phone_gallery_filter = " "
    $fix_pics()
    call screen phone_screen with dissolve
    return

label phone_message_label:
    $phone_what_screen = "main_menu"
    show phone off with dissolve
    pause
    show screen phone_screen(False) with Dissolve(0.1)    
    hide phone off
    pause
    show screen phone_message with Dissolve(0.1)
    hide screen phone_screen
    return

label phone_message_end_label:
    hide phone off
    hide screen phone_message with dissolve
    return

screen phone_message:         
    $xadj = ui.adjustment()

    add "bg phone gallery.jpg"
    vbox:
        xmaximum 0.4
        xpos 0.3

        frame:
            xsize 1.0
            background "#333333"
            padding (10,10,10,10)
            hbox:
                spacing 10
                $ talking_to_image = "date/"+talking_to._id+"_icon.png"
                add talking_to_image zoom 0.5 yalign 0.5

                text "[talking_to.name]" style "message_title_text" yalign 0.5

        side "c":
            area (0.0, 0.0, 1.0, 0.975)

            viewport id "vp":
                yadjustment message_y_adj
                draggable False
                vbox:
                    spacing 5

                    frame:
                        xsize 1.0
                        ysize 0
                    
                    

                    


                    for message in messages_to_show:                        
                        hbox:
                            null width 10

                            if(message.character!=talking_to):
                                xalign 1.0
                            else:
                                xalign 0.0
                            
                            frame:
                                if(message.character!=talking_to):
                                    style "msg_frame_player_style"
                                else:
                                    style "msg_frame_girl_style"
                                
                                if(message.is_typing):
                                    add "typing_img"
                                else:
                                    if(message.is_video==True):
                                        frame:
                                            background "#ffffff"
                                            padding (3,3,3,3)
                                            add "phone/videopreview.png" zoom 0.5
                                    elif(message.image!=""):
                                        frame:
                                            background "#ffffff"
                                            padding (3,3,3,3)
                                            if(message.is_preview):
                                                add im.Blur(get_image_or_video(message.image),10) at msgPreview
                                            else:
                                                add get_image_or_video(message.image)                                    
                                    else:
                                        text message.text style "message_text"                                    
                                    
                                    
                                                
                            
                            null width 10
                    
    $ message_y_adj.change(float('inf'))
    
    

screen phone_message_overlay:
    if(messages_open_picture!=""):
        add "black"
        add get_image_or_video(messages_open_picture) xalign 0.5 yalign 0.5