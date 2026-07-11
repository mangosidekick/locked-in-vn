label friday:

    scene bg room

    show claro

    c "This is friday"

    menu:
        "study":
            "study yes"
            jump study_friday
        "no study":
            jump after_friday

    label study_friday:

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

        label favor_friday:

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

    label after_friday:
        menu:
            "Go to next day":
                jump saturday