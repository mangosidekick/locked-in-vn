# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define c = Character("Claro", who_color="#738125", what_color="#6F1C21")
define p = Character("[playername]")

default points_favor = 0
default points_study = 0

label start:

    scene bg classroom

    "Ah... college. You've been studying in this institution as an art student for a year now."
    "Here, you have introduced yourself countless times throughout your varied classes."

    $ playername = renpy.input("My name is...", default = "Juno", length = 32)
    $ playername = playername.strip()
    $ playername = playername.capitalize()

    $ surname = renpy.input("My surname is...", default = "Flores", length = 32)
    $ surname = surname.strip()
    $ surname = surname.capitalize()

    p "{i}I go by...{/i}"

    menu:
        "she/her":
            $prosub = "she"
            $procon = "she's"
            $proobj = "her"
        "he/him":
            $prosub = "he"
            $procon = "he's"
            $proobj = "his"
        "they/them":
            $prosub = "they"
            $procon = "they're"
            $proobj = "their"

    "You and your fellow students have been prepared by your professors for this dreaded week many times before."
    menu:
        "I've been pretty productive when it came to my studies.":
            p "{i}The last thing I want is to fail this year.{/i}"

        "I've just been chilling for the majority of this term.":

            p "{i}Having average scores is fine, no need to sweat about stuff like this.{/i}"

        "I've barely done any studying at all.":
            p "{i}I submit my work on time- most of the time? Well, I've gotten this far...{/i}"

    "{size=-10}{color=#6F1C21}Psst.{/color}"

    "Nevertheless, you'd be happy to finally take a break after this exhausting term. And if you succeed, you're finally a third year!"

    "{color=#6F1C21}{i}Hoy!{/i}{/color}"

    "Looks like someone's trying to get your attention."

    # DRAW CG HERE!!!

    scene cg_classroom with dissolve

    c "Earth to Captain [surname], I repeat, Earth to Captain [surname]?"

    c "[playername]. You've been staring into space for like, 5 minutes now."

    scene bg classroom with dissolve:
        blur 0
        linear 1 blur 6

    show claro bhuh esmile mnormal with dissolve

    p "Ah-"

    show claro hnormal onormal enormal mnormal bhuh

    "Your friend Claro's been trying to get your attention this entire time."

    show claro hnormal enormal mnormal bnormal

    "You can't help but reminisce about when you first met him..."

    show claro hnormal onormal elid bnormal mnormal
    
    "You happened to be classmates in several subjects during your first year. The two of you instantly clicked, and you've been close friends ever since..."
    
    show claro hnormal onormal bmad mfrown esquint
    
    "But even though it's been a year already, it feels like you don't know Claro as much as you'd have hoped..."

    show claro hnormal onormal esmile mopen_wide bmad

    c "Yeah, okay, nice talk."

    show claro mnormal

    p "W-WAIT! Wait- sorry. Do you need anything?"

    show claro enormal bhuh mopen

    c "Before that, you okay?"

    show claro bnormal enormal mnormal
    menu:
        "Just thinking about finals season.":
            p "I need to lock in next week, I haven't been able to catch up."
            show claro eclosed_2 mscowl bmad
            c "Ugh... don't even get me started."
            p "Well, what's up with you?"

        "Just thinking about you.":
            show claro bmad esquint msmile_open
            c "Riiight. You're up to something. "
            p "Hmm, maybe."
            c "You're always up to something."
            p "No comment, so what's up with you?"

    show claro
    c "Uh... so..."
    show claro
    c "I kind of. Sort of."
    show claro
    c "NEED HELP STUDYING. PLEASE."

    


    "Your professor arrives, marking the end of your conversation. The next week is the perfect opportunity to get to know Claro a little more..."

    label calendar_select:
    menu:
        "Monday":
            jump monday
            




    # This ends the game.
    return
