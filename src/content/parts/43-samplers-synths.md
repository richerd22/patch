## Samplers, drum machines and synths

Hardware boxes on a dark table next to the decks. Find your model, or start with the first tree. Laptop shows, loopers and stage keyboards also have rows in [live acts](/live-acts/).

[[TREE:smp-start|The box is on and nobody can hear it]]

| id | Ask | Yes | No | Source |
|---|---|---|---|---|
| smp-s1 | Does it make sound in its own headphones? | > smp-s2 The box is fine. Look at the way out | > smp-s4 Look at the box | smp-404dj smp-e2 |
| smp-s2 | Is the cable in the main output, and not in an assignable, cue or track output? | > smp-s3 Look at the mixer end | Move it to the main output. Some track outputs carry only what you send to them | smp-tr8ref smp-mpcman |
| smp-s3 | Does the mixer channel meter move? | The trouble is after the mixer channel. Look at the fader and the master | Set the channel to line, turn the volume up on the box, then swap the cable | smp-elotfaq smp-e2 |
| smp-s4 | Do the pads make sound with every MIDI and USB cable unplugged? | A cable was the cause. See [out of time](#smp-time) and [local off](#smp-local) | > smp-s5 Check mutes and level | smp-elotfaq smp-tr8ref |
| smp-s5 | Is a track or pad muted, or its level at zero? | Unmute it or turn it up | Save, then load a project that you know makes sound | smp-dtman smp-mpcman |

[[TABLE:smp-silent|No sound, or one part missing]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| smp-usbmain | Digitakt, Digitone or Syntakt goes silent at the main outputs when a computer is connected | INT TO MAIN is on AUTO or OFF. On AUTO the main output stops while the computer is streaming audio | Close Overbridge, or stop the computer using it as a sound card | Set INT TO MAIN to ON in the audio routing settings | smp-dtman smp-dnman smp-stman |
| smp-mute | Digitakt pattern runs but a track is silent | The track is muted | Press FUNC + BANK. Lit keys play, unlit keys are muted. Press the key to unmute | Check pattern mute as well: FUNC + BANK pressed twice | smp-dtman |
| smp-mute2 | Digitone or Syntakt track still silent after you unmuted it | There are two kinds of mute. One is for every pattern, the other is only for this one | FUNC + BANK opens global mute | FUNC + BANK pressed twice opens pattern mute | smp-dnman smp-stman |
| smp-local | TR-8S pads and patterns make no sound of their own | LocalSw is set to OFF or SURFACE | Set LocalSw to ON in the MIDI utility settings | - | smp-tr8ref |
| smp-local2 | MiniFreak, Nord Electro 6 or TORAIZ AS-1 keys do nothing but send MIDI | Local Control is off | Turn Local Control on | On the Nord, switching off and on also puts it back to on | smp-minif smp-ne6 smp-as1man |
| smp-assign | TR-8S instrument missing from the main mix | It is sent to an ASSIGNABLE OUT. Sounds sent there do not come out of MIX OUT | Set that instrument's output back to MIX | Or run a cable from that output to the mixer | smp-tr8ref |
| smp-mpcroute | MPC track plays on the meters but not from the main outputs | Its program is routed to another pair of outputs | In the Channel Mixer, set the program to Out 1,2 | Check the pad and track mutes. Red pads are muted | smp-mpcman |
| smp-mpcspk | MPC Live II speakers are silent | The speaker switch on the back is off, or the master volume is down | Set the switch to on | Turn up Master Vol. It sets the outputs, headphones and speakers together | smp-mpcman |
| smp-404dj1 | SP-404MKII in DJ mode: the sample plays and nothing comes out | The channel level is down | Turn up CTRL 1 for channel 1 or CTRL 2 for channel 2 | Press START/END until CTRL 3 is the crossfader, then bring it to your channel | smp-404dj |
| smp-404bank | SP-404MKII sample cuts off when you play one from another bank | Bank Mute is on | Turn Bank Mute off in the system settings | - | smp-404sys |
| smp-po | PO-133 is silent when you press the keys | It may be in write mode, or the volume is down | Press WRITE once | Volume: hold BPM and press a key from 1 to 16 | smp-po133 |
| smp-e2pad | Electribe trigger pads make no sound | The Keyboard button is off, or a motion sequence is changing the part | Turn the Keyboard button on | Turn the motion sequence off for that part | smp-e2 |
| smp-circr | Circuit Tracks: only one speaker plays | Only one of the two outputs is connected and it carries both sides only when the other is empty | Connect both L/Mono and R | With one cable, use L/Mono and leave R empty | smp-ctman |
| smp-movespk | Ableton Move speakers went silent | USB-C Audio is set to Main Out, which switches the speakers off | Set USB-C Audio back to Mic in the Setup menu | - | smp-move |
| smp-movusb | Live hears nothing from Move over USB | Live is not set to 44,100 Hz | Set Live's sample rate to 44,100 Hz | In Control Live mode only Move's input is sent, not its main mix | smp-move |
| smp-ctusb | No sound from Circuit Tracks over USB | Its USB port does not carry audio | Use the audio outputs | - | smp-ctman |
| smp-as1scr | TORAIZ AS-1 lights are on but the screen is blank | The screen saver has started | Press any button on the panel | Set Screen Saver to Off in the global settings | smp-as1man |

[[TABLE:smp-level|Too quiet, distorted, one side or humming]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| smp-trsmono | Elektron box sounds thin, hollow or nearly silent in one mixer channel | A stereo (TRS) cable went from a stereo output into one balanced mono input. The mixer plays left minus right | Use a splitter cable to two channels, left and right | Or use the two main outputs with two cables | smp-elotfaq |
| smp-trboost | TR-8S is far louder than the decks | The MIX OUT mode may be set to BOOST | Turn the mixer channel down, then set the mode to NORMAL | ASSIGN OUT has the same setting for each jack | smp-tr8ref |
| smp-mpcx | MPC X: one pair of outputs is very loud and the master does nothing | Outputs 3/4, 5/6 and 7/8 run at full level. Master volume does not touch them | Turn down the gain on the mixer channel | Send the program to Out 1,2 instead | smp-mpcman |
| smp-as1low | TORAIZ AS-1 is quiet or silent on one sound | The filters are closed, or the sound's own level is low | Open LPF CUTOFF and lower HPF CUTOFF | Play another program. If that is loud, it is the sound | smp-as1man |
| smp-tronemono | TR-8S or MC-101 with only one cable | Mono comes from the L/MONO jack | Put the cable in L/MONO | - | smp-tr8ref smp-mc101 |
| smp-nordone | Nord Electro 6: piano on one side and organ on the other | Output Routing is set to Main:L Organ:R | Set Output Routing to Stereo in the System menu | - | smp-ne6 |
| smp-eurohot | Modular is far too loud and distorts in the DJ mixer | Doepfer lists 10 volts peak to peak as typical for audio in its A-100. The EP-133 sampler puts out 1.4 volts RMS at most | Turn down the gain on the mixer channel | Turn the level down in the case, at its last module | smp-doet smp-133ts |
| smp-usbhum | Whine or buzz from an Octatrack starts when USB goes in | Noise from the computer comes in over USB | Use balanced cables to the mixer | Run the laptop on its battery. Never remove the safety ground | smp-otman |
| smp-opznoise | OP-Z whines while USB is connected | Noise that comes with USB charging | Hold SCREEN and press the right-most piano key. That turns charging off | A ground loop isolator | smp-opzhw |
| smp-mpcgnd | Turntable hums into an MPC | The turntable's ground wire is loose | Connect it to the grounding terminal on the MPC | Set the input switch to Phono for a turntable and Line for everything else | smp-mpcman |
| smp-phantom | OP-1 or OP-Z is about to go into a mic input | Phantom power on that input could destroy its ports | Turn 48 V phantom power off, or use a line input | - | smp-op1 smp-opz |

[[TABLE:smp-time|Out of time, or it will not start with the others]]

One box is the clock. Every other box listens. Check that first, then look for your model.

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| smp-404clk | SP-404MKII changes tempo by itself | MIDI Sync is on Auto, and it follows any clock coming in on MIDI or USB | Set MIDI Sync to Internal | Or set it to MIDI or USB so it listens to one of them | smp-404sys |
| smp-404late | SP-404MKII is in time but always a little early | Its MIDI timing does not match your other box | Raise SYNC Delay, from 0 up to 20 ms | - | smp-404sys |
| smp-404bend | Boxes synced to the SP-404MKII do not follow when you bend the tempo in DJ mode | Bend SYNC is off, so it sends a fixed clock | Set Bend SYNC(DJ) to ON | - | smp-404sys |
| smp-trtemp | TR-8S tempo knob does nothing | TempoSync is following an outside clock. On AUTO, USB wins over MIDI | Set TempoSync to INT | Unplug USB and MIDI to prove it | smp-tr8ref |
| smp-trnudge | TR-8S has the right tempo but runs early or late next to the deck | The start did not line up | Nudge it: SHIFT + COPY for earlier, SHIFT + UTILITY for later | - | smp-tr8ref |
| smp-dtclk | Digitakt ignores the clock from another box | CLOCK RECEIVE is off, or the wrong port is selected | Turn on CLOCK RECEIVE in MIDI CONFIG | In PORT CONFIG, set INPUT FROM to the port you use | smp-dtman |
| smp-dttrans | Digitakt follows the tempo but does not start | TRANSPORT RECEIVE is off | Turn on TRANSPORT RECEIVE | - | smp-dtman |
| smp-dtdin | Nothing arrives from the Digitakt's MIDI OUT | OUT PORT is set to DIN 24 or DIN 48. Then it sends old-style sync and no MIDI | Set the out port to MIDI in PORT CONFIG | Check OUTPUT TO is set to MIDI, not only USB | smp-dtman |
| smp-otwait | Octatrack MKII waits after you press start on the other box | It received a start and is waiting for MIDI clock. It waits 16 seconds | Check that the other box sends clock as well as start | With only TRANSPORT RECEIVE on, it starts right away on its own tempo | smp-otman |
| smp-mpcin | MPC or Force will not follow another box | Receive is off | In Preferences, MIDI / Sync, set Receive to MIDI Clock | Check the port is listed under Input Ports | smp-mpcman smp-force |
| smp-mpcout | Gear connected to an MPC or Force does not follow it | The clock is not switched on for that port | Set Send to MIDI Clock | Turn on Sync next to the output port you use | smp-mpcman smp-force |
| smp-mpcrec | MPC or Force will not record audio while it follows another box | Audio recording is off while it receives MIDI Clock | Use MIDI Time Code if the other box can send it | Or let the MPC send the clock | smp-mpc3 smp-force |
| smp-maslink | Maschine+ will not let you pick Receive Clock | Ableton Link is active and takes priority | Turn Link off, then set MIDI Sync to Receive Clock | It can still send clock while Link is on | smp-niman |
| smp-maslate | Boxes synced to Maschine+ run late | The clock is delayed on the way | Raise Clock Offset in the MIDI settings. It sends the clock ahead of time | - | smp-niman |
| smp-ctsyn | Circuit Tracks shows SYN and stops | Its outside clock was lost, or is outside 30 to 300 BPM | Press Play. It goes back to the tempo saved in the project | Turn MIDI Clock Rx off in Setup View if it should lead | smp-ctman |
| smp-volcaclk | Volca runs at the wrong speed or stands still with a cable in SYNC IN | A cable in SYNC IN switches the internal clock off. It moves only on pulses | Pull the SYNC IN cable | - | smp-vsam2 |
| smp-volcahalf | Volca sample 2 runs at half or double speed on sync | One box works on one pulse per step and the other on one every two steps | Change step 8 in the global settings: hold FUNC while you switch on, press step 8, then REC | - | smp-vsam2 |
| smp-volcapol | Volca feels late or wrong on analog sync | The polarity is set the wrong way | Change Sync In polarity between Rise and Fall in the global settings | - | smp-vsam2 smp-vfm2 |
| smp-koclk | EP-133 K.O. II ignores MIDI clock | MIDI clock is off when it ships | Press SHIFT + ERASE for system settings, then 101 and ENTER. That is clock in | 102 is clock out. 100 is off | smp-133sys |
| smp-kosync | EP-133 runs at double or half speed on a sync cable | The two ends use different pulse rates. It ships on 1/16 | Set sync in to 1/8, 1/16 or 24 ppqn to match the other box | A Pocket Operator needs 1/8 | smp-133sys smp-133how |
| smp-kodin | EP-133 will not sync an old drum machine with a MIDI cable | Its Sync24 comes from the sync jack. A MIDI cable will not work | Use a 3.5 mm to DIN sync cable | Set sync to 24 ppqn | smp-133hw smp-133sys |
| smp-opzclk | OP-Z ignores MIDI clock | Clock in is off when it ships | Hold TEMPO and SCREEN together and press key 4 | Four green track lights blink when it is following | smp-opztp smp-opzmd |
| smp-op1clk | OP-1 will not follow or send clock | It is in free mode, which does neither | Open tempo and turn the green knob to sync to follow, or beat match to lead | It uses MIDI over USB | smp-op1tp |
| smp-sp16clk | TORAIZ SP-16 ignores the decks | SYNC is not set to PRO DJ LINK | SHIFT + HOME for UTILITY, then set SYNC to PRO DJ LINK | Check the network cable at both ends | smp-sp16 |
| smp-as1seq | TORAIZ AS-1 sequencer or arpeggiator will not run | It is waiting for a MIDI clock | Set MIDI Clock Mode to Master or Off | If it should follow, check MIDI Clock Cable is set to the port you use | smp-as1man |
| smp-e2clk | Electribe ignores its own tempo knob | CLOCK MODE is Auto or an outside source | Set CLOCK MODE to Internal in the global menu, then press Write to keep it | Pull the Sync In cable | smp-e2 |
| smp-rcclk | Boss RC-505mkII tempo will not change | MIDI clock is coming in on MIDI IN or USB | Set SYNC CLOCK to INTERNAL | Turn on TEMPO SYNC for the track, or the loop keeps its old speed | la-rc505 |
| smp-minclk | MiniFreak will not follow the drum machine | Clock Source points at the wrong port | Set Clock Source in the Utility sync settings: USB, MIDI, Clock In or auto | On the Clock In jack, set Clock In Type to the pulses the other box sends | smp-minif |
| smp-pushclk | Push standalone does not follow a drum machine | Sync is off for the MIDI input | Turn on Sync for that input in the MIDI settings | Use Sync Delay if it is steadily early or late | smp-push3 |

[[TABLE:smp-ppqn|Sync settings on the way out]]

| id | Box | What the sync jack sends | Where to change it | Source |
|---|---|---|---|---|
| smp-pvolca | Korg volca fm 2, volca sample 2 | A 5 V pulse at the start of each step. Sample 2 ships on one pulse every two steps | Global settings: hold FUNC while you switch on | smp-vsam2 smp-vfm2 |
| smp-pcirc | Circuit Tracks | 5 V, 2 pulses per quarter note. It can be 1, 2, 4, 8 or 24 | Setup View, third row of pads | smp-ctman |
| smp-pko | EP-133 K.O. II | 3.3 V. 1/8, 1/16 or 24 ppqn, start and stop on the ring | System settings | smp-133ts smp-133sys |
| smp-pdoe | Doepfer A-100 inputs | Above about 3 V counts as on. Below 1 V counts as off | The clock at the other end | smp-doet |

[[TABLE:smp-midi|Wrong sound plays, notes stuck, knobs jump]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| smp-stuckmpc | MPC note will not stop | A hanging note | Press STOP twice | Press STOP three times quickly. That is the MIDI panic and it stops all audio | smp-mpcman |
| smp-stucktr | TR-8S keeps ringing after stop | A long sample or tail | With it stopped, press SHIFT + START/STOP | - | smp-tr8ref |
| smp-stuckdt | Digitakt keeps ringing after stop | The end of a sample, or the effects | Press STOP twice quickly | - | smp-dtman |
| smp-stucknord | Nord Electro 6 notes hang | It happens in MIDI setups | Press SHIFT + REVERB ON. That is PANIC | - | smp-ne6 |
| smp-stuckopz | OP-Z note rings on after a stop | A hanging note, or the effects are still sounding | Press stop again while it is stopped | Press stop twice while stopped to clear the effects too | smp-opzgo |
| smp-ctch | Keyboard plays the wrong part of a Circuit Tracks | Each part has its own MIDI channel: synths 1 and 2, MIDI tracks 3 and 4, all drums 10 | Set the keyboard to the channel of the part you want | Change it in Setup View: SHIFT + SAVE | smp-ctman |
| smp-dtnotes | Digitakt does not react to a MIDI keyboard | RECEIVE NOTES is off, or the channel is different | Turn on RECEIVE NOTES in PORT CONFIG | Send on the AUTO CHANNEL. It plays whichever track is selected | smp-dtman |
| smp-dtext | Digitakt pads play the other synth but not the Digitakt | TRIG KEY DEST is set to EXT | Set it back to INT or INT + EXT | - | smp-dtman |
| smp-kochan | EP-133 answers to every keyboard on stage | It is set to listen on all channels | In system settings, codes 111 to 126 pick channel 1 to 16 | - | smp-133sys |
| smp-e2chan | Electribe ignores MIDI notes | The MIDI channel differs | Set MIDI GLOBAL CH in the global menu | Press Write, or the setting is gone at power off | smp-e2 |
| smp-midicable | TR-8S says MIDI Offline!, or Boss RC-505mkII says OFFLINE | It lost the connection on its MIDI IN | Check the MIDI cable at both ends | Swap the cable | smp-tr8ref la-rc505 |
| smp-jump | Sound leaps when you touch a knob | The knob is not where the sound's setting is | SP-404MKII: set Knob mode to Catch | MiniFreak: set Knob Catch to Hook or Scale. AS-1: set Pot Mode to Relative or Passthru | smp-404sys smp-minif smp-as1man |
| smp-pitch | Nord Electro 6 plays in the wrong key | Transpose is on, or Global Transpose is set in the System menu. The two add up | Turn off TRANSPOSE on the panel | Set Global Transpose to none | smp-ne6 |
| smp-pedal | Nord Electro 6 or MiniFreak sustain works backwards | The pedal is the opposite type | Nord: set Sustain Pedal Type to Auto, Open or Closed | MiniFreak: change Sustain Polarity in Utility, Controls | smp-ne6 smp-minif |
| smp-tune | Analog synth is out of tune | It may be cold, or need a calibration | Let it warm up. Moog asks for 15 minutes on a Sub 37 before it is calibrated | Calibrate before doors. A MiniFreak cannot be played while it runs | smp-mg37 smp-minif |

[[TABLE:smp-lost|Lost patterns, locked banks and card errors]]

Before you switch anything off: if the sound is right now, save it now.

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| smp-trlost | TR-8S pattern or kit went back to how it was | Changes are lost unless they are saved. An asterisk marks a kit you are still editing | Press WRITE before you switch off | Auto Save in the utility settings saves when you turn the POWER switch off. With Ptn Lock on, pattern changes are thrown away | smp-tr8ref |
| smp-e2lost | Electribe pattern lost your edits | Edits go when you change pattern or switch off without writing | Write the pattern after every edit | - | smp-e2 |
| smp-dtlost | Digitakt work gone after opening another project | Loading a project replaces the one in memory | Look for it in LOAD PROJECT. If you saved it, it is there | Save before you load | smp-dtman |
| smp-otcard | Octatrack work gone after the card was changed | The project was not synced to the card first | Before you take the card out, use SYNC TO CARD | Take it out only when CARD STATUS shows a dim, steady green | smp-otman |
| smp-otdemo | Octatrack starts in DEMO mode with a card in it | It cannot see the CF card. Bent pins or a bad card | Take the card out and look at the pins with a light. Do not push | Pins look fine: try another CF card. Pins bent: contact Elektron | smp-elotfaq |
| smp-otbatt | Octatrack says BATTERY LOW | The battery inside that keeps its memory is empty | Sync the project to the card now | A repair shop or Elektron replaces it. It is inside the case | smp-elotfaq |
| smp-404prot | SP-404MKII says Protected! | That bank is locked. The lock covers samples and patterns | Use another bank | Pick the bank, then SHIFT + COPY and choose OK. The same steps lock it again | smp-404e smp-404ps |
| smp-404nosd | SP-404MKII says No SD CARD! | The card is not all the way in | Turn it off, push the card fully in, turn it on | Try another card | smp-404e |
| smp-404sdun | SP-404MKII says Unsupported SD Card! | The card was not formatted in the SP-404 | SHIFT + pad 14, FORMAT SD-CARD. This erases the card | Copy the card to a computer first | smp-404e smp-404fmt |
| smp-404lock | SP-404MKII says SD CARD Protected! | The small lock switch on the card is on | Slide the switch on the left side of the card | - | smp-404e |
| smp-404stor | SP-404MKII says Storage Error! | A problem with its internal storage | Roland's fix is a factory reset. ALL DATA wipes every sample and pattern | Try a backup to an SD card first | smp-404e smp-404fr |
| smp-trsd | TR-8S says SDCard NotReady! | Card not in, or pulled after you picked something on it | Turn it off, push the card in firmly, turn it on | - | smp-tr8ref |
| smp-trsys | TR-8S says Sys Mem Damaged! | Its saved area may be damaged | Roland's fix is a factory reset. ALL also wipes your own samples | Still there: contact Roland or your dealer | smp-tr8ref |
| smp-trnf | TR-8S sample will not import | The screen says why: Not Found!, Not Supported!, Too Long Size! or No Space! | Check the file is on the card and in a supported format | Too long: shorten it or lower its sample rate. No space: delete samples of yours you do not use | smp-tr8ref |
| smp-e2card | Electribe will not read the card | It was formatted in a computer or camera | Copy it to a computer, then format it in the Electribe | It takes SD from 512 MB to 2 GB and SDHC up to 32 GB | smp-e2 |
| smp-koerr | EP-133 shows E.10, E.11 or E.12 | A file system error. The memory needs a format | Hold SHIFT + ERASE while you switch on. This wipes all your work and the factory sounds | The factory sounds come back only with the EP sample tool on a computer | smp-133sys smp-133er |
| smp-koerr2 | EP-133 shows E.01, E.02 or E.03 | A hardware fault | Stop using it tonight | Teenage Engineering says the unit needs repair | smp-133sys |
| smp-kolock | EP-133 forgets everything you change | It is in lock mode, set by holding MAIN while switching on. The screen shows lok | Switch it off and on without holding MAIN | - | smp-133sys |
| smp-polock | PO-133 patterns are frozen and it will not sample | The lock tab has been broken off | It still plays what is in it | It can be undone with a soldering iron. Not tonight | smp-po133 |
| smp-ctsave | Circuit Tracks SAVE button is dark and does nothing | Save Lock is on, and it stays on after a restart | Hold SHIFT + SAVE while you switch it on | - | smp-ctman |
| smp-ctbad | Circuit Tracks starts up strangely | The last project was damaged, for example by a power cut during a save | Hold SHIFT + CLEAR while you switch it on. It loads a blank project | Clear the damaged project | smp-ctman |
| smp-nordprot | Nord Electro 6 will not store a program | Memory Protect is on. It leaves the factory that way | Set Memory Protect to Off in the System menu | - | smp-ne6 |
| smp-masstore | Maschine+ stopped playing and will not go to any other page | It is in Storage mode, sharing its card with a computer | Eject the card on the computer first | Then disconnect from Storage mode on the unit | smp-niman |
| smp-opzsave | OP-Z lost the changes from tonight | Manual save mode is on | Save: hold PROJECT, then hold the slot number | Hold PROJECT and TRACK for a few seconds to turn auto save back on | smp-opzpj |
| smp-rcfull | Boss RC-505mkII says MEMORY FULL or EVENT FULL | Track over about 1.5 hours, all memories over about 13 hours, or too many overdubs | Save the memory, then carry on in another | Clear memories you do not need | la-rc505 |
| smp-rcdam | Boss RC-505mkII says DATA DAMAGED | The data may be damaged | Back up to a computer if it still lets you | Boss's fix is a factory reset of system and memories, which wipes both. DATA READ ERR and DATA WRITE ERR go to service | la-rc505 |

[[TABLE:smp-start2|Will not switch on, or stuck updating]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| smp-404pow | SP-404MKII says Switch to batteries, or will not run from a USB hub or a USB-A cable | The USB port is too weak | Press VALUE to run on batteries. With none inside, it switches off | Use the Roland adapter, or a USB-C to USB-C cable from a supply with 5 V and at least 1.5 A | smp-404usb |
| smp-mpclive | MPC Live switches itself off after you turn it on | It shows a screen where you must tap and hold. It turns itself off if you do not | Tap and hold the button on the screen | Change Power On Screen in the preferences | smp-mpcman |
| smp-mpcxoff | MPC X is frozen | It has stopped responding | Hold the power button for 5 seconds to force it off | - | smp-mpcman |
| smp-mpclag | MPC One+ stutters or freezes | Some plugins need a lot of the system | Open System Resources from the main menu and look at what is in use | Use fewer of the heavy plugins | smp-mpc1 |
| smp-mpcupd | MPC update will not start | Wrong power adapter, or an MPC Live running on battery | Use the adapter made for that model. See [the power table](#smp-power) | - | smp-mpcfw |
| smp-mpcstuck | MPC is stuck in the middle of an update | It can take a long time | Leave it on. Akai says switch off only if it has not responded in update mode for several hours | Then unplug USB drives and try again. If it still fails, contact Akai | smp-mpcfw |
| smp-moveoff | Ableton Move or Push standalone is frozen | It has stopped responding | Hold the power button for 10 seconds to force it off | - | smp-move smp-push3 |
| smp-movectl | Ableton Move plays nothing without the computer | It is still in Control Live mode | In the Setup menu, pick Standalone | - | smp-move |
| smp-pushdim | Push in Control mode is dim, or its battery drains | It has no power supply connected | Plug in its power supply as well as USB | - | smp-push3 |
| smp-lpfreeze | Launchpad X stops responding | A strong static shock can do it | Unplug the USB cable and plug it back in | - | smp-lpx |
| smp-lkdark | Launchkey MK4 is dark but still plays | Standby mode. Only the lights are off | Press SHIFT | - | smp-lk4 |
| smp-volcaoff | Volca switched itself off | Auto power-off after about 4 hours without use | Switch it on again | Turn it off in the global settings: hold FUNC while you switch on, then step 1 and REC | smp-vsam2 smp-vfm2 |
| smp-e2off | Electribe switched itself off | Auto power-off after 4 hours without use | Set AUTO POWER OFF to Off in the global menu, then press Write | - | smp-e2 |
| smp-sp16off | TORAIZ SP-16 went dark in a break | Auto standby after 4 hours without use | Press USB STOP | Turn AUTO STANDBY off in UTILITY | smp-sp16 |
| smp-mgblank | Moog Subsequent 37 or Sub 37 is stuck with a blank screen or all lights on | The firmware needs to go in again | Not a show fix. Moog has you send the firmware from a computer | Still blank: Moog service | smp-mgblank |

[[TABLE:smp-power|Which power supply fits]]

Same plug does not mean same voltage. A wrong voltage or polarity can damage the unit. Read the label on the supply and the print next to the socket, and check both against this table.

| id | Unit | Supply it needs | Watch out | Source |
|---|---|---|---|---|
| smp-w-mpc19 | MPC X series, MPC Live series, MPC One, Force | 19 V DC, 3.42 A | The MPC One+ is different | smp-mpcfw smp-force |
| smp-w-mpc12 | MPC One+, One G2, Key 37, Key 37 G2 | 12 V, 3.0 A | The first MPC One takes 19 V | smp-mpcfw |
| smp-w-mpc61 | MPC Key 61 | Mains cable | No adapter | smp-mpcfw |
| smp-w-elk12 | Digitakt, Digitone, Syntakt, Octatrack MKII, Analog Rytm, Analog Four, Analog Heat | 12 V DC, 2 A or more, 5.5 / 2.5 mm, center positive | - | smp-elotfaq |
| smp-w-elk5 | Model:Samples, Model:Cycles | 5 V DC, 1.2 A or more, 3.5 / 1.35 mm, center positive | Not the 12 V supply | smp-elotfaq |
| smp-w-ot1 | Octatrack MKI, Machinedrum MKII, Monomachine MKII | 6 V DC, 3 A or more | The Octatrack MKII takes 12 V | smp-elotfaq |
| smp-w-md1 | Machinedrum MKI, Monomachine MKI | 6 V AC, 2.5 A | AC, not DC | smp-elotfaq |
| smp-w-volca | Korg volca sample 2, volca drum, volca fm 2 | Korg 9 V DC adapter, or batteries | Korg says other adapters can cause faults. No power from USB on the sample 2 | smp-vsam2 smp-vdrum smp-vfm2 |
| smp-w-e2 | Korg electribe | 9 V DC, or six AA | - | smp-e2 |
| smp-w-404 | SP-404MKII | Its own adapter, USB-C 5 V 1.5 A, or six AA | About 2.5 to 3.5 hours on batteries | smp-404usb smp-404bat |
| smp-w-mc101 | MC-101 | USB, or four AA | - | smp-mc101 |
| smp-w-ct | Circuit Tracks | 5 V DC, 2 A over USB-C, or its battery | Up to 4 hours on battery | smp-ctman |
| smp-w-ko | EP-133 K.O. II | USB-C 5 V, 1 A or more, or four AAA | - | smp-133pw |
| smp-w-op | OP-1, OP-Z | 5 V USB, or the internal battery | Only 5 V | smp-op1 smp-opz |
| smp-w-mini | MiniFreak | The Arturia 12 V, 1 A adapter | Arturia says no other | smp-minif |
| smp-w-rc | Boss RC-505mkII | Boss PSB-1U adapter only | Other adapters may have the opposite polarity | la-rc505 |

[[TABLE:smp-wipe|What a reset wipes]]

None of these belong in the middle of a set. Back up first.

| id | Unit | How you get there | What goes | What stays | Source |
|---|---|---|---|---|---|
| smp-r-404 | SP-404MKII | SHIFT + pad 13, FACTORY | ALL DATA: samples, patterns and settings | SYSTEM DATA: samples and patterns stay | smp-404fr |
| smp-r-tr8s | TR-8S | UTILITY, Factory Reset | ALL: every setting, kit and pattern, and your own samples. KIT or PTN: only those | A backup on the SD card | smp-tr8ref |
| smp-r-mc101 | MC-101 | SHIFT + FILTER, FACTORY RESET | Settings on the unit | It does not put back what was on the SD card | smp-mc101 |
| smp-r-mpc | MPC, Force | Preferences, Reset Preferences | Preferences | Save the open project when it asks | smp-mpc3 smp-force |
| smp-r-dt | Digitakt | Startup menu: hold FUNC while you switch on, then TRIG 3 | The open project, project slot 1 and sound bank A | Other projects, other banks and your samples | smp-elreset smp-dtman |
| smp-r-dn | Digitone | Startup menu | The open project, slot 1, banks A and B | Other projects and banks | smp-elreset |
| smp-r-syn | Syntakt | Startup menu | The open project, slot 1, banks A to E | Other projects and banks | smp-elreset |
| smp-r-ar | Analog Rytm | Startup menu | The open project, slot 1, bank A | Other projects and banks | smp-elreset |
| smp-r-ot | Octatrack MKII | Startup menu: hold FUNC while you switch on, then TRIG 2, empty reset | Everything in its memory | The CF card | smp-otman |
| smp-r-e2 | Electribe | DATA utility, Factory Reset | All your patterns | - | smp-e2 |
| smp-r-ko | EP-133 K.O. II | SHIFT + ERASE while you switch on | All your work and all factory sounds | Nothing. The EP sample tool puts the factory sounds back | smp-133er |
| smp-r-po | PO-133 | Hold PATTERN + WRITE while you put the batteries in | A factory reset | - | smp-po133 |
| smp-r-op1 | OP-1 | Hold COM while you switch on, then 7 | All user content | - | smp-op1te |
| smp-r-opz | OP-Z | Upgrade mode: hold SCREEN while you switch on, then SCREEN + STOP | All custom content | - | smp-opzdk |
| smp-r-move | Ableton Move | Setup, Advanced, Factory Reset | Sets, samples, recordings and settings | Sets in Ableton Cloud | smp-move |
| smp-r-push | Push standalone | Setup, Software, hold SHIFT, Reset Push | User data, Sets and the Live license | - | smp-push3 |
| smp-r-mas | Maschine+ | SETTINGS, System, SHIFT, RESET | Settings and preferences | - | smp-niman |
| smp-r-rc | Boss RC-505mkII | MENU, FACTORY RESET | Your choice: memories, system settings or both | - | la-rc505 |

[[TABLE:smp-euro|Eurorack]]

Dangerous voltage is present inside some supplies. Module changes are a job for the workbench, with the power off and the case unplugged.

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| smp-eurorev | New module does not work after you connected its ribbon cable | The cable may be on the wrong way round | Switch off and unplug the case. Leave that module out tonight | On a Doepfer A-100SSB the red wire points to the bottom. The wrong way can damage the module and the supply | smp-doeb |
| smp-eurocur | You want to add a module and do not know if the case can feed it | Every supply has a current limit | Add up the current of every module on +12 V and on -12 V | The small Doepfer A-100SSB gives 340 mA on each, and 50 mA on +5 V | smp-doeb |
| smp-eurotrig | Modular does not react to a clock from another box | The pulse may be too low. Doepfer A-100 inputs count more than about 3 V as on | Look up what the box sends. The EP-133 sends 3.3 V, Circuit Tracks 5 V | Try one that sends 5 V | smp-doet smp-133ts smp-ctman |
| smp-eurocv | Push does not send CV | The pedal jacks are set for pedals | Set each jack to CV Out in Pedals & CV | One jack carries two outputs. It needs a stereo to two mono splitter | smp-push3 |
