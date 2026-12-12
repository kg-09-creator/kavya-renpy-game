# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define e = Character("Eileen", color="#c8ffc8")
define l = Character("Lorelai", color="#f9d6f2")
define j = Character("Joelle", color="#abd2ff")
define m = Character("Mrs. Halloway", color="#ffe8bf")
define w = Character("Lawyer", color="#ffffff")
define r = Character("Uncle Roland", color="#f4d473")


# The game starts here.

label start:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.
    scene black
    "BZZZZZZ....BZZZZZ...BZZZZZ!!"

    label wake: 
        scene bg room with dissolve
        show eileen1_unsure:
            zoom 0.3

        e "Wha..? Wh-Where am I...?"

    show eileen1_unsure:
        zoom 0.3
    
    e "Huh...?"
    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.
    scene unknown bedroom

    e "Where am I? I've never seen this place before..."

    
    show eileen1_unsure at right:
        zoom 0.3

    show lorelai_smile1 at left: 
        zoom 0.3
    l "Eileen! You're finally awake!"

    show eileen1_shocked at right:
        zoom 0.3
    e "What..? My name's not Eileen, it's-"

    
    show lorelai_smile1 at left: 
        zoom 0.3
    l "Oh Eileen, stop joking around so early in the morning! Come downstairs, everyone's waiting for you! It's the big day, remember? Aren't you excited?"

    # These display lines of dialogue.

    

    e "Should I stay here or play along as Eileen and go downstairs...? I don't know what's going to happen..."

    hide eileen1_shocked
    show eileen1_unsure at right:
        zoom 0.3

    menu: 
        "Go downstairs.":
            jump downstairs

        "Stay in this room.":
            jump stay

    label stay:

        show eileen1_unsure at right:
            zoom 0.3

        e "Ummm, I think I'll stay here, thanks."
        show eileen1_unsure at right:
            zoom 0.3

        show lorelai_smile1 at left:
            zoom 0.3

        l "Why? Are you feeling okay?"
        e "Yeah, I'm feeling fine. I just don't want to come downstairs right now. You guys carry on, no need to worry about me! Heh heh..."
        
        show lorelai_smile1 at left:
            zoom 0.3

        l "Nonsense, it's such an important day! Don't you remember? You're coming downstairs whether you like it or not."
        e "There's no need for that-"

        show lorelai_smile1 at left:
            zoom 0.3
        l "Come on now-"

        show lorelai_smile1 at left:
            zoom 0.3
        l "Oh Eileen, did you get a tattoo?"

        hide eileen1_unsure
        show eileen1_shocked at right:
            zoom 0.3
        e "No... wait what? I've never seen this before in my life-"
        l "Well... I'm sure you have, it couldn't have shown up out of nowhere... it's probably just early-morning sleepiness making you forget. Now come downstairs!"
        
        scene bg downstairs with dissolve
        show eileen1_unsure at right:
            zoom 0.3

        show joelle_smile at left:
            zoom 0.3
        j "Hi Eileen! You ready for today?"
        e "Uhh...hi. Sure I am- but remind me again, what's today...?"
        hide joelle_smile
        show lorelai_smile1 at left:
            zoom 0.3
        l "Don't you remember?"
        e "I- no..."
        jump event 

    label downstairs: 

            scene bg downstairs with dissolve
            show eileen1_unsure at right:
                zoom 0.3
            hide lorelai_smile1
            show joelle_smile at left:
                zoom 0.3

            j "Eileen! There she is!"
            e "Umm... hi- Joelle."
            j "You ready for today? How do you feel?"
            e "Great... if only I knew why this is such a big day for me..."
            j "Did you forget? It's the day you finally get your drivers' license!"
            e "Right...my driver's license...!"
            j "No, I'm just kidding - you got that last week, remember? But jokes aside, it is a big day."
            jump event 

    label event:
        show eileen1_unsure at right:
                zoom 0.3
        hide lorelai_smile1
        show joelle_smile at left:
            zoom 0.3
        j "Today's the day Great Aunt Bellona's will is to be read. We have to host the memorial banquet tonight at her mansion - and we need to leave in an hour to oversee the preparations."
        e "Right... Great Aunt Bellona. And the banquet today - how could I forget?"
        j "Yup. The big day where we see who she left her fortune to."
        e "Right... wait, fortune?"
        j "Yeah... Great Aunt Bellona's mansions, money, and her cars... since she was everyone's favorite aunt, there's a lot of sentiment around her possessions. Anyway, we have to leave now if we want to get to her mansion on time. You coming?"
          
    menu: 
        "Go to the banquet and see what's up with her fortune.":
            jump banquet

        "Stay here and investigate.":
            jump investigate
    
    label investigate: 
        show eileen1_unsure at right:
                zoom 0.3
        show joelle_smile at left:
                zoom 0.3
        e "Actually, I think I'm gonna stay here today. I'm not feeling that great."
        j "What happened? Are you okay?"
        e "I'm fine, just a bad headache. I didn't sleep well tonight. You guys go ahead and let me know what happens. I might come later if I feel better."
        j "Okay... we'll let everyone know why you weren't able to come. We'll check in with you later. Rest well."
        hide joelle_smile
        hide lorelai_smile
        show eileen1_unsure:
            zoom 0.3
        e "now that they're gone, i'll try to look around and see if i can find any clues as to how i got here and why everyone thinks i'm eileen. i'll start with the office room."
        e "Where should I look first?"
    
    menu: 
        "Open the drawers and see if there's anything useful in there.":
            jump drawers 
        "Log onto the computer and see if you can find anything useful on there.":
            jump computer
    
    label drawers:
        scene office 
        show eileen1_unsure at right:
            zoom 0.3
        e "Old letters, papers, nothing that relates to me...or Eileen. Wait... didn't Joelle mention a drivers' license? Let me see if I can find that..."
        e "Here it is! Eileen Callaghan... she has the same birthday and face as me - which would explain why everyone thinks I'm Eileen! Let me see if I can look into the DMV records to see when the processing for this happened. It might give me a better idea on who Eileen really is."
        show joelle_smile at left:
            zoom 0.3
        jump joelle_return

    label joelle_return:
        show joelle_smile at left:
            zoom 0.3
        j "Eileen? I'm back! We were halfway to the mansion when I realized I forgot my phone! Can you believe it?"
        e "Joelle! Hi-"
        show eileen1_shocked at right: 
            zoom 0.3
        show joelle_smile at left:
            zoom 0.3
        j "What are you doing in here...? I thought you'd be resting because of your headache."
        hide eileen1_shocked
        show eileen1_unsure at right:
                zoom 0.3
        e "I, uh, wanted to see if I could find some medicine! But I'm all better now so I guess I don't need any!"
        j "Oh, okay, great! Let's head to the banquet together, then, everyone's probably waiting for us!"
        jump banquet

    label computer:
        scene office
        e "Let me try to search up the meaning of this tattoo. Maybe it means something..."
        e "Huh. It's... connected to the FBI?? Am I - or Eileen - a spy or something?"
        jump joelle_return


    label banquet:
        scene mansion 
        show lorelai_smile1 at left:
            zoom 0.3
        show eileen1_unsure at right:
            zoom 0.3
        l "Well, we're here."
        e "Yeah..."
        hide lorelai_smile1
        show joelle_smile at left:
            zoom 0.3
        j "Wait Eileen, I don't know if Lorelai told you yet, but everyone's gonna be here today. And by everyone, I mean that includes Uncle Roland, who as we know has always been after Great Aunt Bellona's wealth. Try to stay away from him in case he tries to trick you into giving him your share of inheritance or something."
        e "Right... Lorelai did...*"
        l "No, I didn't get the chance to tell you yet, but yeah, keep an eye out for him. Alright, I think we should go inside now."
        scene inside of mansion
        show eileen1_shocked at right:
            zoom 0.3
        e "Woahh, it's huge! And it's so beautiful!"
        show lorelai_smile1 at left:
            zoom 0.3
        l "It really is. But it's been the same since before we were born, it's interesting that you're just noticing it now..."
        hide eileen1_shocked
        show eileen1_unsure at right:
            zoom 0.3
        e "Uhhh... I guess I just didn't pay as much attention earlier! It really has been the same since then..."
        hide lorelai_smile1
        show halloway_smile at left:
            zoom 0.3
        m "Eileen, Joelle, and Lorelai, welcome."
        show lorelai_smile1 at left:
            zoom 0.3
        l "Mrs. Halloway! It's good to see you."
        hide lorelai_smile1
        show eileen1_unsure at right:
            zoom 0.3
        m "It's good to see you too, my dears. I'm glad you're here, Roland just arrived a few minutes ago, and he keeps glancing around unsettlingly... Anyway, I need your help. Joelle, please check in with the caterers to make sure they'll be here on time. Lorelai, please check on the guest list with Mr. Primrose. And Eileen, please come with me."
        e "Okay..."
        scene staircase 
        show eileen1_unsure at right:
            zoom 0.3
        show halloway_smile at left:
            zoom 0.3
        m "So, Eileen, how have you been lately?"
        e "Good, Mrs..."
        show halloway_frown at left:
            zoom 0.3
        m "It's Mrs. Halloway. It's not like you to forget my name, dear, after I raised you all these years. Is everything alright?"
        e "Yes, everything's fine, ma'am..."
        m "Okay, just making sure. To prepare for tonight's banquet, I thought we'd decorate the place with flowers in memory of Lady Bellona. Since you were her favorite niece, I thought you could tell me what her favorite flowers were."
        e "Right, um... she really loved daffodils...?"
        m "Daffodils...that's intriguing. Oh, I see Lorelai over by the flowers."
        hide eileen1_unsure
        show lorelai_smile1 at right:
            zoom 0.3
        l "Hi guys! Mr. Primrose mentioned you wanted to decorate the place with Great Aunt Bellona's favorite flowers, so I asked the florist for four dozen sunflowers."
        m "Sunflowers...Eileen mentioned she was fond of daffodils."
        l "That's odd... she never liked daffodils because they end up killing other plants if they're placed together. She favored sunflowers because of their ability to brighten up a room."
        m "I thought so as well...anyway, Eileen, do you want to come with me to check on the study to make sure everything's ready for the will reading, or help greet the guests in the Great Hall?"
    menu: 
        "Go with Mrs. Halloway to check on the will reading ceremony and maybe get a glimpse on whether Eileen is set to inherit anything.":
            jump study 
        "Head to the Great Hall to avoid any further suspicion from Mrs. Halloway.":
            jump greet

    label study:
        show eileen1_unsure at right:
            zoom 0.3
        show halloway_frown at left:
            zoom 0.3
        e "I'll come with you to the study."
        m "Very well then. Let's go."
        e "Okay."
        m "Has anything exciting happened lately? How's work? And school?"
        e "Nothing much, work's good... school's going great too." 
        m "Good to hear that school's going well... have you seen Hazel in a while?"
        e "Uhhh... no. I haven't seen Hazel in a while..."
        m "You're not really Eileen, are you, dear..."
        show eileen1_shocked at right:
            zoom 0.3
        e "Wh-what? I am Eileen! Mrs. Calloway, you've known me for so long..."
        m "It's Halloway...and I could tell something was off from the moment you walked in, amazed at the mansion as if you'd walked through those double doors for the first time in your life."
        m "And Hazel's the name of my sister, you- rather, Eileen, has never met her before. And school couldn't be going well, or, going at all, because you're on summer break from college."
        m "So tell me... who are you and why are you here?"
       
    menu: 
        "Tell her who you really are and that you're here for the fortune.":
            jump tellM
        "Run before everyone else finds out.":
            jump run
        "Try to convince her that you really are Eileen.":
            jump convince


    label run:
        e "I- bye."
        show halloway_shocked at left:
            zoom 0.3
        m "Where are you going? Get back here or I'm calling the police!"
        "You were arrested for impersonating Eileen and attempting to steal the Callaghan fortune. The end."
        return

    label convince:
        show eileen1_unsure at right:
            zoom 0.3
        show halloway_frown at left:
            zoom 0.3
        e "I- what do you mean, Mrs. Halloway? I am Eileen! Who else could I be?"
        m "I don't know, dear, but you definitely don't seem like Eileen to me."
        e "I really am Eileen, I- I've just been kind of distracted lately... And I do have a friend named Hazel... we go to college together-"
        m "Alright, dear. I believe you. I was just teasing. Now, we're almost at the study. I want you to make sure the study is organized while I speak to the lawyers to see if everything's ready."
        e "Got it."
        m "Okay, everything seems to be in order. Everyone should be arriving in a few minutes."
        jump reading

    label reading:
        show halloway_smile at left:
            zoom 0.3
        scene study 
        m "We'll now be commencing the will reading of Lady Bellona Callaghan now that everyone has arrived."
        m "First off, her porcelain collection from the 1300s... Ms. Callaghan leaves those to her housekeeper, Aurora Halloway."
        m "Her antique furniture and portraits, to Lorelai Callaghan. Her countryside manor, to Joelle Callaghan."
        m "Her cars and other vehicles to Maddy Callaghan. Her bank assets and twelve properties, excluding her mansion, are to be divided between her children as well as her niece and nephew, being Lola, Ivy, Roland, Billie, and Joel Callaghan, in this order."
        show roland at right:
            zoom 0.3
        r "Hmph." 
        m "And finally, her mansion and everything else in it. Ms. Callaghan leaves those to her beloved niece, Eileen Callaghan..."

    menu: 
        "Tell them who you are. Last chance.":
            jump truth
        "Walk away with a bazillion dollars and an enormous mansion.":
            jump rich
           
    label rich:
        "You're now super rich. They'll never have to know. The end."

    label truth: 
        show eileen1_unsure at right:
            zoom 0.3
        e "I'm not Eileen Callaghan."
        show halloway_shocked at left:
            zoom 0.3
        m "What-"
        m "What do you mean? Who are you then?"
        e "I'm...Evelyn Kensington. I don't know why everyone thinks I'm Eileen or why I'm here. I just thought I should tell you all before anything happened."
        hide halloway_shocked
        show roland at left:
            zoom 0.3
        r "Call the POLICE! SHE TRIED TO STEAL THE CALLAGHAN FORTUNE!"
        hide eileen1_unsure
        show eileen1_shocked at right:
            zoom 0.3
        e "No- I didn't- I-"
    
    menu: 
        "Run before they call the police.":
            jump run
        "Try to explain yourself.":
            jump explain

    label explain:
        show eileen1_shocked at right: 
            zoom 0.3
        show roland_yell at left:
            zoom 0.3
        e "I'm telling the truth. I genuinely don't know why everyone thinks I'm Eileen. Whenever I try to explain, people think I'm joking. But I'm not."
        r "Excuses. Regardless of what happened, we cannot allow you to remain here. Leave or we'll call the police."
        "You leave without the fortune or figuring out how you woke up as Eileen. The end."
        return 

    label tellM:
        show eileen1_unsure at right:
            zoom 0.3
        show halloway_frown at left:
            zoom 0.3
        e "I'm...Evelyn Kensington. I have no idea how or why everyone thinks I'm Eileen and why I was brought here, but...I agreed to come because I thought...maybe Eileen would inherit part of the fortune from Bellona."
        m "Ah. That explains it. Well, Evelyn, I'm glad you told me the truth, but, obviously, you cannot receive the fortune Bellona would have wanted Eileen to inherit. I must ask, though, that you continue to act as Eileen for the remainder of the banquet so that...people like Roland- don't seek to usurp all that's left of her possessions."
        e "I understand, ma'am."
        m "Good. I don't know why or where Eileen disappeared, but for now I'd like you to return to the Great Hall and greet guests as she would have done to avoid raising suspicion."
        e "Okay."
        jump greet
  
    label greet:
        show eileen1_unsure at right: 
            zoom 0.3
        show roland at left:
            zoom 0.3
        scene great hall
        e "Um, welcome to the banquet, everyone."
        r "Is that you, Eileen?"
        e "Oh, uh... yup, it's me!"
        r "Haven't seen you in a while. How are things?"
        e "Uh, good, thanks..."
        r "Good, good...now, what do you think you'll be inheriting from Bellona?"
        e "I, uh-"
        r "Of course, I'd expect you'll be receiving the bulk of her fortune, being her favorite niece and all..."
        e "I'm not really sure, Mr- uhh..."
        r "The name's Uncle Roland...you never forget my name. You are really Eileen, aren't you?"
    
    menu: 
        "Tell him who you are. Maybe he can help.":
            jump tellR
        "Make an excuse and get away. Didn't Joelle and Lorelai say to stay away from him...?":
            jump excuse 

    label excuse:
        show eileen1_unsure at right: 
            zoom 0.3
        show roland at left:
            zoom 0.3
        e "Uhh... Of course I am, Uncle Roland! Ha, ha! Who else could I be? Um, I think it's time for the will reading, we should really get going."
        r "Hmmm... alright."
        jump study 
        
    label tellR:
        show eileen1_unsure at right: 
            zoom 0.3
        show roland at left:
            zoom 0.3
        e "I'm...not Eileen. My name's Evelyn Kensington."
        r "Huh. Thought you couldn't be Eileen. So... are you here for Bellona's fortune, or...?"
        e "Yeah I- kinda wanted to see if Eileen would inherit anything from her..."
        r "Mhm...interesting. Hey, what do you say we make an alliance?"
        e "Uhh...what do you mean?"
        r "You and I split Eileen's inheritance 50-50, in exchange for me not telling anyone your identity. Because otherwise, you're not getting anything."
    
    menu: 
        "Trust him.":
            jump trustR
        "Don't trust him.":
            jump noTrustR

    label noTrustR:
        show eileen1_unsure at right: 
            zoom 0.3
        show roland at left:
            zoom 0.3
        e "I...don't think I'd be okay doing that..."
        r "Hmph. I'd suggest reconsidering that...like I said, you're not getting any part of the fortune without my help."
        e "No, really, I think I'm good. I don't even know how to feel about taking Eileen's inheritance."
        hide roland 
        show roland_yell at left:
            zoom 0.3
        r "Alright, suit yourself. EVERYONE! I'D LIKE TO HAVE YOUR ATTENTION, PLEASE."
        m "Roland? What happened?"
        r "This girl here isn't Eileen. She's someone else, pretending to be Eileen, here to steal our beloved aunt's possessions."
        hide eileen1_unsure
        show eileen1_shocked at right:
            zoom 0.3
        e "Roland...? I-"
        r "She's decieved us and tried to ruin our beloved aunt! Seize her!"
        jump run 
        return 

    label trustR:
        show eileen1_unsure at right: 
            zoom 0.3
        show roland at left:
            zoom 0.3
        e "Okay... let's do it."
        r "Wonderful. Let's go to the will reading now."
        jump reading
            # This ends the game.

    # story(1?) - amnesiac [insert her actual name here, not eileen but its undecided tbh, for now it's evelyn kensington] wakes up in a mansion she's never seen surrounded by ppl she's never met on the day the matriarch's will is to be read 

    return
