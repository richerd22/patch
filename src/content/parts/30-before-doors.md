## Before doors

Do this with the lights on and the room empty. Nobody gets another chance to tidy cables once the doors open.[^bd-stage]

[[TABLE:doors|The walk-round, in order]]

| id | Do | You are looking for | If it fails | Source |
|---|---|---|---|---|
| bd-order | Turn on from the source end. Decks and mixer first, amps last, faders down | No thump | [Amps chapter](/pa-and-amps/) | bd-stage |
| bd-left | Play something and pan it, or pull one side | Left and right both there, and the right way round | [One side missing](/no-sound/#ns-one-side) | bd-psw |
| bd-walk | Walk the room while it plays. Back, sides, under a balcony | Every speaker on, no rattle | [Sounds wrong](/sounds-wrong/) | bd-stage |
| bd-decks | A stick in every deck, and a track loaded over LINK from another | All decks see each other | [Ethernet not in a deck](/decks-not-linked/#ln-cable) | cdj3k-man |
| bd-numbers | Read the player number on each deck | It matches the mixer channel | [Wrong number](/decks-not-linked/#ln-number) | cdj3k-man |
| bd-phones | Headphones in, cue each channel | Sound in both ears | [Headphones](/headphones/) | djma9-man |
| bd-fx | Send and return on, turn an effect up | You can hear it | [Effects unit does nothing](/mixer-button/#mx-rmx) | djma9-man |
| bd-mic | Talk into every mic from where it will be used | Sound, and no howl | [Mics](/mics/) | bd-stage shure-fb |
| bd-micoff | Turn every mic off again | Silence with the faders up | [Mic left on](/mics/#mi-left-on) | shure-fb xone23-man |
| bd-batt | New batteries in wireless mics | Full on the receiver, right battery type set | [Battery meter lies](/mics/#mi-wl-batt-lies) | shure-blx shure-slxd |
| bd-lights | Bring up each fixture one at a time | Each answers to its own fader | [Lights](/lights-not-responding/) | ent-dmx |
| bd-screen | Put a test picture on every screen | Right screen, right shape, no black edges | [Picture wrong](/picture-wrong/) | apple-hdmi ms-disp2 |
| bd-haze | Ask who agreed the haze with the building | A name, and what was changed for tonight | [Haze and fire alarms](/haze-and-fog/) | ont-fog uky-haze |
| bd-rcd | Whoever looks after the power presses the test button on each RCD | It trips | The circuit is not used until someone competent has fixed it | iet-temp hse-inde |
| bd-save | Save the show file on every desk | The file is there when you look for it | - | bd-stage |
| bd-floor | Tape or mat any cable people will cross | Nothing to trip on | - | bd-stage |

[[TABLE:freeze|The update freeze]]

| id | Device | Do this the week before, not on the day | Source |
|---|---|---|---|
| fz-mac | Mac | Turn off automatic updates. Do not press Restart on a prompt | apple-updates |
| fz-win | Windows laptop | Pause updates until a date after the show. 35 days is the most you can pick | ms-pause |
| fz-djapp | DJ, lighting or video app | Do not update the night before. Check the maker's page for your system version first | rb-tahoe serato-compat |
| fz-decks | Decks and mixer | Firmware on a quiet day, after reading the maker's page. In December 2026 AlphaTheta pulled a CDJ-3000 update that stopped some tracks loading | rb-vuln2 |
| fz-sleep | Every laptop | Mac: stop it sleeping on the power adapter, in Battery, Options. Windows: set the power mode to Best performance for plugged in | apple-spot ms-power |
| fz-dnd | Every laptop | Notifications off | apple-focus ms-dnd |

Three of whatever you need. One in use, one to swap in, one to lend and not get back. The rule of three comes from the person who runs this page. The sources say what fails and what fixes it, not how many to carry.

[[TABLE:kit|Spare kit]]

| id | Item | How many | What it saves | Source |
|---|---|---|---|---|
| kt-laptop | Laptop charger | 3 | The laptop, when the battery runs down. See also [power plan](/cutting-out/#co-power-plan) | ms-power |
| kt-phone | Phone charger | 3 | The torch, the tuner, the manual, this page | bd-stage |
| kt-usbab | USB-A to USB-B cable | 3 | [Laptop does not see the controller](/laptop-wont-connect/#lc-cable) | numark-mtp ni-ctrl motu-win |
| kt-light | Flashlight | 3 | Reading the back of a mixer. Plugs into the wrong socket | ho-cf |
| kt-eth | Ethernet cable, CAT5e or better, shielded | 3 | [A deck that cannot see the others](/decks-not-linked/#ln-cable) | cdj3k-man |
| kt-rca | RCA pair | 3 | [One channel dead or crackling](/cutting-out/#co-plug-wiggle) | yam-live1 |
| kt-xlr | XLR cable | 3 | [Dead mic](/mics/#mi-cable), one side of the PA | bd-stage yam-live1 |
| kt-jack | Jack lead | 2 | Booth monitor, effects unit | bd-stage djma9-man |
| kt-iec | Power lead with an IEC plug | 2 | [Box with no lights](/master-knob/#power-loose) | ho-cf yam-live1 |
| kt-hpad | Headphone adapter, small to large | 3 | [One dead ear](/headphones/#hp-one-ear) | ni-hp |
| kt-phones | Second pair of headphones | 1 | Finding out if it is the headphones or the mixer | ni-hp |
| kt-stick | Stick with a set on it, exported from rekordbox, FAT32 | 2 | [Laptop dies](/crashed/), stick not read | cdj3k-man xdj1000 |
| kt-batt | AA batteries, the type your mics are set to | 8 | [Wireless mic dies](/mics/#mi-wl-batt) | bd-stage shure-blx |
| kt-usbc | USB-C to USB-A adapter, no other ports on it | 2 | New laptop, old cable. Several-port hubs are not for decks | cdj3k-man motu-win |
| kt-hdmi | HDMI cable, short | 2 | [Black screen](/black-screen/) | hdmi2 |
| kt-dmx | DMX cable and a terminator | 2 | [Every light on one line dead](/lights-not-responding/#ln-cable1) | etc-dmx |
| kt-di | Transformer isolation box or DI, two channels | 1 | [Laptop buzz](/hum-and-buzz/#hb-usb) | sos-laptop whit-ground |
| kt-tape | White tape and a pen | 1 | Bad cables marked before they go back in the box | yam-live1 bd-psw |

A cable that failed gets tape on it that night. It will not be remembered in the morning.

[[TABLE:ffb-home|Left at home]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| ffb-charger | Forgot the laptop charger, and the Mac charges by USB-C | - | Borrow any USB-C power adapter or USB-C screen that supports USB Power Delivery | Too weak, and the menu says Slow Charger. It is still better than nothing. See [Slow Charger](/crashed/#nd-lt-slowmac) | ffb-apwatt nd-ap-chg |
| ffb-psu | Forgot the power supply for a controller, an effect or a keyboard | Round plugs look alike and are not | Do not try one because it fits. Compare the labels: same volts, same plus and minus drawing, both AC or both DC, and at least as many amps | One thing differs: leave it out. The wrong polarity is the quickest way to break the box | ffb-dfarq ffb-leo |
| ffb-stick | Forgot the USB stick, rekordbox is on the laptop | - | Connect the laptop to the CDJ-3000 by network or USB cable and use LINK Export | Or borrow an empty stick and export the playlists you need | cdj3k-man sw2-rb-man |
| ffb-hp | Forgot the headphones | - | Earphones with a small plug will do on a mixer that has a 3.5 mm socket. DJM-A9, DJM-V10, XDJ-RX3, XDJ-AZ and OPUS-QUAD do | Ask the DJ before or after you | djma9-man djmv10b xdjrx3 xdjaz opus2 |

[[TABLE:pp-ask|Ask the venue before the day]]

| id | Ask | Why | Source |
|---|---|---|---|
| pp-ask-who | Who runs the night, who does the sound, and their phone numbers | The person who booked you is rarely the sound engineer. Email is slow when something breaks | pp-sonic |
| pp-ask-gear | Which decks and mixer are there? | You find out now that your set-up does not fit, not at the booth | pp-ddt-rider |
| pp-ask-own | Can I bring my controller, and can house gear be moved for it? | It needs space, cables, a socket and a yes | pp-ddt-rider |
| pp-ask-in | When and where do I load in? When is sound check and how long is it? | You may not be meant to use the front door | pp-sonic |
| pp-ask-limit | Is there a sound limiter or a noise limit, and when does music end? | Some limiters cut the power when it gets too loud. Bands need to know before they are booked | pp-func pp-alive pp-vdj-wed |

[[TABLE:pp-mins|Short on time before doors]]

| id | Time left | Do first | Then | Source |
|---|---|---|---|---|
| pp-m30 | Thirty minutes | One track you know, and walk every part of the room | Then check every input, five to ten seconds each. Mix last | pp-psw-three |
| pp-m10 | Ten minutes for a sound check | Every input once. Does it arrive, on the right channel, without a hum? | Lead vocal before anything else that is broken. Note the small faults for later | pp-psw-three |
| pp-m2 | Two minutes | Ask that all exits are unlocked and the ways out are clear | Mixer to neutral. See [ten seconds](/handover/#step-up) | pp-hse-crowdctl |

### Phantom, amps and the last person out

Phantom power off before you unplug mics.[^djma9-man] Amps off first at the end of the night, mixer last.[^bd-stage]
