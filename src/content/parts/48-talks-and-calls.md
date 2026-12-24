## Talks, slides and video calls

For a talk, a launch, an awards night, or a room with people on a call. If the wall shows the speaker's notes, start at [wrong screen](/video-software/#vs-pp-swap). For lapel, headset and lectern mics, see [speech mics](/mics/#ms-sp-lect).

[[TREE:tlk-tree-far|The people on the call cannot hear the room]]

| id | Ask | Yes | No | Source |
|---|---|---|---|---|
| tlk-far1 | Is the mic button in the call showing a line through it? | Unmute it | > tlk-far2 Look at the mic it uses | tlk-tmic |
| tlk-far2 | Is the call set to the input your desk feeds, and not the laptop's own mic? | > tlk-far3 Look at the permission | Pick the right one in the call's audio settings | tlk-tmic tlk-zmix |
| tlk-far3 | Is the app allowed to use the microphone in the computer's privacy settings? | > tlk-far4 Look at the feed | Switch it on, close the app and open it again | tlk-tmic tlk-winmic tlk-macmic |
| tlk-far4 | Does the computer's input meter move when someone talks into a room mic? | The room side works. Make a test call in the app | Check the cable from the desk and the input volume | tlk-winmic tlk-tmic |

[[TABLE:tlk-t-click|Clickers and cue lights]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| tlk-cl-dead | Logitech R400 clicker does nothing | Flat batteries, or its power switch is off | Check the switch, then the batteries and which way round they are | Check the receiver is plugged in, then restart the computer | tlk-r400 |
| tlk-cl-range | Clicker only works near the laptop | Too far away, or the receiver is hidden. R400 reaches 15 m, R500 20 m, a Kensington 33374 10 m | Get the receiver and the clicker in sight of each other | R500: move cables and dongles away from the receiver | tlk-r400 tlk-r500range tlk-kens |
| tlk-cl-drops | Logitech R700 keeps losing its connection | Low battery, a USB hub in the way, or radio noise | Plug the receiver straight into the computer | Keep other electrical devices 20 cm (8 in) from it, or use another USB port | tlk-r700 |
| tlk-cl-spot | Logitech Spotlight will not connect | It is flat, or the receiver is loose | Charge it, turn it on, and move the receiver to another USB port | Use Bluetooth, and check Logi Options+ is running | tlk-spotconn |
| tlk-cl-noport | No USB port for the R500 receiver | The laptop has no matching port | Hold the laser and back buttons for 3 seconds, then pair by Bluetooth | Press nothing else for 20 seconds, or pairing stops | tlk-r500conn |
| tlk-cl-laser | R500 changes slides, laser is dead | The battery is low and the laser is off to save it | Fit a new AAA | Until then the clicks last about a week more | tlk-r500start |
| tlk-cl-kred | Kensington 33374 receiver flashes red at each press | The clicker's battery is low | Change the batteries | - | tlk-kens |
| tlk-cl-cue | PerfectCue light ignores the remote | The channel switches do not match | Set all 8 small switches the same on the remote and the light | Two lights wired together: the one nearest the remote is MASTER, the other SLAVE | tlk-dsan tlk-dsan3 |
| tlk-cl-auto | PerfectCue light comes on, slides stay put | The AUTO switch has cut the USB link | Set AUTO to the laptop's port, A or B | Check the USB cable to the laptop | tlk-dsan |
| tlk-cl-12v | About to plug a PerfectCue XLR into the sound desk | That socket carries 12 V for other cue lights | Do not. Never connect it to audio gear or a network port | - | tlk-dsan tlk-dsan3 |
| tlk-cl-skip | Slides move or skip by themselves | A second remote on the same channel, or auto-advance is on | PerfectCue: move the light and its remote to another channel | Google Slides: Options, Auto advance options | tlk-dsan3 tlk-gspres |
| tlk-cl-build | One click and the slide does not change | The click plays the next animation first | Click again | Keynote: wait for the bar on the presenter display to go from red to green | tlk-pptkeys tlk-keypres |
| tlk-cl-jump | Need to get to slide 12 fast | - | Type 12 and press Enter. Works in PowerPoint, Google Slides and Keynote | - | tlk-pptkeys tlk-gspres tlk-keypres |

[[TABLE:tlk-t-deck|Slides that come up wrong]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| tlk-dk-nopv | No speaker notes, both screens show the slide | The laptop is duplicating, or Presenter View is off | Windows: press Windows and P, choose Extend | PowerPoint: Slide Show tab, tick Use Presenter View | tlk-winproj tlk-pptmon |
| tlk-dk-swap | Next speaker's laptop gives no picture after the swap | It is set to its own screen only, or has not seen the projector | Windows: press Windows and P, choose Extend or Duplicate | Settings, System, Display, Multiple displays, Detect | tlk-winproj |
| tlk-dk-min | Slides vanished when the screen cable came out | Windows minimizes windows when a monitor goes | Plug it back in. Windows puts them back | Settings, System, Display, Multiple displays, untick the minimize box | tlk-winproj |
| tlk-dk-font | PowerPoint fonts are wrong, or letters are empty boxes | The font is not on this computer | On the speaker's laptop: File, Options, Save, tick Embed fonts in the file | Pick Embed all characters. Some fonts do not allow it | tlk-pptfont |
| tlk-dk-kfont | Keynote says fonts are missing | The font is not on this Mac | Click Show in the message and pick a replacement | Too late for the message: Format, Font, Replace Fonts | tlk-keyfont |
| tlk-dk-43 | Slides are square on a wide screen | They were made in 4:3 | PowerPoint: Design, Slide Size, Widescreen | Asked about scaling: Ensure Fit keeps everything on the slide | tlk-pptsize |
| tlk-dk-crop | Text runs off the slide after changing the size | Maximize was picked | Change it again and pick Ensure Fit | - | tlk-pptsize |
| tlk-dk-mute | Video in PowerPoint plays with no sound | It is muted or turned down in the slide show, or the laptop sends sound elsewhere | Windows: press Alt and U, then Alt and Up | Speaker icon on the taskbar, arrow, pick the right output | tlk-pptkeys tlk-winsound |
| tlk-dk-link | Video in PowerPoint will not play on the show laptop | The file is only linked, and it stayed on the other laptop | Copy the video into the same folder as the slides | Embed it. Online video needs a network | tlk-pptav |
| tlk-dk-wmv | Video in PowerPoint will not play on a Mac | It is a Windows Media file | Convert it to .mp4 with H.264 video and AAC sound | - | tlk-pptavf |
| tlk-dk-lag | Video in PowerPoint stutters | The laptop cannot keep up | Close every other program | Compress the media in the file | tlk-pptav |
| tlk-dk-gvid | Google Slides video will not start on the click | It is set to manual, which needs a click on the video itself | Click the video | Format options, Video playback, Play (on click) | tlk-gsvid |
| tlk-dk-goff | Google Slides will not open without internet | Offline access was never set up | Get online once in Chrome or Edge, then Drive, Settings, Offline | In the file: File, Make available offline | tlk-gsoff |
| tlk-dk-gwho | Google says another user has already enabled offline | One account per browser profile | Make a second browser profile and turn offline on there | - | tlk-gsoff |
| tlk-dk-gadm | Google says offline sync is disabled by your administrator | The account's admin has switched it off | Download it while online, as PPTX or PDF | Use another account | tlk-gsoff tlk-gspres |
| tlk-dk-white | Slide turned blank white in the talk | Someone pressed W, or a comma in PowerPoint | PowerPoint: press W again | Google Slides: press any key | tlk-pptkeys tlk-gspres |
| tlk-dk-dark | Windows laptop screen goes off in the talk | The screen timer. As of December 2026 some laptops start at 5 minutes plugged in, 3 on battery | Touch a key | Settings, System, Power & battery, Screen, sleep & hibernate timeouts | tlk-winpower |
| tlk-dk-mdark | MacBook goes to sleep in the talk | Its display timer | Touch a key and plug the charger in | System Settings, Battery, Options: prevent automatic sleeping on the adapter when the display is off | tlk-macsleep |

[[TABLE:tlk-t-zoom|Zoom]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| tlk-zm-share | Zoom callers see the video, no sound | Share Sound was not ticked | While sharing: Share menu, More, Share computer sound | Next time tick Share Sound before you press Share | tlk-zusc tlk-ztor |
| tlk-zm-music | Live music sounds thin or drops out on Zoom | Zoom filters it out as background noise | Settings, Audio, Original sound for musicians | Then turn Original Sound on at the top left of the meeting | tlk-zorig3 tlk-zorig4 |
| tlk-zm-echo | Echo on Zoom once Original Sound is on | Echo cancellation is not ticked and the sound is on speakers | Settings, Audio, tick Echo cancellation | Listen on headphones | tlk-zorig4 tlk-zorig3 |
| tlk-zm-level | Zoom keeps changing the mic level | Zoom adjusts it automatically | Settings, Audio, switch off Automatically adjust microphone volume | - | tlk-zorig4 |
| tlk-zm-dev | Zoom uses the laptop mic, not the desk | The wrong microphone is picked | Arrow next to Mute, pick the desk's input | Check the speaker in the same list | tlk-zumd |
| tlk-zm-wait | Guest speaker is stuck in the Zoom waiting room | The host has to let them in | Host: admit them, one by one or all together | Join Before Host does nothing while the waiting room is on | tlk-zumd |
| tlk-zm-rec | Someone cannot record the Zoom meeting | The host has not allowed it | Host: Participants, point at the name, Allow Record | The host's account must allow local recording. Attendees cannot start a cloud recording | tlk-zumd |
| tlk-zm-take | A stranger shares their screen onto your wall | Everyone may share | Arrow next to Share Screen, Advanced Sharing Options, Only Host | - | tlk-zumd |

[[TABLE:tlk-t-teams|Microsoft Teams]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| tlk-tm-share | Teams callers see the video, no sound | Sound is not included in the share | Point at the top of the shared window, Share audio | Windows: set Teams and the computer to the same speaker | tlk-tshare |
| tlk-tm-mac | Teams on a Mac will not share sound | The Teams audio driver is missing | Install it when Teams offers | Restart the Mac | tlk-tshare |
| tlk-tm-low | Sound shared in Teams is far too quiet, on Windows | Windows turns other sounds down in a call | Sound Control Panel, Communications, Do nothing | - | tlk-tshare |
| tlk-tm-hdmi | Laptop on the Teams room cable: picture, no sound | Teams room consoles do not take computer sound by cable | Join on the laptop with Audio off, then share with Include sound | - | tlk-tshare |
| tlk-tm-ping | Callers hear your pings and pop-ups in Teams | Include sound sends every sound the computer makes | Turn on do not disturb | In a browser: share one tab with tab audio | tlk-tshare tlk-windnd |
| tlk-tm-mic | Teams callers cannot hear you | Muted, or the wrong mic | Unmute, then look for a mute switch on the mic | Arrow next to Mic, More audio settings, pick the mic | tlk-tmic |
| tlk-tm-music | Music sounds bad on Teams | Teams cleans up everything that is not speech | Arrow next to Mic, More audio settings, High fidelity music mode | Turn off noise suppression. Avoid Bluetooth | tlk-tmusic tlk-tnoise |
| tlk-tm-one | Teams sends one voice and drops the rest of the panel | Voice isolation is on for that person | Arrow next to Mic, Background noise only | - | tlk-tviso |
| tlk-tm-lobby | Guest speaker is stuck in the Teams lobby | Someone has to admit them | An organizer, co-organizer or presenter lets them in | Meeting options: Who can bypass the lobby | tlk-tlobby |
| tlk-tm-rec | You cannot start a Teams recording | Guests and people from another organization cannot | Ask someone in the organizer's organization | Their admin has to allow recording | tlk-trec |
| tlk-tm-cap | Teams captions are nonsense | The spoken language is set wrong | Point at the captions, Open caption settings, Meeting spoken language | - | tlk-tcap |

[[TABLE:tlk-t-meet|Google Meet]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| tlk-mt-share | Meet callers see the video, no sound | Sound is not included in the share | Present a tab with Also share tab audio on | Window or whole screen: turn on Also share system audio | tlk-mpres |
| tlk-mt-comp | No mic and no speaker in Meet | You are in Companion mode | Leave and join again the normal way | Do not use Present on the page before the meeting. It joins in Companion mode | tlk-mandr tlk-mpres |
| tlk-mt-mic | Meet cannot hear you | The browser has no permission for the mic | Site information in the address bar, turn on Microphone | Allow the browser in the computer's own privacy settings | tlk-mandr |
| tlk-mt-music | Music vanishes on Meet | Noise cancellation takes out what is not speech | More options, Settings, Audio, noise cancellation off | - | tlk-mnoise |
| tlk-mt-mac | Meet cannot show a Mac's screen | macOS has not given Chrome permission | Press Allow when macOS asks | Missed it: allow Chrome in screen and system audio recording in System Settings | tlk-mpres |
| tlk-mt-rec | You cannot record the Meet call | The host has no right to record, or recording is off for the account | Ask the host to record | A Workspace admin has to turn it on | tlk-mrec |

[[TABLE:tlk-t-room|The room and the call together]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| tlk-rm-far | Callers hear a distant, boomy room | The call is listening through a mic in the room | Feed the call straight from the desk, by a USB audio interface | Record a test with someone talking in each part of the room | tlk-zmix |
| tlk-rm-echo | Callers hear their own voice come back | Room mics pick up the call from the speakers | One computer only with mic and speaker on | Send the call every mic but not the call itself. That is a mix-minus. Or use echo cancellation | tlk-zmix tlk-tshare |
| tlk-rm-howl | Echo starts when a second laptop joins | Two devices in the room have sound on | Join the second one with audio off | - | tlk-tshare |
| tlk-rm-room | The room cannot hear the callers | The call plays out of another output, such as a monitor | Pick the output that feeds the desk, in the call and on the computer | Turn up the app's own volume too | tlk-mandr tlk-winsound |
| tlk-rm-bt | Sound to the call lags over Bluetooth | Bluetooth adds delay | Use a cable from the desk | - | tlk-zmix |

[[TABLE:tlk-t-panel|Panel mics, automixers and throwable mics]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| tlk-pn-howl | Panel rings when all the mics are open | Every open mic brings it closer to feedback | Mute the mics nobody is using | From four mics up, use an automatic mixer | tlk-automix |
| tlk-pn-goose | Table mic is faint or picks up the speakers | It is too far from the mouth or aimed wrong | Tip 15 to 30 cm (6 to 12 in) from the talker, aimed at them | Point it away from the loudspeaker. Keep the foam on | tlk-mx400 |
| tlk-pn-man | SCM820 howls after switching to Manual | Manual opens every mic to full gain | Go back to Classic | Extreme gives the most gain before feedback | tlk-scm820 |
| tlk-pn-ring | SCM820 channel is silent, its status light is solid red | The channel is muted | Press and hold the channel knob | Not red: check cable, gain, and phantom for a condenser mic | tlk-scm820 |
| tlk-pn-lock | SCM820 front panel does nothing, lockout light red | The panel is locked | Hold the rear lockout button for 5 seconds | Untick Hardware Lockout in its web page | tlk-scm820 |
| tlk-pn-dark | SCM820 is on, only its power light is lit | No Lights Mode is on | Untick it in Preferences in its web page | - | tlk-scm820 |
| tlk-pn-410 | SCM410 opens mics when nobody talks | Noise sets it off, such as a call on a speaker | Put a spare mic by the noise, on a muted channel of its own | An installer wires the mute on the rear logic connector | tlk-scm410 |
| tlk-pn-cube | Catchbox light is orange, no sound | It is not paired with the Hub | Press and hold the pairing button for 10 seconds | - | tlk-cbweb |
| tlk-pn-cflat | Catchbox Cube will not charge on its base | It is off center, or very flat | Put it fully on the base, capsule in its cover | Take the capsule out and charge it by USB-C for 1 to 2 hours | tlk-cbweb |
| tlk-pn-cblink | All the lights on the Catchbox Cube blink | It may be too hot | Take the capsule out of the cover and let it cool | Keep the room below 30 C (86 F) | tlk-cbweb |
| tlk-pn-throw | Throwing the Catchbox into the crowd | - | Tell people first. Never at a head, never over 5 m (16 ft) | Turn it upside down before you throw. The capsule must stay in | tlk-cbweb |

[[TABLE:tlk-t-lang|Interpreters, hearing loops and captions]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| tlk-in-none | Williams Digi-Wave receiver is silent or on the wrong language | The Master is off, or the receiver is on another group | Turn the Master on and set the same group number | Push the headphone plug in and move closer | tlk-dlt400 |
| tlk-in-off | Williams Digi-Wave unit keeps turning off | It cannot find the Master | Turn the Master unit on | - | tlk-dlt400 |
| tlk-in-tx | Interpreter's Williams DLT 400 will not transmit | The mode is wrong, or there are two Masters | Set simultaneous interpretation mode | Leave one unit as Master | tlk-dlt400 |
| tlk-in-lt | ListenTALK receiver is silent | Low volume, a loose plug, or another group | Volume to at least a quarter, headset pushed right in | Check it is in the leader's group | tlk-ltalk |
| tlk-in-tm | No interpreter option in the Teams meeting | It has to be set up before the meeting starts | Meeting options, Roles, Enable language interpretation, before the start | Use the app. Teams in a browser does not have it | tlk-tint |
| tlk-in-loud | Interpreter and speaker are equally loud in Teams | Spatial audio is on | Turn spatial audio off and join again | - | tlk-tint |
| tlk-lp-none | Hearing loop gives nothing | Often it is off, or a cable is out | Check power, cables and volume or gain | Fresh batteries in the listener, then a loop installer | tlk-loopchk |
| tlk-lp-test | Is the hearing loop working? | You cannot hear a loop without a receiver | Hold a loop listener at head height, volume at minimum, and raise it while someone talks into the mic | - | tlk-loopchk |
| tlk-cp-ppt | PowerPoint live subtitles do not show | They are off, or there is no steady internet | Press J in the slide show. On a Mac, use the Toggle Subtitles button | Slide Show, Subtitle Settings, pick the right microphone | tlk-pptcap |

[[TABLE:tlk-t-press|Speaker timer and press feed]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| tlk-cd-stage | Speaker needs a countdown on the stage screen | - | Stagetimer: open the Viewer link full screen on that screen | Run it from the Controller page on your own laptop | tlk-stagetimer |
| tlk-pr-faint | Press box gives almost nothing with a mic plugged in | A passive box needs line level in | Feed it from the desk's line output | - | tlk-press |
| tlk-pr-hum | One press feed brings hum onto the others | Something plugged into the box is noisy | Listen to one output and plug the feeds in one at a time | Leave the bad one out | tlk-press |
| tlk-pr-tone | Camera crews ask for a level before the speech | - | Send the press box's test tone, let them set their level, then turn it off | - | tlk-pressbr tlk-apb |
| tlk-pr-cam | Cameras get a bad sound from a PSC Press Bridge | Their inputs are not at mic level, or phantom is on | Ask crews to set mic level, dynamic, with mic power off | - | tlk-pressbr |

For a countdown in vMix or ProPresenter, see [timers](/video-software/#ov-sh-count). For a recorder that distorts from the desk, see [recording](/sounds-wrong/#ms-rec-line).
