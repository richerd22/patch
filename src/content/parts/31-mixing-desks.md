## Mixing desks

The big digital desk at the back of the room, the small analog one behind the bar, and the tablet that runs either.

[[TREE:md-tree|Nothing comes out of a digital desk]]

| id | Ask | Yes | No | Source |
|---|---|---|---|---|
| md-t-in | Does the channel's input meter move? | > md-t-solo The signal reaches the desk | Wrong socket, wrong patch, gain down, or a mic with no phantom. See [the patch rows](#md-patch-local) | md-siimp md-ui24 md-qlom |
| md-t-solo | Is a solo or cue light on anywhere? | Clear all solos, then look again | > md-t-mute Solos are clear | md-siimp md-ui24 |
| md-t-mute | Is the channel on, and are its mute group and DCA open? | > md-t-fader Not muted | Open them. See [the mute rows](#md-mutegroup) | md-siimp md-qlom |
| md-t-fader | Is the channel fader up, and is the channel sent to the main mix? | > md-t-gate It should pass | Raise it, or switch the main LR assign on | md-siimp md-x32 |
| md-t-gate | Does it come back with the gate and insert off? | One of them was holding it. Set it again before you switch it on | > md-t-out The channel is fine | md-siimp md-qlom |
| md-t-out | Does the main output meter move? | The desk is sending. Look at the cable, amp and speakers | The main is muted, down or patched to another socket | md-siimp md-ui24 |

[[TABLE:md-main|No sound, or the wrong sound, from the main]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| md-silent | All channels meter, the room is silent | Main muted, main fader down, or the console set to turn its main down when it starts | Check the main mute, then bring the main fader up slowly | On an X32 with Safe Main Levels switched on, this happens at every start | md-x32 |
| md-nolr | Channel meters, solo works, not in the main | Channel is not assigned to the main mix | Select the channel and turn Main LR on | Check pan, in case only one side is patched | md-x32 md-siimp md-sl3 |
| md-sip | You pressed solo and the room lost everything else | Solo in place is on | Press the solo clear button | Turn solo in place off in the solo settings and leave it off for the show | md-sl3 md-siimp |
| md-qlsolo | Yamaha QL: a CUE key muted the rest of the show | Solo mode is on | Press the lit CUE key off, then SOLO ON off | The MONITOR button flashes while this mode is on | md-qlrm2 |
| md-gate | One channel cuts in and out, or never opens | Gate threshold too high | Switch the channel's gate off | Lower the threshold | md-siimp md-ui24 md-tfqg |
| md-comp | One channel is up and still far too quiet | Gain low, or the gate or compressor is set too hard | Raise gain, then bypass gate and compressor in turn | Check the EQ is not cut, and any attenuator in it | md-tfqg md-qlom |
| md-insert | Channel meters at the input and dies after it | An insert is switched on with nothing coming back | Switch the insert off | Check both the send and the return patch | md-siimp md-qlom |
| md-phase | Two mics or two copies of one source nearly cancel | One is upside down in phase | Flip phase on one of the two channels only | If that cures it, look for a badly wired balanced lead | md-siimp md-ui24 |
| md-pump | One channel goes up and down by itself | A ducker or an extreme dynamics setting | Switch that channel's dynamics off | - | md-qlom |
| md-dist | One channel is distorted | Gain or the source is too hot | Lower the gain, then the source | On a Yamaha QL, turn Gain Compensation off, set the gain, turn it back on | md-tfqg md-qlom |
| md-break | Mackie ProFXv3+: mics and lines dead, power on | Main mute or break switch is in | Press it out | It sits above the main level control | md-v3p |

[[TABLE:md-fader|The fader does nothing, or does the wrong thing]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| md-sof | Faders jumped, and moving them does not change the room | Sends on fader is on. You are mixing somebody's monitor | On an X32, press the lit Sends on Faders button. On an SQ, press LR | Check nobody's wedge or in-ears got loud while you were in there | md-x32 md-sq md-tfqg md-qlom |
| md-layer | Right fader, wrong sound | Another layer or bank is up | Press the layer button for the inputs and read the name strip | - | md-x32 md-sq md-siimp |
| md-dca | Channel fader is up, channel is silent or low | Its DCA or VCA fader is down or muted | Find the DCA and bring it to 0 | On an X32, press a DCA's Select button. The Select buttons of its channels light | md-qu md-x32 md-qlom |
| md-dcamon | Pulling the DCA down does not quiet the monitors | Pre-fader sends do not follow the DCA fader | Turn the monitor send or the monitor master down | The DCA's mute does cut them on a Qu | md-qu |
| md-mutegroup | Channel looks on but is silent, or its mute light flashes | A mute group or a DCA mute is holding it | Turn off the mute group, not the channel | On a Soundcraft Si Impact, hold the MUTE setup button. The name screens of the member channels glow red | md-sq md-siimp md-tfqg |
| md-nomove | Motor faders stop in the wrong place or do not respond | They need calibrating | Mix from the screen or tablet until there is a break | Yamaha TF and DM3: start with the Home key held, then run fader calibration | md-tfqg md-dm3ts |
| md-oneknob | Yamaha TF: a setting will not move | 1-knob mode is on | Turn 1-knob mode off for that channel | - | md-tfrm2 |
| md-slfader | StudioLive: faders do nothing to the room | Another mix is selected | Press Main Mix, then move a fader | Check the channels are assigned to the main | md-sl3 |
| md-slmaster | StudioLive: the master fader does not change the room | The PA is plugged into the Control Room outputs | Check the PA is on the Main outputs | The master fader also follows the selected mix, unless locked to the main | md-sl3 |
| md-xmaster | X32 or M32: master fader changes your headphones, not the room | The solo option Use Master Fader is on, and a solo is up | Clear solo | Turn the option off in the monitor preferences | md-x32 md-m32r |

[[TABLE:md-patch|Patching and stage boxes]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| md-patch-local | Mic is in socket 5, nothing on channel 5 | Channel is patched to another socket, to a stage box, or to USB | Open the channel's input or patch page and read the source | Yamaha TF: a stage box channel needs INPUT SELECT on SLOT | md-siimp md-tfqg md-qu |
| md-trimonly | X32: gain knob only gives a little trim | The channel is fed from the USB card, not the preamp | Set the inputs back from Card on the routing page | - | md-x32 |
| md-sbox | Stage box is not found | Cable, wrong port, or the box has no power | Reseat the network cable at both ends. Then look at the desk: green squares top right on an X32, a yellow dS icon on a Qu | Try another cable, straight from desk to box. X32 to S16 takes shielded Cat 5e only | md-x32 md-qu md-sq |
| md-sboxqu | Allen & Heath: no stage box icon on a Qu, or Not Connected on an SQ | The desk does not see the box | Check power at the box and the plug at both ends | SLink on an SQ does not run more than one protocol on a connection | md-qu md-sq |
| md-tio | Yamaha Tio1608-D on a TF: no audio | Quick Config, unit ID or the switches are wrong | Quick Config on at the box and on the SLOT SETUP page | Restart the desk and the box | md-tfqg |
| md-tioha | Tio1608-D passes sound but the desk will not change its gain | Head amp control is off, or too many controllers | Turn HA on in SLOT SETUP | Get down to two consoles or remotes, then restart the box | md-tfqg |
| md-qlio | Yamaha QL: rack has no input | Unit ID or DIP switches set after power-up, or wrong | Look for the SIG light on the rack | Power down, set ID and switches, power up | md-qlom |
| md-phantom | Condenser mic or active DI is dead on a Yamaha | Master phantom is off as well as the channel's | Mute the channel, then turn +48V Master on in SETUP, then the channel's | On a QL the rack has its own +48V master | md-tfqg md-dm3ts md-qlom md-x32 |

[[TABLE:ms-snake|Dead lines on a snake or stage box]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| ms-sn-one | One channel on the snake is dead | Desk channel, snake line, mic cable or mic | At the desk, plug a working line into the dead channel | Desk is fine: at the stage box, plug a working mic into the dead socket | ms-ww |
| ms-sn-many | A whole row of channels is dead on a digital desk | The channels are listening to another device | Open the input patch and pick the box the mics are in | - | ms-yam-tr2 |
| ms-sn-out | Digital desk: a mix has level and its output socket is silent | The mix is patched to another socket | Check the output patch | - | ms-yam-tr2 |
| ms-sn-amp | One amp of several gets no signal | The fault is somewhere between the desk and that amp | Swap left and right, starting at the desk | The point where the fault changes sides is the bad one | ms-ww |

[[TABLE:md-scene|Scenes, shows and safes]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| md-wrongscene | Wrong scene recalled, mix is gone | A scene brings back every setting it is allowed to | Pull the main down, recall the right scene, bring it up | An M32R has an undo on the sixth encoder of the SHOW CONTROL home tab | md-m32r md-qu |
| md-safe | Every recall wrecks the DJ channel or the walk-in music | Channel is not safe | Put that channel in the desk's safe list | Block whole kinds of setting with the global filter if the desk has one | md-qu md-sq md-qlrm2 md-ui24 |
| md-notrecalled | Scene recalled, some channels did not change | Safe, filter, focus or user limits | Look for the safe marks on those channels | A SQ safe button is white, a Qu shows a dot on the tab | md-qlom md-sq md-qu |
| md-slowscene | Yamaha QL: scene recalled, faders crawl | The scene has a Fade Time | Wait for it, or set the Fade Time to zero | - | md-qlom |
| md-nostore | Scene will not save | Scene is protected or read-only, or your login is not allowed | Save to an empty scene | Ask whoever holds the admin login | md-qlom md-tfrm2 |
| md-usbstop | SQ: USB audio dropped out when someone saved a show | Storing or recalling a show interrupts USB streaming | Start the player or DAW again | Do not store shows while anything plays from USB | md-sq |

[[TABLE:md-solo|Headphones, solo and talkback]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| md-solostuck | Headphones are stuck on one channel | A solo is on, maybe on a layer you cannot see | Press Clear Solo or Clear Cue | On SQ and Qu, clear is a job you give a soft key | md-x32 md-tfrm2 md-qlrm2 md-sq |
| md-nophones | Nothing in the desk's headphones | Phones level, monitor source or dim | Turn up phones, then pick a monitor source | On a Yamaha QL, check DIMMER is off | md-qlom md-x32 md-sl3 |
| md-faint | Solo is silent with the fader down | Solo is after the fader | Switch solo to PFL | A Si Impact on Auto changes from PFL to AFL when you solo a second input | md-sl3 md-siimp |
| md-talk | Your voice, or a tone, is in the PA or on stage | Talkback is latched, or the oscillator is on | Turn talk off, then the oscillator | On an X32, View beside the Talk button shows where it goes | md-qlom md-x32 |
| md-notalk | Talkback does nothing | No talkback mic, no destination, or the level is down | Press Talk, then check where it is sent and its level | StudioLive has no built-in talk mic. Plug one in the back | md-sl3 md-x32 |

[[TABLE:md-usb|USB recording and playback]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| md-play | Desk plays from USB, meters move, room is silent | The channel is listening to its socket, not to USB | Set the channel's source to playback or USB | On a TF that is ST IN 1, set to PLAYBACK | md-tfqg md-cq md-qu |
| md-sqmode | SQ: computer or stick has no audio | SQ-Drive and the computer port cannot run together | I/O screen, USB tab, USB Source | - | md-sq |
| md-rate | Yamaha TF says USB Sample Rate Mismatch on USB | Desk and computer are on different rates | Set the computer to the rate the desk shows | - | md-tfrm2 |
| md-cqrate | CQ and the laptop play wrong or not at all | Sample rate in the desk and the DAW differ | Set both to the same rate | A CQ on 96 kHz will not play 48 kHz multitracks from the card | md-cq |
| md-stick | Desk does not see the stick, or calls it an illegal format | Wrong format | Copy the files off. On a Yamaha TF or a Qu, format the stick in the desk | FAT32 for Yamaha TF and the Ui24R, FAT16 or FAT32 for a QL. The Ui24R reads 32 GB at most | md-tfrm2 md-qlom md-qu md-uirec |
| md-skip | Recording skips, stops or gives a buffer error | Stick writes too slowly | Use a faster stick. On a Qu, format it in the desk | The Ui24R wants 25 MB/s or better for multitrack | md-uirec md-ui24 md-qu |
| md-tflimit | TF recorder shows no files | More than 150 items in the folder | Move files into other folders | - | md-tfrm2 |
| md-driver | Windows laptop does not see the desk as a sound card | No driver | Install the maker's driver | A Mac needs none for X32, Qu, TF or DL32S | md-x32 md-qu md-tfqg md-dl32s |

[[TABLE:md-clock|Clicks, noise and clock]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| md-click | Clicks, pops or noise over everything after you linked two digital boxes | They do not share one clock | Make one box the clock and set the rest to follow it | A desk on its own goes on Internal | md-sq md-qlom md-siimp |
| md-redsq | X32: a red square at the top of the screen | Set to follow a clock that is not there | Setup, Config, and pick a clock source that is really connected | Changing the sample rate there needs a reboot of the desk | md-x32 |
| md-sqred | SQ: red cross in the title bar | Clock source has no usable clock | Touch it to read the error, then set Audio Clock Source | Linked to a Qu, the SQ has to follow the port the Qu is on | md-sq |
| md-tfclock | TF says Wrong Word Clock! | The Dante card or a Dante box is on another sample rate | Set that device to the desk's rate | - | md-tfrm2 |
| md-gigabit | TF says Linked at 10/100Mbps | A cable or switch in the Dante line is not gigabit | Swap the cable, then the switch | - | md-tfrm2 |

[[TABLE:md-tablet|Tablet and app]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| md-lost | Tablet loses the desk | Tablet hopped to another network, or the channel is crowded | Check which Wi-Fi it is on, then force quit the app and reopen it | Use an external router, and 5 GHz if the desk has it | md-dl32s md-uiconn md-cq |
| md-sleep | App drops each time the screen goes dark | iOS ends network connections when the screen is off | Keep the screen on | - | md-ms-ios |
| md-notlisted | App does not find the desk | Different subnet, blocked permission, or wrong port on the router | Same network and same address range for both | iPad: Settings > Privacy > Local Network. Router: use a LAN port, not WAN | md-ms-start md-dl32s |
| md-cqver | CQ app will not connect | App and firmware do not match, or the wrong network is on | Compare the first two numbers of both versions | On a CQ-20B, a short press of RESET swaps Wi-Fi and Ethernet | md-cq |
| md-full | One more phone will not connect | The desk has a limit on connections | Close the app on phones nobody is using | Mixing Station lists two full connections for SQ and seven for personal mixes | md-ms-sq md-ms-faq |
| md-readonly | Mixing Station shows a WING but changes nothing | Remote lock is on | Setup, Remote, turn Remote lock off for TCP | - | md-ms-wing |
| md-siapp | Soundcraft Si or Vi does not accept the app | Its network side has crashed, or another app holds it | Close ViSi Remote fully for a minute | Only a desk reboot clears the crash. Wait for a break | md-ms-hiq |
| md-uihot | Ui24R shows Connecting again and again | Crowded Wi-Fi, heat, or a show file grown too big | Move it into air and shade | Change its Wi-Fi channel from 9. Make a new show with the same settings | md-uiconn |
| md-jump | Mixing Station on an X32: app keeps jumping to another channel | It follows the desk's selection | Turn Follow ch select off in the app | - | md-ms-x32 |

[[TABLE:md-locked|Locked, frozen or will not start]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| md-xlock | X32 screen shows a big X | Console is locked | Hold HOME for about 5 seconds | - | md-x32 |
| md-lock | Every control is dead, a lock screen is up | Somebody locked it | Touch and hold the lock screen, or touch it on a QL | If it wants a password, the user's or the administrator's opens a Yamaha | md-tfrm2 md-dm3b md-qlrm2 md-qu |
| md-denied | Permission Denied!, or a padlock on one function | Your login is not allowed to do that | Ask the house engineer to log in or do it for you | - | md-tfrm2 md-sl3 md-qu |
| md-update | X32 sits in update mode and never boots | USB View was held at power-on with no good update file | Turn it off, then on without touching that button | - | md-x32 |
| md-off | You have to turn a digital desk off | It may still be writing | Amps off first, then the desk's own shutdown, then the switch | Do not cut the power while it saves | md-x32 md-qu md-sq |
| md-unknown | Hired desk is full of somebody's settings | Old scene | Save theirs first, then reset the mix settings | X32: Setup, Config, Initialize keeps their show and scenes. SQ: Mixer Config, Role. On a Yamaha TF, Initialize Current Memory keeps the scenes and Initialize All Memory wipes them | md-x32 md-sq md-tfrm2 |

A dash in this table means the manual we could open does not say. Menus are as of December 2026, and firmware can move them.

[[TABLE:md-where|Where it lives, desk by desk]]

| id | Desk | Clear solo | Main mute | Protect a channel from scenes | Lock | Source |
|---|---|---|---|---|---|---|
| md-r-x32 | Behringer X32 Compact | Clear Solo button above the main fader | Mute button by the main fader | - | Setup, Global. Hold HOME to unlock | md-x32 |
| md-r-m32 | Midas M32R LIVE | CLR SOLO button | - | Chan safe tab, SHOW CONTROL screen | - | md-m32r |
| md-r-wing | Behringer WING | CLEAR SOLO button | - | GLOBAL SAFES on the snapshot page | - | md-wingqs |
| md-r-sq | Allen & Heath SQ | Soft key you assign | - | Safes in the scene pages | Home, Lock | md-sq |
| md-r-qu | Allen & Heath Qu | Soft key you assign | - | Scenes, Safes | Home, Lock Surface | md-qu |
| md-r-tf | Yamaha TF | CLEAR key by the meter | - | RECALL SAFE | Touch and hold to unlock | md-tfqg md-tfrm2 |
| md-r-dm3 | Yamaha DM3 | - | - | SETUP, Recall Safe | Long-press to unlock | md-dm3a md-dm3b md-dm3d |
| md-r-ql | Yamaha QL | CLEAR CUE in the meter area | - | CH JOB, RECALL SAFE | SETUP, CONSOLE LOCK | md-qlrm2 |
| md-r-ui | Soundcraft Ui24R | CLEAR SOLO in the dashboard | MUTE ALL in the dashboard mutes the channels | Channel Safes in shows and snapshots | MASTER LOCK holds the main fader only | md-ui24 |
| md-r-si | Soundcraft Si Impact | SOLO CLR button, red when a solo is on | - | Isolate on the channel | Security menu | md-siimp |
| md-r-sl | PreSonus StudioLive III | Clear in the solo section | - | Scene Safe. A padlock shows on the name strip | - | md-sl3 |

Mixers with DJ channels are in [the mixer button](/mixer-button/), and hum has [its own page](/hum-and-buzz/).
