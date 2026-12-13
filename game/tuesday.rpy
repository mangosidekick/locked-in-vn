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
                "RGB":
                    hide screen countdown
                    c "You chose 'Choice 1'"
                    $ points_study += 1
                    jump tuesday_right1

                "CMYK":
                    hide screen countdown
                    c "You chose 'Choice 2'"
                    jump tuesday_wrong1

                "HSL":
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
                            "Passion.":
                                hide screen countdown
                                c "You chose 'Choice 1'"
                                jump tuesday_wrong2

                            "Life.":
                                hide screen countdown
                                c "You chose 'Choice 2'"
                                $ points_study += 1
                                jump tuesday_right2

                            "Peace.":
                                hide screen countdown
                                c "You chose 'Choice 3'"
                                jump tuesday_wrong2
                    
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
                            "Colors that lie on points of a rectangle on the color wheel.":
                                hide screen countdown
                                c "You chose 'Choice 1'"
                                jump tuesday_wrong3

                            "Colors that are next to each other on the color wheel.":
                                hide screen countdown
                                c "You chose 'Choice 2'"
                                jump tuesday_wrong3

                            "Colors that are across each other on the color wheel.":
                                hide screen countdown
                                c "You chose 'Choice 3'"
                                $ points_study += 1
                                jump tuesday_right3
                    
                    label tuesday_slow_3:
                        c "Took too long."
                        jump first_study_check_tue

                    label tuesday_right3:
                        c "Oh nice, you got that one."
                        #add dialogue
                        jump first_study_check_tue

                    label tuesday_wrong3:
                        c "Oof, wrong."
                        #add dialogue
                        jump first_study_check_tue

            label first_study_check_tue:

                if not first_study:

                    scene cg_firststudy with dissolve
                    c "Yawn…"
                    c "I'm already beat."
                    c "How about you?"

                    menu:
                        "I'm beat, too…":
                            c "Yay…"
                            c "Let's… relax again…"
                            p "Focus, man! We'll get kicked out."
                            c "Ionwanna…"
                            p "Dude."


                        "I can still keep going.":
                            p "We still have some time."
                            c "Oh… that's nice…"
                            c "I'm gonna sleep… okay?"
                            p "Huh, sure. I'm gonna leave you here then.."


                    scene bg studyroom with dissolve
                    show claro eclosed_1 bmad mpout
                    c "Pfft- Okay, okay! I'm up!"
                    show claro bhappy esmile msmile_open
                    c "Managed to catch up on some subjects. You doing good?"
                    show claro msmile_small
                    p "Yeah! Glad we could recover some study time."
                    show claro eclosed_2 msmile_open
                    c "Thanks for today, [playername]."
                    $ first_study = True

                    jump tuesday_done
                else:
                    jump tuesday_done

    # CHILL PORTION

    elif tuesday_chill == True:
        label tuesday_chill:
            play music "audio/bgm_main.wav" volume 0.5

            scene bg mall
            show claro 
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

            label first_hang_check_tue:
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