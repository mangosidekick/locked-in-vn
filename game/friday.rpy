label friday:

    scene bg classroom
    
    show claro

    "it's friday"

    if friday_study == True:
            label friday_study:

                "friday study"

                jump saturday

    elif friday_chill == True:
            label friday_chill:

                "friday chill"

                jump saturday