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

## Do these in this order

Force quit before you restart. Restart before you hold the power button down. That is Apple's order too.[^apple-force]

When the app comes back, check the audio device before you press play.

Send the crash report when it asks. VirtualDJ sends one by itself when it is online.[^vdj-freeze] DJUCED asks the next time you open it.[^djuced-crash]
