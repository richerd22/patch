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

### What to say to each other

There is no rule everyone agrees on for how the change should sound. Some DJs want their last track to play out. Some are happy to be mixed.[^ho-hh] So ask, before the last ten minutes. Ask if they use the crossfader too.[^ho-hh]

If you are leaving, put EQ and gain back to the middle, take your cup and leave a clear space for a bag.[^ho-hh]

If you bring your own gear, set it up before the first DJ starts, not while someone plays.[^ho-lsa]
