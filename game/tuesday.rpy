label tuesday:
    
    # STUDY PORTION

    if tuesday_study == True:
        label tuesday_study:

            play music "audio/bgm_study.wav" volume 0.5

            scene bg studyroom
            show claro
            with dissolve

            "tuesday study"

            $ time = 5
            $ timer_range = 5.5
            $ timer_jump = 'tuesday_slow_1'

            show screen countdown
            menu:
                "Things that appear on-camera.":
                    hide screen countdown
                    c "You chose 'Choice 1'"
                    $ points_study += 1
                    jump tuesday_right1

                "Organizing stuff for cooking.":
                    hide screen countdown
                    c "You chose 'Choice 2'"
                    jump tuesday_wrong1

                "Putting things on a page.":
                    hide screen countdown
                    c "You chose 'Choice 3'"
                    jump tuesday_wrong1

                    label tuesday_slow_1:
                        c "No answer? Okay."
                        jump study_tuesday2


                    label tuesday_right1:
                        c "Yeah, that's right!"
                        #add dialogue
                        jump study_tuesday2

                    label tuesday_wrong1:
                        c "Nope."
                        #add dialogue
                        jump study_tuesday2


                    # # # # # #

                    label study_tuesday2:
                        $ time = 5
                        $ timer_range = 5.5
                        $ timer_jump = 'tuesday_slow_2'
                        show screen countdown
                        menu:
                            "Introduction - Body - Conclusion.":
                                hide screen countdown
                                c "You chose 'Choice 1'"
                                jump tuesday_wrong2

                            "Level 1, 2 and 3.":
                                hide screen countdown
                                c "You chose 'Choice 2'"
                                jump tuesday_wrong2

                            "Setup - Confrontation - Resolution.":
                                hide screen countdown
                                c "You chose 'Choice 3'"
                                $ points_study += 1
                                jump tuesday_right2
                    
                    label tuesday_slow_2:
                        c "Time's up."
                        jump study_tuesday3
                        
                    label tuesday_right2:
                        c "Yeah, that's right!"
                        #add dialogue
                        jump study_tuesday3

                    label tuesday_wrong2:
                        c "Ah, that's wrong."
                        #add dialogue
                        jump study_tuesday3

                    # # # # # #

                    label study_tuesday3:
                        $ time = 5
                        $ timer_range = 5.5
                        $ timer_jump = 'tuesday_slow_3'
                        show screen countdown
                        menu:
                            "It's been here since the beginning of time.":
                                hide screen countdown
                                c "You chose 'Choice 1'"
                                jump tuesday_wrong3

                            "It's the youngest and most recent.":
                                hide screen countdown
                                c "You chose 'Choice 2'"
                                $ points_study += 1
                                jump tuesday_right3

                            "It's pretty old.":
                                hide screen countdown
                                c "You chose 'Choice 3'"
                                jump tuesday_wrong3
                    
                    label tuesday_slow_3:
                        c "Took too long."
                        jump first_study_check_mon

                    label tuesday_right3:
                        c "Oh nice, you got that one."
                        #add dialogue
                        jump first_study_check_mon

                    label tuesday_wrong3:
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

                    jump tuesday_done
                else:
                    jump tuesday_done

    
    # CHILL PORTION

    elif tuesday_chill == True:
        label tuesday_chill:

            play music "audio/bgm_main.wav" volume 0.5

            scene bg bedroom
            show claro home
            with dissolve

            "tuesday chill"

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
                    c "first hang true"
                    $ first_hang = True

                    jump tuesday_done

                else:
                    jump tuesday_done

        

    label tuesday_done:
        "tuesday is done yay"
        jump wednesday