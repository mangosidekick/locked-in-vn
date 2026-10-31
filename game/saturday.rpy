label saturday:


    if saturday_study == True:
        label saturday_study:

            play music "audio/bgm_study.wav" volume 0.5

            scene bg studyroom
            show claro
            with dissolve

            "saturday study"

            $ time = 5
            $ timer_range = 5.5
            $ timer_jump = 'saturday_slow_1'

            show screen countdown
            menu:
                "Answer 1":
                    hide screen countdown
                    c "You chose 'Choice 1'"
                    jump saturday_right1

                "Answer 2":
                    hide screen countdown
                    c "You chose 'Choice 2'"
                    jump saturday_wrong1

                "Answer 3":
                    hide screen countdown
                    c "You chose 'Choice 3'"
                    jump saturday_wrong1

                    label saturday_slow_1:
                        c "No answer? Okay."
                        jump study_saturday2


                    label saturday_right1:
                        c "Yeah, that's right!"
                        #add dialogue
                        jump study_saturday2

                    label saturday_wrong1:
                        c "Nope."
                        #add dialogue
                        jump study_saturday2


                    # # # # # #

                    label study_saturday2:
                        $ time = 5
                        $ timer_range = 5.5
                        $ timer_jump = 'saturday_slow_2'
                        show screen countdown
                        menu:
                            "Answer 1":
                                hide screen countdown
                                c "You chose 'Choice 1'"
                                jump saturday_wrong2

                            "Answer 2":
                                hide screen countdown
                                c "You chose 'Choice 2'"
                                jump saturday_right2

                            "Answer 3":
                                hide screen countdown
                                c "You chose 'Choice 3'"
                                jump saturday_wrong2
                    
                    label saturday_slow_2:
                        c "Time's up."
                        jump study_saturday3
                        
                    label saturday_right2:
                        c "Yeah, that's right!"
                        #add dialogue
                        jump study_saturday3

                    label saturday_wrong2:
                        c "Ah, that's wrong."
                        #add dialogue
                        jump study_saturday3

                    # # # # # #

                    label study_saturday3:
                        $ time = 5
                        $ timer_range = 5.5
                        $ timer_jump = 'saturday_slow_3'
                        show screen countdown
                        menu:
                            "Answer 1":
                                hide screen countdown
                                c "You chose 'Choice 1'"
                                jump saturday_wrong3

                            "Answer 2":
                                hide screen countdown
                                c "You chose 'Choice 2'"
                                jump saturday_right3

                            "Answer 3":
                                hide screen countdown
                                c "You chose 'Choice 3'"
                                jump saturday_wrong3
                    
                    label saturday_slow_3:
                        c "Took too long."
                        jump first_study_check_sat

                    label saturday_right3:
                        c "Oh nice, you got that one."
                        #add dialogue
                        jump first_study_check_sat

                    label saturday_wrong3:
                        c "Oof, wrong."
                        #add dialogue
                        jump first_study_check_sat

            label first_study_check_sat:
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

                    jump saturday_done
                else:
                    jump saturday_done

    elif saturday_chill == True:
        label saturday_chill:

            play music "audio/bgm_main.wav" volume 0.5

            scene bg mall
            show claro
            with dissolve

            "saturday chill"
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

            label first_hang_check_sat:
                if not first_hang:

                    scene cg_firsthang with dissolve
                    c "first hang true"
                    $ first_hang = True

                    jump saturday_done

                else:
                    jump saturday_done

label saturday_done:
    "saturday is done yay"
    jump sunday