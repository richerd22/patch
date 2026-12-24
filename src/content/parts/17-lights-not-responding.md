## The lights are not responding

[[TREE:lights-tree|No light, or lights that ignore the desk]]

| id | Ask | Yes | No | Source |
|---|---|---|---|---|
| lt-gm | Are the grand master and the playback faders up, and blackout off? | > lt-all Go on | Push them up. Turn blackout off | cs-noout ent-dmx |
| lt-all | Is every fixture dead, not just some? | > lt-power Go on | > lt-first Some work | ent-dmx |
| lt-power | Do the fixtures have power? Are their screens lit? | > lt-out Go on | Check the plug and the power link from the fixture before. A fuse may have blown. See [everything stopped](/everything-stopped/) | ent-dmx |
| lt-out | Does the desk's own output view show levels moving? | > lt-node Go on | The fault is in the desk: cue, page, blind, patch | cs-noout |
| lt-node | If there is a network node, does its port light blink when you move a fader? | The fault is after the node. Swap the first DMX cable | The fault is on the network: address, universe, firewall, cable | ent-sacn |
| lt-first | Are the dead ones all after one point in the chain? | Swap the cable going into the first dead one. Then go round the fixture before it | > lt-mode Go on | ent-dmx |
| lt-mode | Is the dead one's address and mode the same as in the desk? | Plug it straight into the desk's output with a good cable. If it is still dead, it is the fixture | Set them to match | ent-dmx |

[[TABLE:lights|Lights not responding]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| ln-gm | Nothing lights up, movers still move | Grand master is down or blackout is on | Push the grand master up. Turn blackout off | Check sub-masters too | ent-dmx cs-noout |
| ln-blind | You change things and nothing happens on the rig | Desk is in blind | Turn BLIND off | Check the playback has a cue on it | cs-noout cs-nr |
| ln-cable1 | Every fixture on one line is dead | The first cable, from the desk to the first fixture | Swap it | Plug the desk into the second fixture | ent-dmx |
| ln-half | Lights work up to a point, then nothing | The cable at that point, or the output of the last one that works | Swap that cable | Go round the last working fixture. Join its in and out cables together | ent-dmx |
| ln-mode | A light half works, or does the wrong thing | It is in a different mode from the patch | Set the fixture to the mode in the patch | Copy the menu settings from one that works | ent-dmx |
| ln-addr | One light copies another, or answers to the wrong fader | Its start address is wrong | Set the address on its menu | Check the next fixture does not overlap it | ent-dmx |
| ln-auto | A light runs its own show | It is on auto, sound or master/slave | Set its menu to DMX | Factory reset it, then set the address again | ent-dmx |
| ln-32 | Everything is fine until you add one more fixture | Too many on one line. 32 is the limit | Take some off the end | Split the line with a DMX splitter | ent-dmx etc-dmx |
| ln-split | Lights lose data now and then after somebody used a Y cable | DMX has to run from one to the next. ETC says never to Y split it | Take the Y out. Chain them | Use a DMX splitter | etc-dmx |
| ln-splitter | Everything after the splitter is dead | Splitter has no power, or a dead output | Check its power light | Go round it | etc-dmx |
| ln-node-ip | Node is on the network, no output | Computer and node are not in the same address range | Set the computer to the node's range with the same mask | ENTTEC's current nodes fall back to 192.168.0.10. Some other makes use 2.x.x.x | ent-sacn |
| ln-node-uni | Output goes to the wrong lights, or nowhere, over Art-Net | Art-Net counts from 0. Much software counts from 1 | Try the universe one below or one above | Compare net, sub-net and universe on both ends | ent-sacn cs-pcnet |
| ln-fw | Laptop sends nothing to the node | Firewall | Let the lighting app through on UDP 6454 for Art-Net or 5568 for sACN | Turn the firewall off for a minute to check, then back on | ent-sacn |
| ln-wifi | Laptop has Wi-Fi and a cable in, no output | It is sending out of the wrong one | Turn Wi-Fi off | Pick the right network card in the app | ent-sacn cs-pcnet |
| ln-proto | Data reaches the node but the port gives nothing | Port is set to input, or to the other protocol | Set the port to output | Match Art-Net or sACN to the desk | ent-sacn |
| ln-dupe | Two new nodes, neither works right | They may share the address they left the factory with | Unplug one | Give them different addresses, one at a time | ent-sacn |
| ln-later | sACN works, then stops a few minutes in | Network switch lost track of who wants the data | Use a plain, unmanaged switch if you have one | Switch to Art-Net, or type in the nodes' addresses | ent-sacn ent-igmp cs-sacn |
| ln-usb | USB DMX box does nothing | App has not found it, or the output is off | Check the app lists the box, then turn the output on in the app | Close any other lighting app. Two at once can cause output errors | ent-dmx ent-sacn |
| ln-one-app | Lights stopped when you opened a second lighting app | They may be fighting for the network port | Close all but one | Rescan in the one you keep | ent-sacn |

## By desk

[[TABLE:desks|Desk and software faults]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| ds-ma3-onpc | grandMA3 onPC runs but no DMX comes out | onPC gives no output without grandMA3 hardware to unlock it | Connect the grandMA3 hardware that unlocks it | No hardware, no output. Use another desk | ma-out |
| ds-ma3-enable | grandMA3: Art-Net or sACN is set up, nothing arrives | Enable Output is off | Menu, DMX Protocols. Turn Enable Output on | Check the line is Enabled, and the local universe and amount are right | ma-artnet |
| ds-ma3-idle | grandMA3 on its own, not in a session, no Art-Net | It is Idle Master, and that is set not to send | Turn on "Send Art-Net if Idle Master" | Or start a session | ma-artnet |
| ds-ma3-port | grandMA3: a DMX socket does nothing | The port has the wrong universe, or is an input | Menu, Connector Configuration | Try another socket | ma-ports ma-out |
| ds-cs-net | MagicQ on a PC flashes "invalid net" | The address in MagicQ is not the computer's | Setup, View Settings, Network. Double-click the IP address and pick the right card | Check the mask is 255.0.0.0 | cs-inv |
| ds-cs-enable | MagicQ: Outputs Window looks right, no light | Universe is not enabled | Setup, View DMX I/O. Set the type, set it to Enabled | Set the test field to Ramp and watch the rig | cs-noout cs-node |
| ds-cs-mac | MagicQ on a Mac sends nothing, though Local Network is switched on | Versions 1.9.8.3 and earlier are not signed, so the switch has no effect | Update to a stable 1.9.9 or later | ChamSys has a fix for older versions on its page | cs-mac |
| ds-cs-frozen | MagicQ desk ignores you | Look at the clock on the status display. If it moves, the desk is fine | Masters up, right page, desk not locked | If the clock has stopped, restart it | cs-nr |
| ds-cs-slow | MagicQ is slow | Too much open, or it is saving to a stick | SHIFT and CLOSE. Take USB sticks out | Turn off the link to media servers | cs-slow |
| ds-cs-blank | MagicQ screen is blank | Screen is asleep, off or locked | Press SHIFT | Hold CTRL and press the X soft button. CTRL and A locks and unlocks | cs-blank |
| ds-cs-blue | MagicQ: all ten S buttons flash blue | The front panel has lost the computer inside | Plug in a mouse and use it to click on the screen | Service | cs-s10 |
| ds-avo-grey | Avolites Titan on a PC stays on the pulsing gray screen | Antivirus, firewall, the wrong key for the app, or another program using its ports | Close other programs and try again | Turn off the Intel Graphics Command Center service and restart | avo-ts |
| ds-avo-touch | Avolites touch screen jumps about | Dirt in the edges of the screen | Clean the edges with a brush or a business card | Calibrate | avo-ts |
| ds-avo-dongle | Titan One or Mobile cannot find its dongle after an update | Not enough power from that USB port, or the update itself | Use a USB port on the back of the computer, with a short cable | The maker has a document for the update case. It is on their page | avo-ts |
| ds-mad-net | MADRIX 5 sends no Art-Net | It only reads the network settings when it starts | Restart MADRIX after any change to the network | Check the Windows firewall, then Preferences, Device Manager, Art-Net | madrix-net |
| ds-mad-add | MADRIX 5 does not list a node | Not every node answers its search | Add the node by hand | Check the two addresses are different and in the same range | madrix-net |
| ds-hog | Hog: no Art-Net from the console | Patch, or its processor is not running | Setup, Network. It should say Outputs Active | Log off. In the start window settings, turn "run processor" on | hog-artnet |
| ds-ss-serato | SoundSwitch says Not Connected with Serato open | Serato has not accepted it as a remote | Open SoundSwitch first. In Serato, Expansion Packs, External Control, turn SoundSwitch on | Switch from Performance Mode to Edit Mode and back | ss-serato |
| ds-ss-mac | SoundSwitch will not connect on a Mac | macOS may be blocking it | Privacy & Security, Local Network. Turn on SoundSwitch and Serato | Restart both | ss-serato |
| ds-ss-onedeck | SoundSwitch follows only one deck | Fader setting | In its preferences, choose Upfader Only. External Mixer off for Deck 1-2 mode | In Serato Video, check the crossfader link and both upfader links are on | ss-serato |
| ds-ss-engine | Engine Lighting does nothing | Wrong project picked | Pick the drive, then the project and venue you exported | Export again | ss-engine |

If a desk has to be restarted during the show, have the house lights ready first.

## When the desk is the problem

[[TABLE:ov-desk|Desk crashed, will not boot, or the show is gone]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| ov-ma3-back | grandMA3: show file lost, or it will not open | A backup is made each time the show is saved. Look there | Menu, Backup, Load. Tap Shows until it says Backup Shows | Pick by the date and time in the name. That time is UTC, not local | ov-ma3bak |
| ov-ma3-newer | grandMA3: show will not load on an older desk | It was saved in newer software. Shows only move forward | Load it on a desk with that version or a newer one | Look for a copy saved before the update | ov-ma3show |
| ov-ma3-full | grandMA3: warning that the show was not saved, or only partly saved | The drive is full | Backup menu. Pick a USB stick at the top right and save there | Free space shows in the same corner. Red means under 5 GB | ov-ma3save ov-ma3show |
| ov-ma3-oops | grandMA3: someone recorded over a look | - | Press Oops. It cancels the last action | Too late for that: load a backup of the show | ov-ma3oopsk ov-ma3bak |
| ov-mq-back | MagicQ: show is gone, or someone recorded over it | The desk keeps a copy for each quarter hour and each day | Setup Window, SHIFT and LOAD SHOW | Pick by the time in the file name. backup0530.sbk is from just before 5:30 am | ov-cssys |
| ov-mq-boot | MagicQ desk takes very long to start | It lost power while running and is repairing its disk | Let it finish | Next time press QUIT in the Setup Window. It turns itself off when done | ov-cssys |
| ov-mq-lock | MagicQ: screen is locked | Somebody locked it. The show keeps running underneath | Pick the user and type the password | Nobody knows the password: contact ChamSys support | ov-cssys |
| ov-avo-crash | Avolites Titan crashed and the show will not come back | The latest file cannot be loaded | Start it again and press Recover Show if it is offered | Load Show, then filter the list for autosave files | ov-avoload |
| ov-avo-old | Titan: somebody saved over the show | Each save makes a new version, so the old one is still there | Disk, Load Show, then pick an earlier version on the right | It also autosaves every 30 minutes unless that was changed | ov-avoload |
| ov-avo-start | Titan starts with the wrong show, and today's work is gone | Start Up Show is locked. With it on, unsaved changes are lost at shutdown | Disk, Start Up Show, Unlock | Disk, Load Show for your own | ov-avoload |
| ov-avo-dead | Titan desk will not boot at all | The software may need putting back | Plan on an hour or more. It is no use in the middle of a show | Recovery USB stick, Standard Recovery. That one keeps your shows | ov-avorec |
| ov-eos-crash | Eos crashes as soon as it starts | It loads the last show each time, and that file may be damaged | Check you have a copy of the show. Then in the Shell: Maintenance, Deep Clear | Still crashing: call ETC | ov-eoscrash |
| ov-eos-save | Eos says "unable to save to persistent storage" | Something in the show is missing, or the drive is failing | Save to a USB stick before anything else | USB fails too: call ETC. It may be the hardware | ov-eossave |
| ov-eos-undo | Eos: someone recorded over a cue | - | Press Undo twice, then Enter. Press Enter again if it asks | Only the user who did it can undo it. Each user has a separate history | ov-eosundo |
| ov-cso-undo | ETC ColorSource: someone recorded over a playback | - | Undo. It puts the last recording back | One step only. It does not bring back several things erased together | ov-csundo |
| ov-st-hold | Lights stay on after the desk is turned off | They hold the last look when the data stops | Turn the desk on again. They follow it once data is back | Look for DMX loss in the light's menu and set it to black out | ov-etcstuck ov-aputure ov-frh1 |

## House, work and emergency lights

[[TABLE:ov-house|House, work and emergency lights]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| ov-ho-exit | Exit sign or emergency light is spoiling the look | It has to be on. British event guidance wants these lit the whole time | Leave it on and uncovered | Keep decor and screens from hiding it | ov-hseg |
| ov-ho-exitoff | Exit sign or emergency light is off | It should be lit all the time, from its own supply | Tell the venue's manager now | The venue's electrician deals with it | ov-hseg |
| ov-ho-stuck | House lights will not go all the way down from the desk | ETC Unison holds its old levels after a restart. A desk cannot pull them below that | Press a wall preset that covers those lights | The venue's technician can play All Zones Off at the processor | ov-unistuck |
| ov-ho-panels | Wall panels for the house lights are dead | ETC Unison: all of them at once points to the processor. One points to that panel or its wire | Call the venue's technician | If it is the processor, it goes away for repair | ov-unidead2 |
| ov-ho-self | House or work lights go off by themselves | An occupancy sensor turned them off after its set time | Press a button on the wall panel | Ask the venue which sensor it is. Some only turn lights off | ov-echosens |
