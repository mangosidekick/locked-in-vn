label endings:

    scene bg room

    show claro

    c "This is the end of the game"

    label ending_evaluation:
        if points_study >= 4:
            jump exam_pass
        else:
            jump exam_fail

    label exam_fail:
        scene bg room
        show claro
        c "u failed the exam"
        jump end_credits

    label exam_pass:
        scene bg room
        show claro
        c "u passed the exam"
        jump date_ask

    label date_ask:
        scene bg room
        show claro

        menu:
            "ask on date":
                if points_favor >= 4:
                    c "wow dateday"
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