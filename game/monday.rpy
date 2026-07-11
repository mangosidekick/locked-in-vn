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

    $ time = 5
    $ timer_range = 5.5
    $ timer_jump = 'menu1_slow'

    
    show screen countdown
    menu:
        "Choice 1":
            hide screen countdown
            c "You chose 'Choice 1'"
            jump menu1_end
        "Choice 2":
            hide screen countdown
            c "You chose 'Choice 2'"
            jump menu1_end
   
label menu1_slow:
    c "You didn't choose anything."
    jump menu2
    
label menu1_end:
    c "Anyway, let's do something else."
    jump menu2

    label favor_monday:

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