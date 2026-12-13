label thursday:


    # STUDY PORTION

    if thursday_study == True:
        label thursday_study:
            stop sound
            play music "audio/bgm_study.wav" volume 0.5

            scene bg studyroom
            show claro
            with dissolve

            "thursday study"
            $ time = 5
            $ timer_range = 5.5
            $ timer_jump = 'thursday_slow_1'

            show screen countdown
            menu:
                "Spice, Spirit, Silver.":
                    hide screen countdown
                    c "You chose 'Choice 1'"
                    jump thursday_wrong1

                "Blood, Bronze, Beauty.":
                    hide screen countdown
                    c "You chose 'Choice 2'"
                    jump thursday_wrong1

                "God, Gold, Glory.":
                    hide screen countdown
                    c "You chose 'Choice 3'"
                    $ points_study += 1
                    jump thursday_right1

                    label thursday_slow_1:
                        c "No answer? Okay."
                        jump study_thursday2


                    label thursday_right1:
                        c "Yeah, that's right!"
                        #add dialogue
                        jump study_thursday2

                    label thursday_wrong1:
                        c "Nope."
                        #add dialogue
                        jump study_thursday2


                        # # # # # #

                    label study_thursday2:
                        $ time = 5
                        $ timer_range = 5.5
                        $ timer_jump = 'thursday_slow_2'
                        show screen countdown
                        menu:
                            "4th of July, 1946":
                                hide screen countdown
                                c "You chose 'Choice 1'"
                                $ points_study += 2
                                jump thursday_right2

                            "12th of June, 1898":
                                hide screen countdown
                                c "You chose 'Choice 2'"
                                $ points_study += 1
                                jump thursday_right2

                            "5th of November, 1921":
                                hide screen countdown
                                c "You chose 'Choice 3'"
                                jump thursday_wrong2
                        
                    label thursday_slow_2:
                        c "Time's up."
                        jump study_thursday3
                            
                    label thursday_right2:
                        c "Yeah, that's right!"
                        #add dialogue
                        jump study_thursday3

                    label thursday_wrong2:
                        c "Ah, that's wrong."
                        #add dialogue
                        jump study_thursday3

                        # # # # # #

                    label study_thursday3:
                        $ time = 5
                        $ timer_range = 5.5
                        $ timer_jump = 'thursday_slow_3'
                        show screen countdown
                        menu:
                            "The Greater East Asian Co-Affluence Organization.":
                                hide screen countdown
                                c "You chose 'Choice 1'"
                                jump thursday_wrong3

                            "The Greater East Asia Co-Prosperity Sphere.":
                                hide screen countdown
                                c "You chose 'Choice 2'"
                                $ points_study += 1
                                jump thursday_right3

                            "The Greater East Asia Co-Abundance Order.":
                                hide screen countdown
                                c "You chose 'Choice 3'"
                                jump thursday_wrong3
                        
                    label thursday_slow_3:
                        c "Took too long."
                        jump first_study_check_thu

                    label thursday_right3:
                        c "Oh nice, you got that one."
                        #add dialogue
                        jump first_study_check_thu

                    label thursday_wrong3:
                        c "Oof, wrong."
                        #add dialogue
                        jump first_study_check_thu

            label first_study_check_thu:
                if not first_study:

                    scene cg_firststudy with dissolve
                    c "Yawn…"
                    c "I'm already beat."
                    c "How about you?"

                    menu:
                        "I'm beat, too…":
                            c "We should rest…"
                            c "Let's sleep together…"
                            p "...We're gonna get kicked out."
                            c "Not if we're little snuggle bugs…"
                            p "Dude."

                        "I can still keep going.":
                            p "We still have some time."
                            c "Wow, you are so strong…"
                            c "You can be strong for me…"
                            p "I'm kicking you out."

                    scene bg studyroom with dissolve
                    show claro eclosed_1 bmad mpout
                    c "Pfft- Okay, okay! I'm up!"
                    show claro bhappy esmile msmile_open
                    c "...I think we did pretty well today."
                    show claro msmile_small
                    p "Let's do our best to catch up, okay?"
                    show claro eclosed_2 msmile_open
                    c "Yep! We got this, [playername]."
                    $ first_study = True
                    jump thursday_done
                else:
                    jump thursday_done
    # CHILL PORTION

    elif thursday_chill == True:
        label thursday_chill:
            stop sound
            play music "audio/bgm_main.wav" volume 0.5

            scene bg bedroom
            show claro home
            with dissolve

            "thursday chill"
            c "oh wow ur chilling w me today yay."

            menu:
                "+ favor point":
                    $ points_favor += 1

                "no favor point":
                    c "lol"

                "no favor point":
                    c "ok"

            menu:
                "+ favor point":
                    $ points_favor += 1

                "no favor point":
                    c "lol"

                "no favor point":
                    c "ok"

            menu:
                "+ favor point":
                    $ points_favor += 1

                "no favor point":
                    c "lol"

                "no favor point":
                    c "ok"

            label first_hang_check_thu:
                if not first_hang:

                    scene cg_firsthang with dissolve
                    c "first hang true"
                    $ first_hang = True

                    jump thursday_done

                else:
                    jump thursday_done

label thursday_done:
    "thursday is done yay"
    jump friday
