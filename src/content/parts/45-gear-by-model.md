## Mixers, decks and turntables by model

Find the name printed on the unit. Each row is a switch or a setting on that model that makes working gear look broken. Settings and menus are as the makers' manuals give them, as of December 2026.

Something wrong and the model is not here? Start with [the master knob](/master-knob/) or [no sound](/no-sound/). Controllers have [their own chapter](/controllers/).

## Allen & Heath Xone

[[TABLE:mdl-ah|Xone mixers]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| mdl-96-ab | Xone:96: channel A or B is silent, or plays something else | Those two channels share USB 1, a mic, a return and USB 2 | Turn the channel's input selector to the source you want | On channels 1 to 4 the choices are USB 1, PHONO, LINE and USB 2 | mdl-x96 |
| mdl-96-cue | Xone:96: pressing one cue turns off the other | Auto-cue is on. It is the factory setting | To change it, hold a filter type switch on both filters for 3 seconds. When MIDI 1 and MIDI 2 blink fast, press any channel CUE | You have about 3 seconds to press it, then the mixer drops out of the setting | mdl-x96 |
| mdl-96-booth | Xone:96: the booth is silent and the room is loud | Booth MUTE is on. It lights red | Press MUTE in the booth section, with the booth level down | Turn the booth level up | mdl-x96 |
| mdl-96-mic | Xone:96: the mic is in the room and not in the booth | Mics A and B do not go to the booth as it leaves the factory | It is made that way. Nothing is broken | - | mdl-x96 |
| mdl-96-dvs | Xone:96: timecode reaches the laptop thin and quiet, or loud and distorted | The USB LINE / PHONO switch on the back, one for each of channels 1 to 4 | Set it to PHONO for a turntable and LINE for a player | - | mdl-x96 |
| mdl-92-in | Xone:92: one channel is silent, thin or badly distorted | The PHONO / LINE button. Up is phono with a green light, down is line with a red light | Fader down, then press the button | The other button swaps mic and return the same way | mdl-x92 |
| mdl-92-mic | Xone:92 LE: the mic is in the room and not in the booth or the recording | The clean feed is off for that mic. That is the factory setting, to avoid feedback | Turn on that mic's clean feed switch on the back | One switch does both. The booth and the recording come together | mdl-x92 |
| mdl-92-duck | Xone:92: the music drops when somebody touches the mic switch | The switch has three places. Up ducks the four music channels while it is held | Let go of it. Down is mic on, the middle is off | - | mdl-x92 |
| mdl-92-xf | Xone:92: the crossfader does nothing on one channel | That channel's crossfader switch is in the middle | Set it to X or Y | - | mdl-x92 |
| mdl-92-filter | Xone:92: the crossfader sweeps the filter | VCF TO X-FADER is pressed | Press it again | - | mdl-x92 |
| mdl-92-link | Xone:92: the knob for filter 2 does nothing | VCF LINK is on, so filter 2 follows the knob of filter 1 | Press VCF LINK to split them | - | mdl-x92 |
| mdl-db4-sil | Xone:DB4: headphones are silent until you press a cue | Auto-mute is on | Press a cue | Press MENU, go to HP SETUP, set Auto-mute to Off | mdl-db4 |
| mdl-db4-mic | Xone:DB4: channel 1 plays the mic, not the deck | The mic's MIX / CH1 switch is on CH1. On version 2 firmware it takes over analog input 1 on every channel | Look for the lit MIC light and move the switch | - | mdl-db4 |
| mdl-db4-riaa | Xone:DB4: a line source on channel 1 or 4 is badly distorted and its clip lights stay on | SOFT RIAA is on for that input. It is for turntables | Press MENU, go to SOFT RIAA, set it to Off | - | mdl-db4 |
| mdl-db4-rot | Xone:DB4: the channel faders change the effect, not the volume | ROTARY SETUP has swapped the faders with the dry / wet knobs | Press MENU, go to ROTARY SETUP, set it to Linear | - | mdl-db4 |
| mdl-px5-bpm | Xone:PX5: the effects tempo jumps and tap does nothing | It is following MIDI clock from another box. The screen shows MIDI RX | Hold FX SELECT for the CONFIG menu and turn MIDI CLOCK RECEIVE off | Hold TAP for 3 seconds to go back to automatic | mdl-px5 |
| mdl-43c-usb | Xone:43C: the laptop plays and the channel is silent | The channel's three-way switch is on phono or line | Set it to USB | For timecode, set the rear Line / Phono switch to match the deck | mdl-x43c |
| mdl-4d-sc | Xone:4D: a deck in line A or line B is silent | The SC switch is on. It puts the sound card on that channel instead | Turn the channel's SC switch off | - | mdl-x4d |

The meters on the Xone:96 and the PX5 change to the cued channel when you press a cue. They go back to the mix when the cue is off.[^mdl-x96][^mdl-px5] The Xone:92 rows come from the Limited Edition manual. Some Xone:4D settings are links inside the case. That is a job for an approved service center.[^mdl-x4d]

## Pioneer DJ and AlphaTheta mixers

[[TABLE:mdl-pdj|DJM and euphonia]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| mdl-9n2-src | DJM-900NXS2: a channel is silent | The input selector. A and B are the two USB ports, and RETURN AUX only works when the return type is AUX | Turn it to DIGITAL, LINE or PHONO for a player or turntable | For a laptop, pick the letter of the port it is plugged into | mdl-900n2 |
| mdl-9n2-lock | DJM-900NXS2: a menu line has a lock on it and will not change | LOCK is on. That is the factory setting | Set LOCK to OFF in the same menu, then change it | It locks again when you close the screen | mdl-900n2 |
| mdl-9n2-iso | DJM-900NXS2: an EQ knob at zero leaves a little of the sound | The EQ CURVE switch is on EQ. That stops at -26 dB | Set it to ISOLATOR | - | mdl-900n2 |
| mdl-9n2-freq | DJM-900NXS2: the beat effect is on and you cannot hear it | All three FX FREQUENCY buttons are off | Press LOW, MID and HI so they light | - | mdl-900n2 |
| mdl-9n2-ret | DJM-900NXS2: the effects box on the send is silent | The SEND/RETURN selector is on the other connection | Set it to 1/4" for a box on jacks, or USB for an app | - | mdl-900n2 |
| mdl-9n-start | DJM-900NXS: moving a fader starts a deck | Fader start is on. It is off from the factory | Hold ON/OFF (UTILITY) for over a second, then turn FADER START off | - | mdl-900n |
| mdl-9n-off | DJM-900NXS: it went to sleep with quiet music playing | Auto standby. It waits 4 hours, and it does not count sound under -10 dB | Press LFO FORM (WAKE UP) | Turn it off in CLUB SETUP: switch on with ON/OFF (UTILITY) held | mdl-900n |
| mdl-a9-phan | DJM-A9: a condenser mic is dead and the phantom button does not light | Phantom power is locked. That is the factory setting | Mic off. In UTILITY set MIC PHANTOM LOCK to UNLOCKED, then hold the phantom button | Check that the mic is on MIC 1, on the XLR | djma9-man |
| mdl-a9-pin | DJM-A9, V10 or euphonia: a small metal plug is in the phono socket | It is a short-circuit pin plug. It keeps noise out of an unused phono input | Take it out to plug a turntable in | Put it back afterwards, and keep it away from children | djma9-man djmv10b mdl-euph |
| mdl-a9-mute | DJM-A9 or euphonia: the booth goes silent when the mic is on | BOOTH, MUTE WHEN MIC ON is set to ON | Set it to OFF | Turn the mic off to bring the booth back now | djma9-man mdl-euph |
| mdl-450-util | DJM-450: you cannot find the menu | It only opens as the mixer switches on | Mixer off. Hold ON/OFF for SEND/RETURN and press POWER | MASTER ATT, AUTO STANDBY and FACTORY RESET are inside | mdl-450 |
| mdl-250-util | DJM-250MK2: you cannot find the menu | It only opens as the mixer switches on, and the channel lights are the display | Mixer off. Hold FILTER and press the power switch | A light flashes on channel 1 for the item, and on channel 2 for its value | djm250-man |
| mdl-s9-rev | DJM-S9: a fader works backwards | A REVERSE switch is on. There is one for each channel fader and one for the crossfader | Move the REVERSE switch | - | mdl-s9 |
| mdl-s9-att | DJM-S9: the room is far too quiet for what the meters show | The MASTER ATT. switch on the back is at -6 or -12 dB | Ask who set it. It may be there for the speakers | Master down, then move it to 0 dB | mdl-s9 |
| mdl-s7-bt | DJM-S7: a phone plays over the whole mix and no fader stops it | Bluetooth goes to the master by default | Turn down the Bluetooth level | Set BLUETOOTH INPUT to CH1 or CH2 in the menu. Hold PANEL (UTILITY) for over a second | mdl-s7 |
| mdl-s5-usb | DJM-S5: the laptop does not see the mixer | There are two USB sockets, and one of them only takes power | Move the laptop to the socket marked for PC/Mac | Feed the other socket from a power supply, with no hub | mdl-s5 |
| mdl-s5-off | DJM-S5: it switches off or will not start | It runs from USB, and the port does not give enough | Unplug other things from the laptop, or use another port | Connect a power supply to the power socket | mdl-s5 |
| mdl-s11-lock | DJM-S11: the MIC and MIXER menus do not change | SETTINGS LOCK is on. That is the factory setting | Set SETTINGS LOCK to UNLOCK | - | ct2-djm-s11 |
| mdl-eu-knob | euphonia: turning the MASTER LEVEL does not change the recording | From the factory, REC OUT is taken before that knob | Set the level on the recorder | REC OUT SOURCE in UTILITY can be set to MASTER, which follows the knob | mdl-euph |
| mdl-eu-iso | euphonia: the isolator lifts the bass far more than expected | The BOOST LEVEL switch is on +12 | Set it to 0 or +6 | - | mdl-euph |
| mdl-eu-send | euphonia: the SEND buttons do nothing | The SEND FX selector is on HPF | Turn it to another effect | - | mdl-euph |

[Mixer power, lock and saved settings](/mixer-button/#nd-mx-lock) covers the lock, and [factory reset by mixer](/mixer-button/#nd-rm-a9) covers the DJM-A9, V10, V5, 750MK2 and 250MK2.

## Rane and Denon DJ mixers

[[TABLE:mdl-rd|Rane and Denon DJ]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| mdl-sev-src | Rane SEVENTY: a deck is silent | The Deck Source switch. The choices are USB A, USB B, PH/CD and Aux | Set it to where the sound comes from | On PH/CD, check the PH/CD switch on the back as well | mdl-sev |
| mdl-sev-pads | Rane SEVENTY: pads do nothing and the deck still plays | The deck controls only talk to the laptop on USB A or B | Set Deck Source to the laptop's port | - | mdl-sev |
| mdl-sev-stick | Rane SEVENTY or SEVENTY-TWO: a USB stick is in the back of the mixer | Those ports are for TWELVE decks and controllers. Switching Deck Source cuts the stick off and can damage what is on it | Stop using the stick, then take it out | Play the files from the laptop | mdl-sev mdl-72 |
| mdl-sev-duck | Rane SEVENTY: the music drops each time the mic is used | Ducking is on. The Mic 1 button flashes | Hold Mic 1 On for 2 seconds | - | mdl-sev |
| mdl-sev-hpf | Rane SEVENTY: one deck is silent with the fader up and the meter down | Its filter is turned all the way to one side | Put the filter knob in the middle | - | mdl-sev |
| mdl-72-swap | Rane SEVENTY-TWO: the left fader works the right deck | Deck Swap is on | Move the Deck Swap switch | Check Fader Reverse too | mdl-72 |
| mdl-mp-cd | Rane MP2015: a channel is silent, or a CD player distorts | The switch on the back of the channel: PH, CD or S/PDIF | Set it to CD for a player | Put unused channels on CD | mdl-mp2015 |
| mdl-mp-sub | Rane MP2015: a channel vanished from the mix | SUB is on. The channel now goes through the Submix | Turn up the MIX knob in the Submix, or press SUB again | - | mdl-mp2015 |
| mdl-mp-iso | Rane MP2015: the isolator changes the room and not the headphones | It is made that way | Listen to the booth, not the headphones | - | mdl-mp2015 |
| mdl-18-lock | Denon X1800: the crossfader curve knob or the assign switches do nothing | Contour Lock or Through Position Lock is on in the settings | Turn them off in the settings menu | - | mdl-x1800 |
| mdl-18-start | Denon X1800 or X1850: a fader starts or stops a deck | X Fader Start or Channel Fader Start is on | Turn that switch off | - | mdl-x1800 mdl-x1850 |
| mdl-18-dvs | Denon X1800: timecode works on every channel except 1 | Broadcast Mode is on. It takes DVS away from channel 1 | Turn Broadcast Mode off | - | mdl-x1800 |
| mdl-18-usb | Denon X1800 or X1850: the laptop plays and the channel is silent | The input is not on USB, or it is on the other laptop | Set the input selector to USB, then check the USB 1/2 switch | For timecode, choose DVS and set that channel to Phono or Line in DVS Setup | mdl-x1800 mdl-x1850 |
| mdl-18-hp | Denon X1850: the mic is in the room and not in the booth or the recording | Booth Receive is off under the mic settings | Turn it on | - | mdl-x1850 |

## Rotary, boutique and older mixers

[[TABLE:mdl-bq|Rotary, boutique and older mixers]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| mdl-m1-ph | MODEL 1: a turntable is thin, or a player is badly distorted | The small red button on the back, under the ground post of that channel. Its cap glows red for phono | Channel down, then press it | MODEL 1 has them on channels 3, 4 and 5. MODEL 1.4 has them on 2 and 3 | mdl-model1 mdl-model14 |
| mdl-m1-dsub | MODEL 1: a channel ignores what is plugged into it | Its input switch is on DSUB | Press it back to LINE or PHONO | - | mdl-model1 |
| mdl-m1-drive | MODEL 1: one channel sounds distorted at any level | Drive is turned up. The knob's shaft turns red | Turn Drive all the way left | - | mdl-model1 |
| mdl-ms-hp | MasterSounds 4V: headphones play the room, not a channel | No cue is pressed. Then they get the master | Press a cue | - | mdl-ms4v |
| mdl-ms-ins | MasterSounds 4V: the whole mix changed or vanished at one button | INSERT ON was pressed, and the insert is empty or its box is off | Press INSERT ON again | - | mdl-ms4v |
| mdl-ms-riaa | MasterSounds 4V: a turntable is thin, or a player distorts | The LINE / RIAA button on that channel | Set RIAA for a turntable, LINE for a player | - | mdl-ms4v |
| mdl-co-ch1 | Condesa Carmen V: a turntable on channel 1 is silent or thin | Channel 1 is line only | Move it to channel 2, 3 or 4 and set that toggle to phono | - | mdl-condrev |
| mdl-ec-sub | Ecler WARM4: deep bass that is not on the record | The subharmonic synth is on. It makes 25 to 60 Hz from what you play | Turn it off, or turn down SUB on that channel | - | mdl-warm4 |
| mdl-ec-mono | Ecler WARM4: the booth is one-sided, or has no stereo | The booth PAN is off center, or MONO is pressed | Put PAN in the middle, release MONO | - | mdl-warm4 |
| mdl-nuo-midi | Ecler NUO4: channel 2 or 3 has no sound | Its selector is on MIDI. That is for controlling software | Turn it to the input you want | - | mdl-nuo4 |
| mdl-nuo-cut | Ecler NUO4: the CUT-IN knob makes the crossfader behave oddly | It is for the other type of crossfader | Turn it to OFF with the standard one | - | mdl-nuo4 |
| mdl-fs-booth | Formula Sound FF2.2: the booth output is not marked | It is the RCA pair marked record | Follow the cable from there | - | mdl-ff22 |
| mdl-fs-hid | Formula Sound FF2.2: the crossfader is dead, or the mic is missing in the booth | Switches under holes in the base turn the crossfader and the booth mic on and off | Call the technician. Do not remove any screws | - | mdl-ff22 |
| mdl-nm-ch4 | Numark M6 USB: mic 2 is silent | It shares channel 4 | Set the channel 4 selector to Mic | - | mdl-m6 |
| mdl-nm-rev | Numark SCRATCH: the crossfader works backwards | X-Fader Reverse is on | Switch it off | - | mdl-scratch |
| mdl-nm-in | Numark SCRATCH: a deck is silent | The Deck Input Selector is on the wrong side, PC or Line/Phono | Move it | On Line/Phono, check the Line/Phono switch on the back | mdl-scratch |
| mdl-re-setup | Reloop ELITE: you cannot find the setup menu | It opens as the mixer switches on | Mixer off. Hold Shift and Back, then switch on | The limiter, mono master and mic to booth are inside | mdl-elite |
| mdl-re-two | Reloop ELITE: the browse knob moves the other laptop's screen | It works one laptop at a time | Press Shift + Load 1 for USB A, Shift + Load 2 for USB B | - | mdl-elite |
| mdl-mx-mic | Mixars DUO: the mic is silent | The Mic/Aux switch is in the middle, which is off | Move it to Mic | - | mdl-mix |

## Players

[[TABLE:mdl-pl|CDJ, XDJ and SC players]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| mdl-2k-lock | CDJ-2000NXS2, 900NXS or XDJ-700: you cannot load a track while one plays | The load lock is set to LOCK | Pause, then load | Set it to UNLOCK in UTILITY. Hold MENU for over a second | mdl-2000n2 mdl-c900n mdl-xdj7 |
| mdl-3k-lock | CDJ-3000: you cannot load a track while one plays | LOAD LOCK is set to LOCK. It is UNLOCK from the factory | Pause, then load | UTILITY, DJ SETTING, LOAD LOCK, UNLOCK | cdj3k-man |
| mdl-3x-lock | CDJ-3000X: you cannot take a track out, or load one, while it plays | Eject Lock and Load Lock are two settings | Pause first | Set the one you need to Unlock in the Utility settings | cdj3x |
| mdl-2k-lost | CDJ-2000NXS2, 900NXS or XDJ-700: settings you changed have gone after a restart | It was switched off too soon after the change | Change it again | Wait 10 seconds before you switch off | mdl-2000n2 mdl-c900n mdl-xdj7 |
| mdl-2k-num | CDJ-2000NXS2 or CDJ-3000: the player number will not change | A stick, card or disc is in it | Take the media out, then change it | - | mdl-2000n2 cdj3k-man |
| mdl-2k-full | CDJ-2000NXS2: a cue or loop will not store on a disc track | It is full. The limit is 10 points on one track and 100 on one disc | Delete one you do not need | - | mdl-2000n2 |
| mdl-2k-frz | CDJ-2000NXS2 or CDJ-900NXS: frozen | It has locked up | Switch it off. Wait a minute, and until any disc has stopped, then switch it on | - | mdl-2000n2 mdl-c900n |
| mdl-3k-single | CDJ-3000 or 3000X: the music stops at the end of a track | PLAY MODE is on SINGLE. That is the factory setting | Load the next track | CONTINUE loads the next one by itself | cdj3k-man cdj3x |
| mdl-850-rev | CDJ-850: the track plays backwards | DIRECTION REV is on | Press it again | - | mdl-c850 |
| mdl-850-usb | CDJ-850: a USB drive is not read | It draws more than 500 mA | Use a plain stick | - | mdl-c850 |
| mdl-400-code | CDJ-400: an E- code on the screen | E-72 01 is a cracked disc. E-83 01 is a dirty one. E-91 01 is a mechanical time-out | Clean the disc, or play another one | On E-91 01, dust or something else is in the disc slot | mdl-c400 |
| mdl-sc-title | SC6000 or SC5000: a deck plays and its channel is silent | The Layer button has moved you to the other layer. Each layer has its own output | Press Layer to go back | Bring up the channel that has the other layer's cable | engine54 |
| mdl-sc-remote | SC6000 or SC5000: the deck starts when somebody moves the crossfader | A cable is in Remote Input | Pull that cable, or turn off fader start on the mixer | - | engine54 |

## All-in-ones

[[TABLE:mdl-aio|XDJ, OPUS, OMNIS, PRIME and Mixstream]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| mdl-rr-thru | XDJ-RR: the crossfader does nothing | The crossfader curve switch is on THRU | Move the switch to one of the curves | - | mdl-rr |
| mdl-rx2-src | XDJ-RX2: a deck plays and the channel is silent | The channel's source selector is on LINE or PHONO | Set it to DECK | - | mdl-rx2 |
| mdl-rx2-needle | XDJ-RX2 or XDJ-XZ: touching the waveform does nothing during play | NEEDLE LOCK is on LOCK, so it only works in pause | Pause, then touch it | Set NEEDLE LOCK to UNLOCK in UTILITY | mdl-rx2 mdl-xz |
| mdl-xz-eq | XDJ-XZ: the master EQ changes the booth too | MASTER EQUALIZER is set to MASTER AND BOOTH | Set it to MASTER OUT | Hold MENU for a second for UTILITY | mdl-xz |
| mdl-xz-ct | XDJ-XZ: timecode on channel 3 or 4 is too loud or too thin in the laptop | CONTROL TONE is set for the other kind of deck | Set it to PHONO for a turntable, LINE for a player | - | mdl-xz |
| mdl-an-xf | XDJ-AN or OMNIS-DUO: the crossfader does nothing | The crossfader curve is set to THRU | Change it in the mixer settings | - | xdjan-man omnis |
| mdl-an-mono | XDJ-AN: headphones have the cue in one ear and the mix in the other | Mono Split is on | Set headphones to Stereo in the mixer settings | - | xdjan-man |
| mdl-om-flat | OMNIS-DUO: the power button blinks red for 10 seconds and it will not start | The battery is too low | Connect the adapter and charge it for a while | A full charge takes about 3 hours | omnis |
| mdl-om-booth | OMNIS-DUO: the BOOTH level knob does nothing useful, or the booth plays the master | The second output can be booth or master | UTILITY, MIXER, Booth/Master 2 Setting, Booth | - | omnis |
| mdl-om-bt | OMNIS-DUO or XDJ-AN: Bluetooth input will not turn on | Bluetooth output is on. Only one can be on at a time | Turn the output off, then the input on | - | omnis xdjan-man |
| mdl-op-zone | OPUS-QUAD: speakers on the ZONE sockets are silent | The zone is off, or its own knob is down | Press SHORTCUT, choose the channel in Zone Assign, then touch ON for Zone | Turn up the ZONE level knob | opus2 |
| mdl-op-mem | OPUS-QUAD: a turntable or player on channel 3 or 4 is silent after a restart | The input went back to deck 3 or 4. That is the factory setting | Pick LINE or PHONO again for that channel | Turn on Channel Input Select Memory, but not with PHONO chosen. Sound may come out very loud at switch-on | opus2 |
| mdl-op-loud | OPUS-QUAD: loud noise on channel 3 or 4 as it switches on | It remembered PHONO on that channel, and a line source is plugged in | Fader down. Set the selector to what is plugged in | Turn Channel Input Select Memory off | opus2 |
| mdl-op-usb | OPUS-QUAD: a recording on the laptop is very quiet | USB Output Level is -19 dB from the factory | Raise it to -15, -10 or -5 dB | - | opus2 |
| mdl-pr-mono | PRIME 4, PRIME 2 or PRIME GO: the sound has no left and right | The Stereo / Mono switch on the back is on Mono | Set it to Stereo | One PA box on a stick wants Mono. Leave it there | ct2-prime54 |
| mdl-pr-spk | SC LIVE 2 or 4: the built-in speakers are silent | The Speaker button mutes them | Press Speaker | Turn up the speaker level | ct2-prime54 |
| mdl-pr-booth | SC LIVE 4: turning the speakers down turns the booth down | One knob does both | Press Speaker to mute the built-in ones and leave the knob up | - | ct2-prime54 |
| mdl-mi-xf | Mixstream Pro: the crossfader does nothing | X Fader is off on the screen | Swipe down from the top of the screen for the Control Center, and turn X Fader on | - | mdl-mixst |
| mdl-mi-echo | Mixstream Pro: an echo comes in each time you close a fader | Fader Echo is on | Turn it off in the Control Center | - | mdl-mixst |
| mdl-mi-win | Mixstream Pro or Pro+: laptop sound is crunchy on Windows after an Engine update | It needs the newer Windows driver | Install the driver from the product page | A Mac needs no driver | mdl-mixwin |

## Turntables

General faults such as hum, skipping and swapped sides are in [turntables and timecode](/turntables-dvs/).

[[TABLE:mdl-tt|Technics, Reloop, Audio-Technica, Pioneer DJ and Stanton]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| mdl-mk7-blink | SL-1200/1210 MK7: 33 or 45 blinks and the platter does not turn | START-STOP was pressed with the platter off | Switch it off, fit the platter, switch it on | Still blinking: unplug it for 3 seconds. If it comes back, note which one blinks and call service | mdl-mk7 |
| mdl-mk7-rev | SL-1200/1210 MK7: reverse or 78 does not work | Both are off from the factory. Small switches under the platter turn them on | Power off and unplugged first. Set switch 3 for reverse, 4 for 78 | They are screwdriver switches, so do it before the night | mdl-mk7 |
| mdl-mk7-pitch | SL-1200/1210 MK7: the pitch fader does nothing | RESET is lit. It holds the exact speed | Press RESET so its light goes out | - | mdl-mk7 |
| mdl-mk7-range | SL-1200/1210 MK7: small moves of the pitch fader change the speed too much | The x2 range is on, so the fader covers 16% | Press the pitch range button so the light goes out. Then it covers 8% | - | mdl-mk7 |
| mdl-gr-slow | SL-1200GR: the platter starts slowly or stops slowly | Somebody lowered the torque or the brake. Each has two small buttons | Press H for torque or F for brake lightly. The lamp blinks the number it is set to. Press again while the lamp is lit to go up one | The factory settings are 3 for torque and 5 for brake, the highest of each | mdl-gr |
| mdl-mk2-light | SL-1200MK2: the needle light does not pop up | The switch was not pressed all the way | Press it fully down | - | mdl-mk2 |
| mdl-mk2-heavy | SL-1200MK2: the arm will not balance with a heavy cartridge | Over 10 g needs the extra weight | Fit the auxiliary weight on the back of the arm | - | mdl-mk2 |
| mdl-lp-quartz | AT-LP120XUSB or LP140XP: the pitch fader does nothing | The quartz lock is on. It holds the speed whatever the fader does | Press the quartz button | - | mdl-lp120x mdl-lp140 |
| mdl-lp-fast | AT-LP120XUSB or LP140XP: the record plays at the wrong speed | The speed button, or the pitch fader is off its middle click | Press 33 or 45 for the record. Both together is 78 | Press quartz to lock the speed | mdl-lp120x mdl-lp140 |
| mdl-lp-pre | AT-LP120XUSB: too quiet, or loud and distorted | The PHONO / LINE switch does not match the input it is plugged into | PHONO for a mixer's phono input, LINE for a line input | - | mdl-lp120x |
| mdl-lp-lp140 | AT-LP140XP: very quiet into a line input | It has no line output. It is phono only | Use the mixer's phono input | Without one, put a phono preamp in between | mdl-lp140 |
| mdl-rp-line | Reloop RP-7000 MK2: too quiet, or distorted | The Phono/Line switch does not match the input it is plugged into | Phono for a phono input, line for a line input | - | mdl-rp7 |
| mdl-rp-ch | Reloop RP-8000 MK2: the pads work a different deck | The deck number is set on the turntable | Hold the navigation knob for over 3 seconds, turn it, and press | It asks for the deck each time it switches on, says VirtualDJ | mdl-rp8h mdl-rp8mk2 |
| mdl-rp-play | Reloop RP-8000 MK2: pads change the pitch of the record | Platter Play mode is on | Press Shift + Reset | - | mdl-rp8h |
| mdl-cr-sleep | PLX-CRSS12: dead after a long break | Auto standby. It waits 4 hours | Press MOTOR OFF | Hold DECK (UTILITY) and set AUTO STANDBY to OFF | plxcrss |
| mdl-p5-line | PLX-500: no sound, or very little, from a mixer with no phono input | The PHONO/LINE switch is on PHONO | Set it to LINE and use the line input | - | plx500 |
| mdl-st-key | Stanton ST.150: key lock and the digital output do nothing | Both only work with the PHONO/LINE switch on LINE | Set PHONO/LINE to LINE and use the mixer's line input | - | mdl-st150b |
| mdl-st-motor | Stanton ST.150: power is on and the platter will not start | The motor has its own switch | Set MOTOR ON/OFF to on, then press START/STOP | - | mdl-st150b |
| mdl-st-pitch | Stanton ST.150: the pitch fader does nothing | PITCH ON/OFF is off | Press it | - | mdl-st150b |

The MK7 comes without a cartridge. The manual says you will not get enough volume or good sound from an amp with no phono input.[^mdl-mk7]

## Phase wireless timecode

[[TABLE:mdl-ph|Phase Essential]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| mdl-ph-anim | Remote's light keeps running up and down | It is calibrating, and it is being moved | Lay it flat on a platter that is not turning until the light is solid | Put it back in the dock, take it out and try again | mdl-ph-led mdl-ph-cal |
| mdl-ph-white | Remote is solid white | It is not linked to a receiver | Dock it. Hold A or B on the receiver for 3 seconds | - | mdl-ph-led mdl-ph-link |
| mdl-ph-pause | Remote and its button flash and the deck ignores it | Pause mode. A setup button was pressed once | Press that button again | - | mdl-ph-led |
| mdl-ph-low | The bottom of the light flashes red | Battery is low | Dock it | A full charge takes about 2 hours and lasts up to 10 | mdl-ph-led mdl-ph-batt |
| mdl-ph-blink | The light blinks red in the dock and never charges | The receiver is not getting enough power | Feed it from a 5 V wall charger, not from a mixer's USB port | In Phase Manager, reset that remote, pair it and charge it for 2 hours | mdl-ph-red |
| mdl-ph-dark | Receiver has no lights | Cable or power | Try another USB cable | Try a 5 V wall charger, then another computer | mdl-ph-recv |
| mdl-ph-drift1 | Cue points drift, or the track skips | It was moved while calibrating, or radio is being lost | Lay the remote still until its light is solid | Link it again. That picks new radio channels. Then move the receiver closer | mdl-ph-drift mdl-ph-gig |
| mdl-ph-fast | Serato: a deck runs away or stops following the remote | The USB link to the receiver dropped, and Serato changed mode | Dock both remotes, hold A and B to pair, then lay them still until the lights are solid. Go back to REL or WIR | Unplug the receiver and plug it straight into the laptop, not into a mixer or hub | mdl-ph-spin |
| mdl-ph-dot | The scope shows a dot or a tiny line | The mixer input is on PHONO, or the software is not set up | Set the input to LINE | - | mdl-ph-scope |
| mdl-ph-line | The scope shows a straight line, up or across | One RCA is missing | Swap the RCA cable | Plug in one side at a time to see which one is dead | mdl-ph-scope |
| mdl-ph-hid | The scope shows nothing and the deck works | It is on USB only. No sound signal is sent | Nothing to fix | - | mdl-ph-scope |
| mdl-ph-bulge | A remote rocks on a flat table, or its case is bulging | The battery is swollen | Stop using it and do not charge it | Send Phase a photo. They swap it | mdl-ph-swell |

## Cartridge numbers

Tracking force is the balance weight setting. Use the cartridge maker's number, not the turntable's.

[[TABLE:mdl-cart|Tracking force by cartridge]]

| id | Cartridge | Range | Set it to | Good to know | Source |
|---|---|---|---|---|---|
| mdl-c-mix | Ortofon Concorde MkII Mix | 2 to 4 g | 3 g | 18.5 g, no headshell to align | mdl-ortmk2 |
| mdl-c-dj | Ortofon Concorde MkII DJ | 3 to 5 g | 4 g | Round tip | mdl-ortmk2 |
| mdl-c-club | Ortofon Concorde MkII Club | 2 to 4 g | 3 g | Elliptical tip | mdl-ortmk2 |
| mdl-c-scr | Ortofon Concorde MkII Scratch | 3 to 5 g | 4 g | Louder: 10 mV against 6 mV for Mix and DJ | mdl-ortmk2 |
| mdl-c-dig | Ortofon Concorde MkII Digital | 3 to 5 g | 4 g | 10 mV | mdl-ortmk2 |
| mdl-c-m447 | Shure M44-7 | 1 to 3 g | 3 g | 9.5 mV, against 6.2 mV for the M44G | mdl-shure44 |
| mdl-c-m44g | Shure M44G | 0.75 to 1.5 g | 1.5 g | Far lighter than the M44-7 | mdl-shure44 |
| mdl-c-m35s | Shure M35S | 3 to 5 g | 4 g | - | mdl-shure44 |
| mdl-c-35x | Shure 35X | 1.5 to 3 g | 3 g | - | mdl-shure44 |
| mdl-c-m70 | Shure M70BX | 1.5 to 3 g | 3 g | Not for heavy scratching | mdl-shure44 |
| mdl-c-sc35 | Shure SC35C | 4 to 5 g | 4.5 g | - | mdl-shure44 |

Shure's standard DJ set-up is 3 g with anti-skate at 0.[^mdl-shure44] Technics says to match anti-skating to the tracking force, and to leave it at 3 for anything of 3 g or more.[^mdl-mk7] Too much force wears the record and the needle.[^mdl-shure44]

On the Technics MK7 the needle tip sits 52 mm from the end of the headshell.[^mdl-mk7]

## Standby and reset, by model

A factory reset wipes the settings listed. Write down the ones you need first. Do it with nothing playing and the amps off. For other models see [players and all-in-ones](/deck-acting-up/#nd-rs-3000) and [mixers](/mixer-button/#nd-rm-a9).

[[TABLE:mdl-reset|Standby and factory reset]]

| id | Model | Goes to sleep | Wake it with | Factory reset | What it wipes | Source |
|---|---|---|---|---|---|---|
| mdl-r-9n2 | DJM-900NXS2 | 10 hours | QUANTIZE | Hold QUANTIZE while pressing POWER. Choose YES with BEAT, press TAP, switch off | Every utility setting | mdl-900n2 |
| mdl-r-9n | DJM-900NXS | 4 hours | LFO FORM | In CLUB SETUP: Factory Reset, INITIAL, YES | Every setting | mdl-900n |
| mdl-r-450 | DJM-450 | 10 hours | TAP | FACTORY RESET in the utility menu | Every setting | mdl-450 |
| mdl-r-s9 | DJM-S9 | 10 hours | PANEL (UTILITY) | FACTORY RESET in the utility menu | Every setting | mdl-s9 |
| mdl-r-s7 | DJM-S7 | 20 minutes | PANEL (UTILITY) | FACTORY RESET in the utility menu | Every setting | mdl-s7 |
| mdl-r-eu | euphonia | 20 minutes | MASTER INSERT | Hold MASTER INSERT while switching on. Choose YES, press MASTER INSERT, switch off | Every setting | mdl-euph |
| mdl-r-sev | Rane SEVENTY | Not listed | - | Factory Reset in the main menu. Shift + Tap opens it | All settings | mdl-sev |
| mdl-r-72 | Rane SEVENTY-TWO | Not listed | - | Factory Reset at the end of the main menu | All settings | mdl-72 |
| mdl-r-18 | Denon X1800 and X1850 | Not listed | - | Factory Reset in the utility menu | All settings go to default | mdl-x1800 mdl-x1850 |
| mdl-r-db4 | Xone:DB4 | Not listed | - | Press MENU, go to MIXER RESET | All user options. SAVE SETUP puts most of them on a stick first | mdl-db4 |
| mdl-r-2k | CDJ-2000NXS2, CDJ-900NXS, XDJ-700 | 4 hours, with nothing loaded, linked or plugged in | Any control | Not listed | - | mdl-2000n2 mdl-c900n mdl-xdj7 |
| mdl-r-crss | PLX-CRSS12 | 4 hours | MOTOR OFF | FACTORY RESET, RESET in the utility settings | Every setting | plxcrss |
| mdl-r-an | XDJ-AN and OMNIS-DUO | 20 minutes | It switches off. Switch it on again | XDJ-AN: Restore Defaults. OMNIS-DUO: Default. Both in the utility menu | Every setting | xdjan-man omnis |

"Not listed" means the manual read for this page does not give one. Each manual lists what counts as idle.
