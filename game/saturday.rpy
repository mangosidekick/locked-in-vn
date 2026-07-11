label saturday:

    scene bg room

    show claro

    c "This is saturday"

    menu:
        "study":
            "study yes"
            jump study_saturday
        "no study":
            jump after_saturday

    label study_saturday:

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

        label favor_saturday:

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

    label after_saturday:
        menu:
            "Go to next day":
                jump sunday