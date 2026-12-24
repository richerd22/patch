## New laptop, or it updated last night

[[TABLE:updated|After an update or a new laptop]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| nu-perm-doc | App says it cannot save, or cues and playlists do not stick, after a Mac update | The update took away its access to folders | System Settings, Privacy & Security, Files and Folders. Turn the folders on for that app | Remove it from the list and open it again. It will ask | djuced-perm |
| nu-mic | Mac: controller's mic input does not work in the app, on a new laptop | The app was refused the microphone | System Settings, Privacy & Security, Microphone. Turn the app on | Quit the app and open it again | apple-mic djuced-perm |
| nu-gate | Mac will not open the app you just installed | macOS does not know the developer | Look for the same app in the Mac App Store | Ask the maker for a version Apple has checked. Apple says not to override the warning | apple-privsec |
| nu-routing | Traktor's outputs, sample rate and buffer all went back to default | Traktor 4.4.2 resets them once | Set Output Routing and Audio Setup again | Open the old version from the Backup folder and copy the settings down | ni-routing |
| nu-phones | Traktor: no headphones after the update, with a controller from another maker | Same reset | Preferences, Output Routing. Pick the Output Monitor channels again | | ni-routing |
| nu-driver | New Windows laptop, old controller, no sound | No driver | Install the driver from the maker | Use the laptop's own output for now | vdj-cnw ni-hw |
| nu-ndriver | New Mac, no driver to be found | Most controllers do not need one on a Mac | Plug it in and try | Install a driver only if the maker has one for that model | djay-drop |
| nu-avx | DJUCED on a cheap laptop: "The application was unable to start correctly (0xc0000142)" | The processor does not have AVX. No update adds it | Use another laptop | Use another app that runs on it | djuced-avx |
| nu-avx-rb | rekordbox will not run on an old laptop | rekordbox 7 needs a processor with AVX2 | Use another laptop | Play from a stick | rb-sysreq |
| nu-spot | Mac stutters for a while after an external drive goes in | Spotlight is indexing the drive | Wait for it to finish | Plug the drive in hours before the set | djay-drop |
| nu-analyze | New laptop runs hot and slow with a big library | It is analyzing every track | Stop the analysis and play | Analyze at home, the day before | djuced-slow vdj-cpu |
| nu-lib | rekordbox shows "File is Missing" on tracks from a drive | On Windows the drive letter changed | Change the drive letter back | Play from the stick in a deck | rb-faq5 |
| nu-vdjerr | VirtualDJ shows Error on a deck | The file was moved or renamed outside VirtualDJ | Load another track | Browse to the folder and choose Add to search DB | vdj-errdeck |
| nu-license | rekordbox forgot its license | The startup disk was changed or restored from a backup | Use EXPORT mode or a stick | Activate again. Two computers per license | rb-faq5 |
| nu-stick73 | Stick shows more playlists than before on some decks | rekordbox 7.3.0 now fills both libraries on a stick when you plug it in | Nothing. That is the fix | | rb-730sync |
| nu-cdj364 | CDJ-3000 stopped loading some tracks after a firmware update | Version 3.64, taken down by the maker on 18 December 2026 | Load from a stick in that deck | Contact the maker's support. Do not put 3.64 on any more decks | rb-vuln2 |
| nu-unenc | "Unencrypted connection" on a CDJ after its update | One deck has the new link security and another does not | Check the model and player number on the screen match the gear in the booth | Accept if they match. If they do not, find out what is plugged in | rb-vuln2 |
| nu-win10 | Windows 10 laptop gets no more fixes | Microsoft ended support on 14 October 2025 | It still runs. Leave it alone tonight | Check that each app still lists Windows 10 | ms-pause |

## Which app runs on what

As of December 2026. Each row is what the maker's own page said when it was read. The maker's page wins.

[[TABLE:os-compat|Operating systems and DJ software]]

| id | Product | macOS | Windows | Status | As of | Source |
|---|---|---|---|---|---|---|
| os-rb | rekordbox 7.3.0 | 13, 14, 15, 26 and 27 | 10 and 11 | Listed as supported | Dec 2026 | rb-sysreq |
| os-at-hw | AlphaTheta and Pioneer DJ players, mixers and all-in-ones | 26 | Not stated on that page | Verified on macOS 26 with the latest driver and firmware | June 2026 | pio-tahoe rb-tahoe |
| os-serato | Serato DJ Pro 5.1.0 and later | 27 | See the maker's page | App supported. Hardware makers were still testing | Dec 2026 | serato-compat |
| os-traktor | Traktor Pro 4 | 15, 26 and 27 | 11 | Needs 4.4.1 for macOS 26 and 4.5.1 for macOS 27 | Dec 2026 | traktor-req ni-compat |
| os-traktor-hw | Traktor S2, S4, X1 and Z1 (MK2 and later), S3, S5, S8, D2, F1, Z2, MX2, Audio 2 MK2, Audio 6 and 10. The Z1 MK1 is on the list too | 27 | See the maker's page | Listed as compatible | Dec 2026 | ni-compat |
| os-traktor-old | Traktor Audio 2, 4 and 8 DJ, first versions | Not after 10.14, or 11, or 12, by model | See the maker's page | Dropped by the maker | Dec 2026 | traktor-req |
| os-engine | Engine DJ Desktop | 27 from version 5.3.0. 26 from version 4.3.4 | See the maker's page | Supported | Dec 2026 | engine-dl |
| os-vdj | VirtualDJ 2026 | 10.15 or later. The same page also says 10.14 | 10 or 11, 64-bit | Maker recommends macOS 26 or Windows 11 | Dec 2026 | vdj-req |
| os-djay | djay Pro for Mac | 12 or later | Separate app | Listed as required | Dec 2026 | djay-req |
| os-djuced | DJUCED with Hercules controllers | 26 | 11 | Most need no driver. Four old models need the latest one | Oct 2025 | djuced-mac djuced-w11 |

## Settings that bite

Do these at home. None of them needs doing twice, but a big system update can put some of them back.

[[TABLE:bites|Settings that bite]]

| id | Setting | What it does to a set | Where to change it | Source |
|---|---|---|---|---|
| sb-mac-acc | Mac: Allow accessories to connect | Asks before a controller or stick can connect. Does it with the lid open and the Mac unlocked | System Settings, Privacy & Security, Accessories. "Automatically allow when unlocked" is the easy one for a gig | apple-usbacc |
| sb-mac-lpm | Mac: Low Power Mode | Slows the machine to save power | System Settings, Battery | apple-lpm |
| sb-mac-sleep | Mac: sleep on the power adapter | Screen goes off, then the Mac sleeps | System Settings, Battery, Options. Turn on "Prevent automatic sleeping on power adapter when the display is off" | apple-spot |
| sb-mac-hdd | Mac: Put hard disks to sleep | A drive with the music on it goes to sleep | Same place. Turn it off | apple-spot vdj-cpu |
| sb-mac-gpu | Mac: Automatic graphics switching, on models that have it | Blurry waveforms, then a crash or a dropout, in Traktor Pro 4 | System Settings, Battery, Options. Turn it off | ni-gpu apple-batt |
| sb-mac-upd | Mac: automatic updates | Downloads and installs on its own when the power is in | System Settings, General, Software Update. The button next to Automatic Updates | apple-updates |
| sb-mac-focus | Mac: notifications | Pings go out of the PA if the Mac's own sound does | System Settings, Focus. Set one that turns on when the DJ app opens | apple-focus |
| sb-mac-corner | Mac: hot corners | A quick move into a corner opens something over the app. The bottom right one opens a Quick Note unless you change it | System Settings, Desktop & Dock, Hot Corners. Set them to nothing | apple-stage |
| sb-win-usb | Windows: USB selective suspend | Turns a USB port off to save power. The controller drops out | Edit power plan, Advanced, USB settings. Disable | motu-win ms-sleepusb |
| sb-win-hub | Windows: USB Root Hub power saving | Same | Device Manager, each USB Root Hub, Power Management. Untick "Allow the computer to turn off this device" | motu-win |
| sb-win-fast | Windows: fast startup | MOTU says to turn it off when USB audio breaks up | Control Panel, Power Options, Choose what the power buttons do | motu-win |
| sb-win-power | Windows: power mode | On Best power efficiency it runs slower | Settings, System, Power & battery. Best performance | ms-power ni-win |
| sb-win-upd | Windows: updates | Restarts by itself to finish one | Settings, Windows Update, Pause updates. Pick a date after the gig | ms-pause |
| sb-win-dnd | Windows: notifications | Pop-ups and pings | Settings, System, Notifications. Turn on Do not disturb | ms-dnd |
| sb-win-default | Windows: default speaker | Windows grabs the controller for system sounds and the DJ app cannot have it | Control Panel, Sound. Make the laptop's own speakers the default | vdj-winerr |
| sb-win-excl | Windows: exclusive mode | One app takes the sound card and others go quiet. It helps on some machines and hurts on others | Control Panel, Sound, the device, Properties, Advanced. Try it both ways | djay-drop motu-win |
| sb-ios-lpm | iPhone and iPad: Low Power Mode | Slows djay down | Settings, Battery | djay-drop |
| sb-sync | Dropbox, OneDrive, iCloud Drive | Upload in the middle of a set and break up the audio | Pause each one before you play | djay-drop |

## Before a new laptop plays a room

Play a whole set on it at home, on the same cable, with the same controller. Then update nothing until after the gig. The makers' own pages say much the same: Native Instruments asks you to check every other maker's gear before you move to a new macOS,[^ni-compat] and Serato's page said its hardware partners were still testing macOS 27 after the app itself was ready.[^serato-compat]
