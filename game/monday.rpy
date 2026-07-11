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

label study_monday1:
    $ time = 5
    $ timer_range = 5.5
    $ timer_jump = 'monday_slow_1'

    show screen countdown
    menu:
        "Answer 1":
            hide screen countdown
            c "You chose 'Choice 1'"
            jump monday_right1

        "Answer 2":
            hide screen countdown
            c "You chose 'Choice 2'"
            jump monday_wrong1

        "Answer 3":
            hide screen countdown
            c "You chose 'Choice 3'"
            jump monday_wrong1
   
label monday_slow_1:
    c "No answer? Okay."
    
label monday_right1:
    c "Yeah, that's right!"
    #add dialogue
    jump study_monday2

label monday_wrong1:
    c "Nope."
    #add dialogue

# # # # # #

label study_monday2:
    $ time = 5
    $ timer_range = 5.5
    $ timer_jump = 'monday_slow_2'
    show screen countdown
    menu:
        "Answer 1":
            hide screen countdown
            c "You chose 'Choice 1'"
            jump monday_wrong2

        "Answer 2":
            hide screen countdown
            c "You chose 'Choice 2'"
            jump monday_right2

        "Answer 3":
            hide screen countdown
            c "You chose 'Choice 3'"
            jump monday_wrong2
   
label monday_slow_2:
    c "Time's up."
    
label monday_right2:
    c "Yeah, that's right!"
    #add dialogue
    jump study_monday3

label monday_wrong2:
    c "Ah, that's wrong."
    #add dialogue
    jump study_monday3

# # # # # #

label study_monday3:
    $ time = 5
    $ timer_range = 5.5
    $ timer_jump = 'monday_slow_3'
    show screen countdown
    menu:
        "Answer 1":
            hide screen countdown
            c "You chose 'Choice 1'"
            jump monday_wrong3

        "Answer 2":
            hide screen countdown
            c "You chose 'Choice 2'"
            jump monday_right3

        "Answer 3":
            hide screen countdown
            c "You chose 'Choice 3'"
            jump monday_wrong3
   
label monday_slow_3:
    c "Took too long."
    
label monday_right3:
    c "Oh nice, you got that one."
    #add dialogue
    jump favor_monday

label monday_wrong3:
    c "Oof, wrong."
    #add dialogue
    jump favor_monday

    label favor_monday:
        c "this will be narrative stuff, you get to earn favor points here."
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