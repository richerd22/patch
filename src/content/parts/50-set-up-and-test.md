## Set it up right, and test it

How the usual rigs plug together, and how to check them before the doors open. If something is already broken, start with [no sound](/no-sound/) or go to the tree on this page.

Two rules run through all of it. Amps and powered speakers are off, or all the way down, while you plug and unplug audio.[^yam-live1] Anything on the mains side of a plug, and anything hanging over people, belongs to an electrician or a rigger.

## How it connects

[[TABLE:set-connect|What plugs into what]]

| id | Set-up | The path | Set this | Watch for | Source |
|---|---|---|---|---|---|
| set-booth | Two decks and a mixer | Each deck's audio out to its own channel. Mixer master out to the PA. Mixer booth out to the booth monitor | Selector on each channel to match the socket used | A player goes in the line input, not phono | djma9-man |
| set-link | Players linked by network cable | Each player's LINK socket to one switch. Mixer to the same switch | Player number the same as its mixer channel | On a CDJ-3000 take the stick or card out before you pull the network cable | cdj3k-man |
| set-vinyl | Two turntables and a mixer | RCA pair and the ground wire from each to a phono input | Selector on phono | No ground wire means hum | mdl-mk7 |
| set-ctrl | Laptop and controller | USB to the laptop. Controller master out to the PA | Software's audio output set to the controller | Plug straight into the laptop. Many makers say no hubs | djay-audio mdl-450 |
| set-tc | Timecode with turntables | Turntable to the mixer or interface phono input. USB from there to the laptop | Mixer's USB or control tone switch on phono. For Phase or a player, line | Each deck needs its own channel | mdl-x96 mdl-xz mdl-ph-scope |
| set-b2b | Two laptops, back to back | One laptop in each of the mixer's USB ports | Each channel's selector on the right port | A mixer with one port takes one laptop. The other DJ needs their own controller on a line input | mdl-900n2 mdl-x1800 |
| set-aio | All-in-one into a small PA | Master out on XLR to the speakers or the desk | The desk's input at line level, with its pad on | One speaker only: switch the output to mono if the unit has it | ct2-prime54 set-yam-dj |
| set-desk | DJ mixer into a PA desk | XLR master to two line inputs, or RCA to a stereo input | Pan the first fully left and the second fully right | It is a hot signal. Press PAD if the peak light stays on | set-yam-dj |
| set-active | Powered speakers | Mixer out to each speaker's input. No amp between them | Speaker's input switch on LINE | Do not plug an amp's output into a powered speaker | set-yam-basic set-yam-dj |
| set-subs | Two powered subs and two tops | Mixer left and right to the subs. Sub's thru or output to the top on its side | The tops' high-pass matched to the subs' low-pass, for example 120 Hz | Set it on both or there is a hole or a hump in the bass | set-yam-basic set-yam-dj set-qsc-sub |
| set-subaux | Sub on its own volume | Mixer left and right to the tops. An aux output to the sub | Crossover in the tops still switched to match the sub | Only what you send to the aux reaches the sub | set-qsc-sub |
| set-passive | Passive speakers and an amp | Mixer, then crossover, then amps, then speakers | Speaker cable from amp to speaker, with Speakon or jack plugs | The amp and the speakers must match in ohms and watts. The wrong amp can blow the speakers or catch fire | set-yam-basic |
| set-boothmon | Booth monitor | Mixer booth out to a powered speaker, or to an amp and a passive one | Booth level down before it goes on | It has its own level. On the Xone:92 LE the master fader does not move it | djma9-man mdl-x92 |
| set-band | Band and a DJ on one PA | Mics and DI boxes to the desk. DJ mixer to two line channels. Aux outs to the stage monitors | DJ channels panned left and right | Send the DJ to the monitors too, or the stage hears nothing | set-yam-basic set-yam-dj |
| set-phone | Phone or tablet into a DJ mixer | Phone, headphone adapter if it has no headphone socket, then a 3.5 mm to two RCA cable into a spare channel's line input | That channel on line, not phono. Phone volume up, trim down first | iPhone 15 and later need a USB-C to 3.5 mm adapter. Turn on Do Not Disturb. See [alerts through the PA](/phones-tablets/#tab-focus) | djma9-man on-ap-usbc |
| set-phonedesk | Phone or tablet into a sound desk | Phone's headphone output to a stereo DI box with a 3.5 mm input, then two XLR cables to two mic channels | Phone volume up, desk gain from zero | A stereo DI made for laptops and players takes the 3.5 mm plug as it is | la-jpc |
| set-di | Laptop, keys or bass into the desk | Instrument to a DI box, DI box to a mic input on XLR | Pad on for a hot line signal. Ground lift if it hums | A laptop needs both sides: a stereo DI, or one that merges them | la-jdi la-jpc la-j48 |
| set-proj | Projector and laptop | HDMI to the projector, sound separately to the desk | Windows: press Windows + P and pick Duplicate or Extend | Test with the cable you will use on the night | ms-disp2 |
| set-led | LED wall | Laptop or switcher to the wall's processor, processor to the panels | Output size set to what the processor expects | Panels, power and hanging are for the wall's own crew | set-ledset |
| set-dmx | A line of lights | Controller to the first light. Out of each light into the next. Terminator in the last | A different address for each light that should move alone | No Y-splits. A splitter makes a second line | etc-dmx set-ent-term |
| set-artnet | Lights over a network | Desk or laptop by network cable to the node. DMX lines from the node | Same subnet at both ends, same universe, Art-Net switched on | No two boxes may share an address | cs-node ma-artnet |
| set-rec | Recorder | Mixer's record out to the recorder's line input | Recorder on line, not mic. Peaks clear of the top | On many DJ mixers the master knob does not change record out | ms-dr40xp mdl-x96 mdl-euph |
| set-stream | Stream sound | Mixer's record out to an audio interface, interface to the laptop | Only one side in the meters? Set the source to mono in OBS | Ask for a feed with the mics in it. Some mixers leave them out | ov-obsaud mdl-x92 |

RCA leads are best kept under about 3 m.[^rane110] Use XLR for the run to the PA.

## Switching on and off

[[TABLE:set-power|The order]]

| id | Step | On | Off | Why | Source |
|---|---|---|---|---|---|
| set-on1 | 1 | Plug everything in with it all off. Every master, amp and speaker volume down | Masters down. Amps and powered speakers off | A plug pulled with the amps on can thump hard enough to hurt speakers | ms-psw-seq yam-live1 |
| set-on2 | 2 | Decks, laptops and effects | Speaker processor or crossover | Many boxes thump as they switch. Nothing should be there to play it | ms-psw-seq |
| set-on3 | 3 | Mixer | Mixer | - | ms-psw-seq |
| set-on4 | 4 | Speaker processor or crossover | Decks, laptops and effects | - | ms-psw-seq |
| set-on5 | 5 | Amps and powered speakers, last | Now unplug the cables | The amps are the last on and the first off, every time | ms-psw-seq set-yam-dj |
| set-on6 | 6 | Start the music and raise the master slowly | - | - | set-yam-dj |

## Levels from the deck to the speaker

Start at the source and work forward. Each box gets a healthy level before you touch the next one.[^set-rane135][^set-biamp]

[[TABLE:set-gain|Gain, one step at a time]]

| id | Where | Set it to | Too low | Too high | Source |
|---|---|---|---|---|---|
| set-g-amp | Amps and speakers, first | Off or all the way down | - | - | set-rane135 |
| set-g-deck | Laptop or phone | As loud as it goes without the app's own red light | You add hiss when you make it up later | It distorts, and nothing after it can fix that | set-rane135 |
| set-g-trim | DJ mixer trim | Channel meter peaking around 0 dB with the EQ flat | Weak and noisy | Red lights, harsh sound | mdl-450 |
| set-g-mast | DJ mixer master | Meter averaging around 0, peaks a little over. Xone and MODEL 1: up to +6 | The desk has to add gain and noise | Clips, and no knob after it can clean it up | mdl-x96 mdl-model1 |
| set-g-mic | Mic on a desk | Fader down, turn gain up while they talk at show volume. The peak light may flicker once in a while | Hiss, and people ride the fader at the top | Crackle on loud words | set-yam-basic set-rane135 |
| set-g-out | EQ, processor, effects | Same level out as in | - | One box in the red ruins everything after it | set-rane135 |
| set-g-last | Amps and speakers, last | Raise until the room is loud enough | - | Limit lights stay on. Bring it down | set-biamp ms-dxs15 |

The knob on the front of an amp is an input level. It does not change how much power the amp has.[^set-rane135]

## Find the bad link by halving it

Do not wiggle every plug in turn. Test the middle of the chain. Whichever half fails, test the middle of that.[^ms-ww] Bring the volume down before each swap, and switch amps off before you touch their cables.

[[TREE:set-halve|One side, one mic or one channel is dead]]

| id | Ask | Yes | No | Source |
|---|---|---|---|---|
| set-h-which | Is it everything, both sides and every source? | Go to [no sound](/no-sound/). This tree is for one dead part. | > set-h-side One part, then. Use the good part to test the bad one. | ms-ww |
| set-h-side | Is it one side of the PA? | > set-h-swapmix One speaker or side. Start at the mixer output. | > set-h-chan One mic, deck or channel. Start at the mixer input. | ms-ww yam-live1 |
| set-h-swapmix | Swap left and right at the mixer output. Does the dead side move? | The mixer's output is bad on that side. Swap back and try its other master output. | > set-h-swapamp The fault is after the mixer. Put the plugs back. | ms-ww |
| set-h-swapamp | Swap left and right where they enter the amp or speakers. Does the dead side move? | The cable between the mixer and there is bad. Replace it and label it. | > set-h-spk The signal gets that far. Amps off, plugs back. | ms-ww |
| set-h-spk | Are the speakers passive, with an amp? | > set-h-spk2 Amp off before you touch speaker cables. | The powered speaker itself. Check its power, its volume and its input switch. | yam-live1 |
| set-h-spk2 | Amp off, swap the two speaker cables at the amp, amp on. Does the dead side move? | That amp channel is bad. Use another one. | The speaker cable or the speaker. Amp off, then try a known good cable. | ms-ww |
| set-h-chan | Plug a working input into the dead channel. Does it work there? | > set-h-src The channel is fine. The fault is before the mixer. | The channel. Check its input switch, mute, fader and routing, or use another one. | ms-ww |
| set-h-src | Is there a stage box or multicore in the way? | > set-h-box Test it next. | > set-h-lead Only the cable and the source are left. | ms-ww |
| set-h-box | Plug a working mic into the dead socket on the stage box. Is it still dead? | The stage box or its cable. Use a spare line and mark the bad one. | > set-h-lead The box is fine. The cable or the mic, then. | ms-ww |
| set-h-lead | Swap only the cable. Does it work now? | The old cable is bad. Label it and take it out of use. | The mic, deck or player. Swap that. | ms-ww yam-live1 |

A swap only moves the dead side if the fault is before the point where you swapped. If it stays put, the fault is after that point.[^ms-ww] Yamaha's guide reads it the other way, and this page does not follow it there.[^yam-live1] If you are not sure, put in a cable you know works.

Do not plug a bass feed into an amp that drives horns while you test.[^ms-ww]

## Test a cable

[[TABLE:set-cable|Ways to test a cable]]

| id | What you have | Do this | It tells you | It misses | Source |
|---|---|---|---|---|---|
| set-c-swap | No tester | Mute. Put a cable you know works in its place | If the fault goes, the old cable is bad | A loose socket can look the same. Try the old cable again | set-violet |
| set-c-move | No tester, two cables | Swap the left and right cables with each other, both ends | If the dead side moves, the cable is bad | If it stays, the cable is good | ms-ww |
| set-c-flex | No tester, crackles | Low volume, music on. Bend it gently near each plug | Crackle at one bend is a broken wire there | A clean break makes no sound at all | set-violet |
| set-c-look | Your eyes and hands | XLR: does it latch? Jack: is it all the way in? Speakon: is it turned and locked? RCA: does the outer ring still grip? | A plug that is not home, or a worn RCA | A break inside the cable | yam-live1 |
| set-c-tester | A cable tester | Unplug both ends, plug both into the tester, read each pin, then flex the cable | Breaks, shorts and swapped pins | Noise pick-up, and whether it is the right type of cable | set-violet |
| set-c-net | Network cable | Plug it between two boxes that work and look for the link light | No light at either end: try another cable | A light does not mean the settings match | cs-node |

## A multimeter, on cables only

Use it on a loose cable with both ends unplugged. Use the setting that beeps, called continuity. Never put the probes in a wall socket, a power strip, an amp's output or anything that is switched on. Testing mains is for an electrician.

[[TABLE:set-meter|What the meter should say]]

| id | Cable | Should beep | Should stay silent | If not | Source |
|---|---|---|---|---|---|
| set-m-xlr | Mic or XLR cable | 1 to 1, 2 to 2, 3 to 3, end to end | 1 to 2, 1 to 3, 2 to 3 at one end | No beep is a break. A beep between two pins is a short | set-violet |
| set-m-swap | XLR, two pins fail | - | - | If 2 beeps to 3 and 3 to 2, the wires are swapped. It is out of polarity. Label it | set-violet |
| set-m-flex | Any, comes and goes | The same pins while you bend it near each plug | - | A beep that drops out at one bend is the break. Hold the probes still | set-violet |
| set-m-dmx | DMX cable, 3 or 5 pin | Each pin to its own number | Any pin to any other | If 2 and 3 are swapped, lights may do odd things or ignore the desk | set-dmxmeter |
| set-m-term | DMX terminator plug | About 120 ohms between 2 and 3, on the ohms setting | - | Near zero or open means it is bad | set-dmxmeter |
| set-m-line | A whole DMX line, off and unplugged at the desk | 120 to 190 ohms between 2 and 3 with the terminator in | 2 to 1 and 3 to 1 | Thousands of ohms or more: no terminator, or a break on the way | set-pathway |

A mic cable can pass every one of these tests and still be wrong for DMX.[^set-dmxmeter]

## Test sounds

Start quiet. One speaker at a time, with the others muted or their amps down.[^set-csc]

[[TABLE:set-tone|Which sound for what]]

| id | Play this | Listen for | It means | Source |
|---|---|---|---|---|
| set-t-pink | Full pink noise, each output in turn | The right speaker, and matching ones sounding alike | A dull one may have a dead horn. The wrong one is a swapped cable | set-csc bd-psw |
| set-t-6k | Pink noise around 6 kHz | Sound from the horn of every top | No sound from one box: its high driver is not working | set-csc |
| set-t-100 | 100 Hz tone | An even low note from each top | Buzzes and rattles are the box, or something loose near it | set-csc |
| set-t-50 | 50 Hz tone | The subs, and nothing much from the tops | Silence means the sub is off, muted or not fed. Keep it low. Too loud can tear the cone | set-csc |
| set-t-sweep | A sweep from low to high, from a measuring app | Nothing by ear. The app reads it | Play one tone first and check the level, so the sweep does not overdrive the speakers | set-s6d |
| set-t-music | Two tracks you know well | Voice in the middle, bass where you expect it | Check left and right with a track that pans | bd-psw set-yam-tune |
| set-t-osc | The desk's own tone or noise generator | The meter on the output you send it to | Meter moves and no sound: look after the desk | yam-live1 |

## Check the speakers

[[TABLE:set-speakers|Speakers, subs and sides]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| set-s-lr | Left comes out of the right speaker | Swapped at the mixer, the desk or the amp | Play a track you know, or use the balance knob, and listen to one side | Swap the two plugs back at the mixer, with the amps down | bd-psw |
| set-s-pol | Bass is thin in the middle and better by one speaker | One speaker is wired the wrong way round. It is out of polarity | Mute one side. If the bass gets fuller, that is it | Change that side's cable, or press its polarity button. Then listen again | set-atlas-test |
| set-s-subpol | Two subs on, and less bass than one | One sub is reversed. They cancel | Turn one off. More bass means they fight | Press the polarity button on one of them, and keep the louder way | set-atlas-test ms-mk-sub |
| set-s-subon | Is the sub on at all? | Not fed, muted, turned down or in protection | Mute the tops and play a 50 Hz tone or a bass line, quietly | Check its power light, level, and the cable from the mixer | set-csc ms-dxs15 |
| set-s-app | A polarity app or tester says minus | That speaker, or everything before it, is reversed | Test one speaker at a time. All minus means the fault is before the speakers | Work back from the speaker one cable at a time | set-s6d set-atlas-test |
| set-s-batt | Which way round is a passive speaker? | Unmarked wires | Unplug the speaker from the amp. Touch a 1.5 V battery to the wires. Plus on plus pushes the cone out | Brief touches. Do not do this to horns or tweeters | set-human set-psw-pol |
| set-s-mono | The voice vanishes and the backing stays | A stereo jack is feeding one balanced input, so the middle cancels | Use a proper splitter lead into two channels | Pan one left and one right | jbl-phase |
| set-s-match | One side is louder | Different level or input switch on the back of one speaker | Set both speakers' knobs and switches the same | Play pink noise on each side in turn and match them by ear or with a meter app | set-s6d bd-psw |

## Check the rest of the kit

[[TABLE:set-kit|Sticks, lights and network]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| set-k-stick | A cheap USB stick loses tracks | A fake. It says it is bigger than it is | Copy everything off it first | Fill and read it back with h2testw on Windows or F3 on Linux. The test may erase the stick | set-h2 set-f3man |
| set-k-dmxhalf | Lights after one point do not respond | The cable, or the light, at that point | Swap in a good cable at that point | Plug the desk straight into the first dead light. If it works, the break is before it | set-dmxmeter |
| set-k-dmxfollow | One DMX cable is suspect | - | Move it to a part of the line that works | If the fault moves with it, bin it or label it | set-dmxmeter |
| set-k-dmxflick | Lights at the end of a long line flicker | No terminator on the last light | Fit a 120 ohm terminator in the last light's DMX out | Remove any that sit in the middle of the line or at the desk | set-ent-term |
| set-k-dmxcount | Random flicker with many lights on one line | More than 32 devices, or a very long line | Count them | Use a splitter. Each of its lines needs its own terminator | etc-dmx set-ent-term |
| set-k-node | Art-Net node is on and no light moves | Address, subnet or universe does not match | Check the link light on both ends | Compare the IP address and mask, then the universe number on both | cs-node ma-artnet |
| set-k-proj | Projector says no signal | The laptop is not sending to it, or the input is wrong | Pick the right input. On Windows press Windows + P and choose Duplicate | Choose Detect in the display settings, then swap the cable | ms-disp2 |
| set-k-wall | LED wall shows only part of the picture | The output size does not match the wall's processor | Set the laptop to the size the processor expects | Call the wall's crew. Do not open panels | set-ledset |

## Label, coil and pack

[[TABLE:set-label|Cables that last]]

| id | Job | Do it like this | Why | Source |
|---|---|---|---|---|
| set-l-ends | Label | Tape on both ends of each cable, with where it goes | Faster to patch, and faster to trace when it breaks | bd-psw |
| set-l-bad | Mark a bad cable | Label it the moment you find it, and keep it away from the good ones | It will come back into the rig if you do not | yam-live1 set-violet |
| set-l-spare | Keep one test cable | One of each type that you have tested, for swaps only | A swap test only works with a cable you trust | set-violet |
| set-l-slack | Leave slack | Start each run at the desk or stage box and leave the spare length at the speaker or mic | Things on stage get moved | bd-psw |
| set-l-dmx | Keep DMX apart | Mark DMX cables so nobody grabs a mic cable | Mic cable on a DMX line can cause flicker and lost signal | ent-dmx |
| set-l-coil | Coil over-under | One loop the normal way. Turn the wrist for the next so it goes under. Keep alternating | The twists cancel, so it lies flat and does not knot | set-lew-coil set-psa-coil |
| set-l-elbow | Never round the elbow | Loops in the hand, about forearm length for cables of 25 ft (8 m) and up | Same-way loops twist the wires until they break. This goes for extension cords too | set-psw-coil set-tamu-coil |
| set-l-long | Very long cables | Lay them in a figure 8 on the floor | - | set-lew-coil |
| set-l-fix | A cable that has gone curly | Lay it out straight, run it through your hands to push the twist out of the far end, then coil it over-under | Do not force it. That does damage too | set-tamu-coil |
| set-l-pack | Mic packs | Do not wind the wire around the pack | Tight little loops break it | set-psa-coil |

## Looking after the gear

Switch it off and unplug it before you clean it. Anything that needs a case opened is for a technician.

[[TABLE:set-care|How often, and with what]]

| id | Gear | How often | Do this | Not this | Source |
|---|---|---|---|---|---|
| set-v-player | Players and mixers | When dirty | Soft dry cloth | No solvents, acids or alkalis | cdj3k-man djma9-man |
| set-v-fader | Crackly faders | When they crackle. The makers we read give no interval | Power off. Follow the maker's steps for that fader. Let it dry before you power up | Do not spray into a mixer that is on | ct2-a866779 |
| set-v-needle | Needle | Before and after each record | Brush gently from the back to the front | No solvent | mdl-ortmk2 |
| set-v-stylus | Needle life, Audio-Technica | About 300 hours on the LP120XUSB, 300 to 500 on the LP140XP | Replace the stylus | A worn one damages records | mdl-lp120x mdl-lp140 |
| set-v-shell | Headshell contacts | When one side drops out | Amp down, take the headshell off, wipe the contacts with a soft dry cloth | - | mdl-mk7 |
| set-v-cold | Gear that came in from the cold | Each time | Leave it off until it is at room temperature, about 2 to 3 hours | Water can form inside and damage it | mdl-mk7 |
| set-v-ant | Fog machine, Antari F-80Z | Every 40 hours of use | 80% distilled water and 20% white vinegar through it, in a room with air | Never with the machine hot or plugged in when you clear the nozzle | set-f80 |
| set-v-tho | Fog machine, Thomann manual | Every 30 hours, and before a long break | A fog machine cleaner, run through for about 20 minutes | - | set-thofog |
| set-v-fro | Fog machine, Froggy's Fog | Every 80 to 100 hours, and before storage | Their cleaner through it, then store it with a little fluid in the lines | Never store it with vinegar in the lines | set-fogfc |
| set-v-phase | Phase remotes | Every 6 months if unused | Charge them | Do not store them empty. No fast charger | mdl-ph-batt |
| set-v-spk | Speakers | Once a year, twice if you run them loud | The one-at-a-time listening test above | - | set-csc |

These sources disagree on hours and on vinegar. Go by the manual for your own machine. A haze machine is not the same thing, so do not use these numbers for one.
