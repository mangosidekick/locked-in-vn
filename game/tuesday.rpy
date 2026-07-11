label tuesday:

    scene bg room

    show claro

    c "This is tuesday"

    menu:
        "study":
            "study yes"
            jump study_tuesday
        "no study":
            jump after_tuesday

    label study_tuesday:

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

    label favor_tuesday:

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

    label after_tuesday:
        menu:
            "Go to next day":
                jump wednesday