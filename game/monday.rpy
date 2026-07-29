label monday:

    hide screen choiceButtons 
    hide screen calendarView
    scene bg classroom
    with dissolve
    
    show claro

    "it's monday"

    if monday_study == True:
            label monday_study:

                "monday study"

                jump tuesday

    elif monday_chill == True:
            label monday_chill:

                "monday chill"

                jump tuesday