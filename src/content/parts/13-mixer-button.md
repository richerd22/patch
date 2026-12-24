## A mixer button does nothing

[[TABLE:mixer|Mixer button and effects faults]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| mx-rmx | The RMX or other effects unit is on and does nothing | The mixer is not sending to it. Nobody pressed the button on the mixer | DJM-A9: press INSERT so it blinks. DJM-V5: press ON/OFF in MULTI I/O. DJM-750MK2: press SEND/RETURN ON/OFF | Set the send channel to the one that is playing. On a DJM-750MK2 that is the Beat FX channel selector | djma9-man djmv5-man djm750-man |
| mx-sendch | Effects unit works on one channel only | The send is set to that channel | Turn the SEND CH or CH SELECT switch to the channel you want | | djma9-man djmv5-man |
| mx-source | Effects unit is in, INSERT is on, still nothing | The source switch is set to USB, for a phone | DJM-A9: set INSERT SOURCE to RETURN | DJM-V5: check SOURCE. DJM-750MK2: set the 1/4" JACK or USB switch | djma9-man djmv5-man djm750-man |
| mx-sendlevel | Effects unit's meter does not move | Send level is down | Turn SEND LEVEL up | Check the cables. SEND goes to the unit's input, RETURN to its output | djma9-man xone23-man |
| mx-return-cut | Turn INSERT on and the channel goes silent | Signal goes out and does not come back | Turn INSERT off. The music returns | Check the unit has power and its output is in RETURN | djma9-man xone23-man |
| mx-returntype | On a DJM-750MK2, the effect only works through a channel | RETURN TYPE is on AUX | Set RETURN TYPE to INSERT | Or put a channel's input switch on the return | djm750-man |
| mx-aux-loop | MULTI I/O turns itself off | A channel is set to RETURN and to send at once. The mixer refuses that | Set the channel's input switch back to the deck | | djma9-man |
| mx-fxdist | Effects unit sounds distorted | Its own output is too high | Turn the unit's output down | Check that the channel peaks near 0 dB | djma9-man djm750-man |
| mx-xone-ext | External effect not heard on a Xone:23 | EXT is off, or the channel's FILTER switch is | EXT ON lit red, and the channel FILTER lit blue | | xone23-man |
| mx-xone-extcut | Xone:23 loses sound when FILTER is pressed | EXT is on with nothing connected to it | Turn EXT off | | xone23-man |
| mx-beatfx | Beat FX does nothing | It is set to another channel, or the band buttons are all off | Set the effect's channel selector to the channel that is playing | Press HI, MID and LOW under FX FREQUENCY so they light | djma9-man djm750-man |
| mx-colorfx | Color FX does nothing | COLOR knob is in the middle | Turn the COLOR knob on that channel | On a DJM-A9, check the PARAMETER knob too | djma9-man djm750-man |
| mx-micfx | Mic effect does nothing | Its PARAMETER knob is turned down | Turn the MIC FX PARAMETER knob | | djma9-man |
| mx-v5send | DJM-V5 send effect is not heard | SEND knob or MASTER MIX LEVEL is down | Turn SEND up on the channel | Raise MASTER MIX LEVEL in the SEND section | djmv5-man |
| mx-xfader | Crossfader does nothing | Channels are set to THRU | Set CROSSFADER ASSIGN to A and B | | djma9-man djm900n2 |
| mx-xfadercut | A channel is silent for no reason | It is assigned to the far side of the crossfader | Set its assign switch to THRU | | djma9-man |
| mx-input | Channel is dead, deck is playing | Input switch on the wrong source | Turn it to the socket the deck is in | | djma9-man djm900n2 |
| mx-bpm | Echo and delay are out of time | The mixer read the wrong tempo | Tap TAP in time | Trim the channel so it peaks near 0 dB. It reads better | djma9-man |
| mx-midi | Buttons do nothing in the software | MIDI is off, or not mapped | Press MIDI ON/OFF | Map it in the software. Its own manual says how | djma9-man djm750-man |
| mx-phone | Effects app on the phone does nothing | Phone not supported, or the app is not open | Open the app. A blinking light on the port means the phone is not compatible | DJM-V5 needs a USB-C phone. Lightning will not work | djma9-man djmv5-man |
| mx-quiet | Whole mixer is quieter than it should be | MASTER OUT ATT. is set to cut the level | Utility, MASTER OUT, ATT. | Ask first. Someone may have set it on purpose | djma9-man djm900n2 |
| mx-dirty | No sound or low sound from one socket | Dirt on the plug or socket | Power down. Wipe the plug and the socket | Use another channel | djma9-man djm750-man |
| mx-digital | Digital output gives nothing | Sample rate does not suit the other box | Utility, DIGITAL MASTER OUT, SAMPLING RATE | Use the analog output | djma9-man djm900n2 |

### The effects unit on the side

An RMX or another effects unit sits on the mixer's send and return. Sound goes out of SEND, through the unit, and comes back at RETURN. There is a switch on the mixer that decides whether that trip happens. If nobody presses it, the unit can have power and still change nothing.[^djma9-man][^djm750-man]

There are two ways to bring it back. Insert puts the unit in the path of the channel you picked. Return puts it on a channel of its own, and you mix it in with that fader.[^djma9-man] If the unit works and you cannot find its sound, check which of the two the mixer is set for. A DJM-V5 has insert only.[^djmv5-man]

The button has a different name on each mixer: INSERT on a DJM-A9, ON/OFF under MULTI I/O on a DJM-V5, SEND/RETURN ON/OFF on a DJM-750MK2, EXT ON on a Xone:23.[^djma9-man][^djmv5-man][^djm750-man][^xone23-man]
