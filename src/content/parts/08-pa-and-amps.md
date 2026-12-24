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
