## Live acts

Singers, bands, synths and laptops that play in a DJ room. Turn the channel down before anything is plugged in or pulled out.

[[TREE:la-tree|The act is on stage and one source is silent]]

| id | Ask | Yes | No | Source |
|---|---|---|---|---|
| la-t-meter | Does its channel meter move on the desk? | > la-t-out The signal gets there | > la-t-box Look at the stage end | md-siimp |
| la-t-box | Is there an active DI in the line? | Phantom on, with the channel down first | > la-t-inst Not a power problem at the DI | la-j48 la-jpc |
| la-t-inst | Does the instrument make sound in headphones plugged into it? | The cable, the DI or the desk socket. Swap one at a time | The instrument itself. Go to [keys](#la-keys) or [boxes](#la-boxes) | la-mont la-go88 |
| la-t-out | Is anything else reaching the main? | That channel is muted, unassigned or gated | The main is the problem. Go to [mixing desks](/mixing-desks/#md-silent) | md-siimp md-ui24 |

[[TABLE:la-track|Singer with a track on a phone or laptop]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| la-thin | Only half of the track arrives | A stereo jack is going into one mono socket | Use a stereo DI, or a cable that splits stereo into two mono plugs | See [mono and one side](/no-sound/#ns-one-side) | la-jpc |
| la-hum | Track hums only when the laptop is plugged in | Ground loop between laptop and desk | Put a transformer DI in the line, ground lifted | See [hum](/hum-and-buzz/) | la-jpc la-prodi |
| la-jpcdead | Laptop DI passes nothing | It has no phantom, and it needs it | Channels down, phantom on for both. Look for two lights on a JPC | - | la-jpc |
| la-tdist | Track is distorted at the desk | Headphone output is overloading the DI | Turn the laptop or phone right down, press the pad on the DI | - | la-jpc |
| la-tweak | Track is weak into a wireless transmitter or mixer input | Consumer level into a pro input | Turn the player up close to full, short of distortion | Set the input to the lower level, often marked Aux or -10 | la-psm3b |
| la-btdrop | Track is on Bluetooth and drops | Shared radio space or a disconnect | Use a cable | Connect the phone again by hand | md-v3p md-cq |

[[TABLE:la-di|DI boxes, guitars and bass]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| la-dibuzz | Buzz on a DI channel | Ground loop | Flip the ground lift on the DI | Look for a power supply or transformer near the cable | la-prodi la-jdi |
| la-active | Active DI is dead, thin or scratchy | No phantom, or not enough of it | Phantom on at the desk | On a J48, press the low-cut switch. The light comes on for a moment if 48 V is there | la-j48 |
| la-hot | Digital piano, sampler or active bass distorts | Output is too strong for the DI | Lower the desk gain, then press the -15 dB pad | Set the gain again after the pad | la-j48 la-prodi |
| la-dull | Bass or guitar is dull through a laptop DI | Passive pickup loaded by the wrong kind of box | Use an instrument DI | A piezo pickup with no preamp needs a DI with very high input impedance | la-jpc la-prodi |
| la-nodi | No DI in the building | Guitar straight into the desk | A guitar cable straight into the mixer works up to about 6 m (20 ft) | Any longer run needs a DI | la-prodi |
| la-line | DI plugged into a line input is very quiet | A DI puts out mic level | Move it to a mic input | - | la-prodi la-jpc |
| la-boom | Acoustic guitar booms or howls | Body resonance in the lows | Low-cut on, at the DI or the desk | Roll off more bass on the channel | la-j48 la-shlive |
| la-twice | DI and mic on one instrument sound hollow together | They are out of phase | Flip polarity on one | - | la-j48 |

[[TABLE:la-mon|Feedback, wedges and mics]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| la-howl | Howl as soon as the band's mics are open | Too many open mics, too far from the source | Turn off every mic nobody is using | Get each mic closer. Halving the distance buys about 6 dB | la-shlive |
| la-wedge | Howl from one wedge | It points at the live side of the mic | Cardioid mic: wedge straight behind it. Supercardioid: off to one side | Turn that send down | la-shlive |
| la-pa | Mic is in front of the PA | The mic hears the speakers | Get the mic as far from the speaker as you can, and close to the mouth | Speaker closer to the audience, back of the mic toward the speaker | la-shlive |
| la-3to1 | Two mics near each other sound hollow | The same sound reaches both | Space them three times as far apart as each is from its source | Turn one off | la-shlive |
| la-acmic | Mic on an acoustic guitar feeds back | Too far, or pointed at a speaker | About 20 cm (8 in) from the sound hole, lows rolled off | A clip mic inside the hole resists it better | la-shlive |
| la-pop | Pops and thumps on p and b | Air is hitting the capsule | Mic a little to the side, pop filter on | Move closer or further. About 8 cm (3 in) is the worst distance | la-shlive |
| la-suppress | Allen & Heath CQ: the Feedback Assistant cuts a flute, a synth or guitar feedback | It can take those sounds for feedback | Turn HOLD on | Leave it in Live mode if nobody is watching it | md-cq |

[[TABLE:la-iem|In-ear monitors]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| la-iemnone | Shure PSM300: no sound in the pack | Pack and transmitter are on different channels, or a volume is down | Match group and channel | Check the transmitter's meter, then the earphone plug and pack volume | la-psm3b |
| la-iemdist | Ears are distorted | Overload in the chain, weak batteries, or a half-in plug | Turn the send down until the meter stops hitting the top | Fresh batteries. Never feed it from a speaker output | la-psm3b |
| la-iemlow | One performer hears almost nothing | Mix knob is turned to an empty side | Turn the pack's mix knob back | With one send, set the transmitter to mono | la-psm3b |
| la-iemdrop | Ears drop out | Busy frequency or no clear line to the antenna | Move the transmitter so it can see the performer | Scan with everything on, then sync the pack | la-psm3b |
| la-iemsync | Pack will not sync | Distance is wrong | Hold the pack 6 to 11 cm from the sync window | - | la-psm3b |
| la-iemknob | Mix knob does nothing | Transmitter is in mono, or both sends are the same | Set it to Stereo-MX and the pack to MixMode | Send two different mixes | la-psm3b |
| la-iemsenn | Sennheiser G4: RF Mute warning on the transmitter, pack hears nothing | RF is muted | Press STANDBY, turn the dial to change the RF mute, press it | The warning on the display and the warning lights go away | la-senn |
| la-iemmono | Sennheiser G4: one side only with one send | Transmitter mode and pack mode do not match | Transmitter to Mono, cable in the left input | Pack to Focus, pilot tone evaluation off | la-senn |
| la-iemlock | Pack or rack will not take settings | It is locked | Sennheiser: unlock on the display, it locks again after 10 seconds | Shure PSM900 rack: press exit, select OFF, press enter | la-senn la-psm900 |
| la-iemloud | Performer says the ears are painfully loud | No limiter, or a jump in level | Pack down now, then the send | Turn the pack's limiter on, set low, before the ears go back in | la-senn la-psm900 |
| la-iembatt | PSM900 pack light is red | Battery is nearly gone | Change it now | - | la-psm900 |

[[TABLE:la-click|Click track and playback]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| la-clickpa | The room hears the click | Click and tracks share one output | Ableton: turn off the click track's Track Activator | Send it to another output with the track's output chooser, if the interface has one | la-lvroute la-lvmix |
| la-clickmet | Ableton: the metronome is in the PA | It is switched on | Turn the metronome off in the control bar | The Preview Volume knob sets how loud it is | la-lvrec |
| la-clickgone | Ableton: no metronome | It is off, or set to sound only while recording | Switch it on and turn up the preview volume | Untick Enable Only While Recording | la-lvrec |
| la-ltcpa | A harsh screech when a track starts | Timecode audio is routed to speakers | Mute that channel | See [timecode in the room](/sync-and-timecode/#tc-pa) | la-q-tc |

Ableton rows follow the Live 12 manual as of December 2026.

[[TABLE:la-live|Ableton Live]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| la-lnone | Meters move, nothing leaves the laptop | Wrong audio device | Settings, Audio, pick the interface | Check Main Out. On Windows use the ASIO driver | la-lvfirst la-lvmix |
| la-lchooser | Outputs 3 and 4 are not in the list | They are switched off in Live | Settings, Audio, Output Config, turn them on | - | la-lvroute la-lvcpu |
| la-loffline | A clip says Offline and plays silence | Its sample is missing | Click the message in the status bar, then Go under Automatic Search | Plug in the drive it came from. Before the next show, Collect All and Save | la-lvfiles |
| la-lback | Arrangement plays and one track is silent or wrong | A Session clip took that track over | Click the lit Back to Arrangement button | - | la-lvsess |
| la-lsolo | Everything but one track went quiet | A solo is on | Turn the lit Solo off | Check Track Activators, then the crossfader assignments | la-lvmix |
| la-lmon | Clips on a track are silent, the input is live | Monitor is set to In | Set Monitor to Auto | - | la-lvroute |
| la-ldouble | The singer hears themselves twice, a little late | Live is passing the mic through as well as the desk | Set Monitor to Off on that track | - | la-lvroute |
| la-lcrackle | Crackles or dropouts | Processor or disk cannot keep up | Look at the Overload light. Other apps can cause it | Freeze the heaviest tracks. If it says Disk, put clips in RAM mode | la-lvcpu la-lvclipv |
| la-lfrozen | A track will not let you change its effects | It is frozen | Unfreeze Track, if the laptop can take it | - | la-lvcpu |
| la-lkeys | MIDI keyboard plays nothing | Track is off for that port, or the track is not armed | Settings, Tempo & MIDI, turn Track on for its input | Arm the track. Set its input to All Ins | la-lvroute |
| la-lctrl | Controller knobs and pads do nothing | Remote is off for that port | Turn Remote on for its input | For lights and motor faders, turn it on for the output too | la-lvmidi |
| la-lnote | One key on the keyboard is silent and does something else | That key is mapped to a control | Delete the mapping | - | la-lvmidi |
| la-ltakeover | A fader does nothing until you move it a long way | Takeover is on Pick-Up | Move it through the value on screen | - | la-lvmidi |
| la-lsyncin | Live does not follow the drum machine | Sync is off for the port, or External Sync is off | Turn Sync on for the input, then External Sync in the control bar | The upper light by that switch flashes when clock arrives. Tempo Follower blocks it | la-lvsync |
| la-lsyncout | Drum machine does not follow Live | Sync is off for the output, or the box is not listening | Turn Sync on for the output port | Set the box to receive clock | la-lvsync |
| la-llink | Tempo changed and nobody in the act touched it | Another Link device on the network changed it | Turn Link off if you are not using it | See [Link](/sync-and-timecode/#sy-link-tempo) | la-lvsync |

QLab rows follow the QLab 5 manual as of December 2026.

[[TABLE:la-qlab|QLab]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| la-qx | A cue has a red X | It is broken and will not play | Hover on the X and read the reason | Window, Workspace Status, Warnings lists them all | la-q-ws la-q-status |
| la-qgroup | A group has a red X and looks fine | One cue inside it is broken | Open the group and find the red X inside | - | la-qxts |
| la-qpatch | All audio cues are broken at once | The interface in the output patch is off or unplugged | Reconnect it and turn it on | Workspace Settings, Audio, pick the device again | la-q-patch la-qxts |
| la-qfile | Cue says Missing audio file | File moved, or its drive is not connected | Connect the drive, or set the file again | Move whole shows by copying the project folder | la-q-audio la-q-man |
| la-qgrey | Cue runs, no sound | Its outputs go nowhere | Open the Levels tab. A gray handle means that output is not connected | Set the routing in the output patch | la-q-audio la-q-patch |
| la-qslash | Cue runs and sends nothing, with a red slashed circle | Output override is on | Window, Override Controls, turn it off | - | la-q-over la-q-ws |
| la-qred | GO does nothing for a moment, red border | Double-GO protection | Wait for the red to clear and press once | The time is in Workspace Settings | la-q-ws la-q-set |
| la-qesc | Everything faded out and stopped | Somebody pressed Escape, the panic key | Pick the cue, then GO | A second press while it fades stops everything at once | la-q-set |
| la-qlic | A cue that worked elsewhere is broken here with License required | This Mac has no license, or a rental ended | Install the license on this Mac. That needs internet | Free QLab plays to two outputs. Mic cues and audio effects need the audio license | la-q-audio la-q-feat la-q-lic |
| la-qseat | License button is gray | It is already on two Macs | Remove it from one of them | - | la-q-lic |
| la-qmic | Mic cue is silent | macOS has not given QLab the mic | Allow QLab under Microphone in the Mac's Security & Privacy settings | Check the cue's input patch | la-q-mic |
| la-qtcin | Timecode comes in, cues do not fire | The cue list is not set to listen, or the format differs | Select the list, Timecode tab, tick the sync box | Match source, channel and frame rate, then look at the Timecode window | la-q-usetc la-q-tcwin |
| la-qtcout | Timecode cue runs, the other end sees nothing | LTC output channel is still 0 | Type the real channel number | Match the frame rate exactly. For MTC use a good MIDI interface, not a network | la-q-tc |
| la-qremote | QLab Remote does not find the Mac | Different network, or OSC access is off | Same network, then check OSC Access in Workspace Settings | Tap Other and type the Mac's address, or use the USB cable | la-q-rem |
| la-qstutter | Late cues or stuttering playback | The Mac is busy with something else | Keep Spotlight off the show drives | Stop it sleeping. See [the freeze list](/before-doors/) | la-q-mac |

[[TABLE:la-ms|MainStage]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| la-msnone | MainStage is silent | Interface or its driver | Unplug it and pick the Mac's own speakers in Preferences, Audio | If that works, the interface is the fault | la-msapple |
| la-msplug | It misbehaves in one patch | A third-party plug-in | Bypass the plug-ins in that patch | - | la-msapple |
| la-msfile | One concert acts up, others are fine | The concert file is damaged | Make a new concert and test | After the show, export layout and patches and rebuild it | la-msapple |

[[TABLE:la-keys|Keyboards and synths]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| la-ksilent | Workstation is silent | Master volume, a muted part, or a pedal at zero | Master volume up, then move the foot pedal | Pick another sound. On a Yamaha MONTAGE M check Local Control is on | la-mont |
| la-koff | Keyboard switches itself off | Auto off | Turn it back on, then turn auto off to Off | A Roland GO:PIANO88PX goes after 20 minutes idle | la-go88 |
| la-kpedal | Sustain works backwards or sticks | Pedal was down when it was switched on | Foot off, power off and on | Check the plug is fully in | la-go88 |
| la-kkey | Keyboard is in the wrong key | Transpose or tuning is set | Set transpose to 0 | Check the master tuning | la-go88 la-mont |
| la-kdouble | Every note sounds twice | Two tones are layered | Turn dual mode off | - | la-go88 |
| la-khp | Built-in speakers went silent | Something is in the headphone socket | Pull the plug out | - | la-go88 |

[[TABLE:la-boxes|Drum machines, samplers and loopers]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| la-bmute | Digitakt II runs, tracks are silent | Tracks are muted | FUNC and TRK, then press the unlit TRIG keys | It has global mutes and pattern mutes. Check both | la-dt2 |
| la-bsync | Digitakt II ignores clock | Clock receive is off | Settings, MIDI CONFIG, SYNC, turn CLOCK RECEIVE on | TRANSPORT RECEIVE is a separate switch for start and stop | la-dt2 |
| la-busb | Digitakt II has no audio over USB | USB is set to MIDI only | Settings, System, USB CONFIG, USB AUDIO/MIDI | - | la-dt2 |
| la-belek | Elektron box behaves strangely | Data coming in by MIDI or USB | Unplug every MIDI and USB cable | Try a new project. Factory reset only with a backup | la-elek |
| la-btr | TR-8S tempo is not the one you set | It is following clock from MIDI or USB | Utility, SYNC/TEMPO, set TempoSync to INT | On AUTO, USB wins over the MIDI socket | la-tr8s |
| la-bdjs | Pioneer DJ DJS-1000 does not read the stick | Hub, loose stick or a type it does not take | Plug it in directly, all the way | Turn the unit off, wait 1 minute, turn it on | la-djs |
| la-bdjsoff | DJS-1000 screen is blank | Auto standby | Wake it, then set AUTO STANDBY to OFF in Utility | - | la-djs |
| la-bquiet | Synth into a sampler is weak or distorted | Input level is wrong | Set INPUT LEVEL while you watch the input meter | - | la-djs |
| la-lpnone | Looper plays nothing back | Level down, or nothing was recorded | Look at the track light. RC-500 EDIT is blue on an empty track. RC-505mkII button is unlit | Track level, then the expression pedal, then the output routing | la-rc500 la-rc505 |
| la-lptempo | Looper runs at the wrong tempo | It follows MIDI clock | Set SYNC to INTERNAL | For loops to follow the tempo, turn TEMPO SYNC on for the track | la-rc505 la-rc500 |
| la-lpstop | Looper stops recording early | Memory is full, or Loop Sync is on | Clear loops you do not need | With Loop Sync on it goes to overdub at the end of the longest track | la-rc505 la-rc500 |
| la-lpmem | Looper will not change memory | It is not on the play screen | Press EXIT | - | la-rc505 la-rc500 |

[[TABLE:la-change|Between the DJ and the band]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| la-chbang | A bang in the PA each time a DI or mic is swapped | Phantom is live on the line | Mute or pull the channel down first | Mute the channel before phantom goes on or off as well | la-jpc md-x32 |
| la-chopen | Stage noise and howl while the DJ plays | Band mics are still open | One mute group for every band channel | - | md-qu la-shlive |
| la-chmusic | DJ music dies each time the band's scene is recalled | The DJ channel is in the scene | Make the DJ channels scene safe | See [scene safes](/mixing-desks/#md-safe) | md-qu md-sq |
| la-chfx | Reverb hangs on the singer's voice between songs | Vocal effects are still open | Mute the effects return or its mute group | - | md-qu |
| la-chbreak | Mackie ProFXv3+: DJ comes back and there is no sound | Break switch is still in | Press the main mute or break switch out | - | md-v3p |

The band's mics are covered in [mics](/mics/), and MIDI clock and timecode in [sync](/sync-and-timecode/).
