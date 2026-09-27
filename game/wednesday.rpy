label wednesday:

    play music "audio/study.wav" volume 0.5

    scene bg park
    show claro fancy_dry hnormal

    "it's wednesday"

    c "this day is special hehe"

    scene bg park_rain
    stop music
    play sound "audio/rain.mp3" volume 0.4 fadein 5.0 loop
    show rainbacks
    show claro fancy_wet wet
    show rain1
    show rain2

    c "im wet"
    jump thursday