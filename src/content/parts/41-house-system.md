## House system, zones and background music

The sound that belongs to the building: ceiling speakers, zones, the panel by the bar, the TVs, the music service. Most of it was set by an installer and much of it is locked on purpose.

[[TREE:zon-tree|A zone is silent or wrong]]

| id | Ask | Yes | No | Source |
|---|---|---|---|---|
| zon-t1 | Is a red mute light lit on the zone mixer? | The fire system or another outside contact may be muting the music. Find out why. Do not work around it | > zon-t2 Go on | zon-ccx zon-cz4 |
| zon-t2 | Is every zone silent? | > zon-t3 Look at the source and the processor | > zon-t4 Look at that one zone | zon-act zon-qna |
| zon-t3 | Do you hear music on headphones plugged into the player? | The player is fine. The fault is in the zone mixer, the amp or the wiring | The player is the fault. Restart it and check its network | zon-actoff zon-act |
| zon-t4 | Does another source play in that zone? | The first source is the fault, or it is not reaching the mixer | Volume at the panel, then the amp, then the speaker line. The line is for the installer | zon-ccx zon-csma |

[[TABLE:zon-line|70 and 100 volt speaker lines]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| zon-what | One amp feeds twenty ceiling speakers. How can that work | It is a 70 or 100 volt line. Each speaker has a small transformer | Leave the wiring as it is | 100 volts is usual in Europe, 70 in the US | zon-ytut zon-hcv |
| zon-normal | You want to add a normal speaker to the ceiling speaker line | A plain 4 or 8 ohm speaker has no transformer and does not belong on that line | Do not connect it | An installer can fit a speaker with a transformer, set to a tap the amp has room for | zon-hcv zon-ytut |
| zon-toomany | House amp overheats, distorts or shuts off since speakers were added | Too much load. The taps on the speakers add up to more watts than the amp has | Turn it down | Installer sets lower taps, or fits a bigger amp | zon-hcv |
| zon-prot | House amp shows PROT and the ceiling speakers are silent | A short on the line, too much load or heat | Off, then on, once. On a Monoprice mixer amp that is how it resets | It comes back: leave it off and call the installer | zon-mono zon-das |
| zon-onedead | One ceiling speaker is dead and the rest play | That speaker or its transformer has failed open. The others carry on | Note which one it is for the installer | - | zon-pex |
| zon-oneloud | One ceiling speaker is much louder or quieter than its neighbors | It is on a different tap | Installer changes the tap. Half the watts is 3 dB quieter | - | zon-hcv zon-ytut |
| zon-raspy | Ceiling speakers rasp on bass-heavy music | Strong lows overload the small transformers | Turn the bass down | The installer can switch in a low cut on the amp, 70 Hz on some | zon-hcv |
| zon-hiz | JBL CSMA mixer amp on ceiling speakers: no sound or very low | The Hi-Z switch is off. It must be on for a 70 or 100 volt line | Ask the installer to check it | - | zon-csma |
| zon-lowtap | House amp plays and the ceiling speakers are very quiet | The amp is set to low impedance and the speakers are the high impedance kind | Installer checks which output the line is on | - | zon-eca |
| zon-damp | Ceiling line was fine and acts up after a leak | A 70 volt line is sensitive to partial shorts. Water in a conduit can do it | Call the installer | - | zon-hcv |

A 100 volt line is above the 50 volts where European low voltage rules begin, so the amp's output terminal has a plastic cover.[^zon-ytut] Leave it on.

[[TABLE:zon-zone|Zones and wall panels]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| zon-frontdead | Cloud CX261: music level and source knobs on the front do nothing | A wall plate has taken over. The LOC/REM button on the back is pressed in | Use the wall plate | Green LOCAL/REMOTE light means the same. Ask before changing it | zon-ccx |
| zon-platedead | Cloud RL or RSL wall plate does nothing | The zone is still on local control | Use the knobs on the front of the mixer | Installer sets the button on the back to remote | zon-ccx zon-cz4 |
| zon-mutered | Cloud zone mixer: red MUTE light and no music | An outside contact is muting it. Usually the fire system | Check whether there is an alarm | Whoever looks after the fire system. Never disconnect it | zon-ccx zon-cz4 |
| zon-csp-red | Bose CSP-428 or CSP-1248: every light blinks red | Muted from software or by the Mute contact on the back | Find out what is wired to the contact | Ask the installer before anyone changes it | zon-bcsp |
| zon-csp-pwr | Bose CSP-428 or CSP-1248: Power light is solid red | An error | Unplug it and plug it in again. Allow 40 seconds | Call Bose Professional | zon-bcsp |
| zon-mp3 | Cloud CX261: the source on Line 1 is dead | The LINE 1/MP3 switch is on MP3, which turns off the Line 1 sockets on the back | If the green LINE 1/MP3 light is on, switch it back | - | zon-ccx |
| zon-line6 | Cloud CX261: another source takes over by itself, then goes away | Line 6 has priority. It cuts in when it hears signal | Stop the source on Line 6 | It hands back after 3, 6 or 12 seconds | zon-ccx |
| zon-wander | dbx ZonePRO: volume goes up and down by itself | A priority source or a page is ducking the music | See whether something is playing into the priority input | Cable from a wall panel run beside mains or speaker cable. Installer | zon-dbxvol |
| zon-agc | dbx ZonePRO: you turn the wall knob and the level creeps back | An automatic level control on the output is working against the knob | Installer moves it or takes it out | - | zon-dbxvol |
| zon-zpdark | dbx ZonePRO: screen is blank or too dark to read | The contrast | Restart it. Before you touch anything else, push the Utility wheel in until it clicks, then turn it | Push again to keep it. No better: repair | zon-dbxlcd |
| zon-zpstop | dbx ZonePRO: stops passing sound and is fine again after a restart | Older units can have worn power supply parts | The installer can look for Power Down Hits under Help in the software | dbx service | zon-dbxvol |
| zon-panelmax | Wall panel is at full and the zone is still quiet | The installer set an upper limit on the knob | Ask the manager. It may be there for the neighbors or the speakers | Installer changes it | zon-dbxman zon-ydcp zon-arct |
| zon-panellock | Yamaha DCP wall panel: knobs and switches do nothing | Panel lock is on | Ask whoever runs the system | - | zon-ydcp |
| zon-paneldim | Yamaha DCP wall panel has gone dim | It went inactive after a while without use | Touch a control | - | zon-ydcp |
| zon-qsysmute | Q-SYS: meters move and no zone makes a sound | System Mute is on. A button or a snapshot can do that by accident | Ask whoever has Q-SYS Designer to look at the speaker icon at the top right | A red circle and slash on it means muted | zon-qna |
| zon-qsysboot | Q-SYS Core 110f is stuck on the logo or restarts over and over | It is not finishing its start-up | Off and on once. Allow about two minutes for a normal start | Try a known good outlet and cable. Then Q-SYS support | zon-qboot zon-q110 |
| zon-qsysdark | Q-SYS Core: front screen is dark | A loose cable or board inside | See whether sound still passes | Q-SYS support | zon-qblank |
| zon-tscpin | Q-SYS touch screen asks for a log-in again | It turned itself off after a set time, and the panel needs a log-in | Ask the manager for the code | The time is set in the system | zon-tsc |
| zon-crdark | Crestron TSW-70 touch screen is black | Standby. It can be set from 0 to 120 minutes | Touch it | - | zon-crpm |
| zon-croff | Crestron TSW-70 touch screen is lit and no button does anything | It may have lost its control system | Ask the installer or IT whether the control system is up | The IP Table screen shows a green light when the controller is online | zon-crpm |
| zon-bialarm | Biamp Tesira: Alarm light is yellow or red | Yellow is a minor fault, red a major one | The Fault menu on the front screen lists them | If only the AIS light is on, the fault is in another box | zon-bifp |
| zon-bistop | Biamp Tesira: Activity light is red, no sound | Audio is stopped, or the unit has no configuration | Installer starts it from the software | - | zon-bifp |
| zon-bipower | Biamp Audia or Nexia: all front lights blink | The processor has stopped | Off and on | Installer | zon-biaud2 |

[[TABLE:zon-page|Paging, priority and the DJ feed]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| zon-pagecut | Music drops whenever somebody uses the paging mic | It is meant to. The mic has priority | Wait. It comes back within seconds | The time and the depth are the installer's settings | zon-cz4 zon-ccx zon-dbxman |
| zon-pagegap | Music jumps back in between the words of an announcement | The system waits for a gap in the voice, and the gap was long enough | Talk without long gaps | Installer raises the hold time, or uses the button on the mic as the trigger | zon-dbxduck zon-cz4 |
| zon-pagelost | dbx ZonePRO: paging mic or jukebox cuts in and out, or is never heard | It is too quiet to cross the threshold | Speak closer to the mic, or turn the jukebox up | Installer lowers the threshold | zon-dbxduck |
| zon-pagestuck | JBL CSMA mixer amp: only the mic on channel 1 comes through | The Ch 1 Priority switch is closed | Find the switch or the contact that is holding it | Installer | zon-csma |
| zon-emc | Monoprice 70 volt mixer amp: everything but MIC 1 is silent | Signal on the EMC input. That input is for emergency messages | Find out what is feeding it | Whoever looks after the alarm | zon-mono |
| zon-djfeed | DJ plugs into the house system and nothing comes out | The zone is on another source, or that input is off | Pick the DJ's input at the wall panel or the zone mixer | Check the input's own level knob on the back | zon-ccx zon-csma |
| zon-djloud | Zone gets much louder or quieter when you switch from background music to the DJ | The inputs were never matched | Play one, then the other, and set the input trim so they match | - | zon-ccx |
| zon-djrough | DJ feed into the house mixer sounds distorted | Mixer output is too hot, or the input is set to MIC | Turn the DJ mixer's master down | On a JBL CSMA put MIC/LINE to line | zon-csma |
| zon-djcut | DJ set in a Cloud zone drops to almost nothing, then comes back | A paging mic or a Line 6 priority source ducked it | Find out who was on the paging mic, or what is playing on Line 6 | The installer can set the priority differently | zon-cz4 zon-ccx |

On a Cloud mixer the fire system can mute the music at the mixer itself.[^zon-ccx] A DJ rig wired straight to the amps is not muted by that. Ask whoever looks after the alarm before anyone wires it that way.

[[TABLE:zon-sonos|Sonos and streaming boxes]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| zon-somiss | Sonos speaker or zone is missing from the app | It lost power or the network | Check the plug. Press Play and see if its light reacts | Unplug it for 10 seconds. Then the router for 10 seconds | zon-smiss2 zon-sreb |
| zon-soroute | All of Sonos vanished after a new router or Wi-Fi password | It still has the old network details | In the app: Settings, Visit Help Center, Update Network | Leave Ethernet unplugged until that is done | zon-srouter |
| zon-solimit | Sonos slider is at full and it is still quiet | A volume limit. The slider still shows the full range | Look for the volume limit in that product's settings | Ask who set it | zon-svol |
| zon-soamp | Sonos Amp is silent and its light flashes orange and white | Overload, a short in the speaker wires, or heat | Unplug it. Check for bare wires touching at the back | Give it air. Then connect one speaker at a time | zon-samp |
| zon-soline | DJ or laptop plugged into Sonos Line-In, no sound | Sonos does not switch to Line-In by itself | Pick Line-In as the source in the app | Turn on Autoplay for Line-In in its settings | zon-slin zon-slset |
| zon-solag | Line-In through Sonos comes out late | Sonos adds a delay on Line-In so grouped rooms stay together | Lower the audio delay in the Line-In settings | For a DJ or a live mic, run a cable to the amp and leave Sonos out of it | zon-slset |
| zon-soport | Sonos Port plays into an amp and it is very quiet | Two volumes in a row | Turn up both the app and the amp | Look at Line-Out Level. Fixed means only the amp's knob works | zon-sport |
| zon-soportno | Sonos Port shows music playing and the amp is silent | Amp is on the wrong input, or the leads are in the Port's input sockets | Change the amp's input | Move the leads to the output sockets | zon-sport |
| zon-soorange | Sonos light is solid orange | Too hot, or its setup did not finish | Off, and let it cool | Reboot it. Still orange: Sonos support | zon-sled |
| zon-sogreen | Sonos light is solid green and there is no sound | Muted | Turn it up in the app or on the product | - | zon-sled |
| zon-wiimno | WiiM streamer shows it is playing, no sound | Wrong output picked in the app, or the amp is on the wrong input | In the app's Now Playing screen check the output | On optical or coax, lower the output resolution | zon-wiim |

[[TABLE:zon-lights|Sonos status lights]]

| id | Light | Meaning | What to do | Source |
|---|---|---|---|---|
| zon-l-white | Solid white | On and working | - | zon-sled |
| zon-l-none | None | No power, or the light was turned off in the app | Check the plug | zon-sled |
| zon-l-fwhite | Flashing white | Starting, or waiting for the network | Wait | zon-sled |
| zon-l-fgreen | Flashing green | Ready to be set up. It has no system | Set it up in the app | zon-sled |
| zon-l-forange | Flashing orange, fast, after you press Play | Nothing to play | Start something in the app | zon-sled |
| zon-l-ow | Flashing orange and white | Updating. On an Amp it can be a fault | Leave an update alone | zon-sled |
| zon-l-rw | Flashing red and white | The update failed | Reboot and update again | zon-sled |
| zon-l-red | Flashing red | Nobody set it up within 30 minutes | Reboot it | zon-sled |
| zon-l-blue | Flashing blue, solid blue | Bluetooth pairing, connected | - | zon-sled |

[[TABLE:zon-music|Background music services]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| zon-mstop | Background music stopped in one zone | An off period in the schedule, no program, or the player lost its network | Open the service's dashboard and look at that zone | Restart the player | zon-act |
| zon-mhours | Background music goes off early or comes on at the wrong time | A schedule is doing it | Look at the schedule in the service first | Then the zone processor. dbx ZonePRO can change scenes by day and time as well | zon-act zon-dbxman |
| zon-mwrong | Wrong music in a zone | Each zone has its own program and schedule | Check which program that zone is on in the dashboard | - | zon-act zon-acth |
| zon-mplayer | Music player looks on, nothing in the speakers | Wrong socket on the player, or the fault is after it | Plug headphones into the player | Nothing: power off for 30 seconds, then allow four minutes. Music in the headphones: look at the amp | zon-actoff |
| zon-mbrowser | Music runs from a browser tab and it stopped | The tab was closed, or the computer is muted or asleep | Open the tab and wake the computer | - | zon-act |
| zon-mbuffer | Music service keeps dropping out | Not enough bandwidth, or a firewall | Try another channel, then restart the app | Ask whoever runs the network | zon-mchoice |

[[TABLE:zon-tv|Bar TVs into the sound system]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| zon-optical | TV on optical, no sound from the amp or converter | The TV is sending Dolby and the box only takes PCM | Set the TV's digital audio output to PCM | Reseat the optical cable. Take any plastic cap off | zon-aryl zon-stv |
| zon-optsam | Samsung TV: where to set PCM | The setting is called Digital Output Audio Format | Settings, Sound, Expert Settings | Choose PCM | zon-samfmt zon-orei9 |
| zon-optlg | LG TV: where to set PCM | The setting is called Digital Sound Output | Settings, All Settings, Sound, Advanced Settings, Digital Sound Output, PCM | webOS 5 and older call it Digital Sound Out | zon-lgout |
| zon-tvspk | TV sound works from its own speakers only | Some TVs mute the optical output while the built-in speakers are chosen | Choose the external output in the TV's sound menu | - | zon-aryl zon-lgout |
| zon-tvremote | TV remote no longer changes the volume | Optical does not carry the remote's volume on some gear. Arylic says so of theirs | Change it on the amp or the zone | - | zon-aryl |
| zon-extract | HDMI audio extractor gives no sound | The source sends a format the amp cannot take | Set the source to stereo PCM | Set the extractor's EDID to 2 channel by hand | zon-bzb zon-orei9 |
| zon-extpower | HDMI audio extractor drops out | Not enough power, or the devices disagree on format | Use its own power adapter | Turn everything off and on. Try with CEC and ARC off | zon-cm zon-bzb zon-orei9 |
| zon-extarc | Cable Matters extractor: eARC light flashes | TV and box do not agree about CEC or eARC | Turn eARC on in the TV | Press the eARC button. Solid is on | zon-cm |
| zon-tvarc | TV on HDMI ARC, no sound | Cable is in the wrong HDMI socket, or the TV and the box are confused | Use the socket marked ARC or eARC | Unplug the TV from the wall for two minutes | zon-stv |
| zon-echo | Echo between the TV and the ceiling speakers | Two paths, two delays | Turn the TV's own speakers off | Set the TV to PCM. It has less to process | zon-lgout |
| zon-early | Sound comes before the picture on the bar TVs | The screen takes time to process the picture | Delay the sound for that zone. Start at 40 ms | Go in steps of 10 to 20 ms by eye, then fine-tune | zon-p8 zon-bivlat |
| zon-late | Sound comes after the picture on the bar TVs | The delay is in the sound path | Do not add delay. That makes it worse | Set the source to PCM and look for a box that adds delay | zon-p8 zon-lgsync |
| zon-51opt | Samsung TV: surround from an HDMI box will not come out of the optical socket | Copy protection stops it | Run the box's own sound output to the amp | - | zon-sam51 |

[[TABLE:zon-locked|Locks, limits and lost passwords]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| zon-nopass | Nobody has the password for the sound processor | The installer kept it | Call the installer. Look for the name on the rack | A reset is not a way round it. It wipes the setup as well | zon-bisec |
| zon-reset | Somebody wants to factory reset the processor | A reset wipes the configuration. The building has no sound until it is loaded again | Do not. Find the installer's file first | On Biamp Tesira the file cannot be recovered from the box after a reset | zon-birst zon-bisec |
| zon-tscreset | Somebody wants to factory reset a Q-SYS touch screen | It wipes the network settings and the access control | Leave it to the installer | - | zon-tscfr |
| zon-crpass | Crestron TSW-70 admin password is lost | It only comes back with a factory reset | Installer or IT | - | zon-crpm |

Ask the installer for a copy of the configuration file while everything works. It cannot be read back out of a Biamp Tesira after a reset.[^zon-birst]
