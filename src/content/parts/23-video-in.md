## The camera or other video is not arriving

Check the source on a plain screen first. If the camera shows nothing there, the capture card is not the problem.

[[TABLE:capture|Capture cards and cameras]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| vi-maker | Capture card shows nothing in your app | The card itself sees no signal it can use | Look in the card maker's own app | If it is not there, change the source's resolution and frame rate | res-cap |
| vi-busy | Card works in one app and is black in the other | Only one program can hold it at a time | Quit the first app | Then open the one you need | res-cap vdmx |
| vi-format | Blackmagic card ignores a laptop or camera | It wants an exact broadcast size and rate | Set the source to a broadcast size and rate | Set the same size and rate by hand in the app | res-cap vdmx |
| vi-dir | Blackmagic box does input or output, no input | The port is being used as an output | Turn off output to that device | Update its Desktop Video software | vdmx |
| vi-hdcp | Blackmagic card is black from a disc player or cable box | Copy protection | Use a source that is not protected | - | vdmx |
| vi-mac-perm | Mac: camera or capture is black | macOS has not given the app permission | Privacy & Security, Camera, turn the app on | In OBS: OBS Studio menu, Review App Permissions | obs-mac vdmx |
| vi-mac-net | Mac: network video does not show up | Local Network is off for that app | Privacy & Security, Local Network, turn it on | Check the firewall lets it through | res-ndi |
| vi-obs-res | OBS: capture device added, nothing shown | A resolution or rate it does not support | Properties, Resolution/FPS Type, Device Default | Set it to Custom and pick a size and rate the device supports | obs-vcd |
| vi-obs-delay | OBS: camera lags or stutters | Buffering | Stutter: turn Buffering on | Lag: turn Buffering off | obs-vcd |
| vi-obs-gone | OBS: camera takes a moment each time you switch scene | "Deactivate when not showing" is on | Turn it off in the source's properties | - | obs-vcd |
| vi-lag | Camera on the wall is behind the real thing | Every box adds a little time. Zero is not possible | Send the camera straight to the wall or switcher | A PCIe or Thunderbolt card is quicker than USB | res-cap |
| vi-flick | Camera picture flickers under the room's lights | Shutter and lights do not line up. Mains is 50 Hz in Europe and most of Asia, 60 Hz in North America | Shutter at 1/50 or 1/100 on 50 Hz mains. 1/60 or 1/120 on 60 Hz | Change frame rate. Some LED lights pulse at their own speed | fl-red |
| vi-jag | Camera has jagged edges on anything that moves | Interlaced signal | Turn on de-interlace in the app | Set the camera to progressive | res-cap yt-lat |
| vi-sound | Camera picture is there, no sound in Resolume | Resolume does not take sound from live inputs | Take the sound another way, such as straight to the mixer | - | res-cap |

[[TABLE:ndi|NDI and video over the network]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| nd-missing | NDI source is not in the list | Computers are not in the same address range, or Windows calls the network Public | Check the first three numbers of both addresses match | Windows: set the network to Private | ndi-net ndi-mdns |
| nd-offline | NDI source shows in the list and says Offline, or 0x0 | Different address ranges. They see each other and cannot send | Turn off every network adapter you are not using | Give both an address by hand in the same range | res-ndi |
| nd-wifi | NDI is choppy | It is going over Wi-Fi | Turn Wi-Fi off on both | Gigabit cable all the way | res-ndi vdmx |
| nd-full | NDI is fine with one source and breaks with several | The network is full. One 1080p 60 stream is about 150 Mbps | Send fewer, or smaller | Gigabit switch, on its own network | ndi-bw |
| nd-fw | NDI connects and no picture comes | Firewall or antivirus | Turn it off for a minute to test, then add an exception | Check both computers, not one | ndi-net |
| nd-group | NDI: two computers see some sources and not others | Different groups in Access Manager | Set send and receive groups to Public on both | Compare the multicast setting on both | ndi-net |
| nd-server | NDI: a source vanished after somebody set up a Discovery Server | One computer uses the server and the other does not | Set both the same way | Take the server address out of both | ndi-net ndi-ds |
| nd-screen | NDI Screen Capture runs and nobody sees it | Look on the same computer first | Open Studio Monitor there. If you see it, the network is the fault | Check the firewall and groups | ndi-scr |
| nd-sound | NDI picture without sound | Audio source is not picked | Screen Capture settings, Audio Source | Check the receiving app is not muted | ndi-scr |

[[TABLE:ov-long|Extenders, SDI, converters and long USB]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| ov-lg-none | HDMI extender gives no picture | Power, the network cable, or the wrong way round | Laptop into HDMI IN on the sender. Check power at both ends | BZBGEAR: steady green is a good link, flashing is poor, dark is none | ov-bzb |
| ov-lg-sdi | SDI to HDMI converter shows nothing | No power, no SDI, or no screen found | Blackmagic: the white light means it has power | Lock light flashing: SDI is there, the HDMI screen is not | ov-bmconv |
| ov-lg-level | SDI works on one box and is black on another | 3G SDI comes as Level A or Level B, and some gear takes only one | Change the level on the converter | Blackmagic's default is Level B | ov-bmconv |
| ov-lg-far | SDI drops out on a long cable | The cable is too long for that format or that receiver | Use a shorter cable | SDI is mostly run on 75 ohm coax. 12G may reach half the distance in the tables | ov-belfar |
| ov-lg-usb | Webcam or capture box drops out on a long USB cable | USB video does not like length. Plugable sees trouble after about 2 m (6 ft) | Short cable, and move the computer closer | A powered USB hub | ov-plusb |
