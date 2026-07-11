label monday:

    scene bg room

    show claro

    c "This is monday"

    menu:
        "study":
            "study yes"
            jump study_monday
        "no study":
            jump after_monday

    label study_monday:

        $ time = 5
        $ timer_range = 5.5
        $ timer_jump = 'study_monday_slow1'

        c "This is the first monday question"
        show screen countdown
        menu:
            "answer 1":
                $ points_study += 1
                c "ayee you got this right"

            "answer 2":
                c "oop this is wrong"

            "answer 3":
                c "oop this is wrong"

                label study_monday_slow1:
                    c "Time's up!"
            # # # # # # 
        $ time = 5
        $ timer_range = 5.5
        $ timer_jump = 'study_monday_slow2'

        c "This is the second monday question"
        show screen countdown
        menu:
            "answer 1":
                c "oop this is wrong"
            "answer 2":
                $ points_study += 1
                c "ayee you got this right"
            "answer 3":
                c "oop this is wrong"

                label study_monday_slow2:
                    c "Take your time? Lmao?"
            # # # # # #
        $ time = 5
        $ timer_range = 5.5
        $ timer_jump = 'study_monday_slow3'

        c "This is the third monday question"
        show screen countdown
        menu:
            "answer 1":
                $ points_study += 1
                c "ayee you got this right"

            "answer 2":
                c "oop this is wrong"

            "answer 3":
                c "oop this is wrong"

                label study_monday_slow3:
                    c "It's so joever"

    label favor_monday:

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

    label after_monday:
        menu:
            "Go to next day":
                jump tuesday