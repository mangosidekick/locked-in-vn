label wednesday:

    scene bg room

    show claro

    c "This is wednesday"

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
    "Go to next day":
        jump thursday