label tuesday:

    scene bg classroom
    
    show claro

    "it's tuesday"

    # STUDY PORTION

    if tuesday_study == True:
            label tuesday_study:

                "tuesday study"

                $ time = 5
                $ timer_range = 5.5
                $ timer_jump = 'tuesday_slow_1'

                show screen countdown
                menu:
                    "Answer 1":
                        hide screen countdown
                        c "You chose 'Choice 1'"
                        jump tuesday_right1

                    "Answer 2":
                        hide screen countdown
                        c "You chose 'Choice 2'"
                        jump tuesday_wrong1

                    "Answer 3":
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
                                "Answer 1":
                                    hide screen countdown
                                    c "You chose 'Choice 1'"
                                    jump tuesday_wrong2

                                "Answer 2":
                                    hide screen countdown
                                    c "You chose 'Choice 2'"
                                    jump tuesday_right2

                                "Answer 3":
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
                                "Answer 1":
                                    hide screen countdown
                                    c "You chose 'Choice 1'"
                                    jump tuesday_wrong3

                                "Answer 2":
                                    hide screen countdown
                                    c "You chose 'Choice 2'"
                                    jump tuesday_right3

                                "Answer 3":
                                    hide screen countdown
                                    c "You chose 'Choice 3'"
                                    jump tuesday_wrong3
                        
                        label tuesday_slow_3:
                            c "Took too long."
                            jump tuesday_done

                        label tuesday_right3:
                            c "Oh nice, you got that one."
                            #add dialogue
                            jump tuesday_done

                        label tuesday_wrong3:
                            c "Oof, wrong."
                            #add dialogue
                            jump tuesday_done

    # CHILL PORTION

    elif tuesday_chill == True:
            label tuesday_chill:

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

                jump tuesday_done

label tuesday_done:
    "tuesday is done yay"
    jump wednesday