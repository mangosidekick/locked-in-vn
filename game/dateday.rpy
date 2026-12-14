label dateday:

    scene bg room

    play music "audio/bgm_date.wav" volume 0.5

    show claro

    c "This is dateday"

    if date_yes == True:
        jump dateromantic
    
    else:
        jump dateplatonic

    label dateromantic:
        c "romantic"
        scene cg_dateromantic with dissolve
        c "yay"
        jump end_credits

    label dateplatonic:
        c "platonic"
        scene cg_dateplatonic with dissolve
        c "yay"
        jump end_credits

