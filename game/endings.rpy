label endings:

    scene bg room

    show claro

    c "This is the end of the game"

    label ending_evaluation:
        if points_study >= 3:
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
        jump end_credits


    label end_credits:
        "wow"
    return