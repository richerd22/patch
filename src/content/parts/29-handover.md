## The handover

Two DJs, one mixer, music still playing. Two things to watch for. A cable gets pulled, or a knob is where the last person needed it.

[[TREE:handover-tree|You just took over and there is no sound]]

| id | Ask | Yes | No | Source |
|---|---|---|---|---|
| ht-playing | Is the last DJ's track still playing? | Leave it playing. You have time. Work down this list | > ht-master Put any track on a deck that worked a minute ago. Then go on | yam-live1 |
| ht-master | Does the master meter move? | > ht-out Go on | > ht-channel Go on | djma9-man yam-live1 |
| ht-out | Are the master level up and the master cable in? | The fault is after the mixer. See the amps chapter | Raise the level slowly, or push the cable in with the level down | yam-live1 djma9-man |
| ht-channel | Does your channel's meter move? | Channel fader up. Then the crossfader, or set the channel to THRU | > ht-input Go on | djma9-man |
| ht-input | Is the channel's input switch on the thing you are playing from? | Check the cable from the deck or sound card. Then raise the trim | Turn it to the right input | djma9-man yam-live1 |

[[TABLE:handover|Handover faults]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| ho-pulled | Music stopped while somebody was plugging in | They pulled a cable from the deck that was playing | Put it back | Play from the other deck while you look | ho-cf ho-hh |
| ho-mixeroff | Mixer went dark during the change | Its power lead may have come out. It takes a few seconds to start again | Master level down, then push the lead in | Wait for it to start before you touch anything else | ho-cf bd-stage |
| ho-loop | A deck repeats a few beats after someone reached behind it | The LINK cable or stick it was playing from is out. This is Emergency Loop | Mix to the other deck | Put the cable back, then load a new track | cdj3k-man ho-cf |
| ho-stick | The last DJ's track stopped when you pulled a stick | A deck was playing from that stick, maybe over link | Ask which stick is whose before you pull one | Hold USB STOP until its light stops blinking, then pull | cdj3k-man |
| ho-xf | You bring your fader up and nothing comes out | The last DJ used the crossfader and it is on the far side | Move the crossfader to the middle | Set the channel to THRU | ho-hh djma9-man |
| ho-eq | Your first track sounds thin or dull | EQ was left turned down | EQ to the middle | Filter and color knobs to the middle too | ho-hh djma9-man |
| ho-fx | Echo or a sweep on your first track that you did not add | An effect was left on | Turn Beat FX off | Color FX knob to the middle | djma9-man |
| ho-gain | Your track is far louder or quieter than the last one | Trim was set for the last person's tracks | Set the trim on your channel while it is only in the headphones | Peaks should sit near 0 dB on the channel meter | djma9-man ho-hh |
| ho-cueghost | You hear a track in the headphones that is not yours | Cue is still lit on another channel | Turn off cue on the channels you are not using | Check the cue/master knob | djma9-man |
| ho-booth | Booth monitor is painfully loud | The last DJ had it up | Turn the booth level down | The booth level knob does not touch the room | ho-mix djma9-man |
| ho-settings | The deck behaves differently from yours | It holds the last person's settings | On a CDJ-3000, load your My Settings from your stick | Check jog mode, quantize and tempo range by eye | cdj3k-man |
| ho-dvs | Laptop DJ takes over from a stick DJ | One deck at a time | Change the cables on the deck that is not playing. Mix in from it. Then do the other | If the mixer has a sound card your app supports, one USB cable does it | ho-cf |
| ho-box | A sound card or controller has no place to sit | Somebody will knock it off | Put it on something flat and out of the way before a cable goes in | Do it at the start of the night, not at the change | ho-hh ho-lsa |
| ho-mic | A low hum after the change that was not there before | A mic was left open | Turn the mic off | Pull the channels down one at a time | ho-dco yam-live1 |

[[TABLE:step-up|Before your first track, ten seconds]]

| id | Look at | Where it should be | Source |
|---|---|---|---|
| su-input | Input switch on both your channels | The socket your deck or laptop is in | djma9-man |
| su-eq | EQ, filter and color knobs | Middle | ho-hh djma9-man |
| su-xf | Crossfader | Middle, or every channel on THRU | ho-hh djma9-man |
| su-fx | Beat FX and any effects unit | Off | djma9-man |
| su-cue | Headphone cue | Lit on your next channel. Off on the rest | djma9-man |
| su-trim | Trim on your channel | Peaks near 0 dB, checked in the headphones | djma9-man |
| su-mic | Mic | Off | ho-dco djma9-man |
| su-master | Master | Leave it. It was fine a minute ago | yam-live1 |

[[TABLE:pp-slot|Who plays when]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| pp-wontstop | The DJ before you will not stop | - | Tap them on the shoulder and point at your watch | Still going? Call the person who runs the night. Finish your own set on time anyway | pp-mm-shift pp-mm-booth pp-sonic |
| pp-late | The next DJ is late, or still setting up | - | Play on. Be ready for that at every gig | Keep it easy to leave, and ask "two more, then you?" when they are set | ho-hh |
| pp-twobooked | Two DJs were booked for the same slot | The bookings crossed | Call the person who runs the night and let them settle it | If you share it, split it in two halves or take turns. Agree who starts and who ends | pp-sonic pp-tf-b2b |
| pp-loudset | The DJ keeps turning it up and it sounds harsh | The engineer often sets a limiter just over the agreed level. Past it, louder only distorts | Bring the mixer down until the harshness goes | Ask the engineer where the limit is | pp-psw-dj |
| pp-warm | You are the warm-up DJ. How hard can you go? | - | Start quieter than the night will end. Leave the big tunes for later | Do not play the main act's own tracks unless they said yes | pp-ddt-warm ho-hh |
| pp-b2b | First time playing back to back with someone | - | Agree four things. Who starts, who ends, how many tracks each, who has the mic | Keep a safe track loaded on a spare deck | pp-pdj-b2b pp-tf-b2b |
| pp-b2bmix | Your B2B partner's mix is falling apart | You both reach for the same jog wheel and it gets worse | Hands off. Let them fix it | Agree a hand sign beforehand that means go to the safe track | pp-pdj-b2b pp-tf-b2b |
| pp-b2bstick | Every USB stick looks the same and you need yours out | - | Look at the deck. USB means it plays its own stick. LINK means the music is on a stick in another deck | Playing, with the fader up? That stick stays in. Hang a tag on yours | pp-pdj-b2b |
| pp-noeng | There is no sound engineer tonight | - | Before doors, play a track you know and walk the whole room | Walk it again once it is full. It will sound different | pp-psw-three pp-sg |
| pp-lang | You and the sound tech do not share a language | - | Point at the thing, then point up or down | Finger up means more. A fist means stop. Hold up fingers for minutes | pp-sg pp-psw-fest pp-lost-tr |

[[TABLE:pp-event|Bands, weddings and requests]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| pp-bandshare | DJ and band are on the same PA | One desk, one set of cables, two set-ups | Send the house engineer a list of what you plug in | Do not repatch or move anything without asking | pp-harman pp-sos-sc |
| pp-changeover | The band changeover is taking forever | People stop on one small fault | Note the fault, move on, come back to it | Five to ten seconds per input is enough to know it works | pp-psw-three pp-harman |
| pp-overrun | The wedding is running late and the band is not set up | Speeches ran over | Tell the couple or planner the band still needs its time. A UK agency says 60 to 90 minutes | Play background music while they set up | pp-alive |
| pp-firstdance | Wrong version of the first dance, or the file will not play | Nobody checked the edit, the intro or the ending | Go to your backup choice | Next time, play each special song through beforehand and keep a copy on the machine | pp-vdj-wed |
| pp-reqspam | The same person keeps asking for a song | - | Give them a pen and paper | Listen to requests, but you do not have to play them right away, or at all | pp-ddt-req pp-hh-req |
| pp-reqboss | The couple or the client wants a song you think is wrong | It is their party | Say what worries you | They still want it? Play it | pp-djcity |
| pp-reqban | A guest asks for a song the couple banned | Guests do not know the list | Say no politely | Get a must-play and a do-not-play list before every private party | pp-vdj-wed pp-hh-req |

### What to say to each other

There is no rule everyone agrees on for how the change should sound. Some DJs want their last track to play out. Some are happy to be mixed.[^ho-hh] So ask, before the last ten minutes. Ask if they use the crossfader too.[^ho-hh]

If you are leaving, put EQ and gain back to the middle, take your cup and leave a clear space for a bag.[^ho-hh]

If you bring your own gear, set it up before the first DJ starts, not while someone plays.[^ho-lsa]
