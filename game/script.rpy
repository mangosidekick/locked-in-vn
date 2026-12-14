# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define c = Character("Claro", who_color="#738125", what_color="#6F1C21")
define p = Character("[playername]")

default points_favor = 0
default points_study = 0
# this one v determines if its the first time you study :) it's for the cg to appear
default first_study = False
#this one is for hanging out for the first time yay
default first_hang = False
#for date day
default date_yes = False

label start:

    scene bg classroom

    play music "audio/bgm_main.wav" volume 0.5

    "Ah... college. You've been studying in this institution as an art student for a year now."
    "Here, you have introduced yourself countless times throughout your varied classes."

    $ playername = renpy.input("My name is...", default = "Juno", length = 32)
    $ playername = playername.strip()
    $ playername = playername.capitalize()

    $ surname = renpy.input("My surname is...", default = "Flores", length = 32)
    $ surname = surname.strip()
    $ surname = surname.capitalize()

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
    
    "But even though it's been a year already, you feel like you don't know Claro as much as you'd have hoped..."

    show claro hnormal onormal esmile mopen_wide bmad

    c "Yeah, okay, nice talk."

    show claro mnormal

    p "W-WAIT! Wait- sorry. Do you need anything?"

    show claro enormal bhuh mopen

    c "Before that, you okay?"

    show claro bnormal enormal mnormal
    menu:
        "Just thinking about finals season.":
            p "Gotta focus on studying next week."
            show claro eclosed_2 mscowl bmad
            c "Ugh... don't even get me started."
            p "Well, what's up with you?"

        "Just thinking about you.":
            show claro bmad esquint msmile_open
            c "Riiight. You're up to something. "
            p "Hmm, am I?"

            show claro esmile bmad mpout blushsmall

            c "You're always up to something."
            p "No comment, so what's up with you?"
        
        "I kind of don't want to deal with finals...":
            show claro bmad elid_away mopen_wide
            c "Ugh, for real. I just want to get back to ACTUALLY drawing again."
            show claro enormal bnormal mnormal
            p "I know, right? So, what's up with you?"
        
        "Mmm, just daydreaming about whatever.":
            show claro bhuh mopen_wide
            c "Like, what?"
            show claro mnormal
            p "Just… stuff."
            show claro esquint mopen
            c "What about our finals?"
            show claro enormal mnormal bnormal
            "You simply shrug. You were thinking about Claro, but you're not particularly worried over anything."
            show claro bhappy
            p "So what's up with you?"

        "...I'm stressed out about finals, to be honest.":
            show claro bsad mopen
            c "Oh, [playername]..."
            show claro elid_away bsad mopen_wide
            c "Yeah, I get that. I'm feeling pretty antsy myself."
            show claro enormal msmile_small
            "You nod, a little relieved Claro's feeling the same way as you."
            show claro bnormal enormal
            p "Um, what's up with you?"

    show claro bnormal mopen eaway -blushsmall
    c "Uh... so..."
    show claro bmad elid_away mopen:
        zoom 1.2
        yalign 0.005
    c "I kind of. Sort of."
    show claro bsad  eshock sweat mopen_wide:
        zoom 1.4
        yalign 0.005
    c "NEED HELP STUDYING."

    show claro eclosed_1 bmad mopen_big:
        zoom 1.8
        yalign 0.005
        linear 0.05 xoffset -5 
        linear 0.05 xoffset +5
        repeat 2

    c "{b}PLEASE.{/b}"
    show claro eshock mnormal -sweat:
        zoom 1.0
    p "..."
    
    show claro eshock mnormal -sweat
    "He clenches your shoulders firmly. His look is desperate, dire even."

    p "What the hell happened?"
    show claro bsad eclosed_1 mopen_wide
    c "NOTHING! Nothing happened."
    show claro mopen_wide eclosed_1
    c "I haven't been able to focus in class for the past few weeks, and I've got so many activities due."
    show claro eshock mscowl bmad
    c "I am SO cooked."

    menu:
        "And you need my help?":
            show claro bsad enormal mopen
            c "Yes."
            show claro enormal mfrown bsad
            p "Why?"
        "Damn. Good luck with that.":
            show claro eclosed_2 bsad mopen_wide sweat
            c "[playername] please I am BEGGING."
            show claro eclosed_2 bsad mnormal sweat
            p "Can't you study on your own just fine?"

        "Oh good, I'm cooked too.":
            show claro mopen_wide bsad esquint

            c "Shit, really?"
            p "Yeah. So why me specifically?"
        
        "Ah, then… maybe we should work together?":
            show claro enormal mnormal bnormal
            p "I am. So stressed. And your help would be good."
            show claro esmile msmile_open bnormal
            c "Ah, I was just about to ask that! Since…"
        
        "We should team up then, just the two of us.":
            show claro blushsmall bnormal eaway mopen
            c "Oh."
            show claro bhuh esmile msmile_open -blushsmall
            c "Yeah! I was just about to ask that!"
            show claro eclosed_2 bhappy
            c "Especially since…"

    
    show claro bhappy enormal mopen -sweat
    c "Well, I feel like I absorb information better with you around!"

    show claro enormal msmile_small

    p "It doesn't hurt to have a study buddy."

    show claro bnormal

    p "We've only got one week to study though..."

    show claro ewink bhuh msmile_big

    c "That's fine, I'm a master crammer."

    show claro enormal msmile_small bnormal

    p "Ah well, we did plan to do our Photography final next Wednesday..."

    show claro msmile_open bmad esmile

    c "Exactly. Why not spend the rest of the week studying together, too?"

    show claro msmile_big

    p "Alright, then. Want to reserve a study room?"

    show claro eclosed_2 bhappy msmile_open

    c "I reserved a room for the whole week actually."

    show claro msmile_small

    p "The whole week?!"

    show claro bmad esquint mopen

    c "Yes. I'm locked in for this, for once, for real."

    show claro elid_away bnormal mopen_wide

    c "I'll be in big trouble if I fail."
    
    show claro enormal mnormal bmad

    "He's incredibly determined to catch up with his studies, and it's rubbing off on you."

    menu:

        "Then let's do it! We'll ace this.":
            show claro bhappy eclosed_1 msmile_open
            c "YES. You've always got my back."
            show claro esmile
            c "Thank you."
            show claro bnormal msmile_small
            c "I definitely owe you something for this."

        "Fine, I suppose it'll easier to focus with you.":
            show claro bhappy esmile msmile_small
            c "Perfect, thank you so much."
            show claro msmile_open eclosed_1 bhuh
            c "I owe you one, you're a big help y'know."

        "Welp. We gotta do what we gotta do.":
            show claro esquint msmile_open bmad
            c "Exactly. We'll get through this together."
            show claro msmile_small
            p "And together we are stronger."
            show claro msmile_open eclosed_1 bhappy
            c "That's what's up! We got this. Trust."

        "Just the two of us~":
            show claro msmile_open eclosed_1 bhuh
            c "Pfft- We can make it if we try!"
            show claro msmile_small esmile -blushsmall
            p "We'll ace this together."
            show claro bmad eclosed_1 msmile_open
            c "That's right!"

        "We... we can do this!":
            show claro bnormal msmile_open eclosed_1
            c "Yep, I've got your back!"
            show claro msmile_small esmile
            p "Then I've got yours."
            show claro msmile_big eclosed_2 bmad
            c "Let's do this."
            
    "The both of you agreed to meet up later to set up your schedule."
    "Your professor arrives, marking the end of your conversation. Next week is the perfect opportunity to get to know Claro a little more..."

    jump calendar
