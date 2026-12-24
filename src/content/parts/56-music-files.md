## Music files and libraries

One track fails, or the whole library does. If the stick itself is not seen, go to [USB not reading](/usb-not-reading/). Fixes that belong to one program are also in [DJ software](/dj-software/).

[[TREE:lib-oneway|A track will not load on this deck]]

| id | Ask | Yes | No | Source |
|---|---|---|---|---|
| lib-o1 | Do other tracks on the same stick load? | > lib-o2 | The stick is the problem, not the track. Go to [USB not reading](/usb-not-reading/) | cdj3k-man |
| lib-o2 | Does the same track load on another deck? | > lib-o3 | > lib-o4 | mdl-2000n2 |
| lib-o3 | Is the file FLAC, ALAC, or 88.2 or 96 kHz? | The first deck may not play that format. Check [the deck table](/music-files/#lib-decks). Play it on the deck that can | The file may be marked or damaged in a way only some decks refuse. See [the row on Bandcamp WAV files](/music-files/#lib-wavext) | mdl-c900n mdl-xz lib-wavgo |
| lib-o4 | Is the file size zero, or far smaller than tracks of the same length? | The download or copy did not finish. Get the file again | > lib-o5 | lib-lx-broken lib-bc-trouble |
| lib-o5 | Does it play in a normal music player on a computer? | Convert it to 16-bit WAV or AIFF at 44.1 kHz and export it again | Treat it as damaged. Download it again | mdl-c850 lib-lx-broken |

[[TABLE:lib-noload|A track will not load]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| lib-flac-old | FLAC plays on the new deck and not on the older one | Older decks do not list FLAC. The CDJ-900NXS, CDJ-850, XDJ-700, XDJ-RX2 and XDJ-RR do not | Play it on the deck that can | Later, convert it to AIFF or WAV and export again | mdl-c900n mdl-c850 mdl-xdj7 mdl-rx2 lib-x-ug-xdj-rr |
| lib-alac-rx3 | Apple Lossless (ALAC) will not play on an XDJ-RX3 or XDJ-XZ | Their format lists have FLAC but not Apple Lossless | Play another version | Convert to AIFF, WAV or FLAC. All are lossless | xdjrx3 mdl-xz |
| lib-hires | A 96 kHz or 88.2 kHz file is refused | Many decks stop at 48 kHz. The XDJ-RX3, XDJ-XZ, XDJ-1000MK2, OMNIS-DUO and XDJ-AN do | Use a CDJ-2000NXS2, CDJ-3000, CDJ-3000X, XDJ-AZ or OPUS-QUAD if there is one | Make a 44.1 or 48 kHz copy for club sticks | xdjrx3 mdl-xz xdj1000 omnis xdjan-man mdl-2000n2 cdj3k-man cdj3x xdjaz opus2 |
| lib-float | A WAV you exported yourself will not play on the deck | It may be 32-bit float. Many players cannot play that | Export it again as 16 or 24-bit | The Pioneer DJ decks in the table list only 16 and 24-bit | lib-aud-clip cdj3k-man |
| lib-wavext | Bandcamp WAV gives "unsupported file type" on an older Pioneer deck | The author of a repair tool says some WAV files carry an extended flag that old decks refuse | Download it as AIFF or MP3 | Convert the WAV to AIFF. The sound data stays the same | lib-wavgo lib-bc-fmt lib-ddt-fmt |
| lib-drmitunes | Old iTunes Store purchase will not play, .m4p | It is copy protected. The apps cannot open it | Play another copy | Apple lets you download bought songs again. Its page does not say whether the new copy is unprotected | sw2-mx-lib sw2-tp4 lib-ap-remac |
| lib-streamfile | A track from a streaming app will not go on the stick | It is a licensed stream or a locked file, not a file you own | Buy the track | Amazon says Prime and Unlimited titles cannot be copied or played in another app | lib-am2 trv-xf-cdj |
| lib-notmp3 | The file ends in .mp3 and will not play anywhere | It may not be an MP3. Changing the ending does not convert a file | Play another copy | Serato reports this kind of file as completely invalid. Download or export it again | lib-ext sw2-serato-g4m |
| lib-zero | File is there, size is 0 bytes, nothing plays | The copy or download never finished | Copy or download it again | Lexicon's broken track scan lists 0-byte files | lib-lx-broken |
| lib-cloudonly | Tracks will not load with no internet. They have a blue cloud icon in Windows | OneDrive keeps them online only | Get online and open the file. It downloads then | Before the gig, right-click the music folder and pick Always keep on this device | lib-ms-ondemand |
| lib-iclouddl | Mac music files have a cloud icon and will not open | They are in iCloud and not on the Mac | Select the file and click Download Now | Set the folder to Keep Downloaded | lib-ap-icloud |
| lib-wmaogg | WMA or Ogg file will not load | VirtualDJ plays both. Traktor plays Ogg and not WMA. No Pioneer DJ deck below lists either | Convert it to MP3 or AIFF | Get a better copy. Turning one lossy file into another loses quality | sw2-vdj-man sw2-tp4 lib-ddt-fmt |
| lib-seratohi | 88.2 or 96 kHz file is refused in Serato | An older Serato DJ Pro manual says files over 48 kHz are not supported | Make a 44.1 or 48 kHz copy | Check the notes for your version | sw2-serato-g4m |
| lib-2gb | A very long WAV or recording will not load in Serato | Files of 2 GB or more are not supported in the older Serato DJ Pro manual | Split it, or export it as MP3 or FLAC | WAV and AIFF themselves stop at 4 GB | sw2-serato-g4m lib-aud-clip |
| lib-bigfat | A file over 4 GB will not copy to the stick | FAT32 cannot hold a file of 4 GB or more | Split the file, or use an exFAT stick | Check that the decks read exFAT. See [the formats table](/usb-not-reading/#usb-formats) | lib-ms-fat |
| lib-longpath | rekordbox on a Mac: some tracks will not play over PRO DJ LINK | The path to the file is longer than 256 characters. This is from the help for an older rekordbox | Play it from an exported stick | Move the file to a folder nearer the top of the drive, then relocate it | rb-faq5 |
| lib-longname | "File name too long" when you copy or unzip in Windows | Windows limits a full path to 260 characters in many programs | Unzip to a short folder such as C:\temp | Shorten the folder names | lib-ms-path lib-bc-trouble |
| lib-badchars | Files copy from a Mac but not to Windows or the stick | Windows does not allow some characters in a name, such as a colon, question mark, asterisk or quotation mark | Rename the file | Also take out a space or period at the end of the name | lib-ms-names |

[[TABLE:lib-clicks|Clicks, gaps, or it stops halfway]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| lib-stophalf | Track stops partway through, always at the same place | The file is damaged or part of it is missing. FLAC can do this | Mix out before that point | Download it again. Lexicon's corrupt track scan finds these | lib-lx-broken |
| lib-clicksame | Clicks at the same spot every time, on every deck | Damaged parts in the MP3. Serato plays them as silence, which sounds like a glitch | Play another copy | Get the file again | sw2-serato-g4m |
| lib-secorrupt | Serato shows a corrupt file icon | Serato found damage in the file | Hold the mouse over the icon. The message shows in the bar at the bottom of the library | Get a new copy or encode it again. If you cannot, take it out of the library | sw2-serato-g4m |
| lib-hdsleep | VirtualDJ freezes for a moment when you load from an external drive | The drive went to sleep | Load the next track early | If the delay is new, back up the drive now. It may be failing. If it always takes more than a few seconds, the drive may be old and slow | lib-vdj-delay |
| lib-zipbad | Bandcamp zip says it is empty, asks for a password, or tracks are missing | The download is incomplete | Download the album again from the link in your receipt | Use a wired connection, or pick a smaller format | lib-bc-trouble |

[[TABLE:lib-decks|What each deck plays, from its manual]]

| id | Deck | MP3 and AAC | WAV and AIFF | FLAC | Apple Lossless | Highest rate for WAV and AIFF | Source |
|---|---|---|---|---|---|---|---|
| lib-d-3000x | AlphaTheta CDJ-3000X | Yes | 16 and 24-bit | Yes | Yes | 96 kHz | cdj3x |
| lib-d-3000 | Pioneer DJ CDJ-3000 | Yes | 16 and 24-bit | Yes | Yes | 96 kHz | cdj3k-man |
| lib-d-2000n2 | Pioneer DJ CDJ-2000NXS2 | Yes | 16 and 24-bit | Yes, not from disc | Yes, not from disc | 96 kHz, not from disc | mdl-2000n2 |
| lib-d-900n | Pioneer DJ CDJ-900NXS | Yes | 16 and 24-bit | No | No | 48 kHz | mdl-c900n |
| lib-d-850 | Pioneer DJ CDJ-850 | Yes | 16 and 24-bit | No | No | 48 kHz | mdl-c850 |
| lib-d-1000m2 | Pioneer DJ XDJ-1000MK2 | Yes | 16 and 24-bit | Yes | Yes | 48 kHz | xdj1000 |
| lib-d-700 | Pioneer DJ XDJ-700 | Yes | 16 and 24-bit | No | No | 48 kHz | mdl-xdj7 |
| lib-d-an | AlphaTheta XDJ-AN | Yes | 16 and 24-bit | Yes | Yes | 48 kHz | xdjan-man |
| lib-d-az | AlphaTheta XDJ-AZ | Yes | 16 and 24-bit | Yes | Yes | 96 kHz | xdjaz |
| lib-d-opus | Pioneer DJ OPUS-QUAD | Yes | 16 and 24-bit | Yes | Yes | 96 kHz | opus2 |
| lib-d-omnis | AlphaTheta OMNIS-DUO | Yes | 16 and 24-bit | Yes | Yes | 48 kHz | omnis |
| lib-d-rx3 | Pioneer DJ XDJ-RX3 | Yes | 16 and 24-bit | Yes | No | 48 kHz | xdjrx3 |
| lib-d-xz | Pioneer DJ XDJ-XZ | Yes | 16 and 24-bit | Yes | No | 48 kHz | mdl-xz |
| lib-d-rx2 | Pioneer DJ XDJ-RX2 | Yes | 16 and 24-bit | No | No | 48 kHz | mdl-rx2 |
| lib-d-rr | Pioneer DJ XDJ-RR | Yes | 16 and 24-bit | No | No | 48 kHz | lib-x-ug-xdj-rr |
| lib-d-denon | Denon DJ SC5000, SC5000M, SC6000 and SC6000M PRIME | Yes, also Ogg | 16 to 32-bit | Yes | Yes | 192 kHz | engine54 |
| lib-d-mix | Numark Mixstream Pro, Pro+ and Pro Go | Yes, also Ogg | 16 to 32-bit | Yes | Yes | 192 kHz | lib-en-mixfmt |

Pioneer DJ warns that some files cannot be played even in a format on the list.[^mdl-2000n2] The safe choice for a deck you have not met is MP3, or 16-bit WAV or AIFF at 44.1 kHz. Every deck above lists those.[^mdl-c850][^lib-x-ug-xdj-rr][^engine54]

[[TABLE:lib-apps|What each program plays, from its maker]]

| id | Program | Plays | Will not play, or limits | Source |
|---|---|---|---|---|
| lib-p-rb | rekordbox 7 | MP3, AAC, WAV, AIFF, Apple Lossless, FLAC. Lossless up to 24-bit, 192 kHz | Copy protected files may not play | sw2-rb-730 |
| lib-p-se | Serato DJ Pro, from an older manual | MP3, Ogg, M4A, FLAC, AIFF, WAV. AAC on Mac. Apple Lossless on Mac and Windows 10 | DRM, over 48 kHz, 2 GB or more, WAV that is not PCM | sw2-serato-g4m |
| lib-p-tr | Traktor Pro 4 | MP3, M4A (AAC), WAV, AIFF, FLAC, Ogg Vorbis | DRM and WMA | sw2-tp4 |
| lib-p-en | Engine DJ | AAC, M4A, MP4, MP3 32 to 320 kbps, Ogg Vorbis, FLAC, Apple Lossless, WAV and AIFF up to 192 kHz | DRM files are not added | sw2-engine-man |
| lib-p-vdj | VirtualDJ | MP3, WAV, WMA, Ogg, M4A, AAC, AIFF, FLAC, MPC, APE and many video types | - | sw2-vdj-man |
| lib-p-mx | Mixxx | FLAC, WAV, AIFF, MP3, Ogg Vorbis, AAC, Opus | DRM files. AAC is off by default on Linux | sw2-mx-lib |

These lists are as of December 2026. We found no current maker's list for djay or for Serato 4 and 5 that we could open.

[[TABLE:lib-convert|Converting and choosing a format]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| lib-uptoflac | You turned an MP3 into WAV or FLAC and it sounds no better | What the MP3 left out cannot come back | Buy or download the lossless version | - | sw2-mx-lib lib-ddt-fmt |
| lib-lossylossy | An AAC turned into MP3 sounds worse | Each trip through a lossy format loses more | Go back to the first file | If a deck refuses the file, make a WAV or AIFF from it. It gets bigger and will not sound better | lib-ddt-fmt |
| lib-lossless | You need WAV files as AIFF or FLAC | All are lossless, so no sound is lost between them | Convert freely | AIFF, FLAC and Apple Lossless keep tags better than WAV | lib-ddt-fmt lib-lx-rb |
| lib-which | You do not know which format to buy for clubs | Decks and programs differ | MP3 at 320 kbps, or AIFF for full quality. Every deck in the table above lists both | FLAC saves room but several club decks refuse it | mdl-c900n lib-x-ug-xdj-rr lib-ddt-fmt |

[[TABLE:lib-tags|Names, tags and cover art]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| lib-wavtags | WAV files show no artist, title or cover | WAV has no official place for cover art, and rekordbox may not show the tags of a WAV file | Search by file name | Convert to AIFF. It is the same size and keeps the tags | lib-lx-rb sw2-rb-730 lib-ddt-fmt |
| lib-amp | Titles show `&amp;` where an & should be | A web code was saved in the tag | It is only the name. Play it | Fix the text. Lexicon has a tool for it, Fix Encoded Characters | lib-lx-enc |
| lib-art800 | Cover art is missing on an XDJ-AZ, OPUS-QUAD, CDJ-2000NXS2, XDJ-RX2 or XDJ-RR | The picture is over 800 x 800 pixels, or not a JPEG | It plays without it | Put in a smaller JPEG and export again | xdjaz opus2 mdl-2000n2 mdl-rx2 lib-x-ug-xdj-rr |
| lib-tagold | You fixed the tags in another app and rekordbox shows the old ones | rekordbox does not read the file again by itself | Right-click the track, Reload Tag. It replaces what you typed in rekordbox | - | sw2-rb-730 |
| lib-tagoldvdj | VirtualDJ shows old tags after you edit files elsewhere | It reads the tags only the first time it sees a file | Right-click the folder, Batch Reload tags | - | lib-vdj-upd |
| lib-tagoldse | Serato shows old tags after you edit files elsewhere | It has not read them again | Files panel, Rescan ID3 Tags | It also turns lost files red, so you find them | sw2-serato-g4m |
| lib-tagoldmx | Mixxx shows old tags | It keeps its own copy | If the file has Serato cues, stop. The next step wipes your cues in Mixxx | Right-click, Metadata, Import From File Tags | sw2-mx-lib |
| lib-dywrite | djay Pro says "Failed to write changes" | It cannot save into that file or folder | Go on. Your edit shows only in djay Pro | Copy the file to a folder you can change | lib-dy-medit |
| lib-goldlock | Serato track has a gold lock and cues will not save | The file or drive is read-only. A Windows NTFS drive on a Mac does this | Play it. Changes last for this session only | Check the file is not set to Read Only. For the drive, see [the drive table](/music-files/#lib-drives) | sw2-serato-g4m |

[[TABLE:lib-loud|Loudness and fake quality]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| lib-louddiff | Bought tracks jump up and down in volume, streams did not | Spotify evens the level while it plays. Your files are as loud as they were made | Set the gain on each track by the meter | Turn on auto gain in the program. See [the auto gain row](/dj-software/#sw2-gain) | lib-sp-loud sw2-rb-730 |
| lib-rbaacvol | The volume suddenly drops while an iTunes track plays in rekordbox | The rekordbox help has reports of this with AAC files bought from iTunes | Play another copy | Convert those tracks to AIFF or WAV | rb-c-trouble-shooting-7 |
| lib-fake | A "320" or lossless file sounds dull | It may have been made from a low-quality file | Play another copy | Look at its spectrum. See [how to check](/music-files/#how-to-check-for-a-fake-file) | lib-tne lib-losselot |
| lib-fakecut | The spectrum stops flat at about 16 kHz for the whole track | A sign of a 128 kbps source | Do not buy from there again. Get the track from a store | - | lib-tne lib-losselot |
| lib-fakenot | The spectrum stops at 18 or 20 kHz. Is it fake? | Not proof. MP3 encoders cut there, and some music was filtered when it was made | Compare it with a bought copy by ear | - | lib-aud-lim lib-losselot |

### How to check for a fake file

Open the track in Audacity, click the track name and pick Spectrogram.[^lib-aud-spec] Time runs left to right and pitch runs upward.[^lib-losselot] A 128 kbps MP3 usually ends near 16 kHz, and 320 kbps near 20 kHz. A real lossless file reaches about 22 kHz.[^lib-losselot] Look for a straight edge that stays at the same height through the whole track.[^lib-losselot] A file's label proves nothing, because a converted file reports its new, higher bit rate.[^lib-tne]

[[TABLE:lib-grid|Tempo, grids, keys and cues]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| lib-dbl-vdj | VirtualDJ shows half or double BPM | It counted half or double | Right-click TAP, then /2 or x2 | Tap TAP 4 times on the beat | lib-vdj-bpm |
| lib-dbl-mx | Mixxx shows half or double BPM | It counted half or double | Right-click the track, Change BPM, 50% or 200% | - | sw2-mx-lib |
| lib-dbl-dy | djay Pro shows half or double BPM | It counted half or double | Click the BPM, Edit BPM, halve or double | Set the Range in Settings, Library, BPM Analysis | lib-dy-bpm |
| lib-live-mx | Mixxx: grid drifts on live drums | Assume constant tempo is on | Mix it by ear | Turn off Assume constant tempo in Beat Detection, then analyze it again | lib-x-sw2-mx-beat |
| lib-live-dy | djay Pro: grid moves around on a steady house track | It chose a dynamic grid | Change that track to a straight grid under Edit BPM | Settings, Library, set Tempo change detection to Off (Straight Only) | lib-dy-grids lib-dy-bpm |
| lib-live-tr | Traktor: grid is right at the start and wrong later | One grid marker means one steady tempo | Mix it by ear | Add more grid markers where the tempo changes | sw2-tp4 |
| lib-smalldrift | Grid fits at first and slips slowly by the end | The BPM is a tiny bit off. Mixxx says 0.02 BPM shows on a long track | Turn sync off and ride the pitch | If it is very close to a whole number, type the whole number | lib-x-sw2-mx-beat |
| lib-26ms | All cues and grids are a hair early or late after moving to another program | Programs read the start of some MP3 files in different ways. One test found a 26 ms shift in 6% of files from Traktor to rekordbox | Turn quantize off for those tracks, or play them by ear | Lexicon scans for this and corrects it when it imports and syncs. It can miss some | lib-kb-conv lib-lx-cue |
| lib-mxcues | rekordbox stick in Mixxx: cues are a few milliseconds off | The two programs decode the file with a different start | Shift all cues. Left click moves 10 ms, right click 1 ms | - | lib-mx-rb |
| lib-encues | Engine DJ: rekordbox grids and cues are slightly off after import | Users on the Engine forum report it. We found no page from the maker | Analyze the track again. For one user that moved the grid but not the cues. It overwrites the grid you have | Lexicon has a scan for it | lib-en-mis |
| lib-enover | Your Serato, Traktor or rekordbox cues do not show in Engine DJ | Cues already made in Engine DJ win over imported ones | Check in Engine DJ that the track had none | For rekordbox, choose memory cues or hot cues when you import | sw2-engine-man |
| lib-keynames | One program says 8A, another says Am | They are the same key in different systems. 8A is A minor | Change the key display to one you know | See the settings in the table below | lib-lx-key lib-mik |

[[TABLE:lib-keys|Where the key display is changed]]

| id | Program | Setting | Shows | Source |
|---|---|---|---|---|
| lib-k-rb | rekordbox | Preferences, View, Display Type, Key display format | Classic, or Alphanumeric such as 1A | sw2-rb-730 |
| lib-k-en | Engine DJ | Preferences, key notation | Sharps, Flats, Open Key, Camelot | sw2-engine-man |
| lib-k-mx | Mixxx | Preferences, Key Detection, Key Notation | The names you choose | lib-mx-key |
| lib-k-lx | Lexicon | Settings, General, Key format | Alphanumeric, Open Key, musical key or your own | lib-lx-key |

On the 8A system, start with the same number and letter, one number up or down, or the other letter with the same number.[^lib-mik]

[[TABLE:lib-analysis|Analysis fails or never ends]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| lib-rbmem | rekordbox: "Analysis Failed. There is not enough memory available" | The computer is short of memory | Close other apps | Load the track again | rb-c-trouble-shooting-7 |
| lib-mxslow | Mixxx takes very long to analyze | It reads the whole of each track | Turn on Fast Analysis. It reads the first minute only | Analyze at home before the gig | lib-x-sw2-mx-beat lib-mx-key |
| lib-dyagain | djay Pro 6 analyzes the whole library again | It looks for sections, key changes and loudness. Your cues and grids stay | Let it finish at home | Analyze your set playlists first | lib-dy-ana |

[[TABLE:lib-missing|Missing, moved and double files]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| lib-rbauto | rekordbox Auto Relocate finds nothing | It only looks in the folders you chose | Preferences, Advanced, Database, Auto Relocate Search Folders. Add the folder or drive | Then File, Display All Missing Files, Auto Relocate | sw2-rb-730 |
| lib-rbwrong | After Relocate in rekordbox, wrong songs play | Relocating several tracks at once sends them all to the path of the first one. Or the wrong file was picked | Relocate that track again and pick the right file | Pick files one at a time | sw2-rb-730 |
| lib-ituneslost | rekordbox lost songs after you tidied iTunes or Apple Music | With "Keep iTunes Media folder organized" on, a change to a title can move and rename the file | Relocate them in rekordbox | Turn that option off | rb-faq5 |
| lib-itunesline | rekordbox shows iTunes tracks with a diagonal line | The file is not on the computer | Download the song in iTunes, then restart rekordbox | - | rb-faq5 |
| lib-seslow | Serato Relocate Lost Files runs for a very long time | Clicking the button searches every drive | Drag the right folder onto the button | - | sw2-serato-g4m |
| lib-trmany | Traktor has hundreds of missing tracks | The music folder was moved | Select them, right-click, Relocate, and pick the top folder | Check Consistency lists every missing track | sw2-tp4 |
| lib-vdjcross | VirtualDJ shows a red cross and Missing | The file is not where it was | Plug the drive in | Remove missing files from Search DB cleans old entries out. Do that only when all drives are in | sw2-vdj-man |
| lib-mxpurge | Mixxx: you purged missing tracks and the cues are gone | Purge deletes everything Mixxx knew about them | Put back a copy of the settings folder | Rescan the library first next time, and purge last | sw2-mx-lib lib-mx-inst |
| lib-duprb | The same song is in rekordbox twice | rekordbox lists tracks with the same title and artist as doubles | File, Display All Duplicated Files | Back up, then Merge Duplicate Files. It keeps one track's cues and data and takes the others out of the library. The files stay on the disk | sw2-rb-730 rb-faqlist |
| lib-dupcloud | rekordbox shows everything twice after cloud sync | The song was added on two devices | Filter the Cloud column by where the track is stored | Delete the one you do not want | lib-rb-ls7 |
| lib-dupformat | You have the MP3 and the WAV of the same song | Programs that compare names may miss it | Lexicon compares the sound itself, on its Ultimate plan | It skips tracks over 25 minutes and under 15 seconds | lib-lx-dup |
| lib-endel | You removed a track in Engine DJ and the file is gone | Remove from Drive deletes the music file as well | Copy it back from your backup | Use Remove from Collection or Remove from Playlist | sw2-engine-man |
| lib-trdel | You deleted a track in Traktor and the file is gone | "Additionally delete file(s) from hard drive" was chosen | Copy it back from your backup | Choose the plain delete from collection | sw2-tp4 |

[[TABLE:lib-db|Broken library and restoring]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| lib-rbbak | rekordbox restore brought back the lists and no music | The music folder was not next to the backup, or was never saved | Put the rekordbox_bak folder in the same place as the backup file, then restore again | At the next backup, say Yes to music files | sw2-rb-730 |
| lib-rbtool | rekordbox library broke after using another app on it | The maker says tools it has not approved have damaged libraries | File, Library, Restore Library. It replaces the library you have now | Back up before you run any such tool | lib-x-rb-c-library-7 sw2-rb-730 |
| lib-rbback5 | You want to go from rekordbox 7 back to 5 | The library cannot be turned back | Open the old library in version 5 if you still have it | - | lib-x-rb-c-library-7 |
| lib-enimp | A Serato, rekordbox or Traktor library is broken inside Engine DJ | The imported copy is damaged | Refresh that library | Then import it again | sw2-a815206 |
| lib-enext | Engine DJ backup does not have the external drive in it | The backup is only of the computer's own library | Copy the database files off that drive by hand | Copy them to the computer or to another drive | sw2-a815206 sw2-engine-man |
| lib-enslow | Engine library is slow on the player | Old data has built up, or it is very large | Back up first. Then Preferences, Library, Library Optimization, Run Cleanup. Do not close the app while it runs | Engine DJ suggests up to 50,000 tracks | sw2-engine-man sw2-a815206 |
| lib-seone | You backed up Serato after it broke, and the good backup is gone | The older Serato DJ Pro manual says it keeps one backup and writes over it | Look for a copy on another drive or computer | Copy the backup folder somewhere else each week | sw2-serato-g4m |
| lib-trold | Traktor opened empty after an update | Each update makes a new folder with its number in the name | Import another Collection, and pick collection.nml from the old folder | The Backup folder inside has earlier days | lib-ni-move sw2-tp4 |

[[TABLE:lib-where|What to copy for a backup]]

| id | Program | Copy this | It leaves out | Source |
|---|---|---|---|---|
| lib-w-rb | rekordbox | File, Library, Backup Library. Say Yes to music files if you want them in it | The music, if you say No | sw2-rb-730 |
| lib-w-se | Serato | The _Serato_ folder inside Music, and the one on each external drive | The music files | sw2-serato-g4m |
| lib-w-tr | Traktor | Documents, Native Instruments, the Traktor folder with the highest number | The music files, and the samples, recordings and remix sets in Music, Traktor | lib-ni-move |
| lib-w-en | Engine DJ | Preferences, Library, Backup. Or the Engine Library folder inside Music | Libraries on external drives | sw2-a815206 |
| lib-w-vdj | VirtualDJ | Browser Options, Database, Create Database Backup | The music files | sw2-vdj-man lib-vdj-xfer |
| lib-w-dy | djay | Music, djay, Backups. It makes one a day and keeps ten | The music files | sw2-djay-db |
| lib-w-mx | Mixxx | The whole settings folder. Preferences, Library, Open Mixxx Settings Directory | The music files | lib-mx-inst |
| lib-w-lx | Lexicon | Backup, Database Backup, Create Database Backup | The music files. Lexicon deletes its own backups after a month unless you move or rename them | lib-lx-back |

Keep three copies, on two kinds of media, with one of them somewhere else.[^aft-cisa]

[[TABLE:lib-move|New computer, new drive, new program]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| lib-mv-rb | Moving rekordbox to a new computer | - | Backup Library with music files, then Restore Library on the new one | It works between Mac and Windows. Restoring replaces what is there | sw2-rb-730 |
| lib-mv-tr | Moving Traktor to a new computer | - | Copy the music and the Traktor folder, then Import another Collection, collection.nml | Choose Collection when it asks about tags. Then Check Consistency and Relocate | lib-ni-move |
| lib-mv-en | Engine DJ on the new computer shows every track red | The user name or folders are not the same as before | Put the music in exactly the same path | Or right-click, Auto Relocate All. Then export the sticks again with Sync Manager | lib-x-sw2-a822782 sw2-engine-man |
| lib-mv-vdj | Moving VirtualDJ to a new computer | - | Make a backup in VirtualDJ and restore it there | Keep the music in the same folders. Log in for the license | lib-vdj-xfer |
| lib-mv-dy | Moving djay playlists to a phone, tablet or new computer | iCloud does not carry playlists or BPM | Right-click the playlist, Add to USB Library | On the new device, open USB Library, then Add to My Collection. It asks whether to overwrite cues you already have there | lib-dy-move lib-dy-icloud |
| lib-c-rben | rekordbox library does not show in Engine DJ | Engine DJ reads the rekordbox XML file | rekordbox, File, Export Collection in xml format | In rekordbox 6 this needs 6.3.0 or later. Then right-click the collection in Engine DJ, Import Collection | sw2-engine-man lib-en-rb6 sw2-rb-730 |
| lib-c-seen | Serato library in Engine DJ is missing some lists or stars | Smart crates and star ratings do not come across | Make them again in Engine DJ | - | sw2-engine-man lib-x-sw2-a874549 |
| lib-c-xmlold | rekordbox xml playlists import, but old tracks do not change | A known fault, says Lexicon. Importing a list does not update tracks already there | Right-click the tracks themselves and import them | - | lib-lx-rb |
| lib-c-noxml | You cannot see rekordbox xml in rekordbox | It is hidden | Preferences, View, Layout. Tick rekordbox xml | Preferences, Advanced, Database. Set the Imported Library file, then restart | sw2-rb-730 lib-lx-rb |
| lib-c-lost | Things vanished after converting | Not every program has the same features | Colored cues in Traktor, Serato FLIP and Traktor remix sets do not come through Lexicon | Tracks lying directly in a Serato or Engine folder do not come across. Put them in a list first | lib-lx-lim |
| lib-c-djcu | DJ Conversion Utility on a new Mac | The old app is at the end of its life and needs Rosetta 2. Its maker says Apple stops giving that out with macOS 28 | Use DJ Conversion Utility TWO | Engine DJ needs one more app from the same maker | lib-djcu |
| lib-c-mxrb | Mixxx does not show your rekordbox collection | It reads only sticks exported from rekordbox | Export to a stick and plug it in while Mixxx runs | - | lib-mx-rb |

rekordbox and Engine DJ both warn about other programs writing to their libraries.[^lib-x-rb-c-library-7][^sw2-a815206] Make a backup in every program before you convert, and test a few tracks on the deck before you trust the rest.

[[TABLE:lib-cloud|Cloud libraries]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| lib-cl-acct | rekordbox will not sync to Dropbox | rekordbox and the Dropbox app are signed in to different accounts | Sign both in to the same one | - | lib-rb-ls7 |
| lib-cl-20 | rekordbox cloud sync stops at 20 tracks | Free and Core plans sync only the Trial playlist, up to 20 tracks | Use a stick for the rest | The Creative or Professional plan, or the Cloud Option, syncs all of it | lib-rb-ls7 |
| lib-cl-apple | Songs will not play in iTunes or Apple Music after uploading in rekordbox | Upload was set to Move, so the files left the old folder | Right-click the track, Cloud Library Sync, Move to local storage | Set Operation for uploading tracks to Copy | lib-rb-ls7 |
| lib-cl-enbox | Engine DJ cannot use files in Dropbox | Paid Dropbox accounts can turn files to online only | Set the Engine Library folder to be available offline | - | sw2-a836210 |
| lib-cl-dy | djay cues do not show on the iPhone | iCloud sync carries cues, loops and Automix points only, with the Mac App Store version | Check iCloud Drive is on for djay on both | The title, artist and length must match exactly | lib-dy-icloud |

[[TABLE:lib-stores|Get a bought track again]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| lib-st-bc | Lost a Bandcamp purchase | - | Open the receipt email and use the download link | You can pick another format each time | lib-bc-trouble lib-bc-fmt |
| lib-st-bs | Beatsource purchases are not in Beatport | Tracks bought there cannot be downloaded again after the account moves | Download them all before you move | After the move the list is there as a playlist, without the files | lib-en-bs |
| lib-st-tx | Lost Traxsource purchases | - | Log in to the Traxsource Downloader. One click downloads all your orders | - | lib-tx-dl |
| lib-st-ap | Lost iTunes Store purchases | - | Mac. Music app, Account, Purchased | Windows. Apple Music app, click your name, Purchased | lib-ap-remac lib-ap-repc |
| lib-st-aphid | An iTunes purchase is not in the list | Wrong account, or it is hidden | Check which Apple Account is signed in | Account Settings, Hidden Items, Manage, Unhide | lib-ap-remac |
| lib-st-am | Lost Amazon Music purchases | - | On an iPhone, Library, Purchased, then Download | On a computer use the Amazon Music app | lib-am2 |
| lib-st-qo | Lost Qobuz purchases | - | Log in at qobuz.com, open Downloads in your profile | It needs the Qobuz Downloader app | lib-qob |

[[TABLE:lib-stems|Stems, acapellas and video]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| lib-sm-mp4 | A .stem.mp4 file plays as one normal song | That program or deck sees only the full mix in it | Play it as a normal song | Traktor plays the four parts. Load it on a Stem Deck | lib-dtt-stems sw2-tp4 |
| lib-sm-tr | A bought stem file will not load as a stem in Traktor | It has not been analyzed | Analyze it, then load it | - | sw2-tp4 |
| lib-sm-dy | djay Neural Mix does nothing on a track | It is an Apple Music or Spotify track, or you have no PRO plan | Use a file you own | - | lib-dy-stem2 |
| lib-sm-enexp | Stems are missing on the stick from Engine DJ | The Export Stems box in Sync Manager removes stems on the drive that the computer does not have | Drag the tracks onto the drive. That brings the stems made on the computer and removes none | Make stems in one place only, the computer or the player | sw2-engine-man |
| lib-vd-rb | Video file will not play in rekordbox | Not a type it reads, or over 1920 x 1080 | Use an MP4 with H.264 | Video works in PERFORMANCE mode | sw2-rb-730 |
| lib-vd-dy | Video will not play in djay Pro | It plays H.264 and MPEG-4, up to 1080p at 30 frames | Convert it to an H.264 .mp4 | - | lib-dy-vid |
| lib-vd-audio | You need only the sound from a video file | - | Open it in Audacity with the FFmpeg library added, then export | Copy protected video will not open | lib-aud-fmt |

[[TABLE:lib-drives|Drives and sticks for music]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| lib-dr-both | You need one drive for Mac and Windows | Windows cannot read Mac drives. A Mac can read a Windows NTFS drive but not write to it | Format it as exFAT or FAT32 on day one | Formatting wipes it. Copy the music off first | lib-vdj-hd lib-ap-fs |
| lib-dr-fake | Songs on a new stick are damaged after you filled it | It may be a fake that reports more space than it has. New files write over old ones with no warning | Use another stick | Copy the music off, then test it. H2testw or f3 fills the stick and reads it all back | lib-getusb lib-f3 |
| lib-dr-worn | An old stick starts losing files | Flash memory wears out with writing | Copy it all off now | Use a new one, and keep a second copy of the music | lib-kin2 lib-getusb |
| lib-dr-chk | Files on a Windows drive look damaged | Errors in the file system | Copy off what you can | chkdsk with the drive letter shows the state. With /f it fixes errors, with /r it also looks for bad sectors. On FAT drives a repair can lose data | lib-ms-chk |
| lib-dr-rename | You renamed the drive and Engine DJ lost its tracks | The manual says not to rename a drive after you add tracks from it | Give it exactly the old name back | - | sw2-engine-man |
| lib-dr-pulled | Library on an external drive broke after it was pulled out | It was unplugged while the program was writing | Play from another copy | Always eject first. exFAT and FAT32 keep no journal to repair from | sw2-a815206 lib-ms-fat |
