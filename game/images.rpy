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

image rain1 = Fixed(SnowBlossom("gui/rain1.png", 100, xspeed=(-600, -1000), yspeed=(1500, 2000), start=100))
image rain2 = Fixed(SnowBlossom("gui/rain2.png", 100, xspeed=(-600, -1000), yspeed=(1500, 2000), start=100))
image rainback:
    "gui/rain1.png"
    pause 0.1
    "gui/rain2.png"
    pause 0.1
    repeat