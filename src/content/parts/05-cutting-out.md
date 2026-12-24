## It keeps cutting in and out

[[TABLE:cutting-out|It keeps cutting in and out]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| co-tap | Laptop audio drops for a split second when the bass hits | Worn USB plug losing contact | Tap the USB plugs at both ends while it plays. If it drops, change the cable | Use another port | djay-drop |
| co-cable | Random dropouts from a laptop | The USB cable | Swap it for a short one that works. MOTU says no more than six feet (about 1.8 m) | Plug in direct, not through a hub | motu-win djay-drop |
| co-hub | Drops out when something else is plugged in | A USB hub with no power of its own | Plug the audio device straight into the computer | If you need a hub, use one with its own power supply | motu-win djay-drop ni-win |
| co-crackle | Constant crackle or clicks | Audio buffer too small | Raise the buffer. 256 or 512 samples is a fair start | One step higher again. Bigger buffers respond slower | motu-win ni-win djay-drop |
| co-home-fine | Works at home, glitches in the club | USB run beside speaker or power cables, or a ground loop | Move the USB cable away from speakers and power. Cross them, do not run them side by side | Put the laptop and the speakers on the same power strip, if it can carry the load | djay-drop yam-live1 |
| co-vibration | Glitches only when it is loud | Vibration on the table | Take speakers off the DJ table | Foam or rubber feet under the gear | djay-drop |
| co-win-power | Windows laptop drops audio on and off | Windows is powering down the USB port to save energy | Device Manager > USB Root Hub > Power Management, untick "Allow the computer to turn off this device to save power". Do it for each hub | Turn off USB selective suspend in the power plan | motu-win ni-win djay-drop |
| co-power-plan | Windows laptop crackles and the power plan is on a saving mode | The power plan is set to save energy, not for audio | Set the power plan to High Performance | Raise the buffer. If the charger adds a whine, see [hum](/hum-and-buzz/) | ni-win |
| co-background | Drops when the laptop is busy | Cloud sync, browser, antivirus | Quit the browser and pause Dropbox, OneDrive or iCloud Drive | On a Mac, wait for Spotlight to finish indexing a new drive | djay-drop |
| co-stream | Only streaming tracks stutter | The internet connection | Play a local file. If it is clean, it is the network | Keep a folder of local tracks and use it | djay-drop |
| co-usb3 | A controller misbehaves on one port | Some USB 2.0 gear does not get on with some USB 3.0 ports | Try a USB 2.0 port, or a different port | Try a powered USB 2.0 hub | vdj-asio djay-drop |
| co-phone | djay on an iPhone or iPad glitches | Low Power Mode, or the phone is hot | Settings > Battery, turn off Low Power Mode | Take the case off and keep it out of the sun | djay-drop |
| co-android | djay on Android glitches | Battery optimisation | Settings > Apps > djay > Battery > Unrestricted | Turn off Bluetooth devices you do not need | djay-drop |
| co-bluetooth | Bluetooth audio into the mixer cuts out | Distance, or something in the way | Move the phone next to the mixer | Move whatever is between them | djma9-man |
| co-bt-wifi | Bluetooth audio cuts out while Wi-Fi is on, XDJ-AN | The two radios may be clashing | Turn Wi-Fi off on the unit | Or set [Wi-Fi Frequency] to 5GHz in the Utility settings | xdjan-man |
| co-latencymon | Windows laptop crackles whatever you do | A driver may be holding things up | Run LatencyMon for at least five minutes and look at the highest execution times | Update or disable the device it names, if the laptop can run without it. Not mid-show | ni-win |
| co-exclusive | djay on Windows drops out | Another program and exclusive mode | Sound > Properties > Advanced, flip "Allow applications to take exclusive control of this device" and compare | Try the other audio driver, WASAPI or ASIO | djay-drop motu-win |
| co-rate | Crackle after changing interface or settings | Sample rate set differently in Windows and the software | Set both to the same rate | 44.1 kHz is the CD rate and 48 kHz is common on pro gear. Pick one for both | ni-win |
| co-plug-wiggle | One channel cuts out when a cable is touched | A bad cable or a loose RCA | Swap that cable now | Mark the bad one and take it out of the booth | yam-live1 |
| ms-co-gate | A mic or channel chatters on and off | Noise gate threshold is too high | Lower the threshold | If it stays, swap the cable | ms-yam-tr2 |
| ms-co-dclick | Dante audio clicks and pops | Two devices on different sample rates, or a clock problem | Check that everything is on one rate, 44.1 or 48 kHz | In Dante Controller, delete the subscription and make it again | ms-qs-click |
| ms-co-dgone | Dante devices show up and then vanish, and the sound goes with them | A network fault, such as two devices on one IP address | Look for doubled addresses and swap the suspect cable | Laptop: check that a firewall or VPN is not in the way | ms-qs-disc |

### Mid-show

Do the things that need no menu first. Cable, port, hub, then quit the browser. Change the buffer between tracks. Leave drivers and power plans for the afternoon.

### USB cables

There are several kinds, and Native Instruments tells you to try different ones when a controller is not seen.[^ni-ctrl] If a box has power but the computer never sees it, change the cable before you touch a driver.
