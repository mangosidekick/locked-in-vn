label wednesday:

    play music "audio/bgm_study.wav" volume 0.5

    scene bg park
    show claro fancy_dry hnormal

    "it's wednesday"

    c "this day is special hehe"

    scene bg park_rain
    stop music
    play sound "audio/sound_rain.mp3" volume 0.4 fadein 5.0 loop
    show rainback
    show claro fancy_wet wet
    show rain1
    show rain2

    c "im wet"
    jump thursday