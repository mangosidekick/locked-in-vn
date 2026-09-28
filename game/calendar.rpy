## choice button (this makes the proceed button be clickable after you press all of the dates im lowk proud of this)
default show_choice_buttons = False

## clicked day status
default monday_clicked = False
default tuesday_clicked = False
default thursday_clicked = False
default friday_clicked = False
default saturday_clicked = False

## study status
default monday_study = False
default tuesday_study = False
default thursday_study = False
default friday_study = False
default saturday_study = False

## chill status
default monday_chill = False
default tuesday_chill = False
default thursday_chill = False
default friday_chill = False
default saturday_chill = False

## day highlight status (if selected)
default monday_highlight = False
default tuesday_highlight = False
default thursday_highlight = False
default friday_highlight = False
default saturday_highlight = False

## day marker status (chill vs study)
default monday_mark = False
default tuesday_mark = False
default thursday_mark = False
default friday_mark = False
default saturday_mark = False


screen calendarView():

    #monday
    imagebutton:
        xpos 251
        ypos 595
        auto "images/calendar/calendar_highlight_%s.png"
        activate_sound "sfx_click.mp3"
        action [Show("choiceButtons"), 
                SetVariable("monday_highlight", True),
                SetVariable("tuesday_highlight", False),
                SetVariable("thursday_highlight", False),
                SetVariable("friday_highlight", False),
                SetVariable("saturday_highlight", False),
                SetVariable("monday_mark", True),
                SetVariable("tuesday_mark", False),
                SetVariable("thursday_mark", False),
                SetVariable("friday_mark", False),
                SetVariable("saturday_mark", False),
                SelectedIf(monday_highlight == True)
                ]
    #tuesday
    imagebutton:
        xpos 382
        ypos 575
        auto "images/calendar/calendar_highlight_%s.png"
        activate_sound "sfx_click.mp3"
        action [Show("choiceButtons"), 
                SetVariable("monday_highlight", False),
                SetVariable("tuesday_highlight", True),
                SetVariable("thursday_highlight", False),
                SetVariable("friday_highlight", False),
                SetVariable("saturday_highlight", False),
                SetVariable("monday_mark", False),
                SetVariable("tuesday_mark", True),
                SetVariable("thursday_mark", False),
                SetVariable("friday_mark", False),
                SetVariable("saturday_mark", False),
                SelectedIf(tuesday_highlight == True)
                ]
    #thursday
    imagebutton:
        xpos 648
        ypos 538
        auto "images/calendar/calendar_highlight_%s.png"
        activate_sound "sfx_click.mp3"
        action [Show("choiceButtons"), 
                SetVariable("monday_highlight", False),
                SetVariable("tuesday_highlight", False),
                SetVariable("thursday_highlight", True),
                SetVariable("friday_highlight", False),
                SetVariable("saturday_highlight", False),
                SetVariable("monday_mark", False),
                SetVariable("tuesday_mark", False),
                SetVariable("thursday_mark", True),
                SetVariable("friday_mark", False),
                SetVariable("saturday_mark", False),
                SelectedIf(thursday_highlight == True)
                ]

    #friday
    imagebutton:
        xpos 781
        ypos 520
        auto "images/calendar/calendar_highlight_%s.png"
        activate_sound "sfx_click.mp3"
        action [Show("choiceButtons"), 
                SetVariable("monday_highlight", False),
                SetVariable("tuesday_highlight", False),
                SetVariable("thursday_highlight", False),
                SetVariable("friday_highlight", True),
                SetVariable("saturday_highlight", False),
                SetVariable("monday_mark", False),
                SetVariable("tuesday_mark", False),
                SetVariable("thursday_mark", False),
                SetVariable("friday_mark", True),
                SetVariable("saturday_mark", False),
                SelectedIf(friday_highlight == True)
                ]

    #saturday
    imagebutton:
        xpos 913
        ypos 501
        auto "images/calendar/calendar_highlight_%s.png"
        activate_sound "sfx_click.mp3"
        action [Show("choiceButtons"), 
                SetVariable("monday_highlight", False),
                SetVariable("tuesday_highlight", False),
                SetVariable("thursday_highlight", False),
                SetVariable("friday_highlight", False),
                SetVariable("saturday_highlight", True),
                SetVariable("monday_mark", False),
                SetVariable("tuesday_mark", False),
                SetVariable("thursday_mark", False),
                SetVariable("friday_mark", False),
                SetVariable("saturday_mark", True),
                SelectedIf(saturday_highlight == True)
                ]

    #proceed
    imagebutton:
        xpos 600
        ypos 800
        auto "images/calendar/calendar_proceed_%s.png"
        sensitive (monday_clicked and tuesday_clicked and thursday_clicked and friday_clicked and saturday_clicked)
        activate_sound "sfx_plitonk.mp3"
        action Jump("proceed")

    

screen choiceButtons():

## monday
    if monday_mark:
        imagebutton:
            xpos 1034
            ypos 11
            activate_sound "sfx_plonk.mp3"
            auto "images/calendar/calendar_study_%s.png"
            action [SetVariable("monday_study", True),
                    SetVariable ("monday_chill", False),
                    SetVariable("monday_clicked", True)]
            
        imagebutton:
            xpos 1400
            ypos 444
            auto "images/calendar/calendar_chill_%s.png"
            activate_sound "sfx_plonk.mp3"
            action [SetVariable("monday_study", False),
                    SetVariable ("monday_chill", True),
                    SetVariable("monday_clicked", True)]
## tuesday
    if tuesday_mark:
        imagebutton:
            xpos 1034
            ypos 11
            auto "images/calendar/calendar_study_%s.png"
            activate_sound "sfx_plonk.mp3"
            action [SetVariable("tuesday_study", True),
                    SetVariable ("tuesday_chill", False),
                    SetVariable("tuesday_clicked", True)]
            
        imagebutton:
            xpos 1400
            ypos 444
            auto "images/calendar/calendar_chill_%s.png"
            activate_sound "sfx_plonk.mp3"
            action [SetVariable("tuesday_study", False),
                    SetVariable ("tuesday_chill", True),
                    SetVariable("tuesday_clicked", True)]

## thursday
    if thursday_mark:
        imagebutton:
            xpos 1034
            ypos 11
            auto "images/calendar/calendar_study_%s.png"
            activate_sound "sfx_plonk.mp3"
            action [SetVariable("thursday_study", True),
                    SetVariable ("thursday_chill", False),
                    SetVariable("thursday_clicked", True)]
            
        imagebutton:
            xpos 1400
            ypos 444
            auto "images/calendar/calendar_chill_%s.png"
            activate_sound "sfx_plonk.mp3"
            action [SetVariable("thursday_study", False),
                    SetVariable ("thursday_chill", True),
                    SetVariable("thursday_clicked", True)]

## friday
    if friday_mark:
        imagebutton:
            xpos 1034
            ypos 11
            auto "images/calendar/calendar_study_%s.png"
            activate_sound "sfx_plonk.mp3"
            action [SetVariable("friday_study", True),
                    SetVariable ("friday_chill", False),
                    SetVariable("friday_clicked", True)]
            
        imagebutton:
            xpos 1400
            ypos 444
            auto "images/calendar/calendar_chill_%s.png"
            activate_sound "sfx_plonk.mp3"
            action [SetVariable("friday_study", False),
                    SetVariable ("friday_chill", True),
                    SetVariable("friday_clicked", True)]

## saturday
    if saturday_mark:
        imagebutton:
            xpos 1034
            ypos 11
            auto "images/calendar/calendar_study_%s.png"
            activate_sound "sfx_plonk.mp3"
            action [SetVariable("saturday_study", True),
                    SetVariable ("saturday_chill", False),
                    SetVariable("saturday_clicked", True)]
            
        imagebutton:
            xpos 1400
            ypos 444
            auto "images/calendar/calendar_chill_%s.png"
            activate_sound "sfx_plonk.mp3"
            action [SetVariable("saturday_study", False),
                    SetVariable ("saturday_chill", True),
                    SetVariable("saturday_clicked", True)]

##marker display
    #monday
    if monday_study:
        add "images/calendar/calendar_marker_study.png":
            xpos 246
            ypos 650
    if monday_chill:
        add "images/calendar/calendar_marker_chill.png":
            xpos 246
            ypos 650

    #tuesday
    if tuesday_study:
        add "images/calendar/calendar_marker_study.png":
            xpos 340
            ypos 615
            rotate 30
    if tuesday_chill:
        add "images/calendar/calendar_marker_chill.png":
            xpos 340
            ypos 615
            rotate 30

    #thursday
    if thursday_study:
        add "images/calendar/calendar_marker_study.png":
            xpos 615
            ypos 560
            rotate 30
    if thursday_chill:
        add "images/calendar/calendar_marker_chill.png":
            xpos 615
            ypos 560
            rotate 30

    #friday
    if friday_study:
        add "images/calendar/calendar_marker_study.png":
            xpos 790
            ypos 550
    if friday_chill:
        add "images/calendar/calendar_marker_chill.png":
            xpos 790
            ypos 550

    #saturday
    if saturday_study:
        add "images/calendar/calendar_marker_study.png":
            xpos 890
            ypos 510
            rotate 30
    if saturday_chill:
        add "images/calendar/calendar_marker_chill.png":
            xpos 890
            ypos 510
            rotate 30

label calendar:

    $ _skipping = False

    scene calendar_bg with dissolve

    p "Alright, time to decide."
    c "Let's be sure to take days off though, okay?"
    c "We can like, chill out and stuff..."
    p "M'kay, but we're studying too of course."
    c "Of course! Yeah."

    scene calendar_bg

    call screen calendarView with dissolve

    play music "audio/study.wav" volume 0.5

    #$ renpy.pause(hard=True)



label proceed:
    
    hide screen choiceButtons 
    hide screen calendarView
    jump monday
    with dissolve



