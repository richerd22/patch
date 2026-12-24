## Screen is black

Two questions split this in half. Does the screen or projector show its own menu? Does a second source work on the same cable?

[[TREE:black-tree|Black screen, one question at a time]]

| id | Ask | Yes | No | Source |
|---|---|---|---|---|
| bt-power | Does the screen, wall or projector have a light on? | > bt-menu Go on | Power, switch, plug, then the strip it is on | eps-noimg dak-led |
| bt-menu | Press Menu on the projector or screen. Does its own menu show up? | > bt-input The screen works. Go on | > bt-mute Go on | eps-noimg |
| bt-mute | Projector: is the lens cap off, and did you press A/V Mute once to check? | Turn the projector off and on again. If the menu still does not show, the fault is likely in the projector | Take the cap off. Press A/V Mute | eps-noimg eps-nosig |
| bt-input | Is it set to the input the cable is in? | > bt-laptop Go on | Press Source or Input until you land on it | eps-nosig |
| bt-laptop | Is the laptop set to use a second screen? | > bt-direct Go on | Windows: Windows key and P, then Extend or Duplicate. Mac: System Settings, Displays | ms-disp2 eps-pc res-out |
| bt-direct | Does it work with the laptop plugged straight in, with no dock, splitter or switcher? | Put the boxes back one at a time. The last one you added is the fault | > bt-cable Go on | eps-nosig apple-disp |
| bt-cable | Does a different, shorter cable work? | Bin the old one | > bt-res Go on | eps-nosig apple-disp |
| bt-res | Does it work at 1080p, 60 Hz? | The screen or the cable cannot take what you had set. Leave it at 1080p | Try another laptop. If that works, the fault is in the first one | eps-notsup apple-disp |

[[TABLE:black|Black screen]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| bs-input | Screen says "No Signal" | Wrong input, or the laptop is not sending | Press Source and wait a few seconds | Check the laptop is set to use a second screen | eps-nosig |
| bs-pconly | Windows laptop, nothing on the big screen | It is set to "PC screen only" | Windows key and P, then Extend | Settings, System, Display, Multiple displays, Detect | ms-disp2 |
| bs-mac | Mac, second screen stays dark | The Mac has not detected it | Unplug the screen from the Mac and from power, then plug both in | System Settings, Displays, hold Option, click Detect Displays | apple-disp |
| bs-allow | Mac laptop, new adapter, dark screen | macOS asked to allow the accessory and nobody clicked | Unlock the Mac, unplug, plug in, click Allow | Plug straight in, no hub | apple-disp apple-usbacc |
| bs-lid | Screen goes off when the Mac's lid is closed | Lid closed needs power, a keyboard and a mouse | Open the lid | Plug in power, a keyboard and a mouse | apple-disp |
| bs-mute | Projector is on, no picture | A/V Mute is on, or the lens cap | Press A/V Mute | Take the cap off | eps-noimg |
| bs-notsup | Screen says "Not Supported" | Resolution or frame rate is higher than it can take | Set the laptop to 1080p, 60 Hz | Check the input signal setting on the projector | eps-notsup |
| bs-dock | System sees the screen, Resolume's output on it is black | The dock uses DisplayLink | Plug the screen straight into the laptop | Use a dock or adapter that is not DisplayLink | res-dock |
| bs-usbc | USB-C adapter, no picture | The adapter or cable does not carry video | Use an adapter with DisplayPort Alt Mode or Thunderbolt | Use the laptop's HDMI port, if it has one | apple-disp apple-hdmi |
| bs-count | Mac: the second outside screen stays dark, the first is fine | That Mac model has a limit on outside screens | Unplug one and see if the other comes up | Look up the limit for that exact model | apple-disp |
| bs-switch | Picture drops when somebody switches source | Screen and laptop do not get each other's details after the switch | Unplug and replug the laptop end | Use a switcher that keeps the screen's details (EDID) for each input | ext-edid |
| bs-long | It works on a short cable and not on the long one | The signal does not make it | Use the short cable and move the laptop | HDBaseT is made for runs of up to 100 m (328 ft) | eps-nosig hdbt |
| bs-ledall | Whole LED wall is black | Sender box has no power, no source, or it has hung | Look at the sender box. Power cycle it and wait two to three minutes | Put up the sender's own test pattern | dak-led |
| bs-ledpart | Part of the LED wall is black | Power or data stops at the first dark panel | Find the first dark panel in the chain. Swap the network cable into it | The wall's technician checks its power supply and receiver card | dak-led vs-led |
| bs-res-full | Resolume is running, output screen shows the desktop | Output is Disabled, or on the wrong screen | Output menu, Identify Displays, then Fullscreen on the right one | Quit Resolume, set up the screens in the system, start it again | res-out |
| bs-wallpaper | Resolume crashed or quit, and your desktop picture is on the big screen | With Resolume's output gone, the desktop behind it shows | Open Resolume again | For the next show, on a Mac: [Safety Curtain](https://curtain.cold.fyi/) keeps the desktop black through a crash. Free, and made by us | sc-site |
| bs-res-ui | Resolume's output has covered the controls | Fullscreen went to the main screen | Ctrl Shift D. On a Mac, Cmd Shift D | Pick the other screen in the Output menu | res-out |
| bs-vdmx | VDMX: output does not show on the second screen | It is held to one desktop space | Right-click its Dock icon and choose All Desktops | Windows menu, Full-Screen Options, switch the display on | vdmx |
| bs-content | Everything says it has a signal, still black | The content is black | Put up a test card | Trigger another clip | res-out eps-noimg |
| bs-sleep | It was fine and went dark by itself | Laptop or projector went to sleep | Press the projector's power button once to wake it | Wake the laptop. Check for a blank screen saver | eps-noimg |
| bs-prot | Everything works except one film or streaming site | Copy protection. HDCP needs a compatible screen | Play a file that is not protected | On a Mac that went to sleep, quit the app that plays it and open it again | apple-hdmi eps-noimg |

Safety Curtain is made by the same people as this guide, so weigh that. It is a free Mac plugin for Resolume Arena and Avenue 7 that covers the desktop picture with black, or your logo, while Resolume is open. It stays black for an hour after Resolume quits or crashes, or until you open Curtain Up. It does not hide desktop icons, the Dock, the menu bar or system messages. It is new, and its own page says big rigs with many screens still need testing, so run it at home first. There is no Windows version.[^sc-site] [curtain.cold.fyi](https://curtain.cold.fyi/)

[[TABLE:cables|Cables and adapters]]

| id | Cable or adapter | Carries | Longest run | How it usually fails | Source |
|---|---|---|---|---|---|
| cb-hdmi-hs | HDMI, High Speed | 1080p, and 4K at 30 Hz. Up to 10.2 Gbps | HDMI's page gives no length. Shorter is safer | Used for 4K at 60 Hz, which it is not made for | hdmi2 eps-nosig |
| cb-hdmi-prem | HDMI, Premium High Speed | 4K at 60 Hz with HDR. Up to 18 Gbps | HDMI's page gives no length | Not a real one. HDMI says to look for the label on the pack | hdmi2 |
| cb-hdmi-ultra | HDMI, Ultra High Speed | 8K at 60, 4K at 120. Up to 48 Gbps | HDMI's page gives no length | Same. Scan the label to check it is real | hdmi2 |
| cb-hdbt | HDBaseT over network cable | Uncompressed video, control and power | 100 m (328 ft) | Older cable shortens the run. Cat5e is the minimum | hdbt |
| cb-usbc-hdmi | USB-C to HDMI adapter | Video, if the adapter and port support it | - | No DisplayPort Alt Mode or Thunderbolt, so no picture | apple-disp apple-hdmi |
| cb-displaylink | USB dock with DisplayLink | Compressed video over USB | - | Black output from live video apps | res-dock |
| cb-usb-ab | USB-A to USB-B | Audio, control and data for controllers and mixers | 6 ft (about 1.8 m), says MOTU | Worn plug that drops when bass hits | motu-win djay-drop |
| cb-rca | RCA, unbalanced | Line or phono sound | 10 ft (3 m), says Rane | Outer ring wears loose. Buzz on long runs | rane110 yam-live1 |
| cb-xlr | XLR, balanced | Mic and line sound | - | Not latched | yam-live1 |
| cb-speakon | Speakon | Amp to speaker | - | Pushed in and not turned until it locks | yam-live1 |
| cb-powercon | powerCON | Mains into and between boxes | - | Pulled out live. The maker says never connect or disconnect it under load | neut |
| cb-minijack | Stereo mini-jack to one stereo jack | Left and right on one plug | - | Into one balanced input, left and right mix wrongly and cancel, says JBL | jbl-phase |
