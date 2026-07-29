label thursday:

    scene bg classroom
    
    show claro

    "it's thursday"

    if thursday_study == True:
            label thursday_study:

                "thursday study"

                jump friday

    elif thursday_chill == True:
            label thursday_chill:

                "thursday chill"

                jump friday