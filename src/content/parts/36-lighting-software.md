## Lighting software

Programs that run lights from a laptop. The bigger desks and SoundSwitch with Serato are in [Lights not responding](/lights-not-responding/). Version facts here are as of December 2026.

If two lighting programs are open, close one before anything else. [Why](/lights-not-responding/#ln-one-app).

[[TREE:lw2-tree|The program runs and no light answers]]

| id | Ask | Yes | No | Source |
|---|---|---|---|---|
| lw2-t1 | Is any other lighting program open? | Close it, then rescan for the box | > lw2-t2 Look at the levels | lw2-emunet lw2-lk2 |
| lw2-t2 | Does the program's own DMX view show levels moving? | > lw2-t3 Follow it out | Look at the master, blackout, and the free channel limit in the [limits table](/lighting-software/#lw2-limits) | lw2-lk2 |
| lw2-t3 | Is the box or node listed and switched on for that universe? | > lw2-t4 Test one light | Patch the universe to it. If it is not listed, try another cable and port | lw2-lk2 lw2-qlc-io |
| lw2-t4 | Does one light on one short cable from the box work? | The fault is down the line. [Lights not responding](/lights-not-responding/#ln-half) | Check that light's address and mode, then suspect the box | ent-sacn lw2-ss2 |

[[TABLE:lw2-boxes|USB boxes and nodes, any program]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| lw2-nodev | USB box is not in the program's list | Another program has it, or the cable or driver is bad | Close every other lighting program. Unplug the box and plug it back in | Try another USB cable, under 1 meter | lw2-enwin lw2-enmac |
| lw2-devmgr | ENTTEC USB Pro is still not found, Windows | Windows itself may not see it | Look in Device Manager for USB Serial Converter, USB Serial Device or Other Devices | Not there with any cable: try another computer | lw2-enwin |
| lw2-sysrep | ENTTEC USB Pro is still not found, Mac | macOS may have blocked the driver, or two drivers clash | System Settings, Privacy & Security. Click Allow if something was blocked, then restart | Look for it under USB in System Report | lw2-enmac |
| lw2-proled | ENTTEC USB Pro light stays on and never blinks | The box is in error mode and has to be restored | Use another box tonight | Contact ENTTEC | lw2-enled |
| lw2-prooff | ENTTEC USB Pro light stays off | Normal. It is waiting for a program to send | Turn the output on in the program | Replug it. One blink means it has power | lw2-enled |
| lw2-cheapflick | Lights flicker on a cheap USB box when the laptop is busy | It has no processor of its own, so late data goes out as zeros | Close other programs | Use a box with its own processor, or a network node | lw2-lk2 |
| lw2-portled | Art-Net or sACN node, no light | You need to know which side is broken | Look at the node's port light. On most nodes it reacts to data. If so, the fault is on the DMX side | No reaction: look at the network and the universe | ent-sacn |
| lw2-fire | Program finds no node, or sends and nothing arrives | A firewall is blocking it | Allow the program through the firewall | Art-Net uses UDP port 6454. sACN uses 5568 | ent-sacn lw2-emunet |

[[TABLE:lw2-qlc|QLC+]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| lw2-qout | No output | No output line is ticked for that universe | Input/Output tab. Pick the universe, tick the output next to your box | If the only choice is None, QLC+ does not see a device it knows | lw2-qlc-io |
| lw2-qeuro | Eurolite USB-DMX512 Pro is listed, no output | QLC+ needs it set to one type by hand | Open the box's settings and force it to Pro RX/TX | - | lw2-qlc-usb |
| lw2-qvcp | Box is not found, or stops, after you installed a driver | The VCP driver gets in the way | Remove the VCP driver | Windows needs the D2XX driver. A Mac needs none for QLC+ | lw2-qlc-usb |
| lw2-qlinux | Linux: box is listed, no output | Your user may not have access to the port | Add your user to the dialout group | Check libftdi is installed | lw2-qlc-usb |
| lw2-qflick | Windows: flicker with a copy of the ENTTEC Open DMX | QLC+ says copies can flicker at 44 Hz | Lower the output frequency in the box's settings | Keep lowering it until it stops | lw2-qlc-usb |
| lw2-quni | Art-Net goes to the wrong port on the node | QLC+ universe 1 is sent as Art-Net universe 0 | Set the node one lower than the QLC+ number | Or change the Art-Net universe in the plugin settings | lw2-qlc-artnet |
| lw2-qloop | Art-Net to a program on the same computer fails | The output is set to the computer's own address | Use 127.0.0.1 | - | lw2-qlc-artnet |
| lw2-qpass | Some levels ignore the QLC+ grand master | Passthrough is on. It skips the grand master | Use Blackout. That one works on passthrough | Turn Passthrough off for that universe | lw2-qlc-io |
| lw2-qmidi | MIDI pad or program does not press a button | It sends Note On at velocity 0, which counts as off | Send a velocity above 0 | Check the MIDI channel, or set it to 1-16 | lw2-qlc-midi |
| lw2-qfeed | MIDI lights on the controller stay dark | Feedback is off, or that device is set as an output | Tick Feedback for it in Input/Output | It can be an output or feedback, not both | lw2-qlc-midi |
| lw2-qaudio | Sound trigger fires once and never again | The level never drops below the disable threshold | Bring the two thresholds closer together | - | lw2-qlc-audio |
| lw2-qaudio2 | Sound trigger moves nothing | Nothing is assigned to that bar, or the enable threshold is too high | Watch the bars. Set the threshold where the beat crosses it | Assign a function or a button to the bar | lw2-qlc-audio |

[[TABLE:lw2-lk|Lightkey]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| lw2-l24 | Some lights work, others show zero in the DMX Monitor | They are past your license's channels. The free edition covers 24 | Lightkey menu, Manage License. Check it is active | Move the lights you need into the active channels. Others are gray in the Fixture Manager | lw2-lk2 |
| lw2-lbox | USB box is not recognized | The wrong output option is on | Settings, DMX Output. Turn on the option for your box | Unplug it for a minute, plug it back in. Then restart the Mac | lw2-lk2 |
| lw2-lreset | Box was there, then another program took it | The two programs clash over it | Quit the other one, then choose Reset DMX Output in the Lightkey menu | Restart the Mac, open Lightkey again | lw2-lk2 |
| lw2-lnet | No Art-Net or sACN on macOS 15 or later | The Mac has not given it local network access | Privacy & Security, Local Network. Turn Lightkey on | If it is already on, turn it off and on. Update macOS to 15.3 or later | lw2-lk2 |
| lw2-lnode | Art-Net node is not found | Wrong network port, or another address range | Settings, DMX Output, Art-Net. Pick the right network, then Find Nodes | Cable the node straight to the Mac and give the Mac a fixed address | lw2-lk2 |
| lw2-lmaster | All lights dark, everything looks right | The Master Dimmer is down | Raise it, on the left of the Live view | Check the universe is patched to an output | lw2-lk2 |
| lw2-lpreview | A light does the wrong thing on the rig but looks right in the Preview | Wrong address, mode or profile | Match the address and mode | Select it, Fixture menu, Show DMX Output. Compare with the light's DMX chart | lw2-lk2 |
| lw2-lother | Show will not open on another Mac | That Mac has an older version | Install the same version on both | The project file holds its fixture profiles, so copy just that | lw2-lk2 |
| lw2-lmove | You must move the license to a spare Mac | It can be active on one Mac at a time | Old Mac: Manage License, Deactivate License. New Mac: Activate License | No internet: use the No Internet connection option. It is handled in office hours | lw2-lk2 |

[[TABLE:lw2-ox|Obsidian ONYX on a PC]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| lw2-ofree | Only universe 1 comes out | With no ONYX hardware it runs in FREE mode | Move what you need to universe 1 | A NETRON node or NX-DMX opens universes 1 to 4 | lw2-ox-pc |
| lw2-ousb | Your USB DMX box is not offered | ONYX does not support other makers' USB boxes | Use Art-Net or sACN with a node | Or an Obsidian NX DMX | lw2-ox-pc |
| lw2-omidi | MIDI, OSC or timecode stopped | In FREE and NOVA mode they are only on for a short trial | Restart ONYX to get another trial | An NX-Touch, NX-K, NX-P or a key turns them on for good | lw2-ox-pc |
| lw2-owater | A watermark shows on DyLOS pixels | You use more zones than the license has | FREE, NOVA and ONYX 8 have 2 zones. Go back to 2 | ONYX 16 and larger keys have 5 | lw2-ox-pc |
| lw2-otwo | Two ONYX keys in, no more universes | Only one license counts, the highest | Take the lower one out, it adds nothing | - | lw2-ox-lic |
| lw2-onx | NX DMX plugged in, wrong lights move | It sends universes 1 and 2 until told otherwise | Change it in DMX Settings | - | lw2-ox-nx |

[[TABLE:lw2-eos|ETC Eos and ETCnomad]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| lw2-ekey | Nomad only offers Offline w/ Viz, Mirror, Offline and Settings | It does not see its dongle | Check the dongle is plugged in | Windows: Device Manager should show a Sentinel entry under USB. If not, contact ETC | lw2-nom1 |
| lw2-egate | Nomad is in Primary with the dongle, no light | The dongle alone sends nothing | Use an sACN or Art-Net gateway | Or a Gadget I, Gadget II or Eos Programming Wing over USB | lw2-nom2 |
| lw2-emode | Eos console does not output | It is running as Client, Backup or Offline | Press About. Look at Assigned As | Exit to the Welcome Screen and pick Primary | lw2-eosoff |
| lw2-eboot | No output after every cold start. Fine once you exit and pick Primary again | It starts before its network is up | Exit to the shell, pick Primary again | Shell, Settings, Network. Tick Delay Eos launch until interface is online | lw2-eosshell |
| lw2-ewait | Screen says Waiting for networks to initialize | A network port it was told to wait for is not up | Check the cable and switch on that port | Start Anyway opens it without waiting | lw2-eosshell |
| lw2-eup | Upgrade Dongle does nothing in Eos 3.0 | A fault in that version | Update to 3.1.0 or later | A Mac has no such option. Plug the dongle into a Windows PC | lw2-eosdong |

[[TABLE:lw2-dl|Daslight and ADJ myDMX]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| lw2-ddet | Daslight does not detect the interface | Old software or firmware, or the USB path | Another cable and another socket | Update the program, then the firmware in Hardware Manager | lw2-das |
| lw2-dgzm | A GZM interface is not detected | Its memory card may not be read | Take the miniSD card out and put it back | - | lw2-das |
| lw2-dno | Detected, no DMX | You need to know if it is the box or the program | Close the program. Test the output in Hardware Manager | Works there: look in the show. Dead there: suspect the box | lw2-das lw2-my1 |
| lw2-dold | An older interface will not work in Daslight 5 | Daslight 5 needs a box with SUT | DVC4 Gold and DVC4 GZM work in Daslight 4, not in 5 | - | lw2-das |
| lw2-dfour | A fifth scene will not run, or Super Scenes are missing | You are in Express mode | Run four scenes or fewer | Upgrade the interface to the full version | lw2-das |
| lw2-dpulse | Scenes do not follow the music | Wrong audio input, or the Pulse level is too high | Settings, MIDI / Audio / BPM. Pick the input | Lower the Pulse slider at the top right | lw2-das5m |
| lw2-dbpm | BPM jumps around or sits still | It listens to the wrong source | Set the BPM source to Tap Tempo and tap it | Audio Sync wants a strong, steady beat | lw2-das5m |
| lw2-dsnap | Live changes are gone when you run the scene again | Live edits are not part of the scene until saved | Save Adjusted Live Values into the scene | Or take a snapshot into a new scene and keep the old one | lw2-das5m |
| lw2-dmidi | MIDI controller does nothing | Its input is not turned on | Turn on MIDI Input for it in Settings | Open the MIDI watcher. If nothing shows, the fault is before Daslight | lw2-das5m |
| lw2-dremote | Daslight Remote shows an empty page | It is not connected to the computer yet | Same Wi-Fi on both. Tap Software Instances and pick the computer | Refresh the list | lw2-das5m |
| lw2-myblock | myDMX 3 box looks fine, lights show no signal | ADJ forum staff say the program may be holding the output down | Check the master dimmer and the blackout button | Close it, then use the DMX tester in Hardware Manager | lw2-mydng lw2-my1 |
| lw2-mygo | myDMX GO box is not in the app | The tablet is on another network | Join the Wi-Fi named Smart DMX Interface and its serial number | Wait 20 seconds, then refresh Controllers in Settings | lw2-mygo |
| lw2-mygo1 | myDMX GO is connected to one thing and refuses another | It takes one connection at a time | Disconnect the app or Hardware Manager | - | lw2-mygo |
| lw2-mygonet | The tablet has no internet while on myDMX GO | Normal when it is joined to the box itself | Leave it for the show | Later, use Hardware Manager on a computer to put the box on your own network in Station mode | lw2-mygo |

[[TABLE:lw2-sx|Chauvet ShowXpress]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| lw2-sled | USB light on the XPRESS box is not flashing | It is not talking to ShowXpress | Close ShowXpress, unplug the box, wait 10 seconds, plug it in, open ShowXpress | Install the driver again by hand | lw2-xpf |
| lw2-sart | Art-Net node gets nothing from ShowXpress | Art-Net is off, or the fixtures have no address | Preferences, Network. Turn on Art-Net, then restart the program | Right-click the fixture, Artnet IP Address, and enter the node's | lw2-sxan |
| lw2-suni | Second universe is missing | The program is set for one | Preferences, Main, Quantity of Universes. Restart it | - | lw2-sxan |
| lw2-slost | An Art-Net universe stopped when the XPRESS box came out | Each box unlocks one extra universe, while it is plugged in | Plug the box back in | - | lw2-xpf |

[[TABLE:lw2-emu|ENTTEC EMU]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| lw2-mout | Output Error | Another program is using the box or the network port | Close the others. Rescan for devices | Turn each output off and on again | lw2-emunet |
| lw2-mopen | EMU does not find an Open DMX USB | EMU does not support that box | Use QLC+ with it | - | lw2-emuopen |
| lw2-mfree | Second universe or MIDI control does not work | Those are Premium. The free version has one universe | Put tonight's lights on one universe | Check your license under Settings | lw2-emfree |
| lw2-mdead | The laptop with the license died | Each license covers two computers | Run the free version tonight | Log in to ENTTEC, deactivate the old one, make an offline key for the new one | lw2-emdead |
| lw2-mmidi | EMU hears only one of two MIDI controllers | It takes one MIDI input and one channel at a time | Pick the one you need | Merge them in a MIDI utility | lw2-emmidi |
| lw2-mmac | EMU v26 acts strangely on an older Mac | It is not tested on macOS 13 or earlier. Intel Macs on 14 have had trouble | Use another computer tonight | macOS 15 is fully supported | lw2-emmac |
| lw2-maudio | EMU does not react to music playing on the same computer | It needs the sound routed to an input | Loop a cable from a spare output to an input on your audio interface | Or use a virtual audio driver and pick it in Preferences, Audio | lw2-emaud |

[[TABLE:lw2-res|Resolume to lights]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| lw2-ravenue | There is no DMX output option | Only Resolume Arena has it | Open the show in Arena | - | lw2-resin |
| lw2-rusb | ENTTEC USB box is not listed | Arena 6 and later do not support ENTTEC USB boxes | Use an Art-Net node | Arena 5 still supports them | lw2-resin |
| lw2-rnode | Node is not in the list | Different address range, or wrong network card | Preferences, DMX. Pick the right network | Put both in the same range, or type the node's IP by hand | lw2-resin |
| lw2-rlate | Lights run ahead of the picture, or behind it | DMX output has its own delay setting | Preferences, DMX. Change the delay. It starts at 40 ms | Lights only, no picture: set it to 0 | lw2-resin |
| lw2-rspan | Colors go wrong where a long strip crosses into the next universe | A pixel was split between two universes | Turn Align Output on | Check what the strip's driver expects | lw2-resin |
| lw2-rbig | It struggles with many universes | Broadcast sends everything to everyone | Send to a node by name instead | Resolume says stop broadcasting at about 30 universes | lw2-resin |

[[TABLE:lw2-rbx|rekordbox lighting mode]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| lw2-brphrase | Lights ignore some tracks | Those tracks have no phrase analysis | Analyze phrase for them | Use Ambient mode for the gap. It can run at any time | lw2-rb |
| lw2-brent | ENTTEC box does nothing | It needs a Creative or Professional plan | Check your plan, and that the box is Open DMX, USB Pro or Pro Mk2 | Mac: install the FTDI D2XX driver. Again after a macOS update | lw2-rb |
| lw2-brfix | Some features of a light do nothing | It drives things like dimmer, strobe, color and pan/tilt. Others may not work | Use DMX Direct Control for the rest | Lasers, foggers, effect lights and all-in-one systems are not supported | lw2-rb |
| lw2-brvenue | Lights answer to the wrong channels in this room | Another venue is chosen | Preferences, Lighting. Pick the Venue | - | lw2-rb |
| lw2-brdeck | Lighting follows the wrong deck | Auto deck selection does not work with every mixer in External mode | Pick the deck by hand | - | lw2-rb |
| lw2-brlost | Your Macro edits vanished | Changing the Scene or Bank threw them away | Pick the Bank first, then edit | - | lw2-rb |
| lw2-brmove | New laptop has no lighting settings | They do not move by themselves | Old one: LIGHTING mode, File, Library, Export lighting settings | Import them on the new one. Needs 6.5.4 or later | lw2-rb |
| lw2-broff | Fixture Library or preset scenes will not load at the venue | They download from the internet | Get online for a moment | Add your lights before you travel | lw2-rb |

[[TABLE:lw2-ss|SoundSwitch, beyond Serato]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| lw2-ssdet | DMX interface is not detected | Its USB driver, or it is not picked | Preferences, Hardware. Pick it there | Install SoundSwitch again. That puts the drivers back | lw2-ss1 |
| lw2-sslist | Your DMX box is not offered | It is not on the supported list | ENTTEC Open, Pro or Pro Mk2, Eurolite Pro MK2, DMXking ultraDMX Micro or 2 Pro | Engine Lighting only takes SoundSwitch's own boxes | lw2-ssif |
| lw2-ssedit | Lights work in Edit Mode, not in Performance Mode | It may be the link to your DJ program | Check the DJ program link first | See [SoundSwitch says Not Connected](/lights-not-responding/#ds-ss-serato) | lw2-ss2 |
| lw2-sseffect | Laser or effect light stays off | Most lasers in SoundSwitch need Attribute Cues | Make an Attribute Cue for it, then run Autoscript | Check it is in the DMX mode the profile expects | lw2-ss2 lw2-sslaser |
| lw2-ssbpm | BPM does not update | Most often the threshold | Change the threshold in Audio BPM Detection | Check the audio source is the one with sound | lw2-ssbpm |
| lw2-ssmic | BPM detection hears nothing from the laptop mic | No permission to use the microphone, or the wrong source | Allow SoundSwitch to use it, and pick it as the source | Turn off noise suppression. SoundSwitch advises against laptop mics | lw2-ssbpm |
| lw2-ssmidi | Windows: controller works in the DJ program or SoundSwitch, not both | Windows lets one program hold it, unless its driver can share | Update the controller's driver | Use a second small MIDI controller for lights | lw2-ssmidi |
| lw2-sssave | Scripted tracks are gone | Save Project does not save scripting | Use Save Lightshow, then Save Project | Options, Rebuild trackmap, if the tracks are there without their lights | lw2-ssmove |
| lw2-ssmove | Project will not open on another laptop | The .ssproj ending was lost, or the versions differ | Check the file name still ends in .ssproj | Same SoundSwitch version on both. Bring the scripted audio files too | lw2-ssmove |
| lw2-ssvenue | Project opened, the lights are not yours | Wrong venue is chosen | Pick your venue | - | lw2-ssmove |
| lw2-ssapps | Traktor or djay will not run scripted tracks | SoundSwitch does not link to them directly | Use Ableton Link or BPM detection and Autoloops | - | lw2-ssdj |
| lw2-ssrb | rekordbox will not link to SoundSwitch | The version, the plan or a switch | rekordbox: Preferences, Extensions, Lighting. Turn on lighting, then SoundSwitch | Needs rekordbox 7.2.19 or later and a Creative or Professional plan | lw2-rb |

[[TABLE:lw2-cap|Capture visualizer]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| lw2-csave | Capture will not save, or stops by itself | It is the demo. No saving, and 90 minutes at a time | Load your license | - | lw2-capman |
| lw2-cdark | Desk is connected, nothing lights in Capture | That view is not in Live mode | Set the view to Live | Universes tab: link the desk's universe to yours | lw2-capman |
| lw2-cnet | Capture does not see the desk | It is using another network address | Tools, Options. Pick the primary IP address | Mac: try turning the macOS firewall off and on | lw2-capman |
| lw2-csame | Desk software on the same Windows PC is not seen, no network plugged in | With no network it may need a stand-in | Install the Microsoft Loopback adapter | - | lw2-capman |
| lw2-clk | Lightkey on the same Mac does not reach the visualizer | It is not sending to its own computer | Lightkey: DMX Output, Art-Net, Manual, Use loopback device | Or use sACN | lw2-lk2 |

[[TABLE:lw2-limits|What the free and small versions leave out]]

| id | Program | Free or basic version | What it leaves out | Source |
|---|---|---|---|---|
| lw2-x1 | Lightkey free | First 24 channels of one universe | Everything past channel 24 | lw2-lk2 |
| lw2-x2 | ONYX FREE on a PC | Universe 1, over Art-Net or sACN | Output on more universes. MIDI, OSC and timecode after a short trial | lw2-ox-pc |
| lw2-x3 | ONYX NOVA, with a NETRON node or NX DMX | Universes 1 to 4 | MIDI, OSC and timecode after a short trial | lw2-ox-pc |
| lw2-x4 | ETCnomad with no dongle | Offline work | All output | lw2-nom1 |
| lw2-x5 | Daslight 5 Express | 4 scenes at once | Super Scenes and the Live Mixer | lw2-das |
| lw2-x6 | Daslight 4 Express | 4 scenes at once, 32 steps each | More of either | lw2-das |
| lw2-x7 | ENTTEC EMU free | One universe, no time limit | Art-Net to 32 universes, MIDI, the full fixture library | lw2-emfree |
| lw2-x8 | Capture demo, version 23 | Everything, for 90 minutes | Saving | lw2-capman |
