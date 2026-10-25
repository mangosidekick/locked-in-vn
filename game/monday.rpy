label monday:
    
    # STUDY PORTION

    if monday_study == True:
        label monday_study:

            play music "audio/bgm_study.wav" volume 0.5

            scene bg studyroom
            show claro
            with dissolve

            "monday study"

            $ time = 5
            $ timer_range = 5.5
            $ timer_jump = 'monday_slow_1'

            show screen countdown
            menu:
                "Answer 1":
                    hide screen countdown
                    c "You chose 'Choice 1'"
                    jump monday_right1

                "Answer 2":
                    hide screen countdown
                    c "You chose 'Choice 2'"
                    jump monday_wrong1

                "Answer 3":
                    hide screen countdown
                    c "You chose 'Choice 3'"
                    jump monday_wrong1

                    label monday_slow_1:
                        c "No answer? Okay."
                        jump study_monday2


                    label monday_right1:
                        c "Yeah, that's right!"
                        #add dialogue
                        jump study_monday2

                    label monday_wrong1:
                        c "Nope."
                        #add dialogue
                        jump study_monday2


                    # # # # # #

                    label study_monday2:
                        $ time = 5
                        $ timer_range = 5.5
                        $ timer_jump = 'monday_slow_2'
                        show screen countdown
                        menu:
                            "Answer 1":
                                hide screen countdown
                                c "You chose 'Choice 1'"
                                jump monday_wrong2

                            "Answer 2":
                                hide screen countdown
                                c "You chose 'Choice 2'"
                                jump monday_right2

                            "Answer 3":
                                hide screen countdown
                                c "You chose 'Choice 3'"
                                jump monday_wrong2
                    
                    label monday_slow_2:
                        c "Time's up."
                        jump study_monday3
                        
                    label monday_right2:
                        c "Yeah, that's right!"
                        #add dialogue
                        jump study_monday3

                    label monday_wrong2:
                        c "Ah, that's wrong."
                        #add dialogue
                        jump study_monday3

                    # # # # # #

                    label study_monday3:
                        $ time = 5
                        $ timer_range = 5.5
                        $ timer_jump = 'monday_slow_3'
                        show screen countdown
                        menu:
                            "Answer 1":
                                hide screen countdown
                                c "You chose 'Choice 1'"
                                jump monday_wrong3

                            "Answer 2":
                                hide screen countdown
                                c "You chose 'Choice 2'"
                                jump monday_right3

                            "Answer 3":
                                hide screen countdown
                                c "You chose 'Choice 3'"
                                jump monday_wrong3
                    
                    label monday_slow_3:
                        c "Took too long."
                        jump first_study_check_mon

                    label monday_right3:
                        c "Oh nice, you got that one."
                        #add dialogue
                        jump first_study_check_mon

                    label monday_wrong3:
                            c "Oof, wrong."
                            #add dialogue
                            jump first_study_check_mon

            label first_study_check_mon:
                if not first_study:

                    scene cg_firststudy with dissolve
                    c "Yawn…"
                    c "I'm already beat."
                    c "How about you?"

                    menu:
                        "I'm beat, too…":
                            c "Yay…"
                            c "Let's… sleeeep…"
                            p "...We're gonna get kicked out."
                            c "Mmmidon'tcare…"
                            p "Dude."

                        "I can still keep going.":
                            p "We still have some time."
                            c "Wow… I'm so jelly…"
                            c "I'm gonna sleep… okay?"
                            p "Okay, but don't blame me when the staff kicks you out."

                    scene bg studyroom with dissolve
                    show claro eclosed_1 bmad mpout
                    c "Pfft- Okay, okay! I'm up!"
                    show claro bhappy esmile msmile_open
                    c "...I think we did a pretty good job today."
                    show claro msmile_small
                    p "Yeah! A whole day of studying… we're so strong, Claro."
                    show claro eclosed_2 msmile_open
                    c "You're so right, [playername]."
                    $ first_study = True

                    jump monday_done
                else:
                    jump monday_done

    
    # CHILL PORTION

    elif monday_chill == True:
        label monday_chill:

            play music "audio/bgm_main.wav" volume 0.5

            scene bg bedroom
            show claro home
            with dissolve

            "monday chill"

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

            label first_hang_check_mon:
                if not first_hang:

                    scene cg_firsthang with dissolve
                    c "Yawn…"
                    c "I'm already beat."
                    c "How about you?"

                    menu:
                        "I'm beat, too…":
                            c "Yay…"
                            c "Let's… sleeeep…"
                            p "...We're gonna get kicked out."
                            c "Mmmidon'tcare…"
                            p "Dude."

                        "I can still keep going.":
                            p "We still have some time."
                            c "Wow… I'm so jelly…"
                            c "I'm gonna sleep… okay?"
                            p "Okay, but don't blame me when the staff kicks you out."

                    scene bg studyroom with dissolve
                    show claro eclosed_1 bmad mpout
                    c "Pfft- Okay, okay! I'm up!"
                    show claro bhappy esmile msmile_open
                    c "...I think we did a pretty good job today."
                    show claro msmile_small
                    p "Yeah! A whole day of studying… we're so strong, Claro."
                    show claro eclosed_2 msmile_open
                    c "You're so right, [playername]."
                    $ first_hang = True

                    jump monday_done
                else:
                    jump monday_done

        

    label monday_done:
        "monday is done yay"
        jump tuesday