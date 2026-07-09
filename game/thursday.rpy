label thursday:

    scene bg room

    show claro

    c "This is thursday"

    menu:
        "study":
            "study yes"
            jump study_thursday
        "no study":
            jump after_thursday

    label study_thursday:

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

    label after_thursday:
        menu:
            "Go to next day":
                jump friday