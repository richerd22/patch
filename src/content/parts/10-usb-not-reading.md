## The deck will not read the USB

[[TABLE:usb|USB and SD faults]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| us-nothing | Stick is in, deck does not see it | Not all the way in, or the deck needs a restart | Take it out and put it back | Turn the deck off and on with the stick out. Then put it in | cdj3k-man |
| us-hub | Stick is in a hub or an adapter with several ports | Decks do not support hubs | Plug the stick straight into the deck | Use another stick | cdj3k-man cdj3x |
| us-exfat | Fine on new decks, invisible on older ones | The stick is exFAT. Older Pioneer DJ decks cannot read that | Play it in a deck on [the exFAT list](/usb-not-reading/#usb-formats) and use link to share it | Later, format a stick as FAT32 and export again. Formatting wipes it | rb-c-trouble-shooting-7 rb-faqlist cdj3k-man |
| us-ntfs | Works on a Windows laptop, no deck sees it | It is NTFS. None of the Pioneer DJ manuals checked here list it as readable | Play from the laptop, or from someone else's stick | Later, format as FAT32 or exFAT and export again | cdj3x cdj3k-man xdj1000 xdjaz |
| us-denon-fs | Denon DJ player will not read a Mac stick | SC5000 reads exFAT and FAT32. HFS+ is SC6000 only | Use an exFAT stick | Export again from Engine DJ | engine54 |
| us-onelib | "rekordbox OneLibrary (Device Library Plus) not found!" or no playlists on a CDJ-3000X, CDJ-1500X, OPUS-QUAD, OMNIS-DUO, XDJ-AZ or XDJ-AN | These read only the newer library format. The stick has only the old one | On a laptop with rekordbox, right-click OneLibrary under the stick's name and choose Convert from Device Library | No laptop: play from another deck in the booth | rb-c-trouble-shooting-7 xdjan-man rb-730sync |
| us-noplaylist | Folders and file names, no playlists | There is no rekordbox library on it. The files were copied over by hand | Browse by folder and play | Export from rekordbox next time | cdj3k-man |
| us-old-nolib | New OneLibrary stick shows no playlists on an older deck | Only OneLibrary was exported. The older decks use Device Library | Use a newer deck in the booth | Plug it into rekordbox 7.3.0 or later, which keeps both filled | rb-c-trouble-shooting-7 rb-730sync |
| us-cannotplay | E-8302 CANNOT PLAY TRACK | That file is damaged or cannot be read | Load another track | Try the same track in another deck. If it fails there, the file is probably damaged | cdj3x xdj1000 |
| us-unsupported | E-8304 or E-8305 UNSUPPORTED FILE FORMAT | The deck cannot play that type of file | Load another track | Check the [formats table](/usb-not-reading/#file-formats). FLAC and Apple Lossless are the usual ones | cdj3x xdj1000 rb-faqlist |
| us-drm | One track will not play, others do | Copy protection | Load another track | Buy or export an unprotected copy | cdj3k-man |
| us-slow | Stick takes minutes to load | Too many folders, or things on it that are not music | Wait. Do not pull it | Keep only music on the stick | cdj3k-man |
| us-blink | USB light blinks and the deck ignores the stick | The stick drew too much current. The deck cut it off | Take it out | Do not use that stick again. That is the maker's instruction | cdj3x xdjaz |
| us-readonly | Cues will not save to the card | The lock switch on the SD card is on, or it is full | Slide the lock off | Delete something. Ten cues per track is the limit | cdj3k-man |
| us-cuegone | Cues saved last night are gone | The stick was pulled without stopping it, or the deck was turned off while the light blinked | Set them again | Hold USB STOP until the light stops blinking, then pull | cdj3k-man |
| us-engine-eject | Denon DJ player warns when you eject | A track from that stick is still playing somewhere | Load something else first | Press Media Eject, then tap the Eject icon next to the drive | engine54 |
| us-cloud | CloudDirectPlay shows no tracks | The library has not finished syncing, or the tracks never uploaded | Wait for the sync | Use a stick. Do not depend on this for a set | cdj3x xdjaz |
| us-cloud-space | CloudDirectPlay says there is not enough space | It stores the tracks on the stick you have plugged in | Use a stick with 1 GB free or more | Delete something | cdj3x |
| us-stream | Beatport or TIDAL shows nothing | No internet, or the subscription does not cover it | Check the network on the deck | Play from a stick | cdj3x |
| us-names | Track names are garbage characters | Language setting | Set the language on the deck | Play by position. The audio is fine | cdj3k-man |
| us-wholelib | Playlists vanished from the stick after moving to rekordbox 6 | The update reset the sync settings for that stick | Set the stick up again in SYNC MANAGER | | rb-ts6 |

## Which decks read what

[[TABLE:usb-formats|Stick formats each deck reads, as of December 2026]]

| id | Deck | FAT32 | exFAT | HFS+ | NTFS | Library | Source |
|---|---|---|---|---|---|---|---|
| fs-3000x | CDJ-3000X | Yes | Yes | Yes | No | OneLibrary only | cdj3x |
| fs-1500x | CDJ-1500X | Not checked | Yes | Not checked | Not checked | OneLibrary only | rb-faqlist rb-c-trouble-shooting-7 |
| fs-3000 | CDJ-3000 | Yes | Sources differ. Pioneer DJ's list says yes. The first manual leaves it out. Try it in that deck before you rely on it | Yes | No | Device Library | cdj3k-man rb-faqlist rb-730sync |
| fs-nxs2 | CDJ-2000NXS2 and older CDJs | Not checked | No. Not on the list | Not checked | Not checked | Device Library | rb-faqlist rb-c-trouble-shooting-7 rb-730sync |
| fs-1000 | XDJ-1000MK2 | Yes | No | Yes | No | Device Library | xdj1000 rb-730sync |
| fs-opus | OPUS-QUAD | Yes | Yes | Yes | No | OneLibrary only | opus2 rb-c-trouble-shooting-7 |
| fs-omnis | OMNIS-DUO | Yes | Yes | Yes | No | OneLibrary only | omnis rb-c-trouble-shooting-7 |
| fs-az | XDJ-AZ | Yes | Yes | Yes | No | OneLibrary only | xdjaz |
| fs-an | XDJ-AN | Yes | Yes | Yes | No | OneLibrary only | xdjan-man rb-faqlist |
| fs-rx3 | XDJ-RX3 | Yes | Yes | Yes | No | Device Library | xdjrx3 rb-730sync |
| fs-xz | XDJ-XZ | Not checked | Yes | Not checked | Not checked | Device Library | rb-faqlist rb-730sync |
| fs-sc6 | Denon DJ SC6000, SC6000M | Yes | Yes, and preferred | Yes | No | Engine DJ | engine54 |
| fs-sc5 | Denon DJ SC5000, SC5000M | Yes | Yes, and preferred | No | No | Engine DJ | engine54 |

FAT32 is the one format every deck here with a full entry reads. If you play on decks you have not met, carry a FAT32 stick with both libraries on it.

[[TABLE:file-formats|File types each deck plays, as of July 2026]]

| id | Decks | MP3, AAC, WAV, AIFF | FLAC | Apple Lossless | 88.2 and 96 kHz files | Source |
|---|---|---|---|---|---|---|
| ff-top | CDJ-3000X, CDJ-3000, CDJ-TOUR1, CDJ-2000NXS2, OPUS-QUAD, XDJ-AZ | Yes | Yes | Yes | Yes, except AAC | rb-faqlist |
| ff-mid | CDJ-1500X, XDJ-1000MK2, OMNIS-DUO, XDJ-AN | Yes | Yes | Yes | No | rb-faqlist |
| ff-xz | XDJ-XZ, XDJ-RX3 | Yes | Yes | No | No | rb-faqlist |
| ff-other | Everything else from Pioneer DJ | Yes | No | No | No | rb-faqlist |
| ff-denon | Denon DJ SC5000 and SC6000 | Yes | Yes | Yes | Yes, WAV and AIFF up to 192 kHz | engine54 |

### Bring two

Two sticks, same music, both tested in a deck and not only in a laptop. The manual warns that some sticks may not work with the deck.[^cdj3k-man]

### Pull it out properly

Stop the stick with the deck's button and wait for the light to go out. If you pull it while the light blinks, the library data can be deleted or the stick can become unreadable.[^cdj3k-man]
