label sunday:

    scene bg room

    show claro

    c "This is sunday"

    label urgent_study:
        if points_study < 7:
        menu:
            "YOU GOTTA STUDY BRO HOLY SHIT":
                $ points_study += 1
                jump endings
        else:
        menu:
            "study one more time":
                $ points_study += 1
                jump endings

            "hang out with claro one more time":
                $ points_favor += 1
                jump endings

            "relax today":
                jump endings