## Video software and boxes

What goes wrong inside the app, the slideshow, the switcher and the LED processor. For a screen that is simply dark, start at [black screen](/black-screen/). For a camera or feed that never arrives, go to [video in](/video-in/).

[[TREE:vs-tree|Laptop looks right, screen does not]]

| id | Ask | Yes | No | Source |
|---|---|---|---|---|
| vs-t1 | Does the app's own preview show the picture? | > vs-t2 | Content, layer or license. Start with [clips and layers](#vs-res-bypass) | vs-res-comp vs-res-layers |
| vs-t2 | Does the computer list the screen as a second display? | > vs-t3 | Cable, adapter or mirroring. Go to [black screen](/black-screen/) | vs-res-setup vs-res-screens |
| vs-t3 | Is there a switcher or processor between the computer and the screen? | > vs-t4 | The app is sending to the wrong display. See [output number](#vs-vm-screen) | vs-vm-disp |
| vs-t4 | Is a FREEZE, BLACK or FTB button lit or flashing on it? | Someone pressed it. See [switchers](#vs-ftb) | Check which input is selected, then [no picture on one input](#vs-sw-format) | vs-atemmini vs-bar-old vs-cl-x4e |

### Any app: the wrong things on the big screen

[[TABLE:vs-extra|Things the crowd should not see]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| vs-dot | Orange or green dot in the corner of a Mac's output | macOS showing that the mic or camera is in use | Close whatever is using the mic or camera, if the show can spare it | macOS 14.4 or later can hide it on a second display. Apple's page has the steps. The Mac has to start from Recovery first | vs-ap-dot |
| vs-saver | Screen saver starts in the middle of the show on a Mac | Nobody touched the Mac for the time set in Lock Screen settings | Move the mouse | System Settings, Lock Screen. Lengthen the inactive times, on battery and on the adapter | vs-ap-saver vs-ap-lock |
| vs-lock | The Mac wants a password after the screen saver | "Require password" is on in Lock Screen settings | Type it | Change the delay in the same place before the show | vs-ap-lock |
| vs-pop | Messages and pop-ups on the output | Notifications are on | Turn them off. [Mac](/new-or-updated-laptop/#sb-mac-focus), [Windows](/new-or-updated-laptop/#sb-win-dnd) | - | apple-focus ms-dnd |
| vs-nvicon | Small Nvidia icons over a Resolume output | The Nvidia overlay | In GeForce Experience, turn Share off | - | vs-res-shadow |
| vs-cursor | Mouse pointer sitting on a vMix output | Hide Cursor is off | Settings, Display, Hide Cursor | - | vs-vm-disp |

A watermark is a license message. It is not a fault in the cable, the screen or the clip.

[[TABLE:ov-show|Windows, slides, countdowns and karaoke words]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| ov-sh-saver | Windows screen saver or lock screen comes up on the wall | Nobody touched the laptop for the time that was set | Move the mouse | Settings, Personalization, Lock screen, Screen saver. Raise the Wait minutes | ov-mssaver |
| ov-sh-mouse | Mouse pointer shows on top of a PowerPoint | - | Press Ctrl and H. On a Mac, Command and I | - | ov-ppkeys |
| ov-sh-loop | Sponsor logos or slides stop at the end | The slide show is not set to loop | Slide Show, Set Up Slide Show, Browsed at a kiosk | It runs until Esc. Use Rehearse Timings so the slides move by themselves | ov-ppself |
| ov-sh-count | vMix countdown runs the wrong way or stops at the wrong time | Countdown settings | Open the title's Countdown Settings. Check Duration, Stop Time and Reverse | 15 minutes is written 00:15:00 | ov-vmtitle |
| ov-sh-pro | ProPresenter countdown runs but the crowd cannot see it | It needs a Timer, a Theme and a Message | Show the Message. That puts it on the audience screen | Check the Theme's text box is linked to that Timer | ov-ppcount |
| ov-sh-words | Karaoke words are only on the laptop | The words window has not been moved over | KaraFun: extend the display, click Dual screen, drag the words across | Double-click it for full screen | ov-kfwin |
| ov-sh-sound | Video plays on the wall but there is no sound from the laptop | The laptop is sending sound to a different output | Windows: speaker icon, arrow, pick the output. Mac: System Settings, Sound, Output | Some screens have no speakers. Do not leave one of those picked | ov-winsnd ov-applesnd |

[[TABLE:vs-licence|Logo, lines or watermark over the picture]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| vs-lic-res | Resolume logo on the output now and then, and a robot voice in the sound | This copy is running as the demo | Preferences, Registration tab, enter the serial number, click Register | No internet here: use the Offline Registration button. You need the ID Code it shows and another computer that is online | vs-res-regist |
| vs-lic-off | Resolume was registered and the logo came back | No internet for 30 days | Put the laptop online for a few seconds and restart Resolume | A dongle, from version 7.16, needs no internet once it is set up | vs-res-online vs-res-dongle |
| vs-lic-mad | MadMapper watermark, will not save, lights go dark every 30 seconds | It is the demo download | Download the full version. The demo cannot be authorised | - | vs-mm-fq |
| vs-lic-madauth | MadMapper cannot reach the server to authorise | A connection blocker or a SOCKS proxy | Turn the blocker off | On a Mac, turn off the SOCKS proxy in network settings | vs-mm-ts |
| vs-lic-mil | White lines over Millumin | 30-day trial has ended or the license was deactivated | Activate it in the app | Error while activating: set the computer's clock right and make sure wyday.com is not blocked | vs-mi-lic |
| vs-lic-syn | Signed in to Synesthesia, watermark still there | Signing in does not activate the machine | User Account tab, activate this machine | None left: remove an old computer first | vs-sy-lic |
| vs-lic-heavy | HeavyM has a watermark and will not save | It is the demo | Download the licensed version from the license manager | - | vs-hm-trial vs-hm-dl |
| vs-lic-notch | Notch block plays with a watermark, or not at all | The playback license on this machine is the free watermarked type, or missing | Check the CodeMeter dongle is in the playback machine | The playback machine needs a Playback license of its own. The free one adds the watermark | vs-no-blocks |
| vs-lic-td | TouchDesigner output stuck at 1280 x 1280 | Non-Commercial license | Use a paid key for a paid show. The free one is not allowed on paying work | - | vs-td-lic |
| vs-lic-pro | You have lost access to ProPresenter | The subscription was cancelled | The subscription is what gives access. The account holder has to take it out again | - | vs-pro-sub |

### Files and codecs

[[TABLE:vs-files|The clip is the problem]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| vs-choppy | Clip stutters in Resolume | It is not DXV, so the processor is doing the work | Convert it to DXV with Alley | Shut virus checkers and desktop utilities. Resolume says you do not need them running in a show | vs-res-avc vs-res-dxv |
| vs-many | One H.264 clip is fine, three layers stutter | H.264 is made for small files, not several big layers | Keep H.264 to one or two layers | Convert to HAP or the app's own codec | vs-vd-codec vs-mi-rec |
| vs-disk | Large HAP files stutter | The drive cannot read fast enough | Play from the internal SSD, or a fast external RAID | Play fewer at once | vs-td-hap vs-mi-rec vs-vd-codec |
| vs-alpha | Logo has a black box behind it | The file has no transparency. Millumin's page says H.264 and HEVC do not support it | Ask for ProRes 4444, HAP Alpha or DXV with alpha | In Resolume, the Auto Mask effect turns black see-through. Adjust its Contrast | vs-mi-rec vs-res-render vs-res-layers |
| vs-halo | Dark or light edge round a cut-out | The app is reading the transparency the wrong way | In Resolume, change the clip's Alpha Type from Premultiplied to Straight | Look at the clip's A toggle. Off means no transparency at all | vs-res-clips |
| vs-codecpack | Video apps misbehave after a codec pack went on | Resolume says packs can do more harm than good | Take the pack off. Resolume says do not install them | Install only the codecs you use | vs-res-avc |
| vs-band | Stripes in a smooth fade | Compression | Render that one clip in DXV High Quality | Leave the rest on Normal. High Quality doubles the file | vs-res-render |
| vs-skip | Clip skips slightly as it plays | Its frame rate does not match the project | Render all clips at the project's rate | Set the project to match the clips | vs-no-vid vs-res-comp |
| vs-red | Clips are red and will not play in Resolume | The files moved, or you changed laptop | Click Relocate on the clip. It opens the Media Manager and saves the composition | Point it at one missing file, then choose Fix All | vs-res-media |
| vs-mac-perm | Files will not load in VDMX or cannot be relinked | macOS has not given it access to that folder or drive | Help menu, Check App Permissions | Full Disk Access in Privacy and Security | vdmx |
| vs-qt | Video will not play in PowerPoint | Format or codec | Convert it to .mp4 with H.264 video and AAC sound | Or add the missing codec. Microsoft says converting is easier | vs-pp-fmt |
| vs-avg | Media imports do nothing in ProPresenter, or give a blank slide | AVG antivirus has blocked it as ransomware | Allow ProPresenter in AVG | Take it off the blocked list and import again | vs-pro-avg |

From each maker's own page, as of December 2026.

[[TABLE:vs-codecs|What each app plays best]]

| id | App | Plays best | Transparency | Note | Source |
|---|---|---|---|---|---|
| vs-c-res | Resolume | DXV3 | DXV with alpha | Only Resolume gets hardware speed from DXV | vs-res-render vs-res-dxv |
| vs-c-mad | MadMapper | H.264 | - | HAP for very high resolution | vs-mm-ts |
| vs-c-vdmx | VDMX | HAP | HAP with alpha, ProRes with alpha | H.264 or ProRes is fine for one or two layers. ProRes needs Apple's Pro Video Formats | vs-vd-codec |
| vs-c-td | TouchDesigner | Hap Q for very high resolution | Hap Alpha, Hap Q Alpha | Drive speed is the usual limit | vs-td-hap |
| vs-c-mil | Millumin | ProRes 422 | ProRes 4444, HAP Alpha | HAP for 4K and up. Mac only | vs-mi-rec |
| vs-c-heavy | HeavyM | - | - | Lists AppleProRes, H264, H265, HAP and PhotoJPEG / MotionJPEG | vs-hm-dl |
| vs-c-syn | Synesthesia | HAP or DXV | - | Also .mp4, .mov, .gif, .png, .jpg | vs-sy-vid |
| vs-c-notch | Notch | - | - | Lists NotchLC, DXV2, HAP, HAPQ, PhotoJPEG, Animation, HEVC and H.264 | vs-no-vid |
| vs-c-vmix | vMix | - | - | Takes AVI, MPG, MXF, MP4, WMV and QuickTime | vs-vm-video |
| vs-c-ppt | PowerPoint | .mp4 with H.264 and AAC | - | Same advice for Windows and Mac | vs-pp-fmt |
| vs-c-vlc | VLC | - | - | Plays Hap and Hap Q but not Hap Q Alpha or Hap R, as of VLC 3.0.4. That is from the TouchDesigner wiki | vs-td-hap |
| vs-c-hyper | HyperDeck Shuttle | ProRes, DNxHD or H.264 | - | Set its codec to match the files before you press play | vs-hypershut |

HAP and DXV are quick for the same reason. The graphics card unpacks them.[^vs-hapv][^vs-res-avc]

### Resolume

Output on no screen, or on the laptop screen, is in [black screen](/black-screen/).

[[TABLE:vs-resolume|Resolume, clips and layers]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| vs-res-bypass | Clip is playing, nothing comes out | A B button or a pulled-down fader on the layer, the group or the whole composition | Look for a lit B. Look at the M slider, which goes red when it is not full | Solo and Bypass both on also gives nothing | vs-res-comp vs-res-layers |
| vs-res-over | Clip on a lower layer will not show | The layer above covers it. Layer 1 is the bottom | Press X on the upper layer | Look for a Mask layer | vs-res-layers |
| vs-res-white | Three clips together turn into white soup | Add blend on every layer | Pick another blend on the top layers | - | vs-res-layers |
| vs-res-xfade | Half the layers vanish | The crossfader is at one end and they sit on the other side | Move it to the middle | Take the layers off A and B | vs-res-comp |
| vs-res-piano | Clip stops the moment you let go | Trigger style is Piano | Set it to Normal | - | vs-res-clips |
| vs-res-wait | Clip starts late | Beat Snap makes it wait for the beat | Turn Beat Snap off for that clip | - | vs-res-clips |
| vs-res-locked | Layer ignores every clip | Lock Content is on | Unlock the layer | - | vs-res-layers |
| vs-res-shape | Black bars or cropped heads | Clip and composition are different shapes | Change the clip's resize mode. Fill crops, Fit leaves bars, Stretch distorts | - | vs-res-clips |
| vs-res-heavy | Frame rate drops as layers go on | More than the graphics card can draw | Turn the layer's Width and Height down | If it sits between 40 and 60, limit the composition to 30 | vs-res-comp vs-res-layers |
| vs-res-hang | Resolume freezes the moment you go fullscreen, on an ASUS or MSI laptop | Sonic Suite, Nahimic or DTS Sound Unbound | Uninstall or disable it | Windowed output works meanwhile | vs-res-freeze |
| vs-res-optimus | Frame rate falls a lot when output goes to an external screen, on an Nvidia laptop | An Nvidia preset for another program also called Arena.exe | Update to 7.0.5 or later, which places its own profile | Make the external screen the primary one in Windows, start Resolume, then move its window to the laptop screen | vs-res-opt |
| vs-res-block | Short blocky flashes with an Nvidia card | The Nvidia profile, if the hardware checks out | Check the whole signal chain for a broken part | Preferences, Video, untick Use Custom Nvidia Profile, restart | vs-res-nv |
| vs-res-pile | Several outputs piled on one screen on a Mac | The app is tied to one desktop | Open Mission Control and add a second desktop | Right-click Resolume in the Dock, Options, Assign To, All Desktops | vs-res-overlap |
| vs-res-fx | Effects from the old laptop are missing | Windows: a Microsoft package is missing. Mac: the plugins are built for Intel | Windows: install the VS2013 redistributables from Microsoft | M1 and later: get a Universal or ARM build of the plugin, or turn on Run Using Rosetta for Resolume | vs-res-miss |

[[TABLE:vs-advanced|Resolume Advanced Output]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| vs-adv-gone | A screen in the list plays nothing | It has gone back to a virtual output | Pick the real display again | Each display can feed only one screen | vs-res-screens |
| vs-adv-list | Your display is not in the list | The computer cannot see it, or it is mirrored | Set it to extend, then look again | Plug displays in before you start Resolume | vs-res-screens vs-res-setup |
| vs-adv-mask | One slice is empty | Its mask has moved right outside it | Select the slice and look for the mask | Use Transform to move the mask back over the slice | vs-res-insel |
| vs-adv-order | Panels show each other's picture | Displays are in the wrong order | Output menu, Identify Displays. It puts a number and a color on each one | In Advanced Output, right-click the screen and pick the right display | vs-res-setup vs-res-screens |
| vs-adv-blend | Bright strip where two projectors meet | Overlap is too small for soft edge | Overlap by 15 percent or more | Soft edge is in Arena, not Avenue | vs-res-edge |

### Other video apps

[[TABLE:vs-apps|MadMapper, VDMX, TouchDesigner, Synesthesia, Notch, Millumin]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| vs-mad-bpm | MadMapper animations have stopped | The BPM is at zero | Master tab, Global BPM to manual, 120 | - | vs-mm-ts |
| vs-mad-bg | MadMapper shows your photo in the editor, output is black | The background image is only a guide | Load real content on the surfaces | - | vs-mm-ts |
| vs-mad-cam | MadMapper stopped opening a camera | It crashed once on that camera and will not try again | Clear it with the Terminal command on MadMapper's help page, then restart MadMapper | - | vs-mm-ts |
| vs-mad-obs | MadMapper crashes on opening, on Windows with OBS installed | OBS Game Capture hook | Uninstall OBS and restart | - | vs-mm-ts |
| vs-mac-full | Fullscreen goes wrong on a Mac with two screens | Displays have separate Spaces is set the wrong way for that app | Check the setting for your app in the table below | Log out and in after changing it | vs-sy-ts vs-td-window vdmx vs-mi-faq |
| vs-td-perf | TouchDesigner shows its network on the big screen | It is not in Perform Mode | F1 | Esc leaves it. If it does not, Shift and Esc | vs-td-perform |
| vs-td-grey | Black picture with a gray square, bottom right, in TouchDesigner | The movie did not open in time | Raise File Open Timeout | - | vs-td-mov |
| vs-td-slow | TouchDesigner drops frames | Graphics card or processor | Drop the render resolution to something tiny. If it speeds up, it is the graphics card | Raise Pre-Read Frames if only movies stutter | vs-td-opt vs-td-mov |
| vs-syn-black | Some Synesthesia scenes are black | No sound coming in, or no media picked | Check the audio input. The whole indicator glowing red means no signal | Pick a clip for the scene | vs-sy-ts vs-sy-aud |
| vs-syn-slow | Synesthesia looks choppy | The scene is too heavy for the graphics chip | Lower the resolution in Settings | Pick a simpler scene. Cool the laptop | vs-sy-ts |
| vs-notch-load | Output pauses when a Notch block loads in Resolume | Loading holds everything up | Show each block once before doors | The Resolume plugin is unofficial | vs-no-res |
| vs-mil-once | Millumin clip ends and the screen goes black | Loop mode is Once (stop) | Set it to Once (freeze) or Infinite | - | vs-mi-med |
| vs-mil-exit | Millumin output vanished after a key press | Cmd and F leaves fullscreen | Turn the output back on in the Output panel. Cmd and ; opens it | - | vs-mi-out |

The makers do not agree, so go by the app. It is in System Settings, under Desktop and Dock, Mission Control.[^vs-td-window]

[[TABLE:vs-spaces|Mac: Displays have separate Spaces]]

| id | App | Set it to | Source |
|---|---|---|---|
| vs-sp-syn | Synesthesia | On | vs-sy-ts |
| vs-sp-mil | Millumin, with its window maximised | On | vs-mi-faq |
| vs-sp-vdmx | VDMX | Off, or on with the Dock icon set to All Desktops | vdmx |
| vs-sp-td | TouchDesigner, one window over all monitors | Off | vs-td-window |
| vs-sp-mad | MadMapper | On, or do not maximise its window | vs-mm-ts |

[[TABLE:vs-vmix|vMix and ProPresenter]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| vs-vm-screen | vMix fullscreen lands on the wrong display | vMix numbers displays its own way. 1 is always the main one | Settings, Display, pick the number. 2 to 4 run left to right, then top to bottom | Connect displays before you open vMix, set to extend | vs-vm-disp vs-vm-full |
| vs-vm-black | Output window in vMix looks fine, the screen is black | FTB is on. It does not touch the window inside the app | Turn FTB off | - | vs-vm-ftb |
| vs-vm-frozen | Camera is stuck on one frame in vMix | Live Pause on that input | Click the button under the input | - | vs-vm-pause |
| vs-vm-tear | Flickering lines across the middle of moving video | Fullscreen is out of step with the display | Settings, Performance, Display Method on Smooth or Auto. Never Legacy | Ask vMix support before you touch the advanced settings | vs-vm-perf vs-vm-adv |
| vs-vm-alert | vMix warns about GPU or CPU | Render time over 30 ms or processor over 75 percent, for five seconds | Turn off Low Latency Capture | - | vs-vm-perf |
| vs-vm-slides | vMix will not add a PowerPoint | PowerPoint is not installed on that computer | Install it | - | vs-vm-ppt |
| vs-pro-layer | Words show on one ProPresenter screen and not the other | The Look has that layer off for that screen | Open Looks and tick the layer | Text looks different: an alternate theme is set there | vs-pro-looks |
| vs-pro-key | Lyrics arrive at the switcher on a solid black box | The alpha key is off, or the switcher is not using the key signal | Screen Configuration, Alpha tab. Most people want Premultiplied and External Key | Check both cables. Then check the switcher knows which one is key and which is fill | vs-pro-mult |
| vs-pro-card | Blackmagic output missing on a Mac after an update | macOS is blocking the driver | System Settings, General, Login Items & Extensions. Turn on the Blackmagic items in Allow in Background and in Driver Extensions, then restart | Quit ProPresenter, disconnect and power-cycle the device. If System Report does not list it, it is the cable, power or port | vs-pro-bmd |

### Slides, VLC and casting

[[TABLE:vs-slides|PowerPoint, Keynote, Google Slides]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| vs-pp-swap | The audience can see the speaker's notes, PowerPoint on Windows | Presenter view is on the wrong screen | Display Settings at the top of Presenter view, Swap Presenter View and Slide Show | Slide Show tab, untick Use Presenter View | vs-pp-view |
| vs-pp-mac | Same, PowerPoint on a Mac | Same | Swap Displays | Turn Presenter view off | vs-pp-view |
| vs-key-swap | Same, Keynote | Same | Press X | Check the Mac is not mirroring | vs-key-sep |
| vs-gs-swap | Same, Google Slides | Same | Slideshow arrow, Presentation display options, pick the monitor | It needs Chrome, and forgets the choice if the page reloads | vs-gs |
| vs-pp-end | Desktop or laptop screen appears when the slideshow ends | PowerPoint goes back to Duplicate when the show ends | Set the computer to Extend yourself, before you start | - | vs-pp-multi |
| vs-sl-black | Slides went black, app still running | Someone pressed B | Press any key in Google Slides. Press B again in PowerPoint on a Mac | In PowerPoint on Windows, use Black or unblack in Presenter view | vs-gs vs-pp-view |
| vs-pp-big | Slides are huge or tiny on the second screen | An old Office or Windows 10 with screens of different resolution | Update Office | Windows 10 has to be version 1607 or later | vs-pp-size |

Guest Wi-Fi can stop devices from seeing each other.[^vs-cc-iso]

[[TABLE:vs-cast|AirPlay and Chromecast]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| vs-air-none | Apple TV does not appear | Different Wi-Fi networks, or AirPlay is off or limited | Put both on one network | Apple TV: Settings, General, AirPlay. Then restart both | vs-air |
| vs-air-pass | Apple TV asks for a password | It is set in the Apple TV's AirPlay settings, or by its content restrictions | Check both of those on the Apple TV | - | vs-air |
| vs-air-mute | AirPlay picture, no sound | Volume down or muted at one end | Check the phone or laptop, then the TV or receiver | - | vs-air |
| vs-cc-guest | Chromecast will not set up on venue Wi-Fi | Guest networks stop devices talking to each other | Ask whoever runs the network to turn off AP isolation. With it on, Chromecast will not set up | On your own router, turn it off yourself | vs-cc-iso |
| vs-cc-weak | Chromecast will not stay on the Wi-Fi | Weak signal. The TV itself can block it | Move it out on the HDMI extender, if it came with one | Bring the router closer. Google says within 20 feet | vs-cc-wifi |

VLC lists every shortcut in its Preferences, under Hot keys, and you can change them there.[^vs-vlc]

### Switchers, matrixes and recorders

[[TABLE:vs-switch|Switchers and presentation scalers]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| vs-ftb | ATEM Mini output is black and silent, FTB button flashing | Fade to black is on. It fades the sound too | Press FTB again | - | vs-atemmini |
| vs-roland-fade | Roland V-1HD output is black or white | The OUTPUT FADE knob is off center | Turn it to the middle | - | vs-ro-v1man |
| vs-sw-frz | Everything is stuck on one frame | Freeze is on | Roland V-1HD: FREEZE is lit. Barco PDS: FRZ is lit solid. Press it | - | vs-ro-v1man vs-bar-old |
| vs-sw-blk | Barco PDS shows black | BLACK is lit solid, so black is what is on air | Pick a source, press TAKE | A blinking button is only waiting for TAKE | vs-bar-old |
| vs-sw-format | A computer shows nothing on a Roland V-1HD | It takes 1080p, 1080i and 720p, not computer resolutions | Set the laptop's output to 1080p | Buttons flashing white: the source does not match the FORMAT switch | vs-ro-v1man |
| vs-sw-rate | Wrong frame rate on every ATEM Mini input | The first source plugged in set the format | Plug the camera that is right in first | Set it in ATEM Software Control | vs-atemmini |
| vs-sw-hdcp | Protected source is black through a switcher | HDCP is off on the input, or a screen does not support it | Barco PDS and Roland V-1HD both have an HDCP setting in the menu | Connect a screen that supports HDCP. More in [video in](/video-in/#vi-hdcp) | vs-bar-pds vs-ro-v1man |
| vs-sw-menu | Roland V-1HD buttons do nothing | A menu is open | Leave the menu | - | vs-ro-v1man |
| vs-sw-colour | Colors are wrong after a Roland V-1HD | Color space does not match the screen | SETUP, OUTPUT COLOR SPACE | Change it on the screen instead | vs-ro-v1man |
| vs-sw-reset | Barco PDS-4K outputs are misbehaving | HDMI needs to start again | Output menu, HDMI Soft Reset | It blacks out every HDMI output for a few seconds. Pick your moment | vs-bar-pds |

[[TABLE:vs-hyperdeck|HyperDeck]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| vs-hy-noplay | Shuttle will not play the files on the card | Its codec setting does not match the files | Set the codec in the menu to match | Check the card is HFS+ or exFAT | vs-hypershut vs-hyper |
| vs-hy-play | Play button flashes on an SSD deck | The disk is too slow | Use a faster disk | Record in ProRes or DNxHD | vs-hyper |
| vs-hy-rec | Record button flashes fast | Same, while recording | Same | - | vs-hyper |
| vs-hy-full | Timecode is red, stop flashes slowly | Under three minutes left and no spare disk | Put a blank disk in the other slot | - | vs-hyper |

[[TABLE:vs-matrix|HDMI matrix and extenders]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| vs-mx-all | Every screen is dark | The source, its cable to the matrix, or the matrix | Plug the source straight into a screen | If the source works that way, the matrix input may be faulty | vs-p8-none |
| vs-mx-one | One screen is dark, the rest are fine | That cable run, its receiver or that screen | Reseat both ends. Swap the short HDMI cable | Swap the receiver with one that works | vs-p8-none |
| vs-mx-order | Dark after a power cut or a move, cables are fine | The matrix and the screens never agreed a format | Matrix and sources off, screens on, wait 45 seconds. Matrix on, wait for three solid green lights on its front, then 45 seconds more, then sources | - | vs-p8-none |
| vs-mx-4k | 1080p works, 4K does not | The run is too long, or one screen cannot take 4K | Set the source to 1080p | Check the maker's distance. On one range it is 40 meters for 4K and 70 or 100 for 1080p | vs-p8-none vs-p8-edid |
| vs-mx-spark | White sparkles in the picture | Bad HDMI cable or a badly ended network cable | Lower the source's resolution | Replace or re-end the cable | vs-avpro |

### LED processors and PTZ cameras

Panels that are dark, red or in the wrong order are in [picture wrong](/picture-wrong/).

[[TABLE:vs-led|LED processors]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| vs-led-black | Whole wall is blank, Colorlight X4e is on | The Black key on the front | Press Black again | - | vs-cl-x4e |
| vs-led-freeze | Wall is stuck on one picture | The Freeze key | Press Freeze again | Keys do nothing: look at Lock | vs-cl-x4e |
| vs-led-double | Ghost or double image, Colorlight X8m | HDMI cable is poor or too long | Shorter or better cable | Lower the resolution | vs-cl-x8m |
| vs-led-src | Blank after changing source, Colorlight X8m | Nothing is coming in on that input | Check the source and its cable | - | vs-cl-x8m |
| vs-led-green | Linsn TS952D: no green light | Red is power, green is signal | Check the picture going into it | - | vs-linsn |
| vs-led-dim | Wall changes brightness by itself | A light sensor is setting it | Look for a sensor on the sending box | - | vs-linsn |

[[TABLE:vs-ptz|PTZ cameras]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| vs-ptz-none | No picture | Power, cable, or a resolution your equipment cannot take | Look for the power lamp | Check the camera's resolution setting. On PTZOptics it can be a dial on the back | vs-ptz-man vs-ross-ptz |
| vs-ptz-poe | Will not start from the network cable | The switch does not give enough power | Plug in the camera's power cord | Check the type of PoE. Ross's PTZ camera guide asks for PoE++ (IEEE802.3bt) | vs-ross-ptz |
| vs-ptz-ctl | Picture is fine, joystick does nothing | Address, speed or cable | Try the IR remote. If that works, the camera is fine | Match the VISCA address and baud rate at both ends | vs-ptz-man vs-ross-ptz |
| vs-ptz-ip | Lost the camera after changing its IP address | It needs a restart | Power off, wait 20 seconds, power on | - | vs-ross-ptz |
| vs-ptz-shake | Picture shakes when zoomed in | The mount or the building is moving | Zoom out | Check the mount is solid and level. Ceiling mounts pick up more than wall mounts | vs-ptz-man |
