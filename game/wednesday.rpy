label wednesday:

    play music "audio/bgm_study.wav" volume 0.5

    scene bg park
    show claro fancy_dry hnormal

    "it's wednesday"

    c "this day is special hehe"

    scene bg park_rain
    stop music
    show rainback:
        alpha 0.5
    play sound "audio/sound_rain.mp3" volume 0.3 loop
    show claro fancy_wet wet
    show rain

    scene cg_rain with dissolve

    c "im wet"
    jump thursday