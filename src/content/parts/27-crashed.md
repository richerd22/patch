## Crashed, froze, or will not open

If the crowd can hear silence, start another source first. A stick in a deck, the other laptop, a phone on a line input. Then fix the laptop.

[[TABLE:crashed|Software crashes]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| cr-mac-hang | Mac app is frozen | App stopped responding | Press Option, Command and Esc. Pick the app. Force Quit | Apple menu, Restart | apple-force |
| cr-mac-dead | Whole Mac is frozen | macOS stopped | Hold the power button or Touch ID for up to 10 seconds until it goes off. Press again to start | Play from a stick meanwhile | apple-force |
| cr-vdj | VirtualDJ keeps crashing | Old version, bad skin or plugin, or heat | Let it restart itself. It does that | Go back to the default skin. Take out added effects | vdj-freeze |
| cr-vdj-reset | VirtualDJ crashes every time it opens | Its settings file is bad | Move settings.xml out of the VirtualDJ folder in Documents. It starts with factory settings | Install it again | vdj-freeze |
| cr-rb-close | rekordbox closes right after it opens, on Windows | Graphics driver | Update the display driver in Device Manager | Get the driver from Intel, NVIDIA or AMD | rb-faq5 |
| cr-rb-dll | rekordbox: MFReadWrite.dll is missing | An N or KN edition of Windows, with no media software in it | Use another laptop | Install Microsoft's Media Feature Pack for that Windows | rb-faq5 |
| cr-rb-cloud | rekordbox is slow for no reason | Cloud Library Sync is busy | Right-click its icon in the menu bar or tray. Pause sync | Pause it again after every restart. It turns itself back on | rb-ts6 |
| cr-rb-spin | rekordbox shows the busy cursor and will not stop | A big playlist sync | Wait | Sync fewer playlists | rb-faq5 |
| cr-tr-start | Traktor Pro 4 crashes as it opens | Bad permissions on its Beatport and Beatsource folders | Get online and open it once more | Close it. Delete the folders named __guest in Traktor's Streaming folder. Open it | ni-stream |
| cr-tr-load | Traktor 3.9 on an Apple silicon Mac crashes when you load a new track | It was not analyzed first | Load tracks you have played before | Import and analyze new ones before the set | ni-dvs2 |
| cr-tr-wave | Traktor Pro 4 waveforms go blurry, then it crashes or drops out | The laptop is switching between two graphics chips | Switch the deck view to Essential or Small | Preferences, Audio Setup. Untick Multi-Core Processing | ni-gpu |
| cr-serato-win | Serato DJ Pro crashes as it opens, on Windows | A bug fixed in version 5.2.0 | Play from something else | Update Serato DJ Pro | serato-compat |
| cr-dj-audioeng | DJUCED is stuck on "Initialising Audio Engine" | It cannot start one of the sound cards | If it has opened before, delete config.xml in Documents, DJUCED. That resets its settings | On Windows, remove virtual drivers such as ASIO4ALL | djuced-splash |
| cr-dj-db | DJUCED is stuck on "Initialising Audio Database" | Antivirus or privacy settings block its folder | Let it into the Documents folder | Deleting DJUCED.db gets it open but you lose your playlists | djuced-splash |
| cr-hot | Laptop slows down and stutters late in the night | Heat | Put it on a hard surface with air around it. Clear the vents and the keyboard | Find what is loading the processor and quit it | apple-hot vdj-freeze |
| cr-ipad-hot | iPad running djay stutters and is hot to touch | iPadOS slows down when hot | Take the case off. Keep it out of the sun | Turn off heavy screen effects | djay-drop |
| cr-slow | Everything on a Mac is slow | Too many apps open, or the disk is full | Quit apps you do not need | Free some disk space. Restart | apple-slow |
| cr-cpu | CPU meter is high in VirtualDJ | Power saving, tracks not analyzed, or a drive going to sleep | Turn power saving off | Close other apps | vdj-cpu |
| cr-stems | Audio crackles when stems are on | Stems need a lot of processor | Turn stems off | Raise the buffer size. See [cutting out](/cutting-out/) | djuced-lat2 |

## The laptop itself

[[TABLE:nd-laptop|Laptop will not start, open, save or charge]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| nd-lt-bsod | Windows blue or black screen: "Your device ran into a problem and needs to restart" | A driver, a device or a program failed | Let it restart. That is usually the end of it | If it comes back, shut down and unplug the newest thing you added | nd-ms-bsod |
| nd-lt-winblack | Windows laptop is on and the screen is black | The graphics driver, or the picture is going to another screen | Press Windows, Ctrl, Shift and B | Hold the power button for 20 seconds, then start it | nd-ms-blank |
| nd-lt-macblack | Mac laptop screen went black and will not wake | Asleep, or the battery is empty | Press a key. Then plug in the charger and unplug everything else | Hold Command and Control and press the power button. That restarts it | nd-ap-black |
| nd-lt-macoff | Mac will not turn on | Power, or something plugged into it | Charger in. Hold the power button about 10 seconds, let go, press again | Unplug every accessory and repeat | nd-ap-on |
| nd-lt-macstuck | Mac starts to a blank screen and stays there | It did not finish starting | Hold the power button up to 10 seconds, then turn it on | Play from a stick. The next step is Recovery, and that is not a booth job | nd-ap-blank3 |
| nd-lt-pw | Mac says the password is wrong | Caps Lock, or the keyboard is on another language | Look for the Caps Lock symbol, then the input menu in the corner | Restart, try up to three times, then follow the reset message | nd-ap-pw |
| nd-lt-pwwin | Windows password is forgotten | - | Sign-in screen: I forgot my password. Or reset it from a browser on your phone | A local account: the arrow, OK, Reset password, then your security questions | nd-ms-pw |
| nd-lt-upwin | Windows wants to restart for an update before the set | It has to restart to finish | Settings, Windows Update, Schedule the restart, after the gig | Pause updates | nd-ms-wu |
| nd-lt-upmac | Mac is updating at showtime | It may restart and go blank several times | Leave it on, lid open | Play from a stick | nd-ap-softupd |
| nd-lt-beepmac | Mac alert sounds come out of the PA | They follow the sound output | System Settings, Sound, Play sound effects through, pick the laptop's speakers | Turn off user interface sound effects and pull Alert volume down | nd-ap-sound |
| nd-lt-beepwin | Windows notifications pop up in the set | An app is allowed to send them | Settings, System, Notifications, turn on Do not disturb | Turn that app off in the same list | nd-ms-dndset |
| nd-lt-fullmac | Mac disk is full | - | Empty the Trash. Files in it still take up space | Move big files to another drive. System Settings, General, Storage shows what is large | nd-ap-storage |
| nd-lt-fullwin | Windows laptop is out of disk space | - | Delete files you do not need, or move them to another drive | Keep 10 to 15 per cent free | nd-ms-wu nd-ms-bsod |
| nd-lt-drvgone | External drive does not show up on the Mac | The cable, the drive's power, or the drive itself | Check its cable, its connections and its power | Shut the Mac down, unplug everything you do not need, start it and look in Disk Utility. Still missing: the drive or the Mac may need service | q-ap-repair |
| nd-lt-drvro | Mac reads the external drive and cannot save to it | It is NTFS. A Mac may read that and not write it | Keep playing from it. Reading works | File, Get Info shows the format. Changing it erases the drive | nd-ap-save |
| nd-lt-drvtm | Mac cannot put music on a drive it backs up to | A Time Machine drive takes backups only | Use another drive | - | nd-ap-save |
| nd-lt-usbbad | Windows says "USB device not recognized" | The device or its driver has a problem | Open Device Manager and find it. It has a yellow mark | Right-click, Properties. The error code there says what to do | nd-ms-charge |
| nd-lt-drain | Battery goes down with the charger in. Mac | It uses more than the charger gives | Turn the screen brightness down and unplug what you can | Use a stronger charger | nd-ap-nochg |
| nd-lt-slowmac | Mac says "Slow Charger" | The charger gives too few watts for that model | Use a bigger one with a cable to match | A second charger in another port does not help | nd-ap-chg |
| nd-lt-slowwin | Windows says "Slow charger" or "PC isn't charging" | Wrong charger, cable or port, or it goes through a hub | Use the charger that came with it, straight into the charging port | Clean the port with compressed air | nd-ms-charge |
| nd-lt-wiggle | Laptop charges only when you wiggle the cable. Mac | A bad cable | Stop using it. Try another USB-C cable that can charge | Look for dirt in the port | nd-ap-usbcchg |
| nd-lt-hold | Mac says "Charging On Hold" | It is protecting the battery | Battery menu, Charge to Full Now | - | nd-ap-chg |
| nd-lt-surface | Empty Surface will not start on a small charger | Under 60 W, it must reach 10 per cent first | Wait, or use 60 W or more | - | nd-ms-surfchg |

## Do these in this order

Force quit before you restart. Restart before you hold the power button down. That is Apple's order too.[^apple-force]

When the app comes back, check the audio device before you press play.

Send the crash report when it asks. VirtualDJ sends one by itself when it is online.[^vdj-freeze] DJUCED asks the next time you open it.[^djuced-crash]
