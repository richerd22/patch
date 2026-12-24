## Hum, buzz and hiss

[[TABLE:hum|Hum, buzz and hiss]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| hb-mic-on | Buzz, rumble or hiss with no music playing | A mic is on. An open mic picks up the room and its own noise | Turn the mic channel off, and its level to minimum | Pull faders down one at a time until it stops | xone23-man |
| hb-find | Hum from the whole PA | Could be any box | Pull all channel faders down. If it stops, it comes from a channel. Bring them up one by one | If it stays, turn the amps off, unplug the mixer from them, turn them on. Hum now means the amp or its power | yam-live1 |
| hb-charger | Whine or buzz that starts when the laptop charger goes in | The charger's supply is getting onto the USB ground | Unplug the charger. If it goes, that is it | Charge right up to the set and play on battery. A two-channel transformer DI between interface and PA may also cure it | sos-laptop |
| hb-loop | Steady low hum that comes when you connect two boxes | Ground loop. Two boxes are earthed in two places | Run both from the same outlet or strip, if the load allows | Put a transformer isolator in the audio line between them | yam-live1 rane110 |
| hb-turntable | Hum from one turntable | Its ground wire is off | Connect the ground wire to the mixer's ground post | If the wire is on, have an electrician check the earthing in the booth | xone23-man |
| hb-dimmer | Buzz that changes when the lights change | Dimmers putting noise on the power | Move the dimmer to full or off and listen | Feed the sound and the lights from different circuits. That is an electrician's job if it means new wiring | yam-live1 whit-ground iet-temp |
| hb-neon | Buzz near a sign or an old tube light | Fluorescent or neon fitting close to a cable | Turn it off and listen | Move the audio cable away from it | yam-live1 |
| hb-long-rca | Buzz on a long run of RCA cable | Unbalanced cable that is too long. Rane's limit is 10 feet (3 m) | Shorten it, or use the balanced outputs | Transformer-isolate the line | rane110 |
| hb-hiss | Steady hiss, no hum | Some hiss is normal. More means gain set in the wrong place | Turn the amps down and the mixer up to its proper level | Turn down any channel with nothing on it | yam-live1 xone23-man |
| hb-adaptor | Hum after connecting unbalanced gear to balanced gear | The two do not connect cleanly with a plain cable | Use a transformer isolation box or a DI | A cable built for that pairing is the second choice | rane110 |
| hb-moving-cable | Hum changes when you move a cable | The cable is picking up a field from something near it | Move it away from power supplies and mains cable | Cross power cables if you must. Do not run beside them | whit-ground djay-drop |
| hb-usb | Digital whine that follows what the laptop is doing | Computer noise on the USB ground | Run on battery. If it is still there, use a transformer DI on the interface's outputs | Try another interface. Some are worse than others | sos-laptop |
| hb-lift | Someone suggests taking the earth pin off a plug | Dangerous. Whitlock's handout calls it illegal too | Never do it. HSE says removed earths are a common cause of shocks to entertainers, some of them fatal | Isolate the audio line instead. The earth stays | whit-ground hse-inde yam-live1 |
| hb-bad-psu | Hum with nothing connected to the powered speaker | A damaged power lead or a fault inside | Check the plug's earth pin is there and whole. Replace the lead | Take the speaker out of service | yam-live1 |
| gf-bose-hum | Bose L1 Pro hums with nothing plugged into it | The outlet may be wired wrong, or it is on an extension lead | Plug it straight into the wall, no extension | Have the outlet tested. A bad one is a job for an electrician | gf-bosel1 |
| gf-bose-chain | Two Bose L1 Pro units linked, and they hum | The second one is turned up too far | Turn the linked unit down | - | gf-bosel1 |
| gf-at-noise | Wireless receiver buzzes | It shares an outlet with something noisy, or sits near a tube light | Move its power to another outlet | Move the receiver away from the light. LED lamps near the transmitter count too | gf-at3k |
| hb-tv | Hum starts when a video feed is connected | The cable TV or video ground is another path to earth | Unplug the video cable and listen | A ground isolator on that cable, fitted where it reaches the system | whit-ground |

### Hum or buzz

Hum is low and steady, at the mains frequency. That is 50 Hz in the UK and 60 Hz in the USA.[^sos-ac] Buzz is the same thing with harsh edges on it, from dimmers, switching supplies and motors.[^whit-ground]

A whine that changes with what the laptop is doing is neither. That is computer noise.[^sos-laptop]

### The safe test

Work backward from the amps, one connection at a time, with the amps turned off before each change.[^whit-ground] Write down what you did. The box that brings the noise back is the box to isolate.

### The unsafe test

Do not lift a mains earth. If a fault happens in the lifted box, the fault current goes down the audio cable to the next one.[^whit-ground] HSE lists removed earths as a common cause of shocks to entertainers, some of them fatal.[^hse-inde] Isolating the audio line with a transformer box is a different thing. The mains earth stays connected.

### Phones, radio and intercom

[[TABLE:ms-rf|Radio noise, one hissing channel and intercom noise]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| ms-rf-phone | Blip-blip-blip and a buzz through the speakers | An older type of phone signal is getting into the audio | Switch the phone off, or move it at least 5 feet (1.5 m) from the gear | Look for a damaged or badly shielded cable near it | ms-sh-noise ms-foh-rf |
| ms-rf-station | Radio station, taxi or police voices in the speakers | A cable is acting as an antenna | Swap the cable for one with a better shield | Clip a ferrite on it where it enters the gear | ms-sos-rf ms-foh-rf |
| ms-rf-walkie | Wireless mic has noise when crew radios are near | Two-way radios can interfere with it | Keep the radios away from the receiver | Rescan for a clear frequency | shure-blx ms-sh-drop |
| ms-rf-crowd | Wireless mics were fine at soundcheck and drop out with a full room | A crowd's phones can overload the receivers | Move the antennas close to the stage, in sight of the mics | Ask the audio crew about filters or attenuators on the antennas | ms-sh-noise |
| ms-rf-panel | Mic hums, and stops when you turn it | A dynamic mic picks up the field from mains wiring | Turn it, or move away from the electrical panel | Use a condenser mic there | ms-sh-noise |
| ms-rf-leg | Buzz and a thin, weak sound on one XLR line | One of the three wires in the cable is broken | Change the cable | - | ms-yam-tr2 |
| ms-rf-chan | One channel hisses, the rest are clean | A weak source with the gain turned far up | Turn the source up and the gain down | Take off any pad, then lower the high EQ | ms-yam-tr2 |
| ms-ic-hum | Wired intercom hums | A bad cable, or a power lead with no proper ground | Unplug sections one at a time until it stops | Move the line away from power cables | ms-cc-hum |
| ms-ic-howl | Intercom headsets howl | A listen level is too high, or the line has no termination | Turn the listen levels down | One termination per channel, on. Take out headset extension cords | ms-cc-fb |
