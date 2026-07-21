init python:
    gallery = Gallery()

    gallery.button("claro")
    gallery.unlock_image("cg_classroom")

screen gallery:
    add Solid ("#748126")
    tag menu

    hbox: 
        xalign 0.5
        yalign 0.5
        spacing 30

        add gallery.make_button(name="claro", unlocked=im.Scale("cg/cg_classroom.png", 403, 227), locked="cg/small/cg_locked.png")
        textbutton "Return" action Return()