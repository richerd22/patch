## Lighting desks

You found a desk in the booth and nobody who knows it is here. Start with the tree, then find your desk in the first table. Laser software and the messages on hazers are at the end.

Output, network and node faults that are the same on every desk are in [lights not responding](/lights-not-responding/). Computer programs have [their own chapter](/lighting-software/). Menu names are as of December 2026 and move between versions.

[[TREE:ldk-tree|An unfamiliar desk and a dark stage]]

| id | Ask | Yes | No | Source |
|---|---|---|---|---|
| ldk-t-lock | Is there a padlock, a PIN box or a locked message on the screen? | Ask the last operator. See [the lock rows](#ldk-lock-ma3) | > ldk-t-bo Not locked | ldk-m3dl ldk-eoslock |
| ldk-t-bo | Is a button marked Blackout, B.O. or DBO lit or flashing? | Press it once, then look again | > ldk-t-gm No blackout | ldk-m2bkey ldk-mq-troubleshoot ldk-eosnout |
| ldk-t-gm | Are the grand master and the playback masters all the way up? | > ldk-t-page Masters are up | Push them up slowly. People may be looking straight into a light | ldk-mq-troubleshoot ldk-eosnout |
| ldk-t-page | Does any fader or button on the first page bring up light? | Use it. Leave the rest alone | > ldk-t-prog Nothing on page 1 | ldk-m2pages ldk-mq-troubleshoot |
| ldk-t-prog | Pick one light on the screen and set it to full. Does it light? | The desk and cables work. The show on this page is empty, or the wrong show is loaded | > ldk-t-out Still dark | ldk-eosnout ldk-mq-troubleshoot |
| ldk-t-out | Does the desk's own output view show that light at full? | The fault is after the desk. See [lights not responding](/lights-not-responding/) | The patch, blind mode or a disabled output. See [output rows](#ldk-out-any) | ldk-mq-troubleshoot ldk-eosnout |

[[TABLE:ldk-quick|Clear, let go and black out on each desk]]

| id | Desk | Empty the programmer | Let go of everything that is playing | Blackout | Source |
|---|---|---|---|---|---|
| ldk-q-ma2 | grandMA2 and grandMA2 onPC | Clear, up to three times, or hold it two seconds | Press Off twice, then switch things off in the Off menu | B.O. blacks out only while you hold it | ldk-m2clear ldk-m2off ldk-m2bo |
| ldk-q-ma3 | grandMA3 and grandMA3 onPC | Clear, up to three times, or hold it | Press Off twice, then Everything Off | Turn the Grand Master down | ldk-m3clear ldk-m3off ldk-m3-play ldk-m3-dogrand |
| ldk-q-avo | Avolites Titan: Tiger Touch, Quartz, Arena, T2, Titan Go | Clear | Double tap Release | A Grand Master fader, if the desk has one and it is switched on | ldk-avotips ldk-av-button-referen ldk-av-playback-contr |
| ldk-q-mq | ChamSys MagicQ | CLEAR | SHIFT and RELEASE. ALT and RELEASE for ones that are held over | DBO blacks out while you hold it | ldk-mq-programmer ldk-mq-shortcuts ldk-mq-playback |
| ldk-q-qq | ChamSys QuickQ | Lower the faders over the screen, then Clear | Action menu, Release All | Blackout, unless settings gave it another job | ldk-qq-controllingf ldk-qq-recordedcues ldk-qq-settingswind |
| ldk-q-hog | Hog 4 family | Clear | Pig and Release | Pig and the GM key | ldk-hogrel ldk-hg-grandmaster ldk-hg-magickeyscom |
| ldk-q-ox | Obsidian ONYX, NX desks | Clear | Hold Rel and press Snap | - | ldk-oxrel ldk-oxundo ldk-oxcmd |
| ldk-q-flx | Zero 88 FLX S | Clear, twice | Hold Clear, press Fader Funct. Playback 0 needs Clear and the master's Go | The grand master, if a playback was made one | ldk-flx |
| ldk-q-ls | LightShark | CLEAR | - | GrandMaster fader. It is folded away on the screen until you press its button | ldk-lshark |

[[TABLE:ldk-light|No light, wrong light]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| ldk-out-any | Faders are up and the stage is dark, any desk | Blackout, a master down, blind mode, or an empty page | Blackout off. Grand master and playback masters up | Look at the desk's output view. Light there but not on stage means the fault is after the desk | ldk-mq-troubleshoot ldk-eosnout |
| ldk-gm-avo | Avolites Titan: Grand Master fader does nothing | It is off by default in a new show | User Settings, Handles, Grand Master Fader on | Use another fader as a master | ldk-av-playback-contr ldk-av-user-settings |
| ldk-gm-ma3 | grandMA3: some lights ignore the Grand Master | Their patch has Master React set to None | Bring them down in their own cue or group | Leave the patch alone during a show | ldk-m3-dogrand |
| ldk-gm-parked | Hog 4: a light stays on with the Grand Master at zero | It is parked. Parked levels ignore the Grand Master | Select it, then Pig and Park to let it go | Ask first. Somebody may have parked a work light or a bad lamp | ldk-hg-grandmaster ldk-hg-park ldk-hg-magickeyscom |
| ldk-bo-ma2 | grandMA2: the B.O. key is lit all the time | Blackout was switched on by a command and stays on | Type Blackout Off and press Please | The key only holds blackout while you press it | ldk-m2bkey ldk-m2bo |
| ldk-bo-hog | Hog 4 without its own grand master fader: stage is dark | Master 1 is doing the grand master's job, or DBO is on | Look at the GM key. Fast flashing means blackout | Pig and GM turns blackout on and off | ldk-hg-grandmaster |
| ldk-bo-cs | ETC ColorSource: where is blackout | It is on the ribbon at the top left of the screen | Tap the button with several icons, next to the question mark, then Blackout | Setup, Settings, Console can give a button that job | ldk-csbo |
| ldk-cs-masters | ETC ColorSource: live levels work, recorded looks stay dark | The four faders over the screen are down | Push them all up | If they do nothing, they were given other jobs in setup | ldk-csmast ldk-csrec |
| ldk-eos-out | ETC Eos, Ion, Element, Gio: no light at all | Grand Master or the crossfade pair is down, or Blackout is lit red | Push all three faders up. Blackout off | Press About. Count must be over 0 and the desk must be Primary | ldk-eosnout |
| ldk-eos-color | ETC Eos: a light sits at a level and you cannot see why | The color of the number tells you what holds it | Red is set by hand. Yellow is a submaster. A small P is parked | Clear it at that source | ldk-eosnout |
| ldk-eos-led | ETC Eos: LED lights have a DMX address, stay dark | Their power runs through a dimmer or relay that is patched and off | Bring that channel to full and leave it | Ask the house technician which channel feeds them | ldk-eosnout |
| ldk-qq-hold | QuickQ: a light will not go out with the cue faders down | It is held by the programmer | Lower the faders over the screen, then press Clear | - | ldk-qq-controllingf ldk-qq-recordedcues |
| ldk-flx-uni | Zero 88 FLX S: lights on the second DMX socket copy the first | Both sockets send universe 1 unless the desk was upgraded | Plug into either one | For two universes the desk needs the upgrade | ldk-flx |

[[TABLE:ldk-clear|Clearing, letting go and wrong pages]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| ldk-prog-any | Stage does not follow the faders because something was left in the programmer | Hand set values beat the playbacks | Press Clear until its light goes out | See [each desk's keys](#ldk-quick) | ldk-mq-programmer ldk-m2clear ldk-lshark |
| ldk-clr-ma | grandMA2 or grandMA3: Clear pressed once and the lights stay | Clear works in steps. The first press only lets go of the selection | Press it three times, or hold it | Not saved? Those values are gone | ldk-m2clear ldk-m3clear |
| ldk-clr-avo | Avolites: Clear does not let go of a light | The change came from another user's programmer or the phone remote | Hold Clear and pick Clear All Programmers | A cyan dot by the value means another programmer holds it | ldk-av-button-referen ldk-av-multi-user-ope |
| ldk-clr-ox | ONYX: you cleared the programmer by accident | Undo brings it back | Press Undo | It does not undo a recording | ldk-oxundo |
| ldk-rel-any | Looks pile up and nobody knows what is running | Several playbacks are on at once, some on other pages | Release all, then start one look | Warn people. The stage goes to its default state, which may be dark | ldk-hogrel ldk-m2pages ldk-mq-shortcuts |
| ldk-m2-page | grandMA2: faders work, buttons are the wrong ones, or the other way round | Faders and buttons have their own page numbers | Tap page 1 in the page pool. Both jump | Hold Fd Pg - for faders, or Bt Pg - for buttons, two seconds | ldk-m2pages |
| ldk-mq-held | MagicQ: a fader will not take control | The show has the level somewhere else. The screen says Pickup | Move the fader the way the arrow points until it catches | - | ldk-mq-troubleshoot |
| ldk-ox-yellow | ONYX: a playback button flashes yellow, fast | The real fader is at a different level than its cuelist | Move the fader to meet it | Slow yellow is different: selected and paused | ldk-oxstat |
| ldk-hog-page | Hog 4: the page will not change | Guard is on in the page directory | Open the page directory and turn Guard off | Or type Page, the number, Enter | ldk-hg-changepage |
| ldk-flash-swap | MagicQ: a flash button kills all the other lights | ADD/SWAP is on SWAP | Press the button over the Grand Master. Green is add, red is swap | Swap only touches levels, not color or position | ldk-mq-playback |
| ldk-avo-keys | Avolites: Select and Flash buttons do odd things | A different key profile is loaded | Hold Avo and look at the current key profile | Run and Nightclub are two of the profiles that come with the desk | ldk-avorel ldk-av-key-profiles ldk-av-button-referen |
| ldk-solo-ma | grandMA: one light on, all others off, for no reason | Solo is on | Press Solo | Look for Highlight and Freeze too | ldk-m2solo ldk-m2freeze |
| ldk-panic | grandMA3: nothing makes sense before doors | Many small settings were changed | Save the show, then run the Panic macro. Not during a show | It switches off every playback, clears the programmer and stops remotes, timecode and agenda | ldk-m3-panic |

[[TABLE:ldk-lock|Locked, dead or wrong screens]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| ldk-lock-ma3 | grandMA3: the screen says the desk is locked | Somebody locked it. The desk keeps running | Ask the last operator | The same key press that locks it unlocks it. It is in the maker's manual | ldk-m3dl |
| ldk-lock-avo | Avolites: the desk is locked, or only shows a few buttons | Avo and Lock was pressed, or it starts locked | Use the Venue Mode buttons if they show | Ask for the Venue Mode or Programmer password | ldk-av-button-referen ldk-av-other-parts-of ldk-av-user-settings |
| ldk-lock-eos | ETC Eos or Ion: keys and faders do nothing, the screen looks normal | The desk is locked | Hold Shift and Escape. The same keys lock it | Version 1.9.6 and older: Clear and Escape | ldk-eoslock |
| ldk-lock-flx | Zero 88 FLX S: it wants a PIN | Lock Console is on | Ask who set it | No answer: Zero 88 or the dealer | ldk-flx |
| ldk-lock-qq | QuickQ: you can run the show, you cannot change anything | The access level is Operator or Programmer | Run the show as it is | Settings has the level. Passwords forgotten: ChamSys support can get you back in | ldk-qq-settingswind |
| ldk-qq-lvl | QuickQ: the usual home screen is gone | In Operator level the home screen turns into the Execute window | Use the buttons on it | Settings, access level, if you have the password | ldk-qq-settingswind |
| ldk-bk-ma2 | grandMA2: a screen goes black and the desk runs on | The BlackScreen command | Tap Show All Displays in the lower right corner | Or type BlackScreen Off and press Please | ldk-m2bscr |
| ldk-mq-white | MagicQ: a white screen | The display has power but no picture data | Press the S buttons. If the blue light follows, the desk is running | Technician. The cable is inside | ldk-mq-troubleshoot |
| ldk-mq-lines | MagicQ: lines or wrong colors on the screen | The graphics did not start cleanly | Shut down: hold the three cursor keys and press DBO | Start it again | ldk-mq-troubleshoot |
| ldk-mq-ten | MagicQ: all ten S buttons flash blue | The front panel has lost contact with the computer inside | Plug in a mouse and use that | Technician | ldk-mq-troubleshoot |
| ldk-mq-touch | MagicQ: touch lands in the wrong place or not at all | Calibration, dirt in the edges, or liquid | Clean around the edges | CTRL and SET starts calibration | ldk-mq-troubleshoot |
| ldk-mq-ghost | MagicQ: windows open and keys press themselves | A stuck button, something lying on the desk, or a recorded macro | Take everything off the desk | Board test mode, CTRL, ALT and SHIFT, shows the stuck one | ldk-mq-troubleshoot |
| ldk-av-touch | Avolites: touch is offset | Calibration | Tools, Control Panel, Touch Screen Setup | Clean the edges first | ldk-av-the-system-men |
| ldk-av-wet | Avolites: touch went mad after cleaning or a spill | Moisture between the glass and the frame | Dry the edge with clean, dry paper | Clean with a barely damp cloth next time | ldk-av-cleaning-the-c |
| ldk-av-key | Avolites: one hard key is broken in the middle of a show | - | Tools, Virtual Panel. The key is on the screen | Repair it after | ldk-avotips |
| ldk-av-ext | Avolites: an outside screen says disabled | External screens are off until you turn them on | Avo and Disk, Display Setup, then press External Display Disconnected | It changes to Connected | ldk-av-external-displ |
| ldk-eos-touch | ETC Gio, Eos Ti, Gio @5 or Cobalt: parts of the screen are dead or press themselves | The screen is failing | Use a mouse | Call ETC. These screens are not meant to be calibrated by hand | ldk-eostouch |
| ldk-eos-swap | ETC Eos: touching one screen moves things on the other | The screens are matched wrongly, often after a reinstall | Exit to the shell. Settings, General, Monitor Arrangement | Configure Touchscreens, then follow the screen. You need a keyboard | ldk-eoswrong ldk-eostouch |
| ldk-eos-apex | ETC Apex: touch is off target | Calibration | Shell, Settings, General, Monitor Arrangement | Reset Calibration, then Calibrate, and touch each cross | ldk-eosapexcal |
| ldk-flx-ts | Zero 88 FLX S48: the outside touch screen shows a picture, touch is dead | It needs a USB cable as well as the DVI cable | Plug in both | Setup, System Settings, Calibrate | ldk-flx |
| ldk-hog-panel | Road Hog 4, Nano or Hoglet 4: panel buttons and lights come and go | A loose low voltage plug inside | Use the mouse and keyboard | Service. The desk has to be opened | ldk-hfp |

[[TABLE:ldk-boot|Will not start, freezes, shuts down]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| ldk-shut-any | How to turn an unknown desk off | It is a computer. Pulling the plug can hurt its storage | Save, then use its own shut down menu | Only then the switch at the back | ldk-m2shut ldk-mq-systemmanage ldk-av-tiger-touch |
| ldk-ups-any | The desk stays on when the power goes | Some desks have a battery inside, MagicQ for one | Save and shut down properly. Do not wait for it to run flat | Tell somebody the desk lost its power | ldk-mq-systemmanage ldk-mq-troubleshoot |
| ldk-m2-linux | grandMA2: white text on a black screen, ending in root@ | The software crashed and the system under it is still up | Press the up arrow until autostart shows, then Please | It starts with a backup of the show | ldk-m2lin |
| ldk-ma3-clean | grandMA3: starts, then falls over when the show loads | The show file or the user settings | Hold Ctrl while you tap the mode at start-up. This is Clean Start | It clears the loaded show and all user settings. Saved shows can be loaded after | ldk-m3-clean |
| ldk-ma3-wing | grandMA3 onPC: the command wing is not found | USB cable or port, a Windows update, or power settings | Turn the wing off and on. Try another cable and port | Clean Start, which clears the show and user settings | ldk-m3-noconn |
| ldk-mq-grub | MagicQ MQ80: a text menu called GNU GRUB | It was not shut down properly | USB keyboard, pick the top line, MagicOS4, and press Enter | Do not cycle the power at this screen. The maker says it can damage the drive | ldk-mq-troubleshoot |
| ldk-mq-80 | MagicQ MQ80: blue lights by the screen, screen stays black | It has lost its start-up settings | Plug in an outside monitor to see if it runs | ChamSys support. The fix is in the BIOS and needs a keyboard | ldk-mq-troubleshoot |
| ldk-mq-rec | MagicQ MQ50, MQ70 or MQ250M: powers on, MagicQ never starts | The system is damaged | Recovery button on the back, held at power on. It can erase shows | Get your show file off first, or ask ChamSys support | ldk-mq-troubleshoot |
| ldk-cs-off | ETC ColorSource: goes off when the desk is moved | A poor contact at the power plug | Pull the plug right out, wait, push it back in | Tape the cable so it cannot move. Then ETC or the dealer | ldk-cspwr |
| ldk-cs-loop | ETC ColorSource: starts, lights run across the buttons, starts again, for ever | A known fault, cured in software 2.5.0 | Call ETC. The way out wipes the shows on the desk | After that, update it | ldk-csloop |
| ldk-hog-frz | Hog 4: screens freeze, lights still run | One part of the software has stopped | Pig, Open and Backspace opens Launched Processes | Right click the stuck one, then Restart | ldk-hg-crash |
| ldk-hog-out | Hog 4: no DMX from the back of the desk | The DMX part inside is not found, or the processor is off | Setup, Control Panel, System Info. The DMX widget should have a serial number | Setup, Network. It should say Outputs Active | ldk-hg-nodmx |
| ldk-ox-boot | ONYX desk: "Reboot and Select proper Boot device" | An install that did not finish | Desk off. Move the stick to a white USB 2.0 port. Desk on | Obsidian support | ldk-oxos |
| ldk-ox-fw | ONYX: "Old Firmware Detected" | The panel's own software is older than ONYX | Finish the show. Then Menu, Tools, Diagnostic, Firmware Update | "IIC PCB scan failed" can be ignored | ldk-oxfw |
| ldk-flx-start | Zero 88 FLX S: does not start properly | A stick or other USB drive, or a bad show | Pull out every USB drive and try again | Call Zero 88 before you clear show data or install again. Both lose the show | ldk-flx |
| ldk-av-panel | Avolites Tiger Touch: faders and switches go odd, screen is fine | The panel electronics are confused | Panel reset switch on the back. DMX drops while it restarts | Warn people first | ldk-av-tiger-touch |

[[TABLE:ldk-sound|The desk is doing it by itself]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| ldk-auto-any | Lights change and nobody touches the desk | Sound to light, a chase, timecode, a timer or a remote | Look for a lit button marked Music, Sound or Auto | Then timecode, agenda and remotes | ldk-obey40 ldk-m2ag ldk-m3-agenda |
| ldk-auto-ag | grandMA: looks fire at set times, or the desk turns itself off | The agenda | Open the Agenda window. On grandMA2 tap the button at the top right until it says Stopped | Ask who wrote the entries. They may run the house lights | ldk-m2ag ldk-m3-agenda |
| ldk-auto-tc | grandMA3: cues run in step with a track | A timecode show is running | Press Off twice. Switch it off on the Timecodes tab | - | ldk-m3-timecode ldk-m3-play |
| ldk-auto-small | Small 192 channel desk: scenes change to the beat | Music trigger or Auto is on | Press Music. Press Auto/Del | Then pick a scene by hand | ldk-obey40 ldk-dmxop ldk-eur |
| ldk-lc-hold | Behringer LC2412: you change things and the stage stays put | HOLD is on | Press HOLD | Check BLACKOUT too | ldk-lc2412 |
| ldk-lc-p | Behringer LC2412: memories cannot be called up, the display says P | It is in preset mode | Press UP or DOWN to a number and wait three seconds | MAIN and the A or B fader must be up | ldk-lc2412 |

[[TABLE:ldk-small|Small desks and wall panels]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| ldk-small-dark | 192 channel desk, such as ADJ DMX Operator or Eurolite DMX Operator: on, and no light | Blackout is on. The ADJ one starts that way | Press Blackout. The indicator goes out | Pick a fixture button, then a fader | ldk-dmxop ldk-eur |
| ldk-ob-pol | Chauvet Obey 40: on, blackout off, still nothing | The DMX polarity switch on the back | Flip it, then look again | Cable and address of the first light | ldk-obey40 |
| ldk-ob-odd | Chauvet Obey 40: faders control the wrong things | Somebody changed the fader setup | Find out if anybody needs what is stored | A reset puts it right and erases all scenes, chases and settings | ldk-obey40 |
| ldk-ob4-one | Chauvet Obey 4: blackout only works on some lights | It works on the selected ones | Double tap Blackout for all | It fades if Fade Time is up | ldk-obey4 |
| ldk-ob4-snd | Chauvet Obey 4: Sound does nothing | It does not work in every mode | Pick RGB Fade, Auto or one of the Chases | Turn up the microphone knob | ldk-obey4 |
| ldk-wp-stk | Nicolaudie STICK-DE3: all its lights flicker except standby | It does not see an SD card | Take the card out and put it back | A card of 32 GB or less, FAT16 or FAT32, with the show written again | ldk-stde3 |
| ldk-wp-msg | Nicolaudie STICK-DE3: an error word on the display | See the list in the detail | Write the show to the card again | Dealer | ldk-stde3 |
| ldk-wp-touch | Nicolaudie STICK-DE3: touch buttons are dead | It took its zero point with something close to its back | Power off. Fix it to the wall. Power on, hands off | Keep metal away from the back | ldk-stde3 |
| ldk-wp-uni | Unison wall panel: no lights on it, no reaction | No power to it | Try another panel in the room | All dead: the processor. One dead: that panel or its wire. ETC or the installer | ldk-uns |
| ldk-wp-lcd | ETC Paradigm touch panel: stuck on "Unbound" or "Initializing Session State" | A known fault in version 2.1.0 | The house technician can restart the Paradigm processor | Ask ETC for the update, version 2.1.2 or later | ldk-plcd |
| ldk-ls-wifi | LightShark: the tablet lost the desk | WiFi dropped. The show goes on inside the box | Join the network called LightShark and some letters, then open lightshark.work | Use a network cable if the room is full of phones | ldk-lshark |

[[TABLE:ldk-save|Shows: save, load, find]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| ldk-sv-any | You have to touch somebody else's show | - | Save a copy under a new name first, on the desk and on a stick | Do your work in the copy | ldk-mq-systemmanage ldk-hg-backingup ldk-av-loading-and-sa |
| ldk-sv-stick | The desk does not see your USB stick | It has the wrong format or is too big | FAT32. grandMA2: 16 GB or less, no spaces in its name | QuickQ: 32 GB or less | ldk-m2usb ldk-qq-filemanageme |
| ldk-sv-new | A show from another desk will not open | It was made in newer software | Open it on a desk with that version | Shows go forward, not back | ldk-av-loading-and-sa |
| ldk-m2-to3 | grandMA2 show into a grandMA3 | It converts, with holes | On grandMA2 onPC use Save as grandMA3. Then check every cue | Macro commands do not come across, and only simple effects do | ldk-m2save3 |
| ldk-av-few | Avolites: a big show on a small desk, the last universes are dead | The desk's limit is lower than the show needs | The lowest lines go out. Patch what matters there | Nothing is lost. The rest is kept in the file | ldk-av-dmx-output-map |
| ldk-av-art | Avolites: XLR works, Art-Net does not, new show | Art-Net output is off in a new show | DMX settings: turn on the power switch on the Art-Net node | - | ldk-av-dmx-output-map |
| ldk-av-wipe | Avolites: you opened New Show and the patch is gone | New Show clears the desk | Disk, Load Show, then pick the old one | It saves itself every 30 minutes, so look for an autosave | ldk-av-clearing-the-c ldk-av-loading-and-sa |
| ldk-qq-reset | QuickQ: somebody suggests a factory reset | There are two kinds | Reset Settings keeps the shows | Full Reset deletes shows, fixture files and audio | ldk-qq-factoryreset |
| ldk-ma-param | grandMA: some lights in the patch get no output | The show needs more parameters than the desk has | Count what the hardware gives you | More MA hardware adds more | ldk-m2par ldk-m3-param |
| ldk-mq-demo | MagicQ on a computer: "DEMO MODE" in the title bar | No ChamSys box that unlocks it is plugged in | Playback still works, with DMX over a MagicDMX or the network | A bigger interface unlocks remote, timers and more | ldk-mq-magicqpc |
| ldk-mq-uni | MagicQ: values move on the screen, a universe sends nothing | That universe is not enabled | Setup, View DMX I/O. Turn it on | Test, Ramp sends a moving signal to try the cable | ldk-mq-troubleshoot |

[[TABLE:ldk-msg|Words on the screen]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| ldk-mq-box | MagicQ: Master=0, DBO, Blind or Inhibit in the status box | Each one is a reason for a dark stage | Master up. DBO off. Blind off | Inhibit means another desk has taken over | ldk-mq-troubleshoot |
| ldk-mq-net | MagicQ: Net Dis, Inv Net or Inv Net Clash | The network port is off, the address is wrong, or two boxes share one | Setup, network settings | Clash: change one of the two | ldk-mq-troubleshoot |
| ldk-mq-art | MagicQ: Art Cflct or sACN Cflct | Another box sends the same universe | Find it and turn its output off | Out Cflct is two of your own universes set to one number | ldk-mq-troubleshoot |
| ldk-mq-emerg | MagicQ or QuickQ: EMERGENCY, or the desk has gone quiet when another was plugged in | Hot takeover. One system gave way to another | Find the other desk or the wall button | Unplug the visiting desk and the house one comes back | ldk-mq-troubleshoot ldk-qq-hottakeover |
| ldk-m2-errn | grandMA2: a red error with a number after a command | The desk did not understand or was not allowed | 44: your user has no rights. 43: log in. 57: the object is locked | 14: nothing there. 31: a limit. 40: missing hardware | ldk-m2err |
| ldk-m2-user | grandMA2: you may look but not touch | You are logged in with a limited user | Tools, Login, with a user that has the rights | Ask for the password | ldk-m2login |
| ldk-m2-coll | grandMA2: Session Collision on all screens | Two desks both think they are in charge, after a network break | Stop. Talk to the other operator | Join throws your show away. Take Over throws theirs away. Leave keeps both | ldk-m2coll |
| ldk-ma3-msg | grandMA3: a colored envelope with a number | New messages | Red needs you now. Yellow should be looked at | Brown is an error. Green can wait | ldk-m3-msg |
| ldk-ma3-sess | grandMA3: two desks will not join a session | Different software, name or location | The first three parts of the version must match | Then session name and location | ldk-m3-sess |

[[TABLE:ldk-hand|Second desks, hand over, phone apps]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| ldk-ho-two | A guest desk is plugged in and the lights fight | Two desks send the same universe | Turn off the output on one of them | Or pull its DMX cable, if it uses one | ldk-mq-troubleshoot ldk-oxxnet |
| ldk-ho-ox | ONYX: the main desk died and the second one has the show, but no light | X-Net does not switch DMX | Move the DMX cables, or turn network output on at the second desk | Main desk's output off first | ldk-oxxnet |
| ldk-ho-avo | Avolites: main desk died, a backup is linked | The backup waits for you | On the backup, open TitanNet and press Takeover | The old one goes quiet. Leave it that way until after | ldk-av-multi-user-ope ldk-av-linking-consol |
| ldk-app-ma2 | grandMA2 web remote refuses you | Remotes are off, or you used Administrator | Setup, Console, Global Settings, Remotes: Login Enabled | Use another user. Three at a time at most | ldk-m2web |
| ldk-app-ma3 | grandMA3 web remote does not open | It is off, or the address has no port | Turn on Web Remote in the network menu | Type the desk's address and :8080 | ldk-m3-webr |
| ldk-app-flx | Zero 88 remote app does not connect | Remote is off in setup, or a different network | Setup, Remote: turn it on. Check for a password | Phone and desk need addresses in the same range | ldk-flx |
| ldk-app-ox | ONYX Remote app finds no desk | It is off by default | Menu, Settings under Network, Interfaces. Turn on ONYX Remote for that port | The desk needs a WiFi router on it, and the app needs the passcode | ldk-oxrem |
| ldk-app-qq | QuickQ Rack: the phone app finds nothing | WiFi is off. The WiFi light is red | Hold the WiFi button on the back for two seconds | Green is on and waiting. Blue is a phone connected | ldk-qq-gettingstart ldk-qq-factoryreset |

Never point a laser app at a room to test it. The rows below are about the software only. If a laser stops itself, a safety device did its job. Leave it and call the laser's operator. Laser faults and rules are in [lasers](/lasers/).

[[TABLE:ldk-laser|Laser software]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| ldk-las-en | Pangolin QuickShow or BEYOND: cues play on the screen, no laser | Laser output is off each time the program starts | The laser operator turns on Enable Laser Output, with the area clear | Then look at the laser's own emission light and safety chain. Leave the chain alone | ldk-pqen ldk-pqen2 |
| ldk-las-fb4 | QuickShow or BEYOND does not see the FB4 | It has no network address, or it is in another mode | Use the knob on the FB4. Mode must be Beyond/QS | Network settings: turn on AutoIP. Check the cable | ldk-pfb4 ldk-pfbs |
| ldk-las-led | FB4: what the four small lights mean | - | Green is the SD card. Yellow is the network | Orange is DMX or Art-Net. Red is emission | ldk-pfb4 |
| ldk-las-lag | BEYOND: the first lasers run well, the last ones stutter or drop out | The computer cannot keep up, or a weak network adapter | Close other programs. Use a proper network port, not a USB adapter | A plain switch and short, latched cables | ldk-pbynet |
| ldk-las-esc | How to stop all cues in QuickShow at once | - | Press ESC | That stops the program's output. The emergency stop is a separate button, and it is the one for danger | ldk-pqbo |
| ldk-las-cube | Laserworld CUBE app will not start or connect | Location or Bluetooth permission is off | Allow both. Stand one to three meters away | Forget the laser in the phone's Bluetooth list and pair again | ldk-lwcube |

If the smoke alarm sounds, that is a fire until the building says it is not. See [haze and fog](/haze-and-fog/) for alarms, fluid and general faults. These are the words each maker's machine shows. Fog machines are hot inside, and some run on bottled gas. Nobody opens one at a show.

[[TABLE:ldk-haze|Hazer and fog machine messages]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| ldk-hz-refill | MDG theONE: ERROR = REFILL, code C | The machine cannot fill its own tank | Check the outside bottle and that the tube end is in the fluid | Look for a loose or leaking fluid line | ldk-mdgone |
| ldk-hz-plow | MDG: ERROR = P. LOW | Gas pressure is too low | The gas bottle is shut or empty. The person who handles the gas checks it | Listen and look for a leaking or frozen line. If so, shut the bottle and stop | ldk-mdgone ldk-mdgat |
| ldk-hz-phigh | MDG: ERROR = P. HIGH | Gas pressure is too high, or a valve inside sticks | Stop. The person who handles the gas checks the regulator and the bottle type | MDG service if it comes back | ldk-mdgone ldk-mdgat |
| ldk-hz-mheat | MDG: ERROR = HEATER, T. HIGH or T. SAF | The heater or its sensors | Turn it off and on once | Service if it comes back. On HEATER, check the supply voltage is right | ldk-mdgone ldk-mdgat |
| ldk-hz-pcb | MDG: PCB HIGH | The electronics are too hot | Clear its vents. Move it out of the heat | Restart it when it has cooled | ldk-mdgone ldk-mdgat |
| ldk-hz-lk4 | Look Solutions Unique 2 or Smoke Factory Tour Hazer II: E-4 | It is too hot and has turned its heater off | Clear its fan. Let it cool | Unplug it for a moment, then plug it in again | ldk-uniq ldk-tour |
| ldk-hz-lk8 | Look Solutions Unique 2 or Smoke Factory Tour Hazer II: E-8 or E-1 | E-8: the vaporizer is clogged. E-1 is a fault for service | Use another machine | Send it to the dealer | ldk-uniq ldk-tour2 |
| ldk-hz-bvap | Hazebase Bazer: "faulty vaporizer", "vaporizer not present or broken" or "flap open" | The part that makes the fog is worn, loose or its cover is open | Off at the wall. The person trained on it checks the cover | A new vaporizer, or service | ldk-baz |
| ldk-hz-jout | Martin JEM ZR25, ZR35 or ZR45: FLUID OUT | Out of fluid. It stopped to save the pump | Fill it, then SETTINGS, PRIME, YES | Prime again if there is still air in the tube | ldk-zr |
| ldk-hz-jerr | Martin JEM: CALIBRATION ERROR or SYSTEM ERROR | A fault inside | Turn it off. Use another machine | Martin service | ldk-zr |
| ldk-hz-ant1 | Antari HZ-1000: Sensor Error | The case cover is closed | Open the case cover all the way | - | ldk-hz1000 |
| ldk-hz-ant2 | Antari HZ-1000: Temp 1, Temp 2 or Temp 3 Error | 1 and 2 are the compressors, 3 is the inside | Turn it off. Give it air. Let it cool | Service if it comes back in a cool room | ldk-hz1000 |
| ldk-hz-ant5 | Antari HZ-500: "DOOR CLOSED!!" and a beep | The door is not fully open | Open it all the way | Leave the door sensor on | ldk-hz500 |
| ldk-hz-ant6 | Antari HZ-500: "Out Of Order" | Too hot. The thermostat stopped it | Clean the mesh over the fan | Let it cool with room around it | ldk-hz500 |
| ldk-hz-chv | Chauvet Hurricane Haze 2D or Hurricane 1800 Flex: red light, no fog | Red is warming up, up to ten minutes | Wait | Flashing red is air in the tube. Let it warm fully, off for five seconds, then on | ldk-ch2d ldk-ch18 |
| ldk-hz-chb | Chauvet Hurricane Haze 2D or 1800 Flex: blue light, no fog or it spits | The wrong fluid, or a blocked tube | Use the maker's fluid. Clean it with the maker's cleaner | Still bad: Chauvet service | ldk-ch2d ldk-ch18 |
| ldk-hz-hes | High End Systems FQ-100: still says empty after a refill | The fluid sensor has not noticed | Turn the fluid sensor off. Run it until fog comes | Turn the sensor back on | ldk-fqsens |

What a stranger should leave alone: factory resets, New Show, Wipe, updates and any menu called Service. Each of them can cost the house its show.[^ldk-av-clearing-the-c][^ldk-csloop][^ldk-qq-factoryreset]
