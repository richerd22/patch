## The DJ app is doing something odd

The cable is fine and the app is open, but it does the wrong thing. If the app crashed or froze, go to [it crashed](/crashed/). If it cannot see the gear, go to [the laptop will not connect](/laptop-wont-connect/). While a track plays, load the next one from what works and fix the rest later.

[[TABLE:sw2-missing|Tracks missing, gray, red or marked]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| sw2-rb-miss | rekordbox shows [!] next to a track and will not play it | The file was moved, renamed or deleted, or its drive is out | Plug the drive in | File, Display All Missing Files, then Auto Relocate or Relocate | sw2-rb-man |
| sw2-se-miss | Serato tracks turn red | Serato cannot find the file | Plug the drive in | Older Serato DJ Pro manual, Files panel. Drag the right folder onto Relocate Lost Files | sw2-serato-g4m |
| sw2-tr-miss | Traktor says a track could not be played, and a yellow mark appears | Missing file, damaged file, or a format it does not read | Load another track | Right-click it, Relocate, pick the file or its folder | sw2-n453 |
| sw2-en-miss | Engine DJ tracks are red | The path to the file is lost | Plug the drive in | Right-click, Relocate Missing File | sw2-a856265 |
| sw2-en-auto | Engine DJ auto relocate skips some tracks | It found more than one copy of the file | Right-click, Relocate Missing File, and pick one | On a Mac, capitals in the file name must match | sw2-a828907 |
| sw2-en-dropbox | Engine DJ cannot load tracks kept in a paid Dropbox account | The files are online only | Make the Engine Library folder available offline in Dropbox | - | sw2-a836210 |
| sw2-dj-miss | djay Pro for Mac tracks are gray. "Could not load track" or "Track not available" | The file moved, or its drive is out | Plug the drive in | Library, Relink Missing Files in My Collection | sw2-dy-relink2 |
| sw2-mx-miss | Mixxx tracks are missing after you moved a folder | It has not looked again | Library, Rescan Library | The Missing Tracks view keeps their cues and grids | sw2-mx-lib |
| sw2-dc-miss | DJUCED tracks will not load after folders were moved | Paths are out of date | Add the track again from its new folder | Later, gear next to All Songs, Check Library. Remove Missing deletes the dead entries | sw2-djuced-dup |
| sw2-dc-none | DJUCED loads no files at all on Windows | Windows Media Player, and its codecs, are switched off | Use another laptop or app | Windows Features, Media Features, tick Windows Media Player | sw2-dc-noload |
| sw2-m4a | M4A tracks play at the wrong level on Windows 11 | A Windows codec problem | Play another format | Install Windows updates. Fixed for Traktor Pro 3 in March 2024 | sw2-n403 sw2-dc-m4a |
| sw2-prepare | Serato Prepare panel is empty | Closing Serato clears it, and played tracks leave it. From an older Serato DJ Pro manual | Load from your crates | Put the list in a crate next time | sw2-serato-g4m |
| sw2-history | Traktor History is empty after a restart | It is cleared each time Traktor closes | Explorer, Archive holds the old ones | - | sw2-n487 |

[[TABLE:sw2-search|The library looks empty]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| sw2-searchtext | Most of the tracks vanished from the list | Text is still in the search box | Clear the box | Engine DJ, the X. Serato, the X in an older manual | sw2-rb-man sw2-serato-g4m sw2-engine-man |
| sw2-rbfilter | rekordbox list is short and the search box is empty | Track filter is on | Untick the filter's boxes | RST clears the My Tag ones | sw2-rb-man |
| sw2-rbmaster | rekordbox list changes by itself as you mix | The filter follows the tempo or key of the master deck | Turn off MASTER DECK or MASTER PLAYER in the filter | - | sw2-rb-man |
| sw2-vdjtype | VirtualDJ list jumps to nothing when you press a key | Every letter and number types into the search | Delete the text | Hold ALT with the key for deck controls | sw2-vdj-keys |
| sw2-hidden | Mixxx track is not in the library but the file is there | It was hidden | Look in Hidden Tracks | - | sw2-mx-lib |

[[TABLE:sw2-grid|Tempo, beatgrid, sync, key]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| sw2-double | Tempo reads double or half | The app counted it wrong | Press halve or double in the grid tools. Keys are in the table below | Set a narrower BPM range before you analyze | sw2-rb-man sw2-n523 sw2-engine-man |
| sw2-gridlock | Grid tools are gray or do nothing | The track is locked | Turn the lock off for that track | Engine DJ, Beat Grid Lock. Traktor and rekordbox, Analysis Lock | sw2-engine-man sw2-n524 sw2-rb-man |
| sw2-livedrum | Grid is right at the start and wrong later | The tempo moves. A live drummer, a tape, vinyl | Mix it by ear | Later, analyze it again in Dynamic mode. rekordbox and DJUCED have one | sw2-rb-man sw2-dc-grid |
| sw2-syncmaster | Sync pulled the wrong deck | The other deck is the master | Press MASTER on the deck the room hears | rekordbox moves the master by itself when that deck is changed | sw2-rb-man |
| sw2-tr-tempo | Traktor tempo fader does nothing | That deck is synced, and follows the master | Turn SYNC off on that deck | - | sw2-tp4 |
| sw2-bothmove | Both decks change speed when you move one slider | They are synced, or the app ties them together. Mixxx, VirtualDJ and an older Serato manual | Turn sync off on the deck you want to move | VirtualDJ, turn off autoPitchLock in the options | sw2-serato-g4m sw2-mx-dj sw2-vdj-man |
| sw2-syncoff | rekordbox sync drops out when you set a tiny loop | Loops shorter than one beat turn it off | Leave the loop, press BEAT SYNC again | - | sw2-rb-man |
| sw2-synclost | Engine DJ lets go of sync on a new track | You played it before analysis was done | Wait for the analysis, then press SYNC | - | sw2-a810690 |
| sw2-nosyncbtn | Serato has no Sync button | Sync is set to off | Setup, DJ Preferences, Sync Mode, in an older Serato DJ Pro manual | - | sw2-serato-g4m |
| sw2-snap | Cues land off from where you pressed. rekordbox, or Serato in an older manual | Quantize moved them to a beat | Turn quantize off for that press | Fix the grid, then turn it on again | sw2-rb-man sw2-serato-g4m |
| sw2-chipmunk | Voices go high or low when you change the speed | Key lock is off | Turn it on. rekordbox, MT. djay Pro for Mac, the note icon. Mixxx, Keylock | - | sw2-rb-man sw2-dy-key sw2-mx-ui |
| sw2-keylater | Song is in the wrong key | Somebody shifted it | rekordbox, double-click the key to reset | Mixxx, right-click MATCH | sw2-rb-man sw2-mx-ui |

[[TABLE:sw2-decks|Decks, loops and mixer in the app]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| sw2-undo | Wrong track loaded over the playing one | - | rekordbox, Ctrl + Z in PERFORMANCE mode. Serato, Ctrl + Z on its 2014 key list | Mixxx, double-click Eject | sw2-serato-keys sw2-rb-keys sw2-mx-ui |
| sw2-noloadplay | App will not load onto a playing deck | Load lock is on | Stop that deck first | rekordbox, Eject/Load Lock. Traktor, Loading only into stopped Deck. VirtualDJ, loadSecurity | sw2-rb-man sw2-tp4 sw2-vdj-man |
| sw2-jumpback | Track jumps ahead after a scratch or loop | Slip is on | rekordbox, SLIP in the JOG panel. Serato, Slip Mode, in an older manual | - | sw2-rb-man sw2-serato-g4m |
| sw2-xf-off | Crossfader does nothing in Serato or VirtualDJ | It is disabled in the settings | Mix on the channel faders | VirtualDJ, crossfaderDisable. Serato, Setup, Mixer, Disable, in an older manual | sw2-serato-g4m sw2-vdj-man |
| sw2-xf-rev | Crossfader works backward in Serato or VirtualDJ | Reverse is on | VirtualDJ, turn off crossfaderHamster | Serato, Setup, Mixer, Reverse, in an older manual | sw2-serato-g4m sw2-vdj-man |
| sw2-xf-curve | Crossfader cuts too sharply or too softly | Curve setting | Traktor, Preferences, Mixer, between Smooth and Sharp | rekordbox, Preferences, Controller, Mixer | sw2-tp4 sw2-rb-man |
| sw2-gain | One track is much louder or quieter than the rest. rekordbox, Traktor or VirtualDJ | Auto gain may be off | Set it by ear with the gain knob | Turn auto gain on before the next set | sw2-rb-man sw2-n529 sw2-vdj-man |
| sw2-trgain | Traktor gain knob shows a number you did not set | It shows Autogain, not your gain. Orange is Autogain | Click the button next to the knob | Both are added together | sw2-n529 |
| sw2-limred | Limiter light in the app stays red | Too much level | Turn the channel gains down | Leave the limiter on | sw2-vdj-man sw2-tp4 sw2-dc-lim |
| sw2-fxsilent | Traktor effect is on and you hear nothing | The effect unit is not assigned to the deck | Press the FX assign button on that channel | No such button on screen means the layout hides it | sw2-n511 |
| sw2-sandbox | VirtualDJ. You hear the mix, the room hears something else | Sandbox mode | Turn SANDBOX off at the top | - | sw2-vdj-man |
| sw2-shopdemo | VirtualDJ cannot be closed and settings reset every 5 minutes | Shop Demo Mode is on | Turn off shopDemoMode in the options | - | sw2-vdj-man |
| sw2-timecode | Traktor deck has no turntable buttons | The deck is not in Scratch Control | Click the deck letter, choose Scratch Control | - | sw2-n526 |
| sw2-safety | Serato turntable or player dies mid-track | Needle, cable or signal | Older Serato DJ Pro manual, switch that deck to INT. F3 left, F8 right | Fix the needle, then back to REL. F2 or F7 | sw2-serato-g4m |

[[TABLE:sw2-screen|Screen, keys and mapping]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| sw2-layout | Decks, mixer or waveforms vanished | A different layout | rekordbox, View menu. Traktor, the layout menu at the top | Mixxx, Skin Settings buttons. VirtualDJ, the layout menu | sw2-rb-man sw2-tp4 sw2-mx-ui sw2-vdj-man |
| sw2-space | Whole screen turned into the track list. rekordbox or Mixxx | Space was hit | Press Space again | - | sw2-rb-keys sw2-mx-kb |
| sw2-keysdead | Keyboard shortcuts do nothing | Caps Lock, or the wrong mode | djay on Windows, turn Caps Lock off. rekordbox, use PERFORMANCE mode | Serato, Playback Keys Use Shift is on, in an older manual | sw2-dy-kbwin sw2-serato-g4m sw2-rb-keys |
| sw2-hidename | VirtualDJ hides the title and artist | hideSongInfo is on | Turn it off in the options | - | sw2-vdj-man |
| sw2-map | Buttons on the controller do the wrong thing | Changed or wrong mapping | VirtualDJ, Settings, Controllers, Factory default | DJUCED, Settings, Mapping, pick the one you want, restart | sw2-vdj-man sw2-dc-map |
| sw2-trsettings | Traktor lost its look, mappings or audio setup | Settings were changed or reset | Preferences, Import, in the Traktor Pro 2 guide | Pick a file from the Backup, Settings folder | sw2-n522 |
| sw2-djuced-offline | DJUCED mixing features are limited | No controller connected. The controller is the key | Connect the controller, then start DJUCED | - | sw2-dc-unlock |

[[TABLE:sw2-library|The whole library is gone or damaged]]

Do not rebuild a library in the middle of a set. Play from files, a stick or a second laptop, and restore afterward. Copy the damaged one before you change anything.

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| sw2-rb-restore | rekordbox library is empty or wrong | Damage, or a new computer | Play from an exported stick tonight | File, Library, Restore Library, if you made a backup. It replaces the present library | sw2-rb-man |
| sw2-tr-restore | Traktor collection or playlists are gone | A new version, or an overwritten collection | Right-click Track Collection, Import another Collection | Use the newest file in Backup, Collection. Traktor saves one each time it closes | sw2-n494 |
| sw2-tr-root | Traktor "Could not initialize Traktor with root directory" | Its folder is on a drive that is not plugged in | Plug in the drive before you press OK | OK makes a new empty setup. Then choose the old folder as shown in the details | sw2-n521 |
| sw2-vdj-restore | VirtualDJ library or settings are wrong | Damaged or changed database | Browser Options, Database, Restore Database Backup | Tick only what you want back | sw2-vdj-man |
| sw2-en-restore | Engine DJ library is empty or corrupt | Damaged database. Force ejecting a drive is one cause | Preferences, Library, System, Restore. It overwrites the current library | Copy the files from the Engine Library Backup folder back | sw2-a815206 sw2-engine-man |
| sw2-en-drive | Engine DJ says the library on the stick is corrupt | The stick was pulled without ejecting, or written by another tool | Use another stick tonight | Later, sync it again from the computer. See the details | sw2-a815206 |
| sw2-en-playlist | Playlists vanished from an Engine DJ stick | They were unticked in Sync Manager. That removes them | Load from another list | Tick them and sync again | sw2-a812570 |
| sw2-en-music | Engine DJ "Your Music folder can't be accessed" on Windows | Windows Controlled Folder Access, or a folder it cannot write to | Use another laptop or a stick | Have the laptop's owner give Engine DJ access to the Music folder | sw2-a797869 |
| sw2-dj-db | djay "Error reading djay Media Library database" or "Version mismatch" | Damaged, or opened by a different version | Continue. It starts empty and keeps the old one | Put back a daily backup. See the details | sw2-djay-db |
| sw2-dc-db | DJUCED library misbehaves | Damaged audio files in its database | Play from folders tonight | Settings, About, Delete Audio Database. All playlists go | sw2-djuced-reset |
| sw2-dc-unsaved | DJUCED on Windows forgets grids and cues | Antivirus, account rights, or a read-only drive | Copy the tracks to the laptop | Let DJUCED through the antivirus | sw2-dc-ana |

[[TABLE:sw2-stream|Streaming and offline tracks]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| sw2-wifi | Streaming tracks load slowly or break up in Traktor | The Wi-Fi comes and goes | Turn Wi-Fi off and play offline tracks | A loaded track is stored in full and keeps playing | sw2-tp4 |
| sw2-rb-noexport | rekordbox streaming tracks cannot go to a stick, a sampler or EXPORT mode | Not allowed for streaming | Buy the file | - | sw2-rb-stream |
| sw2-beatport | Beatport in Traktor crashes, fails or loads nothing | Connection, account or the app's stored data | Play your own files | Later, clear its folder. See the details | sw2-n393 |
| sw2-tidal-dl | Engine DJ player says "Track Download Failed. Please sign in to TIDAL" | The maker gives no cause. A fresh login fixes it | OK, gear icon, LOG OUT, YES | Source, TIDAL, then type the 5-digit code at link.tidal.com | sw2-a820403 |
| sw2-tidal-login | Engine DJ player says TIDAL Login Failed after you changed the plan | It holds the old plan | Disconnect TIDAL in your Engine DJ profile on the web | Connect it again there | sw2-a854091 |
| sw2-tidal-gray | Downloaded TIDAL tracks are gray on an Engine DJ player | They were not checked online in time | Connect to the internet | Do it within 30 days or they are deleted | sw2-a885642 |
| sw2-tidal-plan | TIDAL does not work in djay or DJUCED | Wrong plan | It needs an Individual plan with the DJ Extension | - | sw2-dy-serv sw2-dc-tidal |
| sw2-streamwave | Streaming waveform does not match the sound. Engine DJ player | Its stored analysis does not fit your quality setting | Mix by ear | Quick Source menu, three dots by the service, Re-analyze streaming track on deck | sw2-a885643 |

[[TABLE:sw2-rec|Recording and stems]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| sw2-norec | Record is gray or refused. djay, rekordbox or DJUCED | A streaming track is loaded | Load only your own files | - | sw2-dy-record sw2-rb-stream sw2-dc-tidal |
| sw2-rb-rec | rekordbox will not record the mix | Your plan or gear does not allow it, or it is in EXPORT mode | Switch to PERFORMANCE mode with the controller connected | EXPORT mode records only an outside input | sw2-rb-man |
| sw2-tr-recsil | Traktor recording is silent | The recorder listens to the wrong source | Preferences, Mix Recorder, Source, Internal | That is for mixing inside Traktor. With an outside mixer use External | sw2-n501 sw2-tp4 |
| sw2-dc-recgone | DJUCED on Windows recorded and there is no file | Antivirus blocked it | Look in Music, DJUCED, Records, Mix | Let DJUCED through the antivirus | sw2-dc-rec |
| sw2-analyzing | Traktor skips while you play | It is analyzing tracks | Stop the analysis | Analyze before the gig | sw2-n506 |
| sw2-stemslow | Stems take a long time in Traktor | It makes a stem file first. That takes one to two thirds of the track's length | Do it before the set | Right-click the status bar to cancel | sw2-tp4 |
| sw2-rbstems | Stems take a long time in rekordbox 7.3 | It is set to favor sound quality | Preferences, STEMS Analysis Process, Prioritize speed | Do it before the set | sw2-rb-730 |
| sw2-enstems | Stems do nothing on an Engine DJ player | No license, or the track was not rendered | Play without them | Render in Engine DJ 4.2 or later on a computer. Only the PRIME 4+ has the license free | sw2-a862792 |

## Which app plays which service

[[TABLE:nd-apps|Streaming services by app, as of December 2026]]

| id | App or player | Services its maker lists | Offline tracks | Recording a mix | Source |
|---|---|---|---|---|---|
| nd-as-rb | rekordbox 7 on a computer | Apple Music, Beatport, SoundCloud, Spotify, TIDAL. No Spotify or SoundCloud in EXPORT mode | Beatport, SoundCloud DJ and TIDAL. Not Apple Music or Spotify | No | nd-rb-st7 |
| nd-as-se | Serato DJ Pro | Apple Music, Beatport, SoundCloud, Spotify, TIDAL | Beatport Professional, up to 1,000 tracks | No | nd-se-stream |
| nd-as-dy | djay | Apple Music, Beatport, SoundCloud, Spotify, TIDAL | Beatport Professional or Professional+, up to 1,000 tracks | No | sw2-dy-serv |
| nd-as-tr | Traktor Pro 4 | Beatport. The manual also lists Beatsource, now part of Beatport | Up to 1,000 tracks, set by your plan | No | sw2-tp4 nd-rb-st7 |
| nd-as-dc | DJUCED | Beatport, SoundCloud, TIDAL | Beatport Professional. TIDAL as a beta | No | sw2-dc-beatport sw2-dc-tidal sw2-dc-sc |
| nd-as-vdj | VirtualDJ | Spotify, SoundCloud, Beatport, TIDAL | It can store online tracks in its cache. Beatport needs the Pro plan for that. Not Spotify | Not checked | nd-sp-dj sw2-vdj-man |
| nd-as-en | Engine OS players | Beatport, SoundCloud, TIDAL. Apple Music and Amazon Music on some models | TIDAL only | Not checked | nd-en-stream sw2-a885642 |
| nd-as-3000x | CDJ-3000X | Beatport, TIDAL | Beatport: no. TIDAL: not checked | - | cdj3x nd-bp-st |
| nd-as-az | XDJ-AZ | Beatport | No | Not checked | xdjaz nd-bp-st |

The plan matters as much as the app. In djay and Serato, Spotify needs Premium and TIDAL needs its DJ extension.[^sw2-dy-serv][^nd-se-stream] Spotify also says its music in DJ software is for personal use, and does not allow mixes in clubs, events or livestreams.[^nd-sp-dj]

[[TABLE:nd-streaming|Sign-in, plans and tracks that will not load]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| nd-sm-two | Spotify stops in rekordbox when something plays on your phone | One account plays on one device at a time | Stop Spotify on the phone | Beatport works the same way | nd-rb-st7 |
| nd-sm-offapp | You downloaded songs in Spotify, TIDAL or Apple Music and djay will not play them offline | Downloads in the service's own app do not carry over | Get the laptop online | Play your own files. Beatport has its own offline store in djay | sw2-dy-serv |
| nd-sm-bsource | Beatsource is gone from the app or the player | It moved into Beatport | Choose Beatport and sign in | Moving the account cannot be undone. Download what you bought first | sw2-a878066 nd-rb-st7 |
| nd-sm-logout | rekordbox wants every streaming login again | An update can sign you out | Log in again while you have internet | - | nd-rb-st7 |
| nd-sm-export | No Spotify or SoundCloud in rekordbox | You are in EXPORT mode | Switch to PERFORMANCE mode | - | nd-rb-st7 |
| nd-sm-missing | A song is in the streaming app and not in the DJ app | Its owner does not allow use in other apps | Play a different track. No setting brings it back | - | nd-rb-st7 nd-se-stream |
| nd-sm-explicit | Apple Music songs marked E will not play | A content restriction | rekordbox: Preferences, Advanced, Others, Apple Music, Explicit | Engine OS players: change the restriction in your Apple Music account | nd-rb-st7 sw2-a874312 |
| nd-sm-shift | Cues and grids on streaming tracks moved | The streaming audio quality was changed | In rekordbox, analyze the tracks again and set the cues again | Spotify: remove it from rekordbox first, then load it again | nd-rb-st7 |
| nd-sm-stems | Stems do nothing on a streaming track | rekordbox and djay do not allow them on Apple Music or Spotify | Use your own file | TIDAL, SoundCloud and Beatport tracks work in djay | nd-rb-st7 sw2-dy-serv |
| nd-sm-tidwin | TIDAL login page is broken when rekordbox opens it | TIDAL does not support that browser | Make a browser TIDAL supports the default | - | nd-rb-st7 |
| nd-sm-sclogin | SoundCloud will not log in from rekordbox | Version 7.0.6 and older no longer can | Update rekordbox | Grids and cues on SoundCloud tracks may need doing again | nd-rb-st7 |
| nd-sm-expire | Offline SoundCloud or TIDAL tracks are gone or will not play in rekordbox | The 30 days ran out | Go online and store them again | Log in near the end of the 30 days to renew them | nd-rb-st7 |
| nd-sm-bplock | Beatport has no offline option | Your plan, or the player | Offline storage needs Professional or Professional+ | It does not work on Engine OS, CDJ-3000, CDJ-3000X, OPUS-QUAD, OMNIS-DUO or XDJ-AZ | nd-bp-st |
| nd-sm-scplus | SoundCloud Go+ will not link to an Engine OS player | It was bought in the App Store | Cancel it there and buy it at soundcloud.com | Then Source, SoundCloud, and type the pairing code on the web | sw2-a842779 |
| nd-sm-amengine | Apple Music is not in the Source menu of an Engine OS player | Not linked, not updated, or not that model | Link it at your Engine DJ profile on the web, Connected Services | Log in to the profile on the player, under About/Update | nd-en-amstart nd-en-amhw |
| nd-sm-3000x | CDJ-3000X has no Beatport or TIDAL to log in to | You must be in CloudDirectPlay first | Log in to rekordbox CloudDirectPlay | SOURCE, then LOG IN for Beatport. TIDAL comes with the first login | cdj3x |

## Keys and menu places that matter mid-set

These are the makers' default keys. Somebody may have changed them. On a Mac read Cmd for Ctrl and Option for Alt unless the cell says otherwise. The Serato keys come from a 2014 page, so test them first.[^sw2-serato-keys] The rekordbox keys are for PERFORMANCE mode, Performance 1 set.[^sw2-rb-keys]

[[TABLE:sw2-keys|Default keyboard shortcuts]]

| id | App | Play left / right | Load left / right | Sync left / right | Find a track | Undo a wrong load | Source |
|---|---|---|---|---|---|---|---|
| sw2-k-rb | rekordbox | Z / N | Shift + Left / Right | Q / Y | Alt + F. Mac, Control + F | Ctrl + Z | sw2-rb-keys |
| sw2-k-se | Serato DJ, 2014 list | W / S | Shift + Left / Right | - | Ctrl + F | Ctrl + Z | sw2-serato-keys |
| sw2-k-vdj | VirtualDJ | Alt + 1 / 7 | Ctrl + Left / Right | Alt + Q / U | Just type | - | sw2-vdj-keys |
| sw2-k-dj | djay on Windows | 1 / 0 | Ctrl + Left / Right | 2 / 9 | Ctrl + F | - | sw2-dy-kbwin |
| sw2-k-mx | Mixxx | D / L | Shift + Left / Right | 1 / 6 | Ctrl + F | Double-click Eject | sw2-mx-kb sw2-mx-ui |
| sw2-k-en | Engine DJ | Space / Ctrl + Space. Mac, Option + Space | Ctrl + 1 / 2 | - | Ctrl + F | - | sw2-engine-man |

[[TABLE:sw2-places|Where things are in each app]]

| id | App | Find missing tracks | Backup or restore | Halve or double the tempo | Source |
|---|---|---|---|---|---|
| sw2-p-rb | rekordbox | File, Display All Missing Files | File, Library | GRID panel | sw2-rb-man |
| sw2-p-se | Serato DJ Pro, older manual | Files panel, Relocate Lost Files | It offers a backup when you quit. Folder Serato_Backup | Edit the BPM, then Alt + Up or Down | sw2-serato-g4m |
| sw2-p-tr | Traktor | Right-click Track Collection, Check Consistency | Right-click Track Collection, Import another Collection | GRID panel, /2 and x2 | sw2-tp4 sw2-n494 |
| sw2-p-vdj | VirtualDJ | Browser Options, Database. It can only remove them | Browser Options, Database | See its manual | sw2-vdj-man |
| sw2-p-en | Engine DJ | Right-click, Auto Relocate All | Preferences, Library, System | Grid edit, /2 and X2 | sw2-a836209 sw2-engine-man |
| sw2-p-dj | djay Pro for Mac | Library, Relink Missing Files in My Collection | Music folder, djay, Backups | See its manual | sw2-dy-relink2 sw2-djay-db |
| sw2-p-dc | DJUCED | Gear next to All Songs, Check Library | Settings, About. Delete saves the old one as DJUCED.back | See its manual | sw2-djuced-dup sw2-djuced-reset |
| sw2-p-mx | Mixxx | Library, Rescan Library | See its manual | See its manual | sw2-mx-lib |
