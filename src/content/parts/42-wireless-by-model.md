## Wireless mics and in-ears by model

Find the name on the receiver, then the light or the word on the display. For wireless trouble that is not tied to a model, start at [mics](/mics/#mi-wl-nolink). For the in-ear mix itself, see [live acts](/live-acts/#la-iemnone).

[[TABLE:wms-t-lamp|What the lights say, by model]]

| id | Unit | Linked or ready | Battery | Muted | Locked, searching or error | Source |
|---|---|---|---|---|---|---|
| wms-k-blx | Shure BLX | Receiver ready light green. Transmitter green | Solid red, under an hour on alkaline. Flashing red, then off: dead | - | Fast red flashing on the transmitter: locked. Receiver display flashes when you press a key: locked | wms-blx |
| wms-k-slxd | Shure SLX-D | Transmitter green is on. SLXD5 RF light blue: receiving | Transmitter red: low | - | SLXD4 sync light flashing: sync mode is on. Solid: the ports are lined up | wms-slxd |
| wms-k-qlxd | Shure QLX-D | Receiver RF light blue | The receiver display flashes under 30 minutes if that alert is switched on | - | RF light red: too much signal. OL and TxOL: too much level. Err and a number: see the rows below | wms-qlxd |
| wms-k-ulxd | Shure ULX-D | One RF diversity light blue. Neither blue: no transmitter and no sound | Transmitter red: low, or a battery error | Transmitter red in Mute Mode, with AUDIO MUTED | RF diversity red: interference. Transmitter amber: its power switch is disabled | wms-ulxd |
| wms-k-glx | Shure GLX-D+ | Receiver RF light on. Transmitter green | Transmitter red under an hour, flashing red under 30 minutes | - | RF light flashing: searching. Transmitter amber flashing: battery error. Three flashes at the power switch: locked | wms-glxp2 |
| wms-k-pgx | Shure PGX-D | Ready light and transmitter green | Solid red low, flashing red dead | Amber | Flashing green: locked. Flashing red for 7 seconds after a sync: the two do not match. A dash and a number on the receiver: an error, contact your Shure reseller | wms-pgxd |
| wms-k-ewd | Sennheiser EW-D receiver | LINK green | LINK flashing red | LINK yellow, or the mic head is off | Steady red: no link. Flashing yellow: clipping. DATA flashing blue: syncing | wms-ewdled |
| wms-k-dx | Sennheiser EW-DX handheld | LINK green | Flashing red low, steady red dead | LINK yellow, or the mic head is off | LINK off: no link, or switched off. Flashing yellow: clipping | wms-dxtled |
| wms-k-at10 | Audio-Technica System 10 | Transmitter green | The same light blinks | Red | The dot beside the System ID goes out: mute lock is on | wms-at10a |
| wms-k-re3 | Electro-Voice RE3 handheld | Solid green | Solid red | Flashing green | Flashing blue: syncing. Solid blue for 3 seconds: synced | wms-re3 |
| wms-k-xdv | Line 6 XD-V75 | Pack battery light blue. Receiver RF ladder green | Pack light red, then flashing. Receiver: the bottom light turns red at 1 hour | Receiver MUTE light red | RF ladder red with the transmitter off: interference on that channel | wms-xdv75 |
| wms-k-g10 | Line 6 Relay G10 receiver | Steady white | Red, slow flash under 30 minutes | - | White pulse: no transmitter. White flicker: dropout or changing channel | wms-l6c |
| wms-k-dji | DJI Mic 2 transmitter | Status light solid green | Solid red at 10 percent or less | Recording light pulses red | Green, slow blink: not linked. Fast blink: linking. Yellow: noise cancelling is on. Blue: Bluetooth | wms-djim2 |
| wms-k-rode | Rode Wireless GO II transmitter | Blue link light not flashing | Battery light flashes, faster when very low. It also flashes while charging | - | Blue link light flashing: the link is lost | wms-rodego2 |
| wms-k-sony | Sony UWP-D transmitter | POWER light green | POWER light flashing green | AUDIO light flashes orange. On the handheld it is the POWER light | AUDIO light red: input too loud | wms-sony |
| wms-k-akg | AKG WMS 470 transmitter | Green | Red: under an hour, or muted, or both | Red | Flashing red: read the error on the display | wms-akg |

[[TABLE:wms-t-shure|Shure handhelds and packs]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| wms-blx-lock | BLX mic will not turn off, light flashes red fast | The controls are locked | Hold group, then press channel for about 2 seconds | On the receiver, hold group and channel together | wms-blx |
| wms-blx-off | BLX receiver is on, ready light stays off, no sound | The mic is off, flat or on another group and channel | Turn the mic on, then fit fresh batteries | Set the mic's group and channel by hand to match the receiver. BLX does not send them across for you | wms-blx |
| wms-blx-dist | BLX sounds distorted, audio light is red | The transmitter gain is too high | Handheld: hold channel for 5 seconds until a dot shows. That is 10 dB less | Pack: turn the gain wheel toward minus | wms-blx |
| wms-blx-drop | BLX drops out, ready light flickers | Interference, distance or a metal rack in the way | Move both units to another group or channel | Lift the receiver to the top of the rack, in sight of the mic | wms-blx |
| wms-slxd-lock | SLX-D mic buttons do nothing, or it will not switch off | Auto Lock is on. Set to Menu & Power, it blocks the switch too | Press enter, then menu | In the menu set Auto Lock to Off, or it locks again at the home screen | wms-slxd |
| wms-slxd-two | SLX-D works until the second mic is switched on | Two mics are synced to one receiver, and only one may be on | Turn one of them off | - | wms-slxd |
| wms-qlxd-lock | QLX-D lock icon flashes and nothing changes | The mic or receiver is locked | Mic: hold menu until OFF and the open lock show, then enter | Receiver: hold menu on the home screen until the open lock shows, then enter | wms-qlxd |
| wms-qlxd-ol | QLX-D shows OL on the RF meter or a red RF light | The mic is too close or its radio power is too high | Take the mic at least 6 m (20 ft) from the receiver | Set the mic's RF power from Hi to Lo | wms-qlxd |
| wms-qlxd-enc | QLX-D shows Err.002 or Err.003, no sound | The encryption settings do not match | Sync mic and receiver again | Err.002, QLX-D with ULX-D: encryption off on both | wms-qlxd |
| wms-qlxd-band | QLX-D shows Err.004 or Err.005 | Mic and receiver are from different bands | Compare the band printed on both labels | Use a mic of the receiver's own band | wms-qlxd |
| wms-qlxd-hot | QLX-D shows Err.010 or Err.011 | The battery is hot. On 011 it shuts down | Take the mic away from the heat and let it cool | Swap the battery | wms-qlxd |
| wms-ulxd-mute | ULX-D switch is on, receiver says Tx Muted | Mute Mode has turned the power switch into a mute switch | Slide the switch the other way | Set UTILITY, MUTE MODE to OFF to get a power switch back | wms-ulxd |
| wms-ulxd-rx | ULX-D has signal, receiver says Rx MUTED | The receiver output is muted, on the unit or by remote | On the receiver press up and down together | It can be muted from Wireless Workbench or a controller too, so look there | wms-ulxd |
| wms-ulxd-int | ULX-D RF light turns red, interference warning on the display | Something else is on that frequency | If the warning stays or the sound drops, scan and sync at the first gap in the show | - | wms-ulxd |
| wms-glx-lock | GLX-D+ shows LK, or the mic will not turn off | The controls are locked | Receiver: hold group and channel until UN shows | Mic: turn it off, hold link while turning it on, and let go as soon as it powers up | wms-glxp2 |
| wms-glx-link | GLX-D+ RF light keeps flashing blue | The receiver cannot find its mic | Turn the mic on and wait. It may be relinking | Link by hand: hold link on the mic within 5 seconds of turning it on, until it flashes green, then hold link on the receiver | wms-glxp2 |
| wms-glx-usb | GLX-D+ mic is silent while it charges by cable | It sends no radio and no audio on the charging cable | Pull the cable out | Swap in a charged battery from the receiver's bay | wms-glxp2 |
| wms-glx-wifi | GLX-D+ crackles or drops near a router | It shares 2.4 and 5.8 GHz with Wi-Fi | Put the receiver 3 m (10 ft) or more from access points and computers | Press channel to scan again, with the Wi-Fi already on | wms-glxp2 |

If the BLX ready light or the GLX-D+ RF light is on and there is no sound, the radio link is up. Look at the cable to the desk and the gain.[^wms-blx][^wms-glxp2]

[[TABLE:wms-t-senn|Sennheiser]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| wms-g4-rxmute | ew 100 G4 has signal, receiver says MUTE | The receiver output or the transmitter is muted | Receiver: short press STANDBY, then SET | Check the pack's MUTE switch | wms-g4b |
| wms-g4-head | ew 100 G4 handheld says MUTE after a battery change | The mic head or the body is not screwed home. It mutes itself when opened | Screw it back together. MUTE clears by itself | - | wms-g4b |
| wms-g4-lock | ew 100 G4 says Locked | Auto Lock is on | Press SET, then UP or DOWN until Unlock? shows, then SET | It locks again after 10 seconds. Turn Auto Lock off in the menu | wms-g4b |
| wms-g4-x | ew 100 G4 sync ends with a cross | No transmitter was found, or it does not fit this receiver | Turn the transmitter on, line up the infrared windows and sync again | Compare the frequency range on both | wms-g4b |
| wms-g4-hiss | ew 100 G4 blasts hiss with the mic off | The squelch is set very low | Turn that receiver's output down at once | Raise the squelch between acts, never during a live show | wms-g4b |
| wms-g3-pilot | ew 100 G3 has radio signal, shows MUTE, no sound | The squelch is too high, or the mic sends no pilot tone | Lower the squelch threshold on the receiver | Turn pilot tone on or off so both units match | wms-g3m |
| wms-dx-rfpeak | EW-DX says RF Peak | The mic is too close to the antenna | Take the mic further away | - | wms-dxwarn |
| wms-dx-low | EW-DX says Low Signal | Weak or poor radio | Check the antenna is on properly and look over the wiring | Bring the mic into range and turn the antenna | wms-dxwarn |
| wms-dx-nolink | EW-DX says No Link | The mic is off, out of range or RF muted | Turn it on and bring it close | Look for RF Mute on the mic | wms-dxwarn |
| wms-dx-ink | EW-DX mic shows its settings and still does nothing | The E-Ink display keeps its picture after power off | Look at the LINK light, not the display | Short press ON/OFF to turn it on | wms-dxsnd wms-dxtled |
| wms-dx-lock | EW-DX receiver says Locked | The lock-off function is on | Press the jog dial, turn it to Unlock?, press again | It comes back after 10 seconds. Turn off Device Lock under This Device | wms-dxlock |
| wms-dx-red | EW-DX receiver light is steady red | Sennheiser's pages differ: clipping on the EW-DX receiver, no link on the EW-D receiver | Read the words on the EW-DX display | On EW-D, turn the mic on and sync | wms-dxled wms-ewdled |
| wms-xsw-sync | XSW 1 or 2 stopped working after a new channel | The mic is still on the old frequency | Hold SYNC on the mic until it flashes red and green, then short press SYNC on the receiver | Check both are the same frequency range | wms-xsw |

For the 2000 and 3000 Series from Audio-Technica, see [no sound on a 3000](/mics/#gf-at-none) and [the 2000's battery light](/mics/#gf-at-dark).

[[TABLE:wms-t-at|Audio-Technica, AKG and Sony]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| wms-at10-lock | System 10 mic will not mute | Mute lock is on. There is no dot beside the System ID | Turn it off, then hold the pairing switch and the power button until it comes on | - | wms-at10a |
| wms-at10-pair | System 10 mic is not found by its receiver | It is not paired | Pick a System ID, press pair on the receiver, then pair on the mic within 30 seconds | - | wms-at10a |
| wms-at10-old | System 10 receiver still knows a mic you no longer use | An old pairing is stored | Clear that ID: hold Pair and the ID button until a blinking o shows | Clear all pairings, then pair each mic again | wms-at10c |
| wms-akg-lock | WMS 470 says LOCK | The controls are locked | Press and hold the key that opens SETUP until LOCK goes away | - | wms-akg |
| wms-akg-ir | WMS 470 says IR ERR or TXBAND | IR ERR: the transfer failed. TXBAND: the mic is from another band | IR ERR: line up the infrared windows and send again | TXBAND: get a mic of the receiver's band | wms-akg |
| wms-sony-tone | Sony UWP-D says NO TONE | Mic and receiver are in different compander modes | Set the same mode on both | - | wms-sony |
| wms-sony-err | Sony UWP-D says PLL ERROR or EEP ERROR | An internal fault | PLL: turn it off and on | Still there, or EEP: Sony service | wms-sony |

[[TABLE:wms-t-cam|Clip-on sets: Rode, DJI, Relay G10]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| wms-rode-link | Wireless GO II blue light flashes | The transmitter has lost its receiver | Bring it closer and check the receiver is on | Pair again: hold the receiver's pair button 3 seconds, then click the transmitter's power button | wms-rodego2 |
| wms-rode-mute | Wireless GO II button does not mute | The button can be set to something else in Rode Central | Mute on the receiver: pick the channel, press the gain button | Set the button to Mute in Rode Central | wms-rodego2 |
| wms-rode-side | Wireless GO II: one speaker left, one right | It is in split mode | Hold both receiver buttons for 3 seconds to merge | - | wms-rodego2 |
| wms-rode-cable | Wireless GO II gives nothing on an iPhone with a Lightning port | Ordinary USB-C to Lightning cables do not work with it | Use Rode's SC15 or SC19 cable | - | wms-rodego2 |
| wms-dji-blue | DJI Mic 2 light is blue, receiver finds nothing | It is in Bluetooth mode | Hold the record button 3 seconds to go back to the receiver | - | wms-djim2 |
| wms-dji-link | DJI Mic 2 light blinks green slowly | It is not linked to the receiver | Put mic and receiver in the charging case together | By hand: hold the linking button 2 seconds, then Link Device on the receiver | wms-djim2 |
| wms-dji-xlr | DJI Mic 2 into the desk by XLR | DJI says it cannot feed an XLR input | Take it in through a phone, camera or computer | - | wms-djifaq |

[[TABLE:wms-t-oth|Electro-Voice, Mipro, Line 6, LD Systems, Behringer]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| wms-re3-nosync | RE3 receiver says NoSYNC | No synced mic is on | Turn the mic on | Sync again with the two ports 5 to 30 cm (2 to 12 in) apart | wms-re3 |
| wms-re3-lock | RE3 buttons do nothing, a lock shows | The keys are locked | Receiver: hold SET for two seconds, then choose OFF | Handheld: hold SET until On starts to flash, then change it | wms-re3 |
| wms-mip-act | Mipro channel and frequency blink and nothing happens | The receiver is waiting for the mic to sync | Hold the mic within 30 cm (12 in) of the receiver's infrared port | Press ACT again and repeat | wms-mip |
| wms-mip-lock | Mipro ACT-3 receiver ignores its buttons | It is locked. The lock icon shows | Hold SET for about 3 seconds | - | wms-mip |
| wms-xdv-lock | XD-V75 mic says LOCKED | A small switch by the battery is set to lock | Open the mic and flip the switch to the left | Pack: hold SELECT and VALUE for 2 seconds | wms-xdv75 |
| wms-xdv-none | XD-V75 is on and silent | The channel, the RF mode or the encryption code differs | Hold SELECT on the mic for 2 seconds and set the receiver's channel | Set the same RF mode. On the mic's CRYPTO page, OFF takes encryption away | wms-xdv75 |
| wms-g70-notx | Relay G70 says NO TX! | There is no wireless link | Turn the transmitter on and match the channel | - | wms-l6a |
| wms-ld-lock | LD Systems U500 says DISPLAY IS LOCKED | Panel lock is on | Hold the MENU encoder for about 3 seconds | - | wms-ld5 |
| wms-ld-stby | LD Systems U300 pack is on with no sound | The switch is on STANDBY, which is on but muted | Slide it to ON | - | wms-ld3 |
| wms-ulm-off | Behringer ULM mic keeps turning off | It powers down 10 seconds after losing its receiver, or 60 seconds after a mute | Check the USB receiver is in its port | Turn it on again: hold the up button | wms-ulm2 |

[[TABLE:wms-t-iem|In-ear packs]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| wms-p3-one | PSM300 plays in one ear with one cable in | Only one side is being fed | Plug into LEFT/CH1 and set the rear switch to MONO | Or hold GROUP while you turn the pack on. MixMode puts each input in both ears | wms-psm300 |
| wms-p3-way | PSM300 sync changes the wrong unit | If the pack's blue light is flashing, the pack sends. If not, the transmitter sends | Wait until the blue light stops, then press SYNC | Hold the windows 6 to 11 cm apart | wms-psm300 |
| wms-p9-rf | PSM900 pack finds nothing, transmitter looks fine | The RF switch on the rack unit is off | Turn the RF switch on | Look for the blue light on the pack | wms-psm900 |
| wms-p9-hiss | PSM900 pack hisses in bursts | Squelch has been lowered | Turn the pack's volume to its lowest | Between acts, find a cleaner channel and put squelch back up | wms-psm900 |
| wms-p9-hot | PSM900 or PSM1000 says Battery Hot | It will shut down if it does not cool | Let it cool, away from heat | Swap the battery | wms-psm900 wms-psm1000 |
| wms-p10-cue | PSM1000 pack plays someone else's mix | It is in CueMode, which steps through a stored list of mixes | Press enter and pick EXIT CUEMODE | CueMode keeps its list after power off | wms-psm1000 |
| wms-ig4-peak | IEM G4 transmitter says AF Peak | Too much level in | Send it less level from the desk | Adjust Sensitivity in the transmitter's menu | wms-iemg4 |

[[TABLE:wms-t-pair|Pair it and find a clear channel]]

| id | Model | Pair or sync | Find a clear channel | Source |
|---|---|---|---|---|
| wms-r-slxd | Shure SLX-D | Press sync on the receiver and line up the infrared ports | Your mics off, other gear on. Menu 1.1 Guided Frequency Setup | wms-slxd |
| wms-r-glx | Shure GLX-D+ | Hold link on the mic, then on the receiver | Press channel on the receiver | wms-glxp2 |
| wms-r-p9 | Shure PSM900 | Press scan on the pack, line up the windows, press sync on the rack unit at SYNC NOW. Then turn its RF switch on | RF off on all rack units, then hold scan on the pack for 2 seconds | wms-psm900 |
| wms-r-g4 | Sennheiser ew 100 G4 | Press SYNC on the receiver and hold the mic to the infrared window | All mics off. Easy Setup, Scan New List | wms-g4b |
| wms-r-dx | Sennheiser EW-DX | Pick the channel, press SYNC on the receiver, short press SYNC on the mic | Scan / Auto Setup in the channel menu | wms-dxsync |
| wms-r-re3 | Electro-Voice RE3 | Press SYNC, ports 5 to 30 cm apart | All mics off. Hold SCAN for 3 seconds, then SET | wms-re3 |
| wms-r-mip | Mipro ACT-3 series | Press ACT, mic within 30 cm of the port | Press SET until the channel blinks, then press and release up or down | wms-mip |
| wms-r-xdv | Line 6 XD-V75 | Set the same channel number on both | Channel scan in the setup menu. No sound while it runs | wms-xdv75 |
| wms-r-ld5 | LD Systems U500 | IR SYNC, RUN, about 10 cm apart | Your mics off. FREQ AUTO, RUN, about 30 seconds | wms-ld5 |

[[TABLE:wms-t-life|Battery life and how many run together]]

| id | Model | Batteries and time | How many together | Source |
|---|---|---|---|---|
| wms-l-blx | Shure BLX | 2 AA, up to 14 hours | Up to 12, depending on band and place | wms-blx |
| wms-l-slxd | Shure SLX-D | 2 AA up to 8 hours, SB903 over 8 hours | 10 in a 6 MHz TV channel, 12 in 8 MHz | wms-slxd |
| wms-l-qlxd | Shure QLX-D | 2 AA about 8 hours, Shure battery over 11, on most UHF bands | 17 in 6 MHz, 22 in 8 MHz | wms-qlxd |
| wms-l-glx | Shure GLX-D+ | SB904, up to 17 hours at 2.4 GHz, 12 at 5.8 GHz | Up to 4 in a typical room | wms-glxp2 |
| wms-l-g4 | Sennheiser ew 100 G4 | 2 AA, about 8 hours | Up to 12 in one bank | wms-g4b |
| wms-l-at10 | Audio-Technica System 10 | 2 AA, over 7 hours | Up to 8 | wms-at10a |
| wms-l-dji | DJI Mic 2 | About 6 hours, transmitter and receiver | 2 transmitters to a receiver | wms-djim2 |
| wms-l-rode | Rode Wireless GO II | Up to 7 hours | 2 transmitters to a receiver | wms-rodego2 |

[[TABLE:wms-t-reset|Factory reset, and what it wipes]]

| id | Model | How | What goes | Source |
|---|---|---|---|---|
| wms-z-glx | Shure GLX-D+ receiver | Hold link while turning it on until RE shows | Gain and locks go back to default. The mic must be linked again | wms-glxp2 |
| wms-z-qlxd | Shure QLX-D receiver | From the home screen hold enter and press menu, press menu to the reset screen, then enter | Factory settings come back | wms-qlxd |
| wms-z-ulxd | Shure ULX-D receiver | DEVICE UTILITIES, SYSTEM RESET, RESTORE, DEFAULT SETTINGS | The receiver's current settings | wms-ulxd |
| wms-z-g4 | Sennheiser ew 100 G4 transmitter | Advanced, Reset | Everything but the pilot tone and the U bank | wms-g4b |
| wms-z-dji | DJI Mic 2 | Factory Reset in the receiver settings | All settings on the receiver. It restarts | wms-djim2 |

Write down the group, channel and gain before you reset anything. A GLX-D+ has to be linked again after a reset.[^wms-glxp2]
