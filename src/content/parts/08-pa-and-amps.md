## The PA, the amps and the booth

[[TABLE:pa|PA, amps and booth monitor faults]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| pa-nolight | Amp has no lights at all | No power reaching it | Check the plug and the switch, then plug something else into that outlet | Too many amps on one outlet can trip the building's breaker. Ask who looks after the power | qsc-pl |
| pa-powered-nosignal | Amp is on, signal light is dark | Nothing is arriving | Check the source is playing, then swap the input cable | Plug the source into another channel or amp | qsc-pl |
| pa-signal-nosound | Amp's signal lights move, no sound | The fault is between the amp and the speaker | Turn the amp off. Check the speaker cable at both ends | Try another speaker and cable | qsc-pl |
| pa-clip-steady | Clip lights on, bright and steady, no sound | The amp has muted itself. Usually heat | Feel the chassis and listen to the fan. Hot and full speed means it is cooling down | Clear the vents. If the fan is not running, the amp needs service | qsc-pl |
| pa-clip-flash | Clip light flashes when music plays, and it sounds wrong | On this amp, a shorted output | Turn it off. Look for loose strands in the speaker wiring | Swap the speaker cable | qsc-pl |
| pa-clip-always | Clip or limit light is on all the time | Too much level going in | Turn the mixer master down | Set the amp or speaker input lower. It should only flicker on peaks | yam-dxr crown-xti |
| pa-limit-idle | Limit light is on with the gain at zero | Too hot, or broken | Leave the gain at zero for 10 minutes somewhere cooler | Still lit means service. That is QSC's rule for the KW series | qsc-kwled |
| pa-standby | Powered speaker was fine, now silent, green STBY light | It went to sleep after five minutes with no signal | Send it signal | Switch it off and on | qsc-kwled |
| pa-restart | Amp clicks off for a few seconds and comes back | Overload in bridge mode | Turn the level down | Bridged, the speakers must add up to 4 ohms or more on this amp. Ask whoever wired the rack | qsc-pl |
| pa-shuts | Amp keeps shutting off | It may have a serious fault inside | Turn it off and unplug it | Technician. Do not keep restarting it | qsc-pl |
| pa-thermal | Speaker got quieter and shows THERMAL | It is hot and has pulled its own level down | Turn it down and get air to the back panel | Keep the sun off the back panel | yam-dxr |
| pa-thermal-mute | Speaker cut out and shows THERMAL | Hotter still. It has muted itself | Turn it down and wait. It comes back when it cools | Get air to the back panel. Clear anything stacked on it | yam-dxr hse-inde |
| pa-blown | Speaker's own meter moves, not muted, no sound | The driver may be blown | Swap the speaker | Dealer or repair shop | yam-dxr |
| pa-quickswitch | Powered speaker will not switch on again | It was turned off and on too fast | Wait six seconds with it off | Check the power lead | yam-dxr |
| pa-screen | Speaker's screen has gone dark but it plays | Screen dimmer | Press the main knob | Set AUTO DIMMER to NEVER in the panel setup | yam-dxr |
| pa-bt | Bluetooth will not reach the speaker | Another phone is already connected, or the pairing is lost | Disconnect the other phone | Pair again. If it connects and then cuts out, move it away from wireless mics and Wi-Fi gear | yam-dxr |
| pa-one-mute | One powered speaker or one input is silent | It is muted on the speaker itself | On a JBL EON700, hold the main knob two seconds. Hold a channel knob for a channel | A muted channel's light flashes | jbl-eon |
| pa-k2-service | Speaker is lit, its signal light flashes, no sound | The speaker has failed | Try that cable in another speaker first | Service | qsc-k2no |
| pa-gain-hunt | Sound is weak and everything is turned up | A processor in between is holding it down | Look for a limiter or a speaker protector between the mixer and the amps | Leave it if it is locked. Ask whoever set it | fs-gear fs-gear2 |
| pa-quiet-cap | It will not go past a certain level however far you push | A sound level limiter or speaker protector is in the chain | Stop pushing. The unit holds the level where it was set, whatever you send it | Ask the venue manager what the level is | fs-gear fs-gear2 |
| gf-bose-asleep | Bose L1 Pro is dead after a quiet spell | AutoOff. It shuts down after four hours without use | Press Standby | Check the Mute button. White means muted | gf-bosel1 |
| gf-bose-fault | Bose L1 Pro: Standby light flashes red | Too hot | Turn it off for 30 minutes | Move it somewhere cooler with air around it. Steady red is a fault. Contact Bose | gf-bosel1 |
| gf-ev-hot | Electro-Voice EKX says AMP HOT! | It is about to cut out or shut down | Get it out of the sun and clear the back | Switch it off to cool if you can. Still there once cool: contact Electro-Voice | gf-evekx |
| gf-db-prot | dBTechnologies DVA: yellow MUTE/PROT light stays on | It has muted itself after a fault | Turn it off at the mains for a few minutes and try again | Still on: an authorized service center. Five seconds of it at switch-on is normal | gf-dbt1 |
| gf-k-prot | Powersoft K amp shows PROT | A short on that output is one cause | Amp off. Check the speaker cable and connector | It tries again every two seconds. After 50 tries it stays off until it is switched off and on | gf-psk |
| gf-k-mute4 | Powersoft K amp is silent for a few seconds after switch-on | Normal. It mutes for about four seconds | Wait | - | gf-psk |
| gf-lg-speakon | Lab.gruppen fP 6400: output bar moves, no sound | A Speakon plug that is not locked | Amp off, then push the plug in and lock it | See whether the VHF protection is active | gf-lgfp |
| gf-lg-lowtherm | Lab.gruppen fP 6400 goes into thermal protection at a low level | A short on the output | Amp off. Check the speaker line for a short | The short can be inside the speaker, when its coil gets hot | gf-lgfp |
| gf-lg-off | Lab.gruppen fP 6400 is in protection with its power lights off | Mains voltage is outside its range | Tell whoever runs the power | If it was put on three-phase by mistake it goes back to the supplier | gf-lgfp |
| pa-booth-only | Room is fine, booth monitor is silent | Booth has its own level and its own speakers | Turn up BOOTH LEVEL. Check the power light on the booth speaker | Check the mixer is not set to mute the booth when a mic is on | djma9-man yam-live1 |

### Order for switching on and off

Amps on last, amps off first. It avoids damage to the speakers.[^fs-sentry] It is the same rule when power comes back after a trip.

### What the limiter is for

A speaker's limit light means it is protecting itself.[^qsc-kwled] Now and then is normal. Lit all the time, or very often, means the level going in is too high.[^yam-dxr]

A locked box in the rack with a security cover is a different thing. It is there to keep the venue inside the local noise rules, or to protect the speakers from the people using them.[^fs-gear][^fs-gear2] It is not a fault and it is not yours to change.

## What the lights mean

[[TABLE:panel-lights|Front-panel lights]]

| id | Device | Light | Color or pattern | Meaning | Source |
|---|---|---|---|---|---|
| pl-kw-power | QSC KW speaker | POWER, rear | Blue | Has mains, switched on, awake | qsc-kwled |
| pl-kw-stby | QSC KW speaker | STBY | Green | Asleep. No signal for five minutes | qsc-kwled |
| pl-kw-sig | QSC KW speaker | SIGNAL | Green | Signal is arriving, whatever the gain knob says | qsc-kwled |
| pl-kw-limit | QSC KW speaker | LIMIT | Red | Limiting, or too hot | qsc-kwled |
| pl-kw-mic | QSC KW speaker | MIC | Yellow | Input is set for a microphone. Wrong for a mixer | qsc-kwled |
| pl-kw-front | QSC KW speaker | Front | Off, bright or follows the limiter | Set by the FRONT LED switch on the back. Off does not mean dead | qsc-kwled |
| pl-k2-power | QSC K.2 speaker | Power | Blue | On | qsc-k2led |
| pl-k2-sig | QSC K.2 speaker | Input A, B or C SIG | Green | Signal is arriving on that input | qsc-k2led |
| pl-k2-mic | QSC K.2 speaker | MIC, input A | Yellow | Input is set for a microphone | qsc-k2led |
| pl-k2-hiz | QSC K.2 speaker | HI-Z, input B | Yellow | Input is set for an instrument | qsc-k2led |
| pl-k2-lim | QSC K.2 speaker | Limiter | Red | Limiting, or too hot | qsc-k2led |
| pl-pl-half | QSC PL amp | POWER | Half bright | Overloaded. It restarts in about three seconds | qsc-pl |
| pl-pl-clip-on | QSC PL amp | CLIP | Red, steady | Muted to protect itself. One second at switch-on is normal | qsc-pl |
| pl-pl-clip-fl | QSC PL amp | CLIP | Red, flashing with signal | Output may be shorted | qsc-pl |
| pl-eon-green | JBL EON700 | Under channel knob | Green | Normal signal | jbl-eon |
| pl-eon-yellow | JBL EON700 | Under channel knob | Yellow | Strong signal | jbl-eon |
| pl-eon-red | JBL EON700 | Under channel knob | Bright red, steady | Clipping | jbl-eon |
| pl-eon-mute | JBL EON700 | Under channel knob | Slow red flash | Channel muted | jbl-eon |
| pl-eon-limit | JBL EON700 | Limit | On | Amplifier is reaching clip | jbl-eon |
| pl-dxr-limit | Yamaha DXR mk3 | LIMIT | On often or always | Input too high | yam-dxr |
| pl-dxr-therm | Yamaha DXR mk3 | THERMAL on the screen | Shown | Too hot. Level cut, or muted | yam-dxr |
| gf-pl-rcf-lim | RCF ART 7 speaker | LIMITER | Orange, blinking | Now and then is fine. Often or steady: turn it down | gf-rcfg |
| gf-pl-rcf-stat | RCF ART 7 speaker | STATUS | Flashing | Temperature protection is active | gf-rcfg |
| gf-pl-ev-clip | Electro-Voice EKX | Screen | CLIP | Input too high. Turn down the input or the mixer | gf-evekx |
| gf-pl-ev-lim | Electro-Voice EKX | Screen | LIMIT, small or large | Small is fine. Large: turn the master down | gf-evekx |
| gf-pl-ev-front | Electro-Voice ZLX | Front LED | Off, on or limit | Set in the menu. In LIMIT mode it goes off while the speaker is limiting | gf-evzlx |
| gf-pl-bose | Bose L1 Pro | Standby | White, flashing red, steady red | On, too hot, system fault | gf-bosel1 |
| gf-pl-bose-sig | Bose L1 Pro | Signal/clip | Green, red | Signal, clipping or limiting | gf-bosel1 |
| gf-pl-ber | Behringer B115D or B112D | CLIP | On | Input is starting to overload. A second CLIP light does the same for the output | gf-ber3 |
| gf-pl-db-ok | dBTechnologies DVA MS12 | READY | Steady | Working | gf-dbt1 |
| gf-pl-db-heat | dBTechnologies DVA MS12 | MUTE/PROT | Yellow, flashing | It is hot and has turned itself down | gf-dbt1 |
| gf-pl-db-dead | dBTechnologies DVA MS12 | MUTE/PROT and LIMITER | Yellow steady, with LIMITER flashing | Serious fault. It is muted | gf-dbt1 |
| gf-pl-xls-clip | Crown XLS DriveCore 2 amp | Clip | Red | That channel's output is overdriven | gf-xls |
| gf-pl-xls-therm | Crown XLS DriveCore 2 amp | Thermal | Red | It is hot and has started to hold the level back | gf-xls |
| gf-pl-xls-blue | Crown XLS DriveCore 2 amp | Blue LEDs | On, or blinking | On, or asleep | gf-xls |
| gf-pl-k-red | Powersoft K amp | Top LED | Red, steady | Clipping, or that channel is muted to protect itself | gf-psk |
| gf-pl-k-yel | Powersoft K amp | Yellow LED | Blinking, or steady | Blinking: 80 to 85 C. Steady: hotter than that and muted, or the output is near clip | gf-psk |
| gf-pl-m-clip | Powersoft M amp | CLIP | Red | Clipping, a short, or DC protection | gf-psm |
| gf-pl-m-temp | Powersoft M amp | TEMP | On | 75 C and holding power back. It mutes above 85 C | gf-psm |
| gf-pl-lab-clip | Lab.gruppen LAB 2002 amp | Clip/limit | Flickers, or stays on longer | Flicker: its limiter is working. Longer: clipping with the limiter off | gf-lab2 |
| gf-pl-lab-temp | Lab.gruppen LAB 2002 amp | Temperature | On | It mutes about five seconds later, and comes back after 15 to 20 seconds | gf-lab2 |
| gf-pl-lgfp-ac | Lab.gruppen fP 6400 amp | AC | Green | Mains is reaching it. It is lit even with the switch off | gf-lgfp |
| pl-blx-ready | Shure BLX receiver | Ready | On | Linked to the transmitter | shure-blx |
| pl-blx-ready-fl | Shure BLX receiver | Ready | Flickering | Losing the signal. Change group or channel | shure-blx |
| pl-blx-batt | Shure BLX transmitter | Status | Red | Steady: under an hour left on alkalines, or rechargeables that are dead. Flashes and goes off: batteries dead. Fast flashing: locked, not a battery fault | shure-blx |
| pl-blx-audio | Shure BLX receiver | Audio | Red, often | Too much transmitter gain | shure-blx |
| pl-qlx-rf | Shure QLX-D receiver | RF | Blue | A linked transmitter is in range | shure-qlxd |
| pl-qlx-rfred | Shure QLX-D receiver | RF | Red | Radio overload | shure-qlxd |
| pl-slx-green | Shure SLX-D portable receiver | Power | Green | Ready | shure-slxd |
| pl-slx-red | Shure SLX-D portable receiver | Power | Red | Low battery | shure-slxd |
| pl-slx-yel | Shure SLX-D portable receiver | Power | Yellow, flashing | Charging. Steady yellow is an error, or it is on external power | shure-slxd |
| pl-slxt-red | Shure SLX-D transmitter | Power | Red | Low battery | shure-slxd |
| pl-sentry-warn | Formula Sound Sentry noise limiter | WARNING | Two red sections lit | Close to the limit | fs-sentry |
| pl-sentry-over | Formula Sound Sentry noise limiter | OVER LIMIT | Third red section lit | Over. A timer is running, 20 seconds from the factory | fs-sentry |
| pl-sentry-reset | Formula Sound Sentry noise limiter | RESET | On | It has tripped, or it has just been powered up | fs-sentry |
| pl-dateq | Dateq SPL-D3 display | Level | Green, orange, red | Under, near, over the set level | dateq-d3 |

## Subs and bass

[[TABLE:ms-subs|No bass, wrong bass, bass in the wrong place]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| ms-nosub | Tops play, no bass from the sub | The sub has no power, no signal, or has muted itself | Check its power, then push its input cable home | Yamaha DXS: a PROTECTION light means it is muted. Let it cool | ms-dxs15 |
| ms-notops | Sub plays, tops are silent | The tops are fed from the sub's output | Check the cable from the sub to the top | - | ms-mk-sub ms-dxs15 |
| ms-linked | Turned the sub down and the tops went down too | Yamaha DXS on HPF POST: its LEVEL also sets what it sends on | Put LEVEL back and balance at the tops | - | ms-dxs15 |
| ms-upside | Bass gets thinner when the subs come on, or when you push them | Sub and tops are canceling each other | Flip the sub's polarity switch and keep whichever has more bass | Put the sub next to the top | ms-mk-sub ms-dxs15 |
| ms-differ | Two of the same sub do not sound the same | Their switches are set differently | Set level, crossover, polarity and mode the same on both | - | ms-dxs15 |
| ms-weaker | Sub is weaker or dirtier than it was | The driver may be failing | Listen to it at a low level | Rattle or distortion at a low level: take it out of use | mnm-blow |
| ms-limit | Yamaha DXS: LIMIT light is on a lot and there is no more bass | The sub is holding itself down to protect the driver | Turn its LEVEL or the mixer down | - | ms-dxs15 |
| ms-spot | Bass is huge in one spot and gone a few steps away | Subs on both sides of the stage cancel everywhere except the center line | Do not blame the sub. Walk the floor before you change anything | Next time, all subs in one place | ms-psw-alley |
| ms-corner | Bass is boomy with the sub in a corner | Walls and corners throw bass back | Move it out by a few feet | - | ms-mk-sub |
| ms-where | Nobody knows where the sub should go | Walls and distance change the bass | Put it on the dance floor, walk the room, and note where it sounds best | That spot is where the sub goes | ms-mk-sub |
| ms-nextdoor | Neighbors hear nothing but bass | Low notes pass through walls and windows most easily | Turn the bass down. Keep doors and windows shut | Get speakers off shared walls and onto a rubber mat | ms-n-york ms-n-bath |
| ms-xover | Sub and tops do not blend | The crossover does not suit the pair | QSC KS118: 80 Hz with K.2 and CP, 100 Hz with KW, KLA and older K | No table for yours: change it and listen | ms-ks118 ms-mk-sub |
| ms-hpf | Tops still get all the deep bass with a sub connected | The sub passes the full signal through | Yamaha DXS: input down, then set THROUGH/HPF POST to HPF POST | Or use the high-pass filter in the top | ms-dxs15 |
| ms-cardio | Cardioid subs, and the bass is still loud on stage | A sub is on the wrong preset or facing the wrong way | At least one faces the stage, on the rear setting | Same model, same input and settings on each. Off the walls | ms-qsc-card ms-dxs15 |
| ms-cardlock | QSC KS118 menu says locked | A cardioid rear mode is on | Leave it if the subs are set up as cardioid | Setting cardioid to OFF frees the menu | ms-ks118 |
| ms-tthowl | Low howl builds up when a record is on | The tonearm picks up the speakers | Turn the booth monitor down | Move the speaker away. A heavy base with shock mounts helps | jbl-eon ms-psw-dj |

### One box, and the bang

[[TABLE:ms-box|One speaker crackles, and thumps at switch-on]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| ms-crackle | One speaker crackles or pops | Loose wire, damaged driver, or a bad signal going in | Swap the left and right feeds | Crackle stays with the box: check its wiring, then stop using it | mnm-blow ms-ww |
| ms-nomids | One speaker has highs and no body | The woofer may be blown | Compare it with the other side at a low level | Swap the feeds. If it stays with the box, it needs service | mnm-blow ms-ww |
| ms-thump | Bang in the speakers when something is switched on or off | A mixer or processor thumps while the amps are on | Amps and powered speakers on last, off first | Wait a moment after the amps go off before the rest | ms-psw-seq |
| ms-miclevel | Mixer into a powered speaker distorts right away | The speaker's input is set to mic | Turn down, then set it to line | - | ms-yam-tr2 |

### Echo and delay speakers

[[TABLE:ms-delay|Echo between front and rear speakers]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| ms-dl-echo | Echo at the back, near the second pair of speakers | Their sound arrives before the sound from the stage | Delay the output that feeds them | Set it by the distance between the two pairs | ms-qsc-delay ms-qsc-delay2 |
| ms-dl-sum | How much delay for the rear speakers | It depends on distance | About 29 ms per 10 m, or 89 ms per 100 ft | QSC K.2 and KS take the distance in meters or feet | ms-qsc-delay2 ms-psw-delay |
| ms-dl-ear | No way to measure the distance to the rear speakers | The delay can be set by ear | Play a click. Stand by the rear speaker and add delay until two clicks become one | Then stand in front of it and check again | ms-psw-delay |
| ms-dl-early | Music seems to come from the rear speakers, not the stage | Their delay is a little short | Add a few milliseconds | - | ms-psw-delay |
| ms-dl-front | People nearer the stage hear the rear speakers | They are too loud and wrap round the back | Turn them down until you hardly notice them | - | ms-psw-delay |
| ms-dl-cold | Outdoor delay was right at soundcheck and is off at night | Sound is slower in cold air | Set it again | 344 m/s at 20 C, 334 m/s at 5 C | ms-qsc-delay2 |
