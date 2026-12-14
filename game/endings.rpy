label endings:

    scene bg room

    show claro

    c "This is the end of the game"

    label ending_evaluation:
        if points_study >= 15:
            jump exam_best
        elif points_study >= 10 and points_study <= 14:
            jump exam_good
        elif points_study >= 7 and points_study <= 13:
            jump exam_pass
        else:
            jump exam_fail

    label exam_best:
        scene bg room
        show claro
        c "full score wow"
        jump date_ask

    label exam_good:
        scene bg room
        show claro
        c "u did great"
        jump date_ask

    label exam_pass:
        scene bg room
        show claro
        c "u barely passed the exam"
        jump date_ask

    label exam_fail:
        scene bg room
        show claro
        c "u failed the exam"
        jump end_credits

    label date_ask:
        scene bg room
        show claro

        menu:
            "ask to hang out":
                    c "this is where u like hang out and stuff"
                    jump dateday

            "ask on date":
                if points_favor >= 4:
                    c "wow dateday"
                    $ date_yes = True
                    jump dateday

                else:
                    c "nah pass"
                    jump end_credits

            "dont ask on date":
                c "ok bye lol"
                jump end_credits

    label end_credits:
        "wow"
    return