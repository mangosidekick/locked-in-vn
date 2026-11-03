layeredimage claro:

    zoom 0.48

    #base
    always "claro_base"

    #outfit
    group outfit:
        attribute onormal default
        attribute home 
        attribute fancy_dry
        attribute fancy_wet
    
    #fx
    group fx:
        attribute blush
        attribute sweat
        attribute blushsmall
    #face
    group brow:
        attribute bnormal default
        attribute bhappy
        attribute bsad
        attribute bmad
        attribute bhuh

    group eyes:
        attribute enormal default
        attribute esmile
        attribute eshock
        attribute eaway
        attribute elid
        attribute elid_away
        attribute esquint
        attribute eclosed_1
        attribute eclosed_2
        attribute ewink

    group mouth:
        attribute mnormal default
        attribute msmile_small
        attribute msmile_big
        attribute msmile_open
        attribute mopen
        attribute mopen_wide
        attribute mopen_big
        attribute mscowl
        attribute mfrown
        attribute mtongue
        attribute mpout

    #hair
    group hair:
        attribute hnormal default
        attribute wet

#wednesday rain definition
image rain:
        "rain1.png"
        0.1
        "rain3.png"
        0.1
        "rain2.png"
        0.1
        repeat

image rainback:
        "rain3.png"
        0.3
        "rain1.png"
        0.3
        "rain2.png"
        0.3
        repeat

image friday1:
    "studyq/fri1.png"
    #transform_anchor True
    #anchor (0.5, 0.5)
    xalign 0.05
    yalign 0.65
    #pause 0.4 rotate 5
    #pause 0.4 rotate -5
    #repeat

image friday2:
    "studyq/fri2.png"
    #transform_anchor True
    #anchor (0.5, 0.5)
    xalign 0.45
    yalign 0.1
    #pause 0.9 rotate -10
    #pause 0.9 rotate 10
    #repeat

image friday3:
    "studyq/fri3.png"
    xalign 1.0
    yalign 0.4
    #pause 0.6 rotate 10
    #pause 0.6 rotate 0
    #repeat