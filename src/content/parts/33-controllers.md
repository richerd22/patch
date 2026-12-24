## The controller is acting up

Controllers, all-in-one units, effects boxes and battery speakers. If the laptop cannot see the controller at all, start at [the laptop will not connect](/laptop-wont-connect/). If the app plays and the room is silent, start at [no sound](/no-sound/).

[[TABLE:ct2-power|No power, or it keeps going off]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| ct2-nopower | USB-powered controller will not turn on | The USB power adapter, battery pack or cable | Change the cable | Change the power adapter or battery pack | ct2-ddj-flx4 |
| ct2-inout | IN and OUT buttons flash on both decks and do nothing. DDJ-FLX4 or DDJ-GRV6 | The USB power supply may be too weak | Use one rated 9 V DC, 3 A | - | ct2-ddj-flx4 ct2-ddj-grv6 |
| ct2-redmeters | Red channel lights flash on a DDJ-GRV6 and it does not work | The computer's USB port does not give enough power | Put the laptop on its charger | Add a 9 V 3 A supply to the controller | ct2-ddj-grv6 |
| ct2-bankoff | Controller switches itself off on a battery pack | The pack has a power-saving mode | Use a pack without one | Run it from a USB power adapter | ct2-ddj-flx4 |
| ct2-sleep | DDJ-FLX10, DDJ-GRV6 or DDJ-REV7 went dark after a quiet spell | Standby | Press the wake button for your model. It is in the settings table below | Turn standby off in the settings | ct2-ddj-flx10 ct2-ddj-grv6 ct2-ddj-rev7 |
| ct2-adapter | Numark NS6II or NS4 FX has the wrong power adapter | It got swapped or lost | Do not try one that only fits the hole | It needs 12 V DC, 2 A, center-positive | ct2-ns6ii ct2-ns4fx |
| ct2-odd | Lights flash or it behaves oddly for no reason. DDJ-FLX10 | It needs a restart | Take the power out, wait, put it back | If it goes on, repair | ct2-ddj-flx10 |
| ct2-static | Controller or RMX-1000 froze after a static shock | Static | DDJ-FLX4, turn it off and on. RMX-1000, unplug the power cord and plug it back in | - | ct2-ddj-flx4 ct2-rmx-1000 |
| ct2-prime-cut | PRIME 4 lost power and let go of the stick | A protection circuit ejects the media so the data is not damaged | Reconnect the power | Load the stick again | ct2-prime54 |
| ct2-go-led | PRIME GO charging light went out | It is full | Nothing to fix | - | ct2-prime54 |
| ct2-btpop | Bluetooth light flashes and the output pops. Party Mix III or MixTrack Go run from a phone | The phone does not give enough power | Add a USB power adapter, 5 V and at least 500 mA, to its power port | - | ct2-a880584 ct2-a880702 |

[[TABLE:ct2-sound|It plays, but the sound is missing or wrong]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| ct2-linein | One PRIME 4 or 4+ deck is dark, dead, and says "Line In" | Its source switch on the front is on Line | Move the switch left, to Engine | - | ct2-a858267 |
| ct2-inputsw | DDJ-FLX10 or DDJ-REV7 channel is silent, the software is playing | The channel's input switch is on LINE or PHONO/LINE | Set it to A or B | Try the other letter. On a DDJ-REV7 the letters are the two computer ports | ct2-ddj-flx10 ct2-ddj-rev7 |
| ct2-filterkill | One channel is silent and its fader is up | The filter knob is turned all the way | Center the filter | Center the EQ and gain too | ct2-a829471 |
| ct2-btphone | DDJ-FLX4 on Bluetooth. Sound comes from the phone | That is how it works. Bluetooth carries no sound to the controller | Connect the phone by USB cable | - | ct2-ddj-flx4 |
| ct2-usbphone | DDJ-FLX4 on a USB cable. The phone is silent | On USB the sound comes out of the controller | Plug speakers into the controller | - | ct2-ddj-flx4 |
| ct2-btnumark | Party Mix III or MixTrack Go plays nothing over Bluetooth | In Bluetooth mode its audio outputs are off | Connect by USB | Or take the sound from the phone | ct2-a880584 ct2-a880702 |
| ct2-btpair | Party Mix III or MixTrack Go is paired, the DJ app does not see it | It was paired in the phone's Bluetooth settings | Pick it in the app's own Bluetooth MIDI settings | Do it again every time Bluetooth was off | ct2-a880584 ct2-a880702 |
| ct2-android | Android phone on a DDJ-FLX4. Distorted, or the headphones are silent | The phone's stereo does not come across right | Rear panel, set Android MONO/STEREO to MONO | - | ct2-ddj-flx4 |
| ct2-double | Everything sounds doubled or has an echo. Serato | The app plays to the controller twice | Serato setup, Audio, untick Use Laptop Speakers | Make something other than the controller the computer's sound output | ct2-a836280 |
| ct2-weakphones | Headphones too quiet on a DDJ-FLX4 or DDJ-REV1 | Weak USB power. The unit turns the headphones down to cope | Unplug everything else from the computer | - | ct2-ddj-flx4 ct2-ddj-rev1 |
| ct2-micoff | Mic is dead. DDJ-FLX10, Rane FOUR or Rane ONE MKII | It has its own switch | DDJ-FLX10, MIC switch to ON. Rane, Mic 1 or Mic 2 to On | Then raise the mic level knob | ct2-ddj-flx10 ct2-rane-four ct2-one2-man |
| ct2-micbooth | Mic is in the room, not in the booth. DDJ-REV7, DDJ-FLX6-GT, Rane FOUR or PRIME 4 | A setting sends it there or not | Look in the settings table below for the mic to booth line | - | ct2-ddj-rev7 ct2-flx6 ct2-rane-four ct2-prime54 |
| ct2-micphones | Mic is not in the headphones. Denon DJ | The cue does not carry the mic | Turn Cue Mix toward Main | Settings, Mic, Send to Headphones on units that have it | ct2-a868409 ct2-prime54 |
| ct2-zone | PRIME 4 Zone output plays something else, or channel 4 has no control | Deck 4 is set as a Zone playlist | Press Zone Channel Assign | Zone has its own level and EQ. Channel 4's are bypassed | ct2-prime54 |
| ct2-eqstems | Rane ONE MKII EQ knobs take out the voice or drums | Stem Level mode is on | Press SHIFT + CUE | - | ct2-one2-man |
| ct2-cfx | Rane ONE MKII Channel FX knob does nothing | It is not switched on | Press CFX ON on that deck | - | ct2-a867558 |
| ct2-linefx | PRIME 4 effects do nothing on a line input | On Line, only Filter Sweep works | Use Filter | - | ct2-prime54 |
| ct2-lowout | Main output is low with the knob up. DDJ-FLX10 or DDJ-REV7 | MASTER ATT is set to -6 or -12 dB | Ask who set it, then change it in the settings | - | ct2-ddj-flx10 ct2-ddj-rev7 |
| ct2-clicks | Clicks and pops on an NS7II with Serato | The maker gives no cause, only two settings that help | Serato setup, Library + Display, lower the maximum screen updates to 20 or 30 | On a Mac, unplug it, then Audio MIDI Setup, MIDI Studio, Remove Device | ct2-a835552 |

[[TABLE:ct2-jogs|Jog wheels and platters]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| ct2-novinyl | Wheel only bends the speed. It will not scratch or stop the track | Vinyl mode is off | Press SHIFT + SLIP on a Rane FOUR, Hercules Inpulse 300 MK2 or Reloop Mixon 8 Pro | On an NS4 FX, press Scratch | ct2-rane-four ct2-h500d ct2-mixon8 ct2-ns4fx |
| ct2-rev7stop | DDJ-REV7 platter does not turn | The input selector is not on A or B | Set it to A or B | Press START/STOP | ct2-ddj-rev7 |
| ct2-motoroff | Motor platter stopped, the track plays on | The motor was switched off by accident | Rane ONE MKII, press SHIFT + SLIP | NS7II, press SHIFT + SLIP MODE | ct2-one2-man ct2-a835552 |
| ct2-hover | Track stops when your hand is above the wheel, not on it | The wheel senses touch from a small distance. This is normal on touch-sensitive platters | Keep your hand farther away | - | ct2-a852939 |
| ct2-primecal | PRIME 4 or 4+ platter reacts too much or too little to touch | Touch sensitivity needs setting again | Settings, Platter Touch Sensitivity, Calibrate | Do not touch any platter while it runs | ct2-prime54 |
| ct2-ns6cal | NS6II wheel misses touches after it was switched on | It learns touch from your hand | Touch both platters before you play | - | ct2-ns6ii |
| ct2-foursens | Rane FOUR wheel too sensitive, or not enough | Touch sensitivity setting | SHIFT + HW / SW FX, then TOUCH, SENSITIVITY | No such line means firmware older than 1.8 | ct2-rane-four ct2-four-fw |
| ct2-s3sens | Kontrol S2 MK3 or S3 wheel misses touches | Its sensitivity setting | Change deck, or play without the wheel for now | With Traktor closed, set it as shown in the details | ct2-ni-jog |
| ct2-s4stiff | Kontrol S4 MK3 wheel too loose or too stiff | Tension setting | Hold JOG and turn the wheel. Clockwise is tighter | - | ct2-ni-jog |
| ct2-s4ttmode | Kontrol S4 MK3 wheels spin by themselves | TT mode, turntable mode | Choose JOG mode | - | ct2-ni-s4man |
| ct2-oldjog | Kontrol S2 or S4, MK1 or MK2. Pushing the wheel does nothing | Jog push is off, or it needs calibration | Traktor Preferences, your model, untick Disable Jog Wheel Push | MK1, Recalibrate Left or Right on that page. MK2, hold LOAD for 2 seconds | ct2-ni-jog |
| ct2-cutout | Platter answers on and off. Rane | Hub or loose USB, or a ground loop | Plug straight into the computer | Put all the gear on one outlet | ct2-a865054 |
| ct2-cold | SC6000M speed drifts early in the night | The motors are cold | Run them 5 to 10 minutes before use | - | ct2-a853176 |
| ct2-slowstart | NS7II tracks start slowly, as if Start Time were at maximum | Serato and the unit do not agree on where the knobs are | Turn the Start and Stop Time knobs fully both ways, on each deck | Move the pitch slider and faders before you play too | ct2-a835552 |
| ct2-striplaunch | Rane ONE track jumps when you brush the strip | The touch strip is very sensitive. Normal | Keep off it while a track plays | - | ct2-rane-one-faq |
| ct2-spinback | Backspin runs too long or too short on a DDJ-FLX4, DDJ-FLX6-GT or DDJ-REV1 | Back Spin Length setting | Change it in Utilities mode. Short, normal or long | FLX4 and REV1, left pads 5, 6, 7. FLX6-GT, right pads 1, 2, 3 | ct2-ddj-flx4 ct2-flx6 ct2-ddj-rev1 |
| ct2-torque | Motor platter feels too strong or too weak | Motor torque setting | Rane ONE MKII, switch on the back | DDJ-REV7 and Rane PERFORMER have it in the menu | ct2-one2-man ct2-ddj-rev7 ct2-a865031 |

[[TABLE:ct2-twelve|Rane TWELVE]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| ct2-12flash | Deck buttons keep flashing | It is waiting to be given a deck | Press one of the Deck Select buttons | - | ct2-a814170 |
| ct2-12wrong | It controls the wrong deck | Wrong deck picked | Hold a Deck Select button 3 to 5 seconds, then pick | All connected TWELVEs start over. Pick for each | ct2-a814170 |
| ct2-12warp | The record looks warped | It is not seated on the spindle | Lift it off and line up the hex screw on the 45 adapter with the slot in the spindle | - | ct2-a814170 |
| ct2-12usb | TWELVE MKII is not seen by Serato | It is in another mode | Hold DVS MODE until it flashes, press it until it says Serato USB | Wait 3 seconds without touching it | ct2-a858292 |
| ct2-12pitch | Pitch fader does not reach full range, or 0 is off center | It needs calibration | Use sync or another deck tonight | Calibrate with the deck switched off first. See the details | ct2-twelve-cal |

[[TABLE:ct2-faders|Faders, buttons and pads]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| ct2-assign | Crossfader does not cut some channels. Rane FOUR | Those channels are on THRU | Set the switches on the front to L or R | Usual setup is 1 and 3 left, 2 and 4 right | ct2-a834842 |
| ct2-xfoff | Crossfader does nothing on a Rane SYSTEM ONE or Denon DJ SC LIVE 2 | It is switched off in the Control Center | Open the Control Center, tap X Fader | - | ct2-sysone ct2-prime54 |
| ct2-xfserato | Crossfader does nothing in Serato DJ Lite or Pro | Disable is on in the crossfader settings | Turn Disable off. The Pro step is from an older manual | Mix on the channel faders meanwhile | ct2-ddj-flx4 sw2-serato-g4m |
| ct2-xfprime2 | PRIME 2 crossfader died after an update | It was off in the old version, and the switch for it is gone | Mix on the channel faders tonight | Later, go back to 2.0, 2.0.1 or 2.0.2, turn X Fader on, then update | ct2-a805393 |
| ct2-cutlag | DDJ-FLX4, DDJ-FLX10 or Rane FOUR crossfader opens too early or too late | Cut lag setting | DDJ, rekordbox Preferences, Cut Lag | Rane FOUR, SHIFT + HW / SW FX, then CROSSFADER | ct2-ddj-flx4 ct2-ddj-flx10 ct2-rane-four |
| ct2-one2dead | Rane ONE MKII crossfader has a dead patch at the end | It needs calibration | Mix on the channel faders tonight | On a Mac, with Serato closed, Rane control panel, Calibrate Crossfader | ct2-one2-xf |
| ct2-scratchcal | Numark Scratch crossfader leaks or drops out | Calibration, and it means opening the mixer | Mix on the channel faders | A repairer, or on the bench with the power out | ct2-a801521 |
| ct2-autostart | A deck starts by itself when a fader moves. DDJ-FLX4, DDJ-REV1 or PRIME 4 | Fader Start is on. On the two DDJ it needs SHIFT held | DDJ, off in Utilities mode. FLX4, HOT CUE dark. REV1, left pad 3 lit | PRIME 4, Fader Start switches on the front. They follow the crossfader | ct2-ddj-flx4 ct2-ddj-rev1 ct2-prime54 |
| ct2-takeover | Fader or pitch slider does nothing at first | Soft takeover. The app waits until the slider meets its own value | Move the slider the whole way, slowly | - | ct2-a830067 |
| ct2-recall | Levels and pitch are odd after a replug. NS6II | It goes back to the software's old positions | Check pitch and effects before you play | - | ct2-ns6ii |
| ct2-knobdrift | Screen knob moves alone or does not match. Traktor Kontrol | Calibration | Use another control | Traktor Preferences, your model, Calibration, Recalibrate. Not every model can | ct2-ni-fader ct2-ni-s4cal |
| ct2-crackle | Channel fader crackles or sticks | Dust and dirt | Move it as little as you can | Clean it another day, power out. See the details | ct2-a866779 |
| ct2-padlock | Denon DJ pads and pad mode buttons are dark and dead | Pad Lock is on | Profile, Safety, Pad Lock off | - | ct2-prime54 |
| ct2-loadlock | Will not load onto a playing deck. Denon DJ | Lock Playing Deck is on | Pause the deck, then load | Profile, Safety, Lock Playing Deck off | ct2-prime54 |
| ct2-layer | Buttons work the wrong deck | The other layer is chosen | Press Layer on an NS4 FX, or Deck 3 and Deck 4 on a PRIME 4 | - | ct2-ns4fx ct2-prime54 |
| ct2-lcport | PRIME 4 Deck buttons do nothing | An LC6000 is in rear USB 3 or 4. That turns them off | Use the LC6000 for decks 3 and 4 | Unplug it to get the buttons back | ct2-prime54 |
| ct2-debounce | Rane FOUR buttons do not respond as they should | Known fault, fixed in firmware 1.8 | Press again and watch the screen | Update before the next gig. It resets all settings | ct2-a867735 ct2-four-fw |
| ct2-midimode | rekordbox or Serato DJ Pro runs, the controller works like a plain MIDI box | It is set to general MIDI | DDJ-FLX6-GT, Utilities mode, left BEAT JUMP button dark | DDJ-REV7 with Serato DJ Pro, MIDI MODE to AUTO | ct2-flx6 ct2-ddj-rev7 ct2-ddj-xp2 |
| ct2-fx1 | First effect button on a Traktor Kontrol is dead | The effect unit is in Group mode | Click the FX unit's number and choose Single | - | sw2-n467 |

[[TABLE:ct2-demo|Lights, screens and demo mode]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| ct2-lightshow | Lights run a show by themselves. DDJ-FLX4 or DDJ-FLX10 | Demo mode. It starts after 10 minutes untouched unless changed | Touch any control | Turn it off in the settings | ct2-ddj-flx4 ct2-ddj-flx10 |
| ct2-numdemo | Mixtrack Platinum lights run by themselves | Demo mode. 30 seconds on USB with no app open | Open Serato DJ | - | ct2-numark-plat |
| ct2-hercdemo | Hercules Inpulse 300 MK2 only runs a light show | It is on a USB power supply, not a computer | Plug it into the computer | - | ct2-h500d |
| ct2-ns7demo | NS7II platters and lights move at power on | Demo mode. Right SYNC and CUE were held | Turn it off and on with nothing pressed | - | ct2-a835552 |
| ct2-mixdemo | Numark MIXDECK screen says PWR ON DEMO | Demo at power on is set | Turn it off with PROG and PARAMETER, on both decks. See the details | - | ct2-mixdeck |
| ct2-oled | Rane FOUR small screens turn inside out | They invert after 2 minutes idle to protect the screen. Normal | Touch a control | - | ct2-rane-four-faq |
| ct2-coldlcd | DDJ-FLX10 display is dark for a while in a cold room | Cold | Give it time to warm up | - | ct2-ddj-flx10 |
| ct2-s4blank | Kontrol S4 MK3 displays are blank on Windows 10 | The display driver did not install | Use the laptop screen for now | Device Manager, Other devices, Traktor Kontrol S4 Mk3 BD, Update driver | sw2-n432 |
| ct2-s4flicker | Traktor Kontrol displays flicker on Windows, or the laptop waveform stutters | Traktor 3.9 on some AMD graphics | Mix by ear | Update to Traktor 3.10.1 or later in Native Access | sw2-n406 |
| ct2-waveover | Some Rane screens show no track overview | Bug in Serato DJ Pro 3.2.0 and 3.2.1 | Watch the laptop | Update to 3.2.2 or later | ct2-a859838 |
| ct2-triangle | Warning triangle flashes on a Kontrol S4, S2 or Z2 | Computer load, laptop on battery, or main or headphone volume near zero | Plug the laptop in and check MAIN and VOL | Raise the buffer in Audio Setup | sw2-n491 |

[[TABLE:ct2-modes|Laptop and standalone modes, firmware, drivers]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| ct2-export | DDJ-FLX10 cannot control rekordbox | rekordbox is in EXPORT mode | Switch it to PERFORMANCE | - | ct2-ddj-flx10 |
| ct2-practice | Serato is open with the controller plugged in, but shows no decks for it | Serato does not see it. DJ Lite shows Practice mode, DJ Pro the offline player | Check the USB cable | Update Serato | ct2-ddj-flx4 ct2-ddj-flx10 |
| ct2-compmode | All-in-one is plugged into the laptop and nothing happens. Mixstream Pro Go | It is not in Computer Mode | Swipe down, SOURCE, Computer Mode | Windows needs its driver first | ct2-a839982 |
| ct2-s4standalone | Kontrol S4 MK3 stops mixing outside gear once a laptop is on it | It cannot be a standalone mixer and a Traktor controller at once | Take the laptop off | Or play the outside gear as Live Input in Traktor | sw2-n431 |
| ct2-fwstuck | PRIME 4 ignores the update from the computer | It reads an update file on a stick first | Take out every stick, then restart update mode | Do not power it off while it says Updating | ct2-prime4-fw |
| ct2-ns7fw | NS7II died in the middle of an update | The update did not finish | Use another controller tonight | There is a recovery start. See the details | ct2-a835547 |
| ct2-rane-win | Rane driver will not finish installing on Windows | Old Microsoft Visual C++ packages in the way | Use another laptop tonight | Remove them, then run the installer again. See the details | ct2-a858209 ct2-a858210 |

[[TABLE:ct2-fx|Effects boxes]]

A dead or quiet RMX in a send and return loop is covered in [the mixer chapter](/mixer-button/#mx-rmx).

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| ct2-ig-usb | RMX-IGNITE passes no sound on its analog plugs | The mixer is also on its USB port for MULTI I/O. That turns the plugs off | Use one or the other. Unplug that USB cable | - | ct2-rmx-ignite |
| ct2-ig-dark | RMX-IGNITE went to sleep and AUTO (WAKE UP) is lit | 20 minutes with no sound and no PRO DJ LINK connection | Press AUTO (WAKE UP) | Set POWER MANAGEMENT to OFF | ct2-rmx-ignite |
| ct2-ig-nofx | RMX-IGNITE levers and isolators do nothing | Its FX SOURCE buttons are off | Light INPUT and SMPLR | Check the knobs and levers are not at rest | ct2-rmx-ignite |
| ct2-ig-loop | A sample will not stop on an RMX-IGNITE | It is set to loop, or roll is held | Press the pad again | Press HOLD/MUTE | ct2-rmx-ignite |
| ct2-ig-long | RMX-IGNITE will not load a sound | It is longer than 16 seconds | Use a shorter one | - | ct2-rmx-ignite |
| ct2-ig-clip | RMX-IGNITE distorts | Too much level, or the CONNECTION switch is wrong | CLIP INPUT on screen, turn the source down | CLIP OUTPUT on screen, back the effect off | ct2-rmx-ignite |
| ct2-rmx-lvl | RMX-1000 is distorted, or much too loud or quiet | The rear CONNECTION switch does not match the wiring | SEND/RETURN for a send loop or a player, MASTER for the main output | Set both level knobs to peak near 0 dB | ct2-rmx-1000 |
| ct2-rmx-bpm | RMX-1000 echoes are out of time | It cannot read the tempo | Tap it in with TAP | Set the input level near 0 dB so AUTO works | ct2-rmx-1000 |

[[TABLE:ct2-spk|Battery and wireless speakers: WAVE-EIGHT]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| ct2-w8-late | Sound arrives late from the speaker | It is on Bluetooth, which is not the low-delay link | Use the SonicLink transmitter | Use a cable | ct2-wave-eight |
| ct2-w8-aux | AUX is silent | SonicLink or Bluetooth is on. AUX waits | Turn the wireless off | LINE IN and MIC always play. Use one of those | ct2-wave-eight |
| ct2-w8-off | Speaker went off by itself | No signal or operation for about 20 minutes, or an empty battery | Turn it on again | Turn the POWER MANAGEMENT switch off | ct2-wave-eight |
| ct2-w8-pair | Pairing does not finish | It gives up after about 3 minutes. A slow blink means waiting, not pairing | Put both within 1 meter and start over. Double blink is pairing | Look for other 2.4 GHz gear nearby | ct2-wave-eight |
| ct2-w8-lock | Speaker answers nothing | It needs a reset | Hold Bluetooth and SonicLink for at least 5 seconds, then press Power | Pair everything again. The reset wipes paired devices | ct2-wave-eight |
| ct2-w8-red | LIMIT or the power light is red | Too much level coming in, or the limiter is working | Turn the source down | Turn the speaker down | ct2-wave-eight |

## Settings, standby and factory reset by model

Do these with no music playing. A factory reset puts every setting back to the maker's default, so whatever the last DJ set up is gone. None of these manuals says it erases music on a stick or a laptop.

[[TABLE:ct2-settings|Where the settings are]]

| id | Model | Open the settings | Demo mode | Standby | Factory reset | Source |
|---|---|---|---|---|---|---|
| ct2-r-flx4 | DDJ-FLX4 | App closed, USB out. Hold left SHIFT + PLAY/PAUSE and plug it in | Left pad 1 lit is off | Not listed | Not listed | ct2-ddj-flx4 |
| ct2-r-flx6 | DDJ-FLX6-GT | App closed, USB out. Hold left SHIFT + PLAY/PAUSE and plug it in. PAD FX lit is mic to booth on | Left pad 1 lit is off | Not listed | Not listed | ct2-flx6 |
| ct2-r-grv6 | DDJ-GRV6 | Hold left SHIFT + PLAY/PAUSE and connect USB. Left pad 6 is mic to booth | Right pad 1 is off | After 20 minutes. Press right QUANTIZE | Not listed | ct2-ddj-grv6 |
| ct2-r-flx10 | DDJ-FLX10 | Hold BACK. With rekordbox connected, use its Preferences | DEMO/S.SAVER | After 4 hours. Press left QUANTIZE | FACTORY RESET in the menu | ct2-ddj-flx10 |
| ct2-r-rev1 | DDJ-REV1 | USB out. Hold left CUE + PLAY/PAUSE and plug it in | HOT CUE lit is on | Not listed | Not listed | ct2-ddj-rev1 |
| ct2-r-rev5 | DDJ-REV5 | Hold BACK. Not while rekordbox is connected, use its Preferences | DEMO | After 4 hours. Press left SLIP | FACTORY RESET in Utility mode | ct2-ddj-rev5 |
| ct2-r-rev7 | DDJ-REV7 | Hold BACK. MIC TO BOOTH is here | DEMO/S.SAVER | After 20 minutes. Press left SLIP | FACTORY RESET, reset | ct2-ddj-rev7 |
| ct2-r-xp2 | DDJ-XP2 | App closed. Hold both LOAD buttons and connect USB. Press the rotary selector to save, and wait until the PAD MODE lights stop flashing | Off from the factory. PAD MODE 1 changes it | Not listed | Not listed | ct2-ddj-xp2 |
| ct2-r-four | Rane FOUR | SHIFT + HW / SW FX. TO BOOTH is under MICROPHONE | - | - | FACTORY RESET, RESTORE. All device settings go back | ct2-rane-four |
| ct2-r-prime | Denon DJ PRIME, GO and SC LIVE | Settings on the touch screen. Send to Booth is under Mic on units with a booth output | - | Screen saver only. Off, 15, 30 or 60 minutes | About / Update, Factory Reset | ct2-prime54 |
| ct2-r-ignite | RMX-IGNITE | Hold BROWSE/UTILITY | - | After 20 minutes. Press AUTO | Hold AUTO while switching on, turn the encoder to YES and press it, then switch off | ct2-rmx-ignite |
| ct2-r-s11 | DJM-S11 | Touch the effect display for MENU, then the Utility menu | - | After 10 hours. Press SMOOTH ECHO ON | FACTORY RESET, OK | ct2-djm-s11 |

"Not listed" means the manual read for this page does not give one.

## Outputs, and what the controller unlocks

[[TABLE:ct2-outs|Sockets on the back]]

| id | Model | Main out | Booth out | Opens these apps while plugged in | Source |
|---|---|---|---|---|---|
| ct2-o-flx4 | DDJ-FLX4 | RCA | None | rekordbox Performance mode, Serato DJ Lite | ct2-ddj-flx4 |
| ct2-o-flx6 | DDJ-FLX6-GT | RCA | RCA | rekordbox Performance mode, Serato DJ Pro | ct2-flx6 |
| ct2-o-grv6 | DDJ-GRV6 | 1/4 inch TRS and RCA | RCA | rekordbox Performance mode, Serato DJ Pro | ct2-ddj-grv6 |
| ct2-o-flx10 | DDJ-FLX10 | XLR and RCA | 1/4 inch TRS | rekordbox Performance mode, Serato DJ Pro | ct2-ddj-flx10 |
| ct2-o-rev1 | DDJ-REV1 | RCA | None | Serato DJ Lite | ct2-ddj-rev1 |
| ct2-o-rev7 | DDJ-REV7 | XLR and RCA | 1/4 inch TRS | See the maker's page | ct2-ddj-rev7 |
| ct2-o-one | Rane ONE | See the maker's page | See the maker's page | Serato DJ Pro | ct2-rane-one-faq |
| ct2-o-one2 | Rane ONE MKII | XLR | XLR | See the maker's page | ct2-one2-man |
| ct2-o-four | Rane FOUR | XLR and RCA | 1/4 inch TRS | See the maker's page | ct2-rane-four |
| ct2-o-sysone | Rane SYSTEM ONE | XLR and RCA | 1/4 inch TRS | Plays without a laptop | ct2-sysone |
| ct2-o-prime4 | PRIME 4 and 4+ | XLR and RCA. Zone out is XLR | XLR | Plays without a laptop | ct2-prime54 |
| ct2-o-ns6 | Numark NS6II | XLR and RCA | RCA | Not listed | ct2-ns6ii |
| ct2-o-ns4 | Numark NS4 FX | XLR | RCA | Not listed | ct2-ns4fx |
| ct2-o-herc | Hercules Inpulse 300 MK2 | RCA | None listed | Serato DJ Lite, DJUCED | ct2-h500d |

RCA outputs are unbalanced. Denon DJ and Rane both label the XLR pair as the balanced one.[^ct2-prime54][^ct2-sysone] For a long run to the speakers, use the XLR pair if the unit has one.
