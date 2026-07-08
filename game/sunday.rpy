label sunday:

    scene bg room

    show claro

    c "This is sunday"

menu:
    "+ study point":
        $ points_study += 1

    "no study point":
        c "ok"

menu:
    "+ favor point":
        $ points_favor += 1

    "no favor point":
        c "ok"
        
menu:
    "ending time":
        jump endings