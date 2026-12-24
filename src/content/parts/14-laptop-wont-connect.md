## The laptop will not connect

One case first. A Mac would not connect. Somebody swapped the USB cable and it connected. The cause is still unknown. Swap the cable before you open a single menu.

[[TREE:connect-tree|Laptop does not see the gear]]

| id | Ask | Yes | No | Source |
|---|---|---|---|---|
| ct-power | Is the controller, mixer or deck lit up? | > ct-cable Go on | Check its own power supply and its power switch. Some gear does not run from USB alone | ni-hw |
| ct-cable | Have you tried a different USB cable? | > ct-port Go on | Swap it now | vdj-cnw ni-ctrl |
| ct-port | Is it plugged straight into the laptop, with no hub? | > ct-ask Go on | Take the hub out. Try each port | vdj-cnw ni-ctrl djay-drop |
| ct-ask | On a Mac laptop, did you click Allow when it asked about the accessory? | > ct-app Go on | Unlock the Mac, unplug, plug in again, click Allow | apple-usbacc |
| ct-app | Is it plugged in before the DJ app starts? | > ct-sound Go on | Quit the app. Plug in. Open the app | vdj-asio |
| ct-sound | In the app's audio settings, is the gear picked as the audio device? | Check the driver and the app version in the table below | Pick it | rb-faq5 vdj-asio |

[[TABLE:connect|Laptop connection faults]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| lc-cable | Laptop does not see the controller or mixer at all | Bad USB cable | Swap the cable | Try every USB port on the laptop | vdj-cnw ni-ctrl |
| lc-hub | It connects at home and not in the booth, through a hub | The hub does not give enough power | Plug straight into the laptop | Use a hub with its own power supply | vdj-cnw djay-drop |
| lc-usb3 | Controller is not found in a blue USB port | Some older gear does not get on with USB 3 | Use a USB 2 port | Put a powered USB 2 hub between them | vdj-cnw vdj-asio |
| lc-allow | Mac laptop charges the thing, or it lights up, but nothing connects | Somebody clicked Don't Allow, or the Mac was locked when it was plugged in | Unlock the Mac. Unplug and plug in. Click Allow | System Settings, Privacy & Security, Accessories | apple-usbacc |
| lc-locked3 | A controller that always worked does not connect to a Mac laptop | The Mac was locked for three days or more. It may need unlocking before it takes gear you already allowed | Unlock the Mac | Plug it in again | apple-usbacc |
| lc-lid | Nothing connects with the Mac's lid shut | You have to allow the screen, mouse and keyboard first, with the lid open | Open the lid and allow each one | Work with the lid open | apple-usbacc |
| lc-firstapp | App was open before the controller was plugged in | VirtualDJ wants the gear connected before it starts | Quit the app, plug in, start it again | Check the app's sound settings | vdj-asio |
| lc-vdj-winerr | VirtualDJ shows a Connection Error on Windows | Windows took the controller as its own default speaker | Close VirtualDJ. In Control Panel, Sound, make the laptop's own speakers the default | Do the same on the Recording tab | vdj-winerr |
| lc-vdj-asio | VirtualDJ says "Error in ASIO Sound Driver" | Wrong sound setup, or Windows is using the same sound card | Open Config, Sound Setup and pick the right card | Make the laptop's own speakers the Windows default | vdj-asio |
| lc-vdj-lic | Controller works in VirtualDJ for 10 minutes and stops | No Plus or Pro license. It is a trial limit | Sign in to the account that has the license | Use another app, or decks and a stick | vdj-cnw |
| lc-portdriver | Audio worked in one USB port and not in the next one | Some Windows drivers belong to one port | Go back to the first port | Install the driver again on the new port | vdj-asio |
| lc-midi11 | Windows 11 sees the controller but jog wheels, faders and buttons are dead | A 2026 Windows update changed how MIDI works | Plug the controller in before you open the app | Read the Windows 11 note under this table. The makers disagree on what to do | engine-winupd ms-midiissues |
| lc-midi-old-herc | Old Hercules controller is dead on Windows 11 | The new Windows MIDI does not support its driver. Microsoft says that is by design | Use another controller | Microsoft planned a way back to the old MIDI from the end of June 2026 | ms-midiissues |
| lc-midi-resolume | Resolume does not get MIDI on Windows 11 | Same Windows change | In Device Manager, choose the USBMidi2-ACX driver for the controller. Plug it in again | Bring Windows up to date, before the night | resolume-midi ms-midiissues |
| lc-midi-twins | Two of the same controller, app talks to the wrong one | Known Windows 11 MIDI bug with identical names | Use one | Update Windows. A fix started going out on 30 April 2026 | ms-midiissues |
| lc-midich | Controller lights up, some buttons do the wrong thing or nothing | Its MIDI channel was changed | Set the MIDI channel back to the default | The controller's own manual says how to change it | vdj-cnw |
| lc-ni-default | Traktor sees the controller but it does nothing | Its settings in Traktor need a reset | Unplug it. In Preferences pick the controller and choose Restore Default. Plug it in | Update Traktor. A version older than the controller may not know it | ni-ctrl |
| lc-ni-agent | Traktor controller lights up and Traktor ignores it | The Native Instruments background service is not running | Restart the laptop | Install the latest Controller Editor. It puts the service back | ni-ctrl ni-hw |
| lc-ni-old | Old Traktor sound card or controller is dead on a newer Mac | macOS 10.15, 11 and 12 each ended some of the old hardware | Use the mixer's own sound card, or another laptop | Look it up in the maker's list | traktor-req ni-compat |
| lc-ni-psu | Traktor controller does not light up, or does not start | It needs its power supply, or the supply is dead | Plug the supply in | Try another official one | ni-hw |
| lc-rb-audio | rekordbox is open, gear is plugged in, no sound | rekordbox is not using the gear for audio | Preferences, Audio. Pick the device | Pick something else, then pick it again | rb-faq5 |
| lc-rb-fast | rekordbox plays the track too fast with no sound | No working audio device | Preferences, Audio. Pick the device | Pick another one, then go back | rb-faq5 |
| lc-rb-mode | No LINK button in rekordbox | rekordbox is in PERFORMANCE mode | Switch to EXPORT mode | See [decks not linked](/decks-not-linked/) | rb-ts6 |
| lc-rx-midi | XDJ-RX: deck 2 comes out of channel 1 | Mixer mode is wrong for a laptop | On the RX, UTILITY, set MIXER MODE to MIDI CONTROL | Play from a stick | rb-faq5 |
| lc-djm-usb | DJM-A9 USB light blinks slowly | The laptop has no driver for it | Install the driver from the maker | Play from a stick or a deck | djma9-man |
| lc-djm-hub | DJM-A9 will not work through a hub | The maker does not promise it will | Plug the mixer straight into the laptop | | djma9-man |
| lc-djm-input | Laptop plays, meters on the app move, nothing on the mixer channel | The channel's input switch is not on USB | Turn it to the right USB position. On the DJM-A9 that is A or B | Pick the mixer in the app's audio output settings | djm750-man djma9-man |
| lc-lc6000 | Denon DJ LC6000 plugged into a Mac, other controllers stop | Serato bug, fixed in a later version | Unplug the LC6000 | Update Serato DJ Pro | serato-compat |
| lc-wrongport | USB-C plug fits and nothing happens | Not every USB-C cable or port does the same job | Try another USB-C port, then another cable | Take out any dock and plug straight in | apple-usbc ms-usbc |
| lc-djay-out | djay plays one deck on the left and one on the right | Mixer mode is wrong | Settings, Audio Devices. Press Reset to Defaults | Match the mixer mode to the gear. Internal for most controllers, external for a mixer | djay-audio |

## The Windows 11 MIDI change

From late January 2026 Windows 11 got a new MIDI system. Some controllers show up and do nothing.[^engine-winupd] The two sides give opposite advice.

- The maker of Engine DJ, Denon DJ, Numark and Rane says to uninstall the Windows update. It names KB5074105, KB5077181 and KB5077241.[^engine-winupd]
- Microsoft says not to uninstall it, because that takes the bug fixes out too. It said on 30 April 2026 that a fix for the inMusic drivers had started going out.[^ms-midiissues]

The Microsoft page is dated after the updates the other page names. So bring Windows up to date first. If the controller is still dead, use another laptop or play from a stick. Do not start removing updates during a set. It needs a restart.

## What to say to the next DJ

Tell them which cable and which port worked. Put tape on the bad cable so nobody uses it again.
