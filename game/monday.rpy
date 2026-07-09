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

        menu:
            "+ study point":
                $ points_study += 1

            "no study point":
                c "ok"

        menu:
            "+ study point":
                $ points_study += 1

            "no study point":
                c "ok"

        menu:
            "+ study point":
                $ points_study += 1

            "no study point":
                c "ok"

        c "favor stuff"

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