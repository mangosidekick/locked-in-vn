label tuesday:

    scene bg classroom
    
    show claro

    "it's tuesday"

    if tuesday_study == True:
            label tuesday_study:

                "tuesday study"

                jump wednesday

    elif tuesday_chill == True:
            label tuesday_chill:

                "tuesday chill"

                jump wednesday