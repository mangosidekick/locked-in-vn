init python:
    gallery = Gallery()

    gallery.button("classroom")
    gallery.unlock_image("cg_classroom")

    gallery.button("study")
    gallery.unlock_image("cg_firststudy")

    gallery.button("hang")
    gallery.unlock_image("cg_firststudy")

    gallery.button("rain")
    gallery.unlock_image("cg_rain")

    gallery.button("romantic")
    gallery.unlock_image("cg_dateplatonic")

    gallery.button("platonic")
    gallery.unlock_image("cg_dateromantic")

screen gallery:
    add "images/bg/bg gallery.png"
    tag menu

    textbutton "Return":
        action Return()
        xoffset 30
        yoffset 35
        text_size 50

    hbox: 
        xalign 0.5
        yalign 0.5
        spacing 30

        grid 3 2:
            add gallery.make_button(name="classroom", unlocked=im.Scale("cg/cg_classroom.png", 576, 324), locked=im.Scale("cg/cg_locked.png", 576, 324))
            add gallery.make_button(name="study", unlocked=im.Scale("cg/cg_firststudy.png", 576, 324), locked=im.Scale("cg/cg_locked.png", 576, 324))
            add gallery.make_button(name="hang", unlocked=im.Scale("cg/cg_firsthang.png", 576, 324), locked=im.Scale("cg/cg_locked.png", 576, 324))
            add gallery.make_button(name="rain", unlocked=im.Scale("cg/cg_rain.png", 576, 324), locked=im.Scale("cg/cg_locked.png", 576, 324))
            add gallery.make_button(name="romantic", unlocked=im.Scale("cg/cg_dateplatonic.png", 576, 324), locked=im.Scale("cg/cg_locked.png", 576, 324))
            add gallery.make_button(name="platonic", unlocked=im.Scale("cg/cg_dateromantic.png", 576, 324), locked=im.Scale("cg/cg_locked.png", 576, 324))
            xspacing 70
            yspacing 70
