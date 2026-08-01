label monday:

    hide screen choiceButtons 
    hide screen calendarView
    scene bg classroom
    with dissolve
    
    show claro

    "it's monday"

    # STUDY PORTION

    if monday_study == True:
            label monday_study:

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
                            jump monday_done

                        label monday_right3:
                            c "Oh nice, you got that one."
                            #add dialogue
                            jump monday_done

                        label monday_wrong3:
                            c "Oof, wrong."
                            #add dialogue
                            jump monday_done
    
    # CHILL PORTION

    elif monday_chill == True:
            label monday_chill:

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

                jump monday_done

    label monday_done:
        "monday is done yay"
        jump tuesday