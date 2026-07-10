label thursday:

    scene bg room

    show claro

    c "This is thursday"

    menu:
        "pic":
            "pic yes"
            jump study_thursday
        "no pic":
            jump after_thursday

    label study_thursday:

        menu:
            "+ pics with claro":
                $ points_study += 3
                $ points_favor += 3

    label after_thursday:
        menu:
            "Go to next day":
                jump friday