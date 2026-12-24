## Phones and tablets

A phone or tablet running the music, the desk app or the DJ app. Menu names move between versions and brands. The iPhone and iPad steps here are from Apple's pages as of December 2026. On Android, search inside Settings if a name does not match.

A guest with one song, or a phone in the booth for the first time: see [Odd nights](/odd-nights/#on-ph-bt).

[[TREE:tab-start|Phone is plugged in or paired and something is wrong]]

| id | Ask | Yes | No | Source |
|---|---|---|---|---|
| tab-s1 | Is the song moving on the screen? | > tab-s2 The app is playing | Check the app itself: signal, download, gray titles. See [music apps](/phones-tablets/#tab-grayrb) | on-sp-off tab-rbhint |
| tab-s2 | Unplug it and turn Bluetooth off. Does the phone's own speaker play? | > tab-s3 The phone is fine | Turn up the media volume while the song plays. See [no sound](/phones-tablets/#tab-novol) | tab-gvol tab-avol |
| tab-s3 | Are you using a cable or adapter? | > tab-s4 Cable | > tab-s5 Bluetooth | tab-hpfix |
| tab-s4 | Take the case off and push the plug all the way in. Does a second pair of headphones work in the same adapter? | The phone and adapter are good. Look at the cable to the mixer and the mixer input | Look in the port for lint, then try another adapter. See [Android adapters](/odd-nights/#on-ph-androidc) | tab-hpfix on-sam-jack |
| tab-s5 | Does the phone show the right speaker as the output? | Another phone may hold the speaker. See [two phones](/phones-tablets/#tab-two) | Pick it by hand. See [wrong speaker](/phones-tablets/#tab-wrongbt) | tab-gbt tab-avol tab-mp |

[[TABLE:tab-calls|Calls, alerts and noises in the PA]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| tab-call | iPhone rings during the set | No Focus is on | Press the side button or a volume button once. That silences the ring | Then Settings > Focus > Do Not Disturb, turn it on | tab-gcall tab-nosnd2 |
| tab-focus | iPhone or iPad: text and app alerts come through the PA | Nothing is blocking them | Settings > Focus, tap +, Custom, name it DJing. Remove all allowed people and apps | Turn off Time Sensitive Notifications. djay's own guide uses this setup | tab-djprep tab-gfoc |
| tab-focusauto | You forget to turn the Focus on | It is waiting to be switched on by hand | In that Focus, tap Add Schedule and pick the DJ app | It turns on when the app opens | tab-gsetf tab-djprep |
| tab-through | Do Not Disturb is on and one person still gets through | That contact has Emergency Bypass, or is on the allowed list | Contacts > the person > Edit > Ringtone, check Emergency Bypass | Text Tone has its own switch | tab-gfoc |
| tab-aalert | Android: alerts come through the PA | Do Not Disturb is off, or it lets some apps in | Swipe down, tap Do Not Disturb | Settings > Modes > Do Not Disturb. Check People, Apps, and Alarms & other interruptions | tab-dnd |
| tab-arepeat | Android: Do Not Disturb is on and a call still rings | Repeat callers are allowed. The same person called twice in 15 minutes | In the mode's People setting, turn off Allow repeat callers | Some alerts always show, such as security ones | tab-dnd |
| tab-alarm | iPhone on silent and the alarm went off in the PA | Silent mode does not stop Clock alarms | Turn the alarm off before the set | - | tab-gsil |
| tab-clicks | Key clicks and lock sounds in the speakers | System sounds are on | iPhone: Settings > Sounds & Haptics, turn off Keyboard Clicks and Lock Sound | Android: Settings > Sound, turn off system tones | tab-djprep |
| tab-callapp | Phone call while rekordbox is feeding the decks by Wi-Fi | rekordbox drops to the background, and iOS may pause or stop it | End the call and go back to rekordbox | If the link dropped, connect to the decks again | tab-rbdj |

Emergency Bypass and allowed people are there for a reason. If the phone belongs to someone on call or with a child at home, use another phone for the music.

[[TABLE:tab-sound|No sound, too quiet, one side]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| tab-novol | Volume buttons do nothing to the music | Nothing was playing, so they moved the ringer or another volume | Start the song, then press volume up | Android: press volume, tap the menu, raise Media volume | tab-gvol tab-avol |
| tab-silent | Is the silent switch the reason there is no music? | Usually not. Music plays with Silent mode on | Look at media volume and the output instead | Ringtones and alerts are what it stops | tab-gsil tab-pvol |
| tab-limit | iPhone will not go loud enough through headphones | Reduce Loud Audio is on | Settings > Sounds & Haptics > Headphone Safety, Reduce Loud Audio | On iPad the menu is called Sounds | tab-hsafe tab-gvol |
| tab-spklimit | iPhone's own speaker is quieter than it should be | Limit Maximum Volume or Reduce Loud Sounds is on | Settings > Sounds & Haptics, look under Built-In Speaker | If it will not change, Screen Time may block it | tab-gvol |
| tab-autodown | iPhone volume dropped by itself when you plugged in | It passed the weekly headphone limit. The next connection starts lower | Turn it back up | Turn off Headphone Notifications for the show phone, where your country allows it | tab-hsafe |
| tab-balance | One side is louder, or missing, on an iPhone | The balance slider has been moved | Settings > Accessibility > Audio & Visual, put Balance in the middle | If one side is gone, try a second pair or cable | tab-gaud tab-hpfix |
| tab-monoon | iPhone sounds mono, or you need it mono | Mono Audio is on, or off | Settings > Accessibility > Audio & Visual, Mono Audio | Use it when only one side of the room is connected | tab-gaud |
| tab-songvol | Songs jump up and down in level | They were mastered at different levels | Apple Music: Settings > Apps > Music, turn on Sound Check | Spotify Premium: Settings and privacy > Playback, volume normalization | tab-gsq tab-spvol |
| tab-eqon | Boomy or thin from one phone only | An equalizer is on in the app or the phone | Apple Music: Settings > Apps > Music > EQ. Spotify: Playback > Equalizer | Samsung: Sounds and vibration > Sound quality and effects. Turn off Dolby Atmos and Adapt sound too | tab-gsq tab-speq tab-ssep |
| tab-dirty | Tablet's own speaker is crackly or dull | A case, a film or dirt over the opening | Take the case and screen film off | A small, soft, clean, dry brush. If it still crackles it needs service | tab-nosnd2 |
| tab-lowq | Spotify sounds rough in the venue and fine at home | It lowers quality when the signal is weak | Settings and privacy > Media Quality, turn Auto-adjust off | Download the list on Wi-Fi first, and set the download quality there | tab-spaq on-sp-off |

[[TABLE:tab-btt|Bluetooth]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| tab-wrongbt | Music came out of someone's earbuds or a car | The phone joined a device it knows | iPhone: tap the AirPlay button in the player and pick the speaker | Android: press volume, tap the menu, then Play media to | tab-gbt tab-avol |
| tab-two | Two phones are fighting for one speaker | The speaker holds two phones at once | Stop the music on the first phone, then play on the second | Turn Bluetooth off on the phone you are not using | tab-mp |
| tab-third | A third phone connected and somebody dropped off | The speaker keeps two and lets one go | Decide which two. Turn Bluetooth off on the rest | Not every speaker takes two. Check its manual | tab-mp |
| tab-btcall | A call rang out of the Bluetooth speaker | The speaker waits for calls from any phone that is connected | Take that phone off the speaker | Turn on Do Not Disturb on every phone that stays | tab-mp |
| tab-btlate | Sound is late when you mix or scratch on a phone | Bluetooth adds delay | Use a cable | No setting in djay removes it. AirPlay is late too | tab-djlat |
| tab-btcue | djay will not cue in headphones over Bluetooth | It does not support cueing over Bluetooth or AirPlay | Use a wired controller, or a split cable | Split Output needs a mono split cable and a PRO subscription | djay-audio |
| tab-btout | Walked off with the phone and the music moved to its own speaker | Out of range. An iPhone goes back to itself | Take the phone back and pick the speaker again | Leave the phone by the speaker, or use a cable | tab-gbt |
| tab-btpair | Android will not connect to the speaker | An old pairing is stuck | Turn Bluetooth off and on, then restart both | Forget the speaker on the phone, clear the phone on the speaker, pair again | tab-abtfix |
| tab-bttype | iPhone gets the level or tone wrong on a Bluetooth speaker | It may not know what kind of device it is | Settings > Bluetooth, tap the info button by the name, Device Type | Pick speaker | tab-gbt |
| tab-sepapp | Samsung: music goes to the speaker and other apps stay on the phone | That is Separate app sound, and it can be useful | Settings > Sounds and vibration > Separate app sound | Pick the music app and the speaker. Turn it off if the music went to the wrong place | tab-ssep |

[[TABLE:tab-wire|Adapters, cables and power]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| tab-loose | Headphones cut in and out in an iPhone or iPad | Lint in the port, or the case holds the plug out | Take the case off. Look in the port | Brush it with a small, soft, clean, dry brush. Try a second pair | tab-hpfix |
| tab-fake | "Accessory not supported" on an iPhone | Dirty port, damaged accessory, or one not made for it | Connect straight to the charger with nothing in between | Restart the phone, then try another cable | tab-wontchg tab-ipchg |
| tab-both | Need power and a DJ controller on one iPhone or iPad port | One socket, two jobs | An adapter with a second socket: Lightning to USB 3 Camera, or USB-C Digital AV Multiport | Plug the charger into the adapter. A USB-C hub with its own power also works | tab-gext tab-gdisplay tab-djhw |
| tab-hdmi | Need a screen and power on one iPhone port | One socket, two jobs | Apple's AV and VGA adapters have an extra socket for the charger | Pick the right input on the screen | tab-gdisplay |
| tab-magsafe | Port is taken and the iPhone is running down | The controller uses the only port | Charge it wirelessly. Serato suggests MagSafe | Watch the heat. Wireless charging warms the phone | tab-serios on-ap-temp |
| tab-drain | iPad is plugged in and the battery still goes down | It uses power faster than it gets it | Plug it into a wall charger, not a computer or keyboard | A computer that is off can drain it | tab-pchg |
| tab-notchg | iPad says Not Charging | The computer or port gives too little power | Use the charger and a wall outlet | - | tab-pchg |
| tab-80 | iPhone stops charging at 80 percent | Optimized charging, a charge limit, or heat | Move it somewhere cooler | iPhone 15 and later: check the Charge Limit setting | tab-wontchg |
| tab-aslow | Android phone charges very slowly | A charger or cable that does not suit it | Use the charger that came with it | Try another cable. Look in the port with a light | tab-slow tab-schg |
| tab-usbstick | iPhone does not read a USB stick or SD card | Wrong format, or more than one partition | Use one partition, formatted exFAT, FAT32, FAT, APFS or Mac OS Extended | A hard drive may need its own power. Use a powered hub | tab-gext |

[[TABLE:tab-stop|It locks, stops or shuts down]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| tab-lock | iPhone or iPad screen locks in the middle of a set | Auto-Lock | Settings > Display & Brightness > Auto-Lock, Never | Put it back after. Keep the phone on power | tab-djprep tab-gdisp |
| tab-alock | Android screen goes dark in the middle of a set | Screen timeout | Make the screen timeout as long as it goes, or turn it off | Keep it on power | tab-djprep |
| tab-sleepapp | Samsung: app stops when you leave it | The phone put the app to sleep | Settings > Battery > Background usage limits > Never sleeping apps, add it | Older phones: Battery and device care > Battery first | tab-ssleep |
| tab-saver | App pauses or loses the network when Battery Saver is on | Battery Saver limits what runs in the background | Settings > Battery > Battery Saver, off | Check its schedule so it does not turn itself back on | tab-slow |
| tab-ytbg | YouTube Music stops when the screen goes off | Playing in the background is a paid feature | Keep the app open and the screen on | YouTube Music Premium plays with the screen off | tab-ytbg |
| tab-hot | Phone is hot, the screen dimmed and it stopped charging | It is protecting itself | Shade, moving air, case off. Close the camera and games | Stop wireless charging until it cools | on-ap-temp djay-drop |
| tab-full | Storage Almost Full on an iPhone or iPad | Video and apps, most of the time | Settings > General > iPhone Storage. Look at the list | Offload an app. It goes, its files stay | tab-store |
| tab-afull | Android phone is full | Video, photos and downloads | Settings > Storage > Free up space | Check what is in the list before you move it to Trash | tab-astore |
| tab-frozen | iPhone is frozen with the music still going, or gone | The system hung | Let the song finish if it plays. Press and let go of volume up, then volume down, then hold the side button until the Apple logo | iPhone 7: hold side and volume down. 6s and older: hold Home and the power button | tab-gforce tab-dead |
| tab-ipfrozen | iPad is frozen | The system hung | No Home button: press the volume button nearest the top button, then the other, then hold the top button until the logo | With a Home button: hold it and the top button together | tab-pforce |
| tab-afrozen | Android phone is frozen | The system hung | Hold the power button for about 30 seconds | Samsung: on most, hold power and volume down | tab-slow tab-schg |

[[TABLE:tab-music|Music apps]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| tab-gap | Dead air between songs on Spotify | No crossfade or gapless set | Settings and privacy > Playback, Crossfade or Gapless playback | Crossfade is Premium only. You cannot set it while playing by Spotify Connect | tab-spcf |
| tab-xfade | Apple Music runs one song into the next and you do not want it | AutoMix or Crossfade is on | Settings > Apps > Music > Song Transitions, off | If you want it and it is not there, turn off Hi-Res Lossless | tab-trans tab-gfmt |
| tab-autoplay | The list ended and Spotify kept going with songs nobody picked | Autoplay | Settings and privacy > Playback > Autoplay, off | Or make the list longer than the night | tab-spauto |
| tab-explicit | Spotify skips songs, or they are gray with an E | Explicit content is switched off | Settings and privacy > Content and display, Allow Explicit Content | On a Family plan the manager may have locked it | on-sp-expl |
| tab-clean | Need clean versions for a family party | Explicit songs are allowed | Turn off Allow Explicit Content. Those songs are then skipped | Search the title for a clean one. Tags can be missing, so play the list first | on-sp-expl |
| tab-rbexp | rekordbox on a phone says a track cannot be played in your region, and names explicit content | Content Restrictions is set to block it | rekordbox: Settings > Streaming services > Content Restrictions, change it to Explicit | - | tab-rbios |
| tab-amdl | Apple Music will not play with no signal | It is in the library and not downloaded | Hold the album or playlist, tap Download | Settings > Apps > Music, turn on Sync Library first if there is no Download | tab-goff |
| tab-ytdl | YouTube downloads will not play | Too long offline, or another account is signed in | Get it online and signed in to the Premium account | Up to 29 days offline, and only 48 hours in some countries | tab-ytoff |
| tab-connect | Your phone started the music on a speaker somewhere else | Spotify Connect picked another device | Tap the device button at the bottom and pick this phone | Turn on Local device visibility, so it lists only devices nearby | tab-spconn |
| tab-noconn | Spotify does not show the speaker | Different Wi-Fi, or the iPhone blocks the local network | Put both on the same Wi-Fi | iPhone: Settings > Spotify > Local Network, on. Then restart the app | tab-spconn |
| tab-otherdev | rekordbox: "track is playing on another device" | The Apple Music account is in use somewhere else | Stop it on the other device | - | tab-rbios |

Crossfade, equalizer and volume normalization cannot be changed while you play through Spotify Connect. Pick the phone as the device, change them, then go back.[^tab-spcf]

[[TABLE:tab-send|Send a song or a video, and files that will not play]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| tab-airdrop | AirDrop does not see the other iPhone | Bluetooth, Wi-Fi or a hotspot | Wi-Fi and Bluetooth on, Personal Hotspot off, on both | Not a contact: they open Control Center, hold the connectivity box, AirDrop, Everyone for 10 Minutes | tab-airdrop |
| tab-airdrop10 | AirDrop worked before and now it does not | Everyone for 10 Minutes has run out | Set it again on the phone that is receiving | It goes back to Contacts Only by itself | tab-airdrop |
| tab-aircode | AirDrop asks for a code | iOS 26.2 or later, and you are not in each other's contacts | The other person taps Get AirDrop Code and reads it to you | It lasts 30 days | tab-airdrop |
| tab-qshare | Quick Share does not find the other phone | It is not receiving, or its screen is locked | Unlock it, open Quick Share, tap Receive | Use QR code on the sending phone | tab-quick |
| tab-cross | Android phone to an iPhone | Only some Android phones can reach AirDrop | iPhone: AirDrop, Everyone for 10 Minutes. Android: Share > Quick Share, pick the iPhone | Any other Android: Quick Share, QR code. Both need internet. 10 GB a day, kept 24 hours | tab-quick |
| tab-big | Video is too big for an email | Mail has a size limit | Apple Mail: send it by Mail Drop, up to 5 GB | The link dies after 30 days. For someone in the room, AirDrop or Quick Share | tab-maildrop |
| tab-wa | Video sent by WhatsApp looks soft on the big screen | WhatsApp squeezes it | iPhone: +, Document, Choose Photo or Video. Up to 2 GB | Ask for the first file again. A squeezed copy does not get better | tab-waorig |
| tab-chat | The song is in a chat and the DJ app cannot see it | It is not in a place the app can open | Save it to Files, then rekordbox: [File] in the library list | Spotify: put it in On My iPhone > Spotify, and turn on Local audio files | tab-rbhint tab-sploc2 |
| tab-ytonly | The song is only on YouTube | A download there plays only in YouTube, signed in to the same account | Play it from the phone into a spare channel | Premium can save it to play offline in the app | tab-ytoff |
| tab-fmt | Android will not open the audio file | A type Android does not list, such as AIFF, WMA or ALAC | Ask for MP3, M4A (AAC), WAV or FLAC | Decks have their own lists. See [USB not reading](/usb-not-reading/) | tab-afmt |
| tab-memo | iPhone voice memo stopped by itself | Another app played sound while it recorded | Do not open other sound until it is done | An iPhone records in mono, stereo or spatial. Pick it in Settings > Apps > Voice Memos | tab-recg |

[[TABLE:tab-dj|DJ apps and controllers]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| tab-nodev | djay on an iPhone or iPad does not see the controller | Not enough power, or the wrong adapter | Plug in the controller's own power | Quit djay and unplug all. Then adapter, controller, power, in that order | tab-djhw |
| tab-allow | iPhone or iPad does not see the controller and no question popped up | Accessory access was refused | Settings > General > USB Accessories, turn on access | Unplug and plug in again, tap Allow | tab-djhw |
| tab-anodev | djay on Android does not see the controller | The adapter is not OTG, or access was refused | Use a USB-C adapter marked OTG, and tap Allow | djay needs Android 10 and PRO for hardware. Try a powered hub | tab-djhw |
| tab-driver | Controller works on a laptop and never on a phone | It needs a driver. Phones cannot install one | Look at the maker's page for "class compliant" or "no driver" | If it needs a driver, use a laptop | tab-djhw |
| tab-rbwhich | rekordbox on a phone ignores the controller | Only a few models work | iPhone and iPad: DDJ-200, FLX2, FLX4, GRV6 and XDJ-AN | Android: the same four DDJ models | tab-rbdj tab-rband |
| tab-rbpow | DDJ-FLX4 or GRV6 dies, or will not start, from a phone | It needs its own power | A USB charger or battery into its power port, the phone into the device port | A battery without a power-saving function. 24 V or less, and able to give 9 V 3 A | tab-rbdj |
| tab-rbspk | rekordbox on iPhone: sound comes from the phone and the controller is silent | "Output audio from the iPhone speaker only" is on | rekordbox: Settings > Audio, turn it off | While it is on, headphone cue and the master knob do nothing | tab-rbdj |
| tab-rbusba | rekordbox on iPhone: cable into the deck and nothing happens | Wrong port. Version 3 and later do not use USB-A | Use the deck's square USB-B port, or its USB-C port | Turn off Wi-Fi on the phone. Wait about 20 seconds before you tap connect | tab-rbdj tab-rbtr |
| tab-rbwifi | rekordbox on a phone will not link to the decks over Wi-Fi | The router keeps devices apart, or a VPN is on | Turn off the VPN | Check the router's security setting that blocks device to device | tab-rbtr |
| tab-rbsec | rekordbox: [Non-secure connection] screen | A device on the link has old firmware | Check the model and player number are yours. If you do not know one, tap Cancel | OK works as before. Keep that network off the venue Wi-Fi | tab-rbtr |
| tab-rbstream | Streaming songs will not go to the decks from the phone | They cannot be used over PRO DJ LINK | Bring files | - | tab-rbios |
| tab-grayrb | rekordbox on a phone: titles are gray | The file is not on that phone | Send it from the laptop: right-click, Mobile Library Sync, Transfer to the mobile device | Or download it from the cloud library | tab-rbhint |
| tab-rbrec | rekordbox on a phone will not record | 500 MB or less free, or the songs are streamed | Free up space, or use files | Without a paid plan it stops at 30 minutes a week | tab-rbhint tab-rband |
| tab-rbusb | Want to make a USB stick from the phone | rekordbox on a phone cannot export to USB | Do it on a laptop | - | tab-rbhint |
| tab-rbturn | rekordbox on a phone will not turn into the DJ screen | Rotation lock is on, or it is linked to the decks | Turn off the rotation lock and tip the phone sideways again | While PRO DJ LINK is connected it stays upright | tab-rbios tab-rband |
| tab-rbcue | rekordbox on a phone: no headphone cue without a controller | Cueing is in the paid plan | Subscribe in the app | A plan bought for the laptop does not count. The phone needs its own | tab-rbios |
| tab-rbsplit | iPad: DJM-REC stops, or XDJ-AN control dies | Split View | Run the apps full screen, one at a time | Open DJM-REC first, then rekordbox | tab-rbdj |
| tab-serneed | Serato DJ will not install on an iPhone or iPad | It needs iOS 26 or later | Update the device before the day of the show | Serato also asks for 2 GB free | tab-serios |
| tab-seroff | Serato DJ on an iPad with no internet | Streaming needs it. Files do not | Sign in once at home and move the songs over | On the iPad tap Transfer & Files. On the laptop use iOS Transfer | tab-serios |
| tab-nics | Traktor controller and an iPhone | Some work with an iPad and not an iPhone | S2 MK2, S4 MK2: both. S2 MK3, S3: iPad only | Plug in the controller's power. These need it | tab-nic |

Desk app that drops when the screen goes dark: [Mixing desks](/mixing-desks/#md-sleep). djay glitches on a phone are in [Cutting out](/cutting-out/#co-phone). FLX4 on Bluetooth is in [Controllers](/controllers/#ct2-btphone).

[[TABLE:tab-hand|Handing it over, hotspots and screens]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| tab-kiosk | People keep leaving the app on the iPad by the door | Nothing holds it there | Settings > Accessibility > Guided Access, on. Set a passcode | Open the app, press the top button three times, Start | tab-guided |
| tab-kiosk2 | iPad in Guided Access goes dark | It has its own lock time | Settings > Accessibility > Guided Access > Display Auto-Lock | Keep it on power | tab-guided |
| tab-kioskvol | Volume buttons are dead on an iPhone or iPad | Guided Access can block them | Press the side or top button three times, enter the passcode | Session Settings, turn on Volume Buttons | tab-guided |
| tab-apin | Android: need to hand over the phone with one app open | Nothing holds it there | Settings > Security, turn on App pinning | Open Overview, tap the app's icon, Pin | tab-pin |
| tab-aunpin | Android phone is stuck in one app | It is pinned | Swipe up and hold | With three buttons, hold Back and Overview. The owner's PIN may be needed | tab-pin |
| tab-hotold | Laptop sees the iPhone hotspot and will not join | Wrong password, the wrong phone, or the phone left the hotspot screen | Settings > Personal Hotspot on the phone. Read the password there and stay on that screen | Check Cellular Data is on. Turn Wi-Fi off and on at both ends | tab-hot tab-hotfix |
| tab-hotmany | One more person cannot join the hotspot | There is a limit | Android: up to 10 devices. iPhone: the carrier and model decide | Take off the devices nobody needs | tab-ahot tab-hot |
| tab-hotmac | Android phone on a USB cable will not give a Mac internet | Macs cannot do that | Use the phone's Wi-Fi hotspot or Bluetooth | - | tab-ahot |
| tab-hotwifi | iPhone hotspot will not pass on the venue Wi-Fi | It only shares mobile data | Join the venue Wi-Fi with each device | Some Android phones can share Wi-Fi | tab-gshare tab-ahot |
| tab-mirror | iPhone will not show on the TV by AirPlay | Two different networks | Put both on the same Wi-Fi | Use a cable adapter for a show | tab-gstream tab-gdisplay |
| tab-tvgrab | Your screen or sound jumped to a TV | Automatic AirPlay | Settings > General > AirPlay & Continuity, set it to Never or Ask | - | tab-gstream |
| tab-ipadring | iPad rings when somebody calls the iPhone | Same Apple Account, and calls are shared | iPhone: Settings > Apps > Phone > Calls on Other Devices. Turn the iPad off in the list | Then turn on a Focus on the iPad for texts and alerts | tab-gother tab-gsetf |

[[TABLE:tab-dead|Dead or wet]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| tab-black | iPhone is black and will not turn on | Flat battery, or it hung | Press volume up, then volume down, then hold the side button. The logo can take more than 10 seconds | Charge it for an hour and try again | tab-dead |
| tab-ipblack | iPad shows nothing when you plug it in | Very flat battery | Wait. The screen can stay blank for up to 2 minutes | It may need 10 minutes on charge before you can use it | tab-pchg |
| tab-swet | Samsung shows a water drop and will not charge | Water, or damp air, in the port | Unplug it. Wipe it and shake it gently with the port down | Dry air or a fan. If it is dry and the drop stays, clear the USB Settings cache | tab-swet |
| tab-schg | Samsung will not charge, no water drop | Cable, charger or dirt in the port | Try another cable and charger | Turn it off and look in the port with a light. Blow gently. Put nothing in it | tab-schg |

A wet iPhone with a liquid alert is in [Odd nights](/odd-nights/#on-iphone-liquid). A lost phone is there too.

[[TABLE:tab-where|Before the set: where each setting is]]

| id | Setting | iPhone and iPad | Android | Source |
|---|---|---|---|---|
| tab-w-dnd | Stop calls and alerts | Settings > Focus | Swipe down, Do Not Disturb. Settings > Modes | tab-gsetf tab-dnd |
| tab-w-lock | Keep the screen on | Settings > Display & Brightness > Auto-Lock | Screen timeout. The place differs by phone | tab-gdisp tab-djprep |
| tab-w-power | Power saving off | Settings > Battery > Low Power Mode | Settings > Battery > Battery Saver | djay-drop tab-slow |
| tab-w-sound | System noises off | Settings > Sounds & Haptics. iPad: Sounds | Settings > Sound | tab-djprep tab-hsafe |
| tab-w-eq | EQ and level tricks off | Settings > Apps > Music, EQ and Sound Check | Samsung: Sounds and vibration > Sound quality and effects | tab-gsq tab-ssep |
| tab-w-space | Free space | Settings > General > iPhone or iPad Storage | Settings > Storage | tab-store tab-astore |
| tab-w-one | Hold one app on screen | Settings > Accessibility > Guided Access | Settings > Security > App pinning | tab-guided tab-pin |
