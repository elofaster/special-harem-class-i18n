
label insertPromoCode:
    $ insertedPromoCode = renpy.input ("{font=fonts/VanillaExtractRegular.ttf}Codes are found on {color=#fa5c5c}Itch{/color}, {color=#5865f2}Discord{/color}, {color=#1da1f2}Twitter{/color}, {color=#228DFF}Bluesky{/color} and {color=#56b8ae}SubscribeStar{/color}", "", length=32,).strip()
    $ success = checkPromoCode(insertedPromoCode)
    
    if(success==False):
        "Couldn't find that promo code."
        "You can find promo codes on each of our social media pages."
        "Would you like to visit those pages?"
        menu choosePromoCodeMenu:
            "Go to {font=fonts/VanillaExtractRegular.ttf}{color=#56b8ae}SubscribeStar{/color}":
                $ renpy.run(OpenURL('https://subscribestar.adult/kagetodev'))
                "Opening SubscribeStar..."
                jump choosePromoCodeMenu

            "Go to {font=fonts/VanillaExtractRegular.ttf}{color=#fa5c5c}Itch{/color}":
                $ renpy.run(OpenURL('https://kagetodev.itch.io/special-harem-class'))
                "Opening Itch.io..."
                jump choosePromoCodeMenu
            
            "Go to {font=fonts/VanillaExtractRegular.ttf}{color=#5865f2}Discord{/color}":
                $ renpy.run(OpenURL('https://discord.gg/eujhDT7rA3'))
                "Opening Discord..."
                jump choosePromoCodeMenu
            
            "Go to {font=fonts/VanillaExtractRegular.ttf}{color=#1da1f2}Twitter{/color}":
                "Twitter and Bluesky share the same promo code."
                $ renpy.run(OpenURL('https://twitter.com/kagetodev'))
                "Opening Twitter (no, I'm not calling it X)..."
                jump choosePromoCodeMenu
            
            "Go to {font=fonts/VanillaExtractRegular.ttf}{color=#228DFF}Bluesky{/color}":
                "Twitter and Bluesky share the same promo code."
                $ renpy.run(OpenURL('https://bsky.app/profile/kagetodev.bsky.social'))
                "Opening Bluesky..."
                jump choosePromoCodeMenu

            "Try another code":
                jump insertPromoCode                    
            "Go back":
                "Ok!"
    jump my_room

label afterPromoCodeInserted:
    menu:
        "Insert another code":
            jump insertPromoCode
        "Check other social media":
            jump choosePromoCodeMenu
        "Go back":
            jump my_room


init python:
    def checkPromoCode(code):
        global promo_pic_to_unlock
        
        #0.2.5

        #ITCH
        if(code=="MakeSureToComment"):
            promo_pic_to_unlock = "pic pr_promo001"
            renpy.jump("promo_pic_unlock")
            return True
        #SUBSCRIBESTAR
        if(code=="ThanksForYourPatronage"):
            promo_pic_to_unlock = "pic other_promo002"
            renpy.jump("promo_pic_unlock")
            return True
        #DISCORD
        if(code=="PleaseReadTheRules"):
            promo_pic_to_unlock = "pic ot_promo_003"
            renpy.jump("promo_pic_unlock")
            return True
        #TWITTER
        if(code=="OneFollowADay"):
            promo_pic_to_unlock = "pic sp_promo004"
            renpy.jump("promo_pic_unlock")
            return True
            
        #0.3.0

        #ITCH
        if(code=="HopeYouLikeTheGame"):
            promo_pic_to_unlock = "pic cl_promo005"
            renpy.jump("promo_pic_unlock")
            return True
        #SUBSCRIBESTAR
        if(code=="KeepUpWithTheUpdates"):
            promo_pic_to_unlock = "pic other_promo006"
            renpy.jump("promo_pic_unlock")
            return True
        #DISCORD
        if(code=="WhoIsBestGirl"):
            promo_pic_to_unlock = "pic other_promo007"
            renpy.jump("promo_pic_unlock")
            return True
        #TWITTER
        if(code=="WhatIfWeReach1k"):
            promo_pic_to_unlock = "pic other_promo008"
            renpy.jump("promo_pic_unlock")
            return True

        
        #0.3.1

        #ITCH
        if(code=="SomeDaysYouAreLucky"):
            promo_pic_to_unlock = "pic ot_promo009"
            renpy.jump("promo_pic_unlock")
            return True
        #SUBSCRIBESTAR
        if(code=="ThanksForTheSupport"):
            promo_pic_to_unlock = "pic md_promo010"
            renpy.jump("promo_pic_unlock")
            return True
        #DISCORD
        if(code=="NiceCommunity"):
            promo_pic_to_unlock = "pic sm_promo011"
            renpy.jump("promo_pic_unlock")
            return True
        #TWITTER
        if(code=="OnTheRoadTo1k"):
            promo_pic_to_unlock = "pic sh_promo012"
            renpy.jump("promo_pic_unlock")
            return True


        
        #0.3.2

        #ITCH
        if(code=="ScratchTheItch"):
            promo_pic_to_unlock = "pic ot_promo013"
            renpy.jump("promo_pic_unlock")
            return True
        #SUBSCRIBESTAR
        if(code=="OnlyTheGOAT"):
            promo_pic_to_unlock = "pic pr_promo014"
            renpy.jump("promo_pic_unlock")
            return True
        #DISCORD
        if(code=="SpecialHaremServer"):
            promo_pic_to_unlock = "pic other_promo015"
            renpy.jump("promo_pic_unlock")
            return True
        #TWITTER
        if(code=="ThanksForTheFollow"):
            promo_pic_to_unlock = "pic other_promo016"
            renpy.jump("promo_pic_unlock")
            return True

        
        #0.3.3

        #ITCH
        if(code=="InItchWeTrust"):
            promo_pic_to_unlock = "pic ot_promo017"
            renpy.jump("promo_pic_unlock")
            return True
        #SUBSCRIBESTAR
        if(code=="InPatreonWeTrust"):
            promo_pic_to_unlock = "pic sm_promo018"
            renpy.jump("promo_pic_unlock")
            return True
        #DISCORD
        if(code=="InDiscordWeTrust"):
            promo_pic_to_unlock = "pic oj_promo019"
            renpy.jump("promo_pic_unlock")
            return True
        #TWITTER
        if(code=="InTwitterWeDoNotTrust"):
            promo_pic_to_unlock = "pic sp_promo020"
            renpy.jump("promo_pic_unlock")
            return True


        
        #0.4.0

        #ITCH
        if(code=="OneRandomPromo"):
            promo_pic_to_unlock = "pic jd_promo021"
            renpy.jump("promo_pic_unlock")
            return True
        #SUBSCRIBESTAR
        if(code=="TwoRandomPromo"):
            promo_pic_to_unlock = "pic vn_promo022"
            renpy.jump("promo_pic_unlock")
            return True
        #DISCORD
        if(code=="ThreeRandomPromo"):
            promo_pic_to_unlock = "pic ot_promo023"
            renpy.jump("promo_pic_unlock")
            return True
        #TWITTER
        if(code=="ThereAreNoPatterns"):
            promo_pic_to_unlock = "pic pr_promo024"
            renpy.jump("promo_pic_unlock")
            return True


        #0.4.1

        #ITCH
        if(code=="ActTwoIsFun"):
            promo_pic_to_unlock = "pic other_promo025"
            renpy.jump("promo_pic_unlock")
            return True
        #SUBSCRIBESTAR
        if(code=="ActTwoIsSexy"):
            promo_pic_to_unlock = "pic cl_promo026"
            renpy.jump("promo_pic_unlock")
            return True
        #DISCORD
        if(code=="ActTwoIsNice"):
            promo_pic_to_unlock = "pic oj_promo027"
            renpy.jump("promo_pic_unlock")
            return True
        #TWITTER
        if(code=="ActTwoIsHorny"):
            promo_pic_to_unlock = "pic sh_promo028"
            renpy.jump("promo_pic_unlock")
            return True

        #0.4.2

        #ITCH
        if(code=="LubeIsImportant"):
            promo_pic_to_unlock = "pic sm_promo029"
            renpy.jump("promo_pic_unlock")
            return True
        #SUBSCRIBESTAR
        if(code=="WhereIsMyCharisma"):
            promo_pic_to_unlock = "pic other_promo030"
            renpy.jump("promo_pic_unlock")
            return True
        #DISCORD
        if(code=="SwimsuitsAreSexy"):
            promo_pic_to_unlock = "pic other_promo031"
            renpy.jump("promo_pic_unlock")
            return True
        #TWITTER
        if(code=="WardrobeChange"):
            promo_pic_to_unlock = "pic other_promo032"
            renpy.jump("promo_pic_unlock")
            return True

        #0.4.3

        #ITCH
        if(code=="TastyUpdate"):
            promo_pic_to_unlock = "pic md_promo033"
            renpy.jump("promo_pic_unlock")
            return True
        #SUBSCRIBESTAR
        if(code=="TastyPromo"):
            promo_pic_to_unlock = "pic vn_promo034"
            renpy.jump("promo_pic_unlock")
            return True
        #DISCORD
        if(code=="TastyDate"):
            promo_pic_to_unlock = "pic oj_promo035"
            renpy.jump("promo_pic_unlock")
            return True
        #TWITTER
        if(code=="TastySex"):
            promo_pic_to_unlock = "pic sh_promo036"
            renpy.jump("promo_pic_unlock")
            return True

        #0.4.4

        #ITCH
        if(code=="MoreClaire"):
            promo_pic_to_unlock = "pic cl_promo037"
            renpy.jump("promo_pic_unlock")
            return True
        #SUBSCRIBESTAR
        if(code=="NowWePlayWithToys"):
            promo_pic_to_unlock = "pic cl_promo038"
            renpy.jump("promo_pic_unlock")
            return True
        #DISCORD
        if(code=="VibrateOnThis"):
            promo_pic_to_unlock = "pic md_promo039"
            renpy.jump("promo_pic_unlock")
            return True
        #TWITTER
        if(code=="DildoInBox"):
            promo_pic_to_unlock = "pic jd_promo040"
            renpy.jump("promo_pic_unlock")
            return True

        #0.4.5

        #ITCH
        if(code=="DarkOnThePark"):
            promo_pic_to_unlock = "pic other_promo041"
            renpy.jump("promo_pic_unlock")
            return True
        #SUBSCRIBESTAR
        if(code=="GirlKissGirl"):
            promo_pic_to_unlock = "pic cl_promo042"
            renpy.jump("promo_pic_unlock")
            return True
        #DISCORD
        if(code=="PentUpSex"):
            promo_pic_to_unlock = "pic pr_promo043"
            renpy.jump("promo_pic_unlock")
            return True
        #TWITTER
        if(code=="SliceOfBeach"):
            promo_pic_to_unlock = "pic vn_promo044"
            renpy.jump("promo_pic_unlock")
            return True

        #0.4.6

        #ITCH
        if(code=="ClaireKnowsBest"):
            promo_pic_to_unlock = "pic cl_promo045"
            renpy.jump("promo_pic_unlock")
            return True
        #SUBSCRIBESTAR
        if(code=="ChillyStreet"):
            promo_pic_to_unlock = "pic jd_promo046"
            renpy.jump("promo_pic_unlock")
            return True
        #DISCORD
        if(code=="KnockOnTheDoor"):
            promo_pic_to_unlock = "pic pr_promo047"
            renpy.jump("promo_pic_unlock")
            return True
        #TWITTER
        if(code=="AmazingTanlines"):
            promo_pic_to_unlock = "pic sp_promo048"
            renpy.jump("promo_pic_unlock")
            return True

        #0.4.6-part2

        #ITCH
        if(code=="ThreesomesAreFun"):
            promo_pic_to_unlock = "pic cl_promo049"
            renpy.jump("promo_pic_unlock")
            return True
        #SUBSCRIBESTAR
        if(code=="ThreesomesAreSexy"):
            promo_pic_to_unlock = "pic vn_promo050"
            renpy.jump("promo_pic_unlock")
            return True
        #DISCORD
        if(code=="ThreesomesAreCool"):
            promo_pic_to_unlock = "pic ot_promo051"
            renpy.jump("promo_pic_unlock")
            return True
        #TWITTER
        if(code=="ThreesomesAreGreat"):
            promo_pic_to_unlock = "pic sm_promo052"
            renpy.jump("promo_pic_unlock")
            return True

        return False



    
    def unlock_all_promos():
        unlock_pic("pic pr_promo001")
        unlock_pic("pic other_promo002")
        unlock_pic("pic ot_promo_003")
        unlock_pic("pic sp_promo004")

        unlock_pic("pic cl_promo005")
        unlock_pic("pic other_promo006")
        unlock_pic("pic other_promo007")
        unlock_pic("pic other_promo008")

        unlock_pic("pic ot_promo009")
        unlock_pic("pic md_promo010")
        unlock_pic("pic sm_promo011")
        unlock_pic("pic sh_promo012")

        unlock_pic("pic ot_promo013")
        unlock_pic("pic pr_promo014")
        unlock_pic("pic other_promo015")
        unlock_pic("pic other_promo016")
        
        unlock_pic("pic ot_promo017")
        unlock_pic("pic sm_promo018")
        unlock_pic("pic oj_promo019")
        unlock_pic("pic sp_promo020")
        
        unlock_pic("pic jd_promo021")
        unlock_pic("pic vn_promo022")
        unlock_pic("pic ot_promo023")
        unlock_pic("pic pr_promo024")        
        
        unlock_pic("pic other_promo025")
        unlock_pic("pic cl_promo026")
        unlock_pic("pic oj_promo027")
        unlock_pic("pic sh_promo028")   
        
        unlock_pic("pic sm_promo029")
        unlock_pic("pic other_promo030")
        unlock_pic("pic other_promo031")
        unlock_pic("pic other_promo032")
        
        unlock_pic("pic md_promo033")
        unlock_pic("pic vn_promo034")
        unlock_pic("pic oj_promo035")
        unlock_pic("pic sh_promo036")
        
        unlock_pic("pic cl_promo037")
        unlock_pic("pic cl_promo038")
        unlock_pic("pic md_promo039")
        unlock_pic("pic jd_promo040")
        
        unlock_pic("pic other_promo041")
        unlock_pic("pic cl_promo042")
        unlock_pic("pic pr_promo043")
        unlock_pic("pic vn_promo044")
        
        unlock_pic("pic cl_promo045")
        unlock_pic("pic jd_promo046")
        unlock_pic("pic pr_promo047")
        unlock_pic("pic sp_promo048")
        
        unlock_pic("pic cl_promo049")
        unlock_pic("pic vn_promo050")
        unlock_pic("pic sm_promo052")
        unlock_pic("pic ot_promo051")



label promo_pic_unlock:
    "Unlocked a picture!"
    show black
    image promo_pic_to_unlock_img = DynamicImage("[promo_pic_to_unlock].jpg")
    show promo_pic_to_unlock_img
    with dissolve
    pause
    $ unlock_pic(promo_pic_to_unlock)
    hide promo_pic_to_unlock_img
    hide black
    with dissolve
    jump afterPromoCodeInserted