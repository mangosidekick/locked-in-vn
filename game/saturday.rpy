label saturday:

    scene bg classroom
    
    show claro

    "it's saturday"

    if saturday_study == True:
            label saturday_study:

                "saturday study"

                jump sunday

    elif saturday_chill == True:
            label saturday_chill:

                "saturday chill"

                jump sunday