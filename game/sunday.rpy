label sunday:

    play music "audio/bgm_main.wav" volume 0.5

    scene bg classroom

    c "This is sunday"

    label urgent_study:
        if points_study < 6:
            menu:
                "YOU GOTTA STUDY BRO HOLY SHIT":
                    $ points_study += 1
                    jump endings
        else:
            menu:
                "study one more time":
                    $ points_study += 1
                    jump endings

                "hang out with claro one more time":
                    $ points_favor += 1
                    jump endings

                "relax today":
                    jump endings