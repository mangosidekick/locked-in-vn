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
                "Blocking.":
                    hide screen countdown
                    c "You chose 'Choice 1'"
                    jump saturday_wrong1

                "Brainstorming.":
                    hide screen countdown
                    c "You chose 'Choice 2'"
                    jump saturday_wrong1

                "Concept art.":
                    hide screen countdown
                    c "You chose 'Choice 3'"
                    $ points_study += 1
                    jump saturday_right1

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
                            "Visual development.":
                                hide screen countdown
                                c "You chose 'Choice 1'"
                                jump saturday_wrong2

                            "Worldbuilding.":
                                hide screen countdown
                                c "You chose 'Choice 2'"
                                $ points_study += 1
                                jump saturday_right2

                            "Narrative storytelling.":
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
                            "Softness":
                                hide screen countdown
                                c "You chose 'Choice 1'"
                                $ points_study += 1
                                jump saturday_right3

                            "Sharpness":
                                hide screen countdown
                                c "You chose 'Choice 2'"
                                jump saturday_wrong3

                            "Firmness":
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
                            c "Oh…"
                            c "Can I sleep…?"
                            p "...No."
                            c "Ugh…"
                            p "Sigh..."

                        "I can still keep going.":
                            p "We barely have enough time to finish our stuff, so..."
                            c "Auuuuhhhh…"

                    scene bg studyroom with dissolve
                    show claro eclosed_1 bmad mpout
                    c "Well. We did {i}something{/i}."
                    show claro bhappy esmile msmile_open
                    c "That's what matters, right?"
                    show claro msmile_small
                    p "We can do this. Good luck, Claro"
                    show claro eclosed_2 msmile_open
                    c "Good luck to you too, [playername]."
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