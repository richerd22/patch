## Karaoke, quiz, comedy, drag and other hosted nights

Nights with a host, a singer, a comic or a caller instead of a DJ. The mic matters more than the bass here.

For howling and dead mics in general, go to [mics](/mics/). For bands and tracks on a phone, go to [live acts](/live-acts/). If the karaoke words are only on the laptop, see [this row](/video-software/#ov-sh-words).

[[TREE:kar-tree|A singer is on and the karaoke is wrong]]

| id | Ask | Yes | No | Source |
|---|---|---|---|---|
| kar-t-words | Can the singer see the words on their own screen? | > kar-t-step The screen works. | The laptop is probably copying one screen onto the other, or the words window is still on the laptop. Set the screens to extend, then drag the words window across. | ov-kfwin kar-sig-trb |
| kar-t-step | Do the words change at the right moment? | > kar-t-howl The words are fine. | Look for an offset control in the karaoke app. If the screen is on AirPlay or Bluetooth, use an HDMI cable. | kar-pcdj-man kar-kf-ios |
| kar-t-howl | Is the mic howling? | Turn the mic away from the speaker and move it back. Then turn the mic down a little. | > kar-t-hear No howl. | kar-sony-sing kar-num |
| kar-t-hear | Can the room hear the voice over the music? | > kar-t-key The levels are fine. | Turn the music down first. Then bring the mic up. | kar-num |
| kar-t-key | Is the song too high or too low for them? | Change the key a step or two in the app. | Leave it alone. The rest is the singer's job. | kar-sig-play kar-kf-dual |

[[TABLE:kar-words|Karaoke words and screens]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| kar-wd-late | Words come late or early all through a song, PCDJ Karaoki | The graphics and the sound are not lined up | Move the Offset control. It shifts the words against the sound | For video files the offset only runs from 0 to 0.5 seconds | kar-pcdj-man |
| kar-wd-behind | Singers always start each line late, PCDJ Karaoki | They read the word at the moment they should be singing it | Set Offset so the words come 0.2 to 0.3 seconds early | - | kar-pcdj-man |
| kar-wd-lag | Words lag on the TV, laptop or tablet looks right, KaraFun | AirPlay or Bluetooth adds delay | Use an HDMI cable, with an adapter if you need one | Keep the phone or tablet on the same Wi-Fi as the screen if AirPlay is all you have | kar-kf-ios ov-kfwin |
| kar-wd-mirror | The crowd sees the song list and the buttons, not just the words | The laptop copies its own screen to the TV | On Windows open Settings, System, Display and choose the extended option | In KaraFun click the Dual screen icon and drag the lyrics window to the other screen | ov-kfwin |
| kar-wd-small | Words sit in a small window on the big screen | The words window is not full screen | KaraFun: double-click the lyrics window. Siglos: press F | Esc takes both of them out of full screen | kar-kf-dual kar-sig-play |
| kar-wd-second | Siglos does not find the TV | The TV was off or unplugged when the computer started | Plug the TV in, turn it on, then start the computer and Siglos | Choose Use secondary monitor in the display settings | kar-sig-trb kar-sig-play |
| kar-wd-screen2 | Singers' screen is gone in PCDJ Karaoki, or opens as a window on the laptop | The Screen 2 button is off, or no second monitor is connected | Connect the TV, then press Screen 2 | - | kar-pcdj-man |
| kar-wd-nowords | Karaoke disc plays the song with no words | It is a plain CD, or the drive cannot read the CD+G data that holds the words | Try a disc that says CD+G | In a computer, try another CD drive | kar-curtis kar-sig-trb |
| kar-wd-pair | Karaoke file plays sound but no words, Siglos | Only the MP3 was opened. The words are in the CDG file beside it | Open the CDG file, not the MP3 | A ZIP with both files inside also opens | kar-sig-play |
| kar-wd-blocks | Words are broken up into blocks from a disc | The disc is scratched or dirty | Wipe the disc with a cloth | Try another drive. Some read bad discs better | kar-sig-trb kar-curtis |
| kar-wd-machine | Karaoke machine plays, TV shows nothing | TV is on the wrong input, or the video cable is loose | Change the TV to the input the machine is plugged into | Push the video plug in at both ends. Try another disc | kar-curtis |

[[TABLE:kar-voice|Karaoke singers and sound]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| kar-sg-quiet | Nobody can hear the singer over the track | The music is too loud for the mic | Turn the music down at the phone, laptop or music fader | Then raise the mic. On many karaoke speakers it has its own control | kar-num kar-sony-sing |
| kar-sg-howl | Karaoke mic squeals when a singer walks to the front | The mic is pointing at the speaker, or is too close to it | Move the singer behind the line of the speakers and turn the mic away | Lower the mic, then the echo | kar-num kar-sony-sing |
| kar-sg-dip | Sony MHC-V73D: mic goes quiet for a few seconds after a squeal | The speaker turned the mic down by itself to stop the howl | Move the mic away from the speaker and turn it another way | Press MIC LEVEL - a few times | kar-sony-sing |
| kar-sg-off | Sony ULT FIELD 7 switched off when the mic howled | It protected itself | Unplug it from the wall, wait a while, then turn it on again | Keep the mic away from the speaker and the volume lower | kar-sony-fb |
| kar-sg-dist | Loud singer sounds harsh and broken up | The mic level is too high | Turn the mic level down | On a Numark Sing Master, bring the master down too | kar-sony-sing kar-num |
| kar-sg-duet | One knob moves both duet mics, Gear4music karaoke speaker with four mic sockets | One knob is for mics 1 and 3, the other for 2 and 4 | Plug the two singers into MIC 1 and MIC 2 | Now each voice has its own knob | kar-g4m |
| kar-sg-duet2 | Duet on a Numark Sing Master: one voice is louder and the dial moves both | There is one mic dial for both sockets | Set the dial for the quieter voice and ask the louder one to hold back | - | kar-num |
| kar-sg-voice | Voice comes out as a robot, a baby or the wrong gender | A voice effect is on | Numark Sing Master: press Voice Effect On/Off. Gear4music speaker: press VOICE until it says OFF | - | kar-num kar-g4m |
| kar-sg-echo | Too much echo, words are lost | The echo is turned up | Turn the ECHO knob down, or press MIC ECHO | Less echo also helps when the mic howls | kar-g4m kar-sony-sing |
| kar-sg-key | Song is too high or too low for the singer | It is in the key of the record | Move the key up or down in the app, one step at a time | Small moves sound better. Siglos says more than 5 steps may hurt the sound | kar-sig-add kar-kf-dual |
| kar-sg-midi | Key slider does nothing in Siglos | The song is a MIDI karaoke file | Find the same song as CDG or video | - | kar-sig-play |
| kar-sg-lead | The original singer is on the track | It is a multiplex track: one version with the lead voice, one without | Siglos: move the Multiplex slider. PCDJ Karaoki: press L or R by the deck | Karaoki shows those buttons only in stand-alone mode, and remembers them for that song | kar-sig-play kar-pcdj-man |
| kar-sg-dead | Karaoke mic is silent | Its switch is off, its level is down or the plug is not fully in | Slide the switch on the mic to on | Turn the mic level up and push the plug all the way in | kar-num kar-curtis |

[[TABLE:kar-queue|Songs, singers and the queue]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| kar-rt-fair | The same people keep singing and others wait an hour | Songs are played in the order they came in | Use the rotation: one song each, then round again | In KaraFun it is in the Queue menu under the player, on Pro plans | kar-sig-mgmt kar-kf-448 |
| kar-rt-group | KaraFun: friends on one phone get one turn between them | One phone counts as one group | Give each singer their own group | Tell friends to add songs from their own phones | kar-kf-448 |
| kar-rt-twice | KaraFun: a group sang twice in a row | Someone used Play with priority after | Use that option rarely. It beats the rotation | Drag the song back in the Singer Rotation view | kar-kf-448 |
| kar-rt-qr | KaraFun: guests cannot find where to add songs | The code is not on the screen | Click the remote control icon, turn on Remote control, then Link, then Display the QR code on the screen | On iPhone and iPad it is in Settings, Remote controller | ov-kfwin kar-kf-ios |
| kar-rt-absent | Singer is called and does not come | They are at the bar or outside | Siglos: press Disable. The singer goes gray and is skipped but stays in the list | Put them back when they turn up | kar-sig-mgmt |
| kar-rt-gone | PCDJ Karaoki: the singer vanished from the list during their song | Auto Delete takes them off after 20 seconds of singing | Nothing is lost. The song is in the played history | Turn Auto Delete off in the rotation options | kar-pcdj-man |
| kar-rt-early | Song starts before the singer is at the mic | The app starts it for you | PCDJ Karaoki: turn on Pause on load | Siglos: turn off Proceed automatically and 'Go to Next' starts the song | kar-pcdj-man kar-sig-mgmt |
| kar-rt-dead | Dead silence between singers | No music is set for the gaps | Siglos: add files to the Fill-In Playlist. It fades in when nobody sings | PCDJ Karaoki: turn on Auto Fade for the background player | kar-sig-fill kar-pcdj-man |
| kar-rt-red | Song is in red with an X, PCDJ Karaoki | The link to the file is broken. The file was moved, or its drive is not plugged in | Plug the drive in, or put the file back where it was | Run Options, File Checking, Check Now before doors | kar-pcdj-man |
| kar-rt-find | Search does not find a song you know you have | The search wants an exact match | PCDJ Karaoki: right-click the search box and pick All Words | Type parts of the artist and the title. It shows 500 results at most | kar-pcdj-man |
| kar-rt-crash | PCDJ Karaoki closes when you play a video | A video codec is missing or wrong. The app does not install any | Play the MP3+G version of the song | Codecs can be installed separately. Test at home, never during the show | kar-pcdj-man kar-pcdj-sup |
| kar-rt-stutter | Song stutters or skips, PCDJ Karaoki | The audio buffer is too small for the computer | Raise the Audio Buffer Size in the stand-alone audio settings | Keep fewer than 10,000 files in one case | kar-pcdj-sup kar-pcdj-man |
| kar-rt-lock | PCDJ Karaoki shows a password screen in the middle of the show | Someone double-clicked the hand icon and turned on Drunk Lock | Press Enter. With no password set, that clears it | If a password was set, type it | kar-pcdj-man |
| kar-rt-okjwarn | OpenKJ install brings up a security warning | An older build | As of December 2026 the project offers build 2.1.39 and says the new Mac and Linux builds fix the warning | Get it from the project's own site, not a copy | kar-okj-site |
| kar-rt-okjempty | OpenKJ opens with no songs | It was not pointed at your song folder | Check where the songs are. During install it asks for one folder and lists what is in it | - | kar-okj-doc |
| kar-rt-youtube | Host wants to run karaoke at the bar from YouTube or home discs | They are for private use. One UK karaoke company says the law does not allow it in a bar | Use a service or tracks sold for business use | Ask the maker of the tracks what your plan covers | kar-singa kar-kf-terms |
| kar-rt-license | You pay for the karaoke app and nobody knows if that is enough | The app and the right to perform in public are two different things | Ask the music rights organization in your country | KaraFun says Pro and Business users have to pay public performance fees as well | kar-kf-terms kar-ppl-pub |

The PCDJ Karaoki rows come from its manual for build 0.6. A newer build may look different.[^kar-pcdj-man]

In the UK the license is called TheMusicLicence, and it covers karaoke, open mic nights, comedy shows and film screenings as well as recorded music.[^kar-ppl-pub] Other countries have their own body.

[[TABLE:kar-quiz|Quiz, bingo and raffles]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| kar-qz-hear | Teams keep shouting that they cannot hear the question | The host talks too fast, or too far from the mic | Mic close to the mouth, slower than feels natural. Read every question twice | One quiz supplier says rooms over 600 square feet need a proper PA | kar-pq-tips kar-ma-quiz |
| kar-qz-dead | Quiz drags and people leave | Marking takes too long | Give the marking to someone else. Keep the gap between rounds under two minutes | If you fall behind, read out the scores every two rounds | kar-pq-tips |
| kar-qz-argue | A team says your answer is wrong | The question had two right answers, or your source is off | Check a second source, say what you decided and move on | If you cannot check it, drop the question and give every team the point | kar-pq-tips kar-pq-run |
| kar-qz-phones | Teams look up answers on their phones | No rule was given at the start | Say the rule before question one. Phones off the tables | Walk round the room. Have a quiet word, no public shaming | kar-pq-tips |
| kar-qz-screen | Projector or screen dies during the picture round | The round was only on the screen | Keep a printed copy. Hand it out with the pictures numbered | Next time hand the pictures out early in the night | kar-pq-tips |
| kar-qz-tie | Two teams finish level | No tie-breaker was ready | Ask one question where the nearest number wins | Say at the start how ties are settled | kar-pq-tips |
| kar-bg-pace | Bingo players shout that you are going too fast | The caller is ahead of the room | Slow down. Games also speed up near the end, so watch faces | Say the digits and then the number: six and three, sixty-three | kar-arrow kar-pta-bingo |
| kar-bg-law | Nobody knows if the bingo night needs a license | Gambling law, and it is different in each country | Ask the gambling regulator where you are | See the note under this table for Great Britain | odv-gov-can |
| kar-rf-early | Raffle tickets are being sold online before the night, Great Britain | Raffles at events may only sell tickets there and then | Stop the online sale. Sell at the event while it runs | For sales before the day, another type of lottery and a registration may be needed | kar-gc-inc kar-gc-types |

Great Britain, as of December 2026. A raffle at an event needs no license if it raises money for charity, uses physical tickets, takes no more than £100 for costs and £500 for prizes out of the money, and does not roll prizes over.[^kar-gc-inc] Bingo for good causes needs no license if the money is not for private gain and players know the cause. Where everyone has an equal chance, the limits are £8 a person and £600 in prizes for a one-off night.[^odv-gov-can] The two official pages do not agree on one thing. The Gambling Commission lets you draw the raffle after the event. The other says winners are announced at the event.[^kar-gc-inc][^odv-gov-can]

[[TABLE:kar-auction|Charity auctions]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| kar-au-hear | Bidders at the back do not hear the auctioneer | Speakers are low, or aimed at the walls | Put the horns above head height and turn them in toward the middle | Cut a little around 300 to 400 Hz. Keep background music far under the voice | kar-auc-aw |
| kar-au-deep | Front tables are deafened and the back still misses the words | One pair of speakers is doing a long room | Add a small speaker halfway back, with delay | About 1 millisecond for each extra foot from the main speakers | kar-auc-aw |
| kar-au-howl | Mic howls when the auctioneer walks into the room | They walk in front of the speakers | Before doors, walk the whole floor with the mic live and note where it rings | Keep the speakers in front of the mic, never behind it | kar-auc-aw |
| kar-au-dead | Mic dies in the middle of a bid | Battery or wireless | Hand over the spare. Keep a wired mic plugged in on its own channel all night | Start with fresh or full batteries | kar-auc-aw |

[[TABLE:kar-comedy|Comedy, poetry and open mic]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| kar-co-boom | Comic is loud and nobody gets the words | The PA is still set for music | Turn the subs down or off | Cut the low end of the voice. Curtains or drapes help an echoing room | kar-tf-com |
| kar-co-bar | Bar noise covers the quiet lines | The voice is not far enough above the room | Set the mic with someone talking on stage. One guide says 10 to 15 dB above the noise of the room | Ask staff to take orders before the show and in the break | kar-tf-com |
| kar-co-howl | Comedy mic feeds back | A speaker is right behind the comic | Move the speaker out in front | Turn the stage monitor down | kar-dtc kar-tf-com |
| kar-co-mic | Comic refuses the clip-on or lectern mic | They work with a mic in the hand and a stand | One mic they can hold, one stand, one flat stool | Keep a spare mic just off stage, and show the comic how to turn it on | kar-ivy |
| kar-co-cut | Wireless mic cuts out during a set | Battery or radio trouble | Swap to the spare. Some comics prefer a wired mic anyway | Charge wireless mics fully before the show | kar-ivy |
| kar-co-dark | Comic's face is in the dark | The lights are aimed for a band | One steady warm light on the place where they stand. Nothing that moves | Dim the house. Guides differ: 10 percent or off, or 20 to 30 percent | kar-tf-com kar-ivy |
| kar-co-blind | Comic says they cannot see anyone | The front light is straight in their eyes | Change the angle of the light | Put a little light on the front tables | kar-tf-com |
| kar-co-blink | A tiny light on an amp pulls every eye | The room is dark | Cover blinking lights on the gear | - | kar-tf-com |
| kar-co-flat | Good jokes, no laughter | People are spread out and far from the stage | Bring the chairs forward and close together before doors | Close off the back rows. Fill from the front | kar-ivy kar-tf-com |
| kar-co-bleed | Music from the next room is all over the comedy | A loud act is on at the same time | Move one of them on the schedule | Put quiet acts as far from the loud room as you can | kar-tf-cfest |
| kar-om-crackle | Guitarist plugs in and it crackles | A bad cable, one of the most common time wasters at a check | Swap the cable | Ask guitarists to bring spare cables. Keep some at the desk | kar-om-mr |
| kar-om-shy | Singer mumbles at the check, then shouts in the set | The check did not show how loud they are | Ask them to sing as loud as they will in the set | Set the gain from that | kar-om-mr |

[[TABLE:kar-drag|Drag, burlesque, dance and fashion]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| kar-dr-cue | Track started before the performer was ready, or far too late | Nobody asked when it starts | Ask each act: music first, or you on stage first? Write it next to the name | Ask when you ask for the music, days ahead | kar-burl-tech |
| kar-dr-order | The wrong track played for the second look | Two files from one act, both badly named | Stop, find the right one, start clean | One folder for each entrance, named first costume, second costume | kar-iana |
| kar-dr-nofile | Act turns up at the last minute with the song on a phone | The file was never sent | Load the file onto the show laptop if there is time | Keep a mini-jack lead at the desk. Ask for files days ahead next time | kar-burl-tech odv-sos-out |
| kar-dr-datacd | Dance group's CD will not play | It is a data disc, or it is scratched | Ask for the same music on a phone or a USB stick | Ask them to bring the music in more than one format | odv-sos-out kar-dteach |
| kar-dr-verbal | "First bit of track seven, then track four, stop after the da da da" | The music was never cut into one file | Ask one person from the group to stand with you and call it | Ask for one finished track next time | odv-sos-out kar-iana |
| kar-dr-mess | Glitter, water or feathers on the floor before the next act | The act needed a cleanup and nobody was told | Hold the next track until the floor is clear | Ask every act about set-up and cleanup when you ask for music | kar-burl-tech |
| kar-dr-tips | Guests walk onto the floor to tip in the middle of a number | They do not know the custom | Hold the money out where it can be seen, between numbers, and stay off the floor. The performer comes to you | Nobody touches a performer or puts money in their clothes without a yes | kar-chari |
| kar-dr-wig | Mic hidden in a wig or hairline sounds muffled | It has slipped toward the ear, or it points the wrong way | Put it just forward of the hairline between the temples, aimed at the mouth | Three clips: one at the mic, one behind it, one at the nape for the cable | kar-sh-th |
| kar-dr-fly | Ear hook mic flies off in the dance number | It was not fixed for that much movement | Clip the mic into the hair instead | Talk to costumes and wigs before rehearsals. Movement, hats and hair decide where a mic can go | kar-sh-th |
| kar-dr-sweat | Mic goes dull or cuts out when the performer sweats | Moisture in the mic or the pack | Use a headset that keeps the mic off the skin | Cover the pack. Ask about latex allergy first | kar-psw-lav |
| kar-dr-tape | Tape on the face comes off halfway | Oil and sweat on the skin | Clean the skin with an alcohol wipe and let it dry, then tape | Ask before you touch anyone's face, and ask about allergies | kar-psw-lav |
| kar-dr-quick | Mic pack comes off with the costume at each quick change | It is fixed to a layer that comes off | Put the pack on the innermost layer that stays on | Talk to whoever does the costumes before the show | kar-psw-lav |
| kar-dr-swap | Hidden mic dies in the middle of the show | The mic, its cable or the pack | Change only the part that failed, at the place backstage with the most time | Watch the receiver. If the radio light stays steady, suspect the mic or cable | kar-psw-lav shure-drop |
| kar-fs-blind | Front row of the fashion show squints | Light spills off the runway | Use lights with shutters or barn doors and cut the beam at the runway edge | Watch out for hanging chandeliers. They throw light back | kar-chv-run |
| kar-fs-ladder | Photographer's ladder throws a shadow on the runway | Nobody gave them a place | Give photo and video one platform next to the desk | Tell the person in charge before doors | kar-chv-run |
| kar-fs-order | Models walk to the wrong track | No show caller, or no written order | One person calls the show, from one written order | Walk it once with music and lights, with every entrance and exit | kar-fc-chk |

For wireless trouble that is not about costumes, see [dropouts](/mics/#mi-wl-drop).

[[TABLE:kar-air|Aerial, circus and fire acts: who may do it]]

| id | What you see | Risk | Do this | Then | Source |
|---|---|---|---|---|---|
| kar-ci-hang | Performer asks to hang silks or a hoop from a beam, a truss or a lighting bar | The point may not hold a moving person | Say no for now. A qualified rigger or flying director decides, not the DJ, the bar or the act alone | Before any show: the load worked out, a rescue plan, a rehearsal | kar-ont-fly kar-actsafe |
| kar-ci-stuck | An aerial performer is hanging and cannot get down | Every rig needs its own way to get someone down | Stop the show and keep people out from under them. The rigging crew runs its rescue plan | If there is no plan or no crew, call your local emergency number | kar-ont-fly kar-actsafe |
| kar-ci-costume | A costume, wig or prop is new tonight | It can get in the way of the harness | Show it to the flying director before the act goes up | Nothing is attached to the harness without their yes | kar-ont-fly kar-actsafe |

Fire acts, sparks and candles on stage are in [special effects](/special-effects/#fx-w-flame). A UK circus guide says low light trips people on steps and seating, and asks for a warning before the lights go down.[^kar-circus]

[[TABLE:kar-family|Children and family events]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| kar-ch-loud | Parents say it is too loud for the children | Loud sound for too long damages hearing | Stand an arm's length from someone. If you have to shout, turn it down | Measure it. At 85 dBA and above, ears need protection. For some people, less than that | kar-nidcd |

Also see [strobe questions](/odd-nights/#on-strobe-ask), [songs with swearing](/odd-nights/#on-wrongtrack), [children by the speakers](/odd-nights/#on-subs-close) and [a lost child](/odd-nights/#pp-child).

[[TABLE:kar-tv|Watch parties, film nights and big screens]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| kar-tv-late | Commentary does not match the lips or the ball, LG or Samsung TV into the PA | The TV needs time for the picture, and the sound takes another road | LG: Sound, Additional Settings, AV Sync Adjustment. Samsung: Sound, Expert Settings, Digital Output Audio Delay | On Samsung that setting works only over HDMI-eARC or SPDIF. The page is for its Australian models | kar-lg-sync kar-sam-sync |
| kar-tv-bt | Sound is late from a Bluetooth speaker | The wireless link is slow | Use a cable. Samsung says no setting fixes this on its TVs | - | kar-sam-sync |
| kar-tv-ads | Lips are out only on some adverts or one channel | It was sent out that way | Leave the settings alone | If it is one box or player, look at that box | kar-lg-sync kar-sam-sync |
| kar-tv-rights | Sports channel in the bar comes from somebody's home account | Home subscriptions are not for public places | Get the business subscription from each broadcaster | A UK licensing lawyer says pubs that do it can be fined | kar-gov-film kar-ma-wc |
| kar-tv-film | Film night is planned from a home streaming account or a disc | Buying or renting a film does not include showing it in public | Ask the film's distributor or a licensing company before you advertise | In the UK you need permission whether or not you sell tickets | kar-gov-film kar-filmbank |
| kar-tv-crowd | Everyone packs into one corner to see the match | The screen is in the wrong place | Put screens where people can stop without blocking a way through | Use tickets for big games, and turn people away when you are full | kar-bolton |

[[TABLE:kar-games|Game tournaments and consoles]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| kar-gm-lag | Players say the game reacts late on a Samsung TV | The TV is working on the picture first | Turn on Game Mode in the TV settings | If it is not offered, try another HDMI socket | kar-sam-game |
| kar-gm-ps5 | PlayStation 5 is black in the capture card or stream | HDCP copy protection is on | Plug it straight into a TV, go to Settings, System, HDMI and turn HDCP off | Then connect the capture card | kar-elg-4ks |
| kar-gm-ps5snd | PlayStation 5 picture is in the stream, game sound is gone | A headset is plugged into the controller, and it takes all the sound | Unplug the headset from the controller | Plug it into the streaming computer | kar-elg-4ks |
| kar-gm-switch | Nintendo Switch is in the dock, TV is blank | The dock, the adapter or something in between | Unplug the dock and adapter for 30 seconds, then plug the HDMI cable straight into the TV | Take out splitters and sound bars. Try another cable and TV socket | kar-nin-sw |
| kar-gm-lite | A Switch Lite will not show on the TV | That model has no TV mode | Use another Switch | - | kar-nin-sw |
| kar-gm-switch2 | Switch 2 charges in the dock, no picture on the TV | It is on the power adapter of the older Switch, model HAC-002 | Use the Switch 2 adapter | Another adapter has to meet the power needs printed on the Switch 2 box | kar-nin-sw2 |
| kar-gm-xbox | Xbox Series X is on, screen is black on this TV | It is sending a picture the TV cannot show | Try another HDMI cable, then another socket on the TV | Start it in low resolution, then set the picture to match the TV | kar-xb-ifix |
| kar-gm-joy | Joy-Con controllers keep dropping, original Switch | The console is behind the TV, under metal or near other wireless gear | Move the console into the open, four feet or more from other wireless gear | Update the console and the controllers. If only one drops, that one needs repair | kar-nin-joy |

[[TABLE:kar-score|Wireless scoreboards, Daktronics All Sport]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| kar-sb-dead | Scoreboard is blank or ignores the console | The console is on the wrong broadcast or channel | Turn both off. Turn the scoreboard on and watch it. At the end of its start-up it shows something like b1 c1 | Turn on the console, press CLEAR, pick the sport code, press CLEAR again and enter the same two numbers | kar-dak-radio |
| kar-sb-gen | Broadcast and channel match and the board is still blank | A Gen V console and a Gen VI receiver, or the other way round | Use a console of the same generation as the receiver | Ask Daktronics which ones match | kar-dak-gen |
| kar-sb-skip | Clock or score blanks, skips or pauses during the game | The console has no clear view of the board | Move the console to where you can see the board | In a press box, open the window. Low-E glass gets in the way of the radio | kar-dak-los |
| kar-sb-batt | Scoreboard loses the console toward the end of the game | The batteries of the 12 V console are weak | Run the console from the 12 V adapter kit | Replace the batteries | kar-dak-batt |
| kar-sb-recv | Scoreboard starts up but shows no broadcast or channel | The radio receiver inside has come unplugged, or is in the wrong socket | Call whoever services the board | Tell them if the receiver has no power lights | kar-dak-unpl |

[[TABLE:kar-chat|Chat on a live stream]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| kar-lc-none | No live chat on your YouTube stream | Chat is turned off, or the stream is set as made for kids | Click Edit, Live chat, Enable live chat. It works after the stream has started | YouTube may also turn chat off when users report a stream that breaks its rules | kar-yt-mod2 kar-yt-chat |
| kar-lc-fast | YouTube chat runs too fast to read | No limit between messages | Click Edit, Customization and check Slow mode under Message delay | Let only subscribers write. Both can be on at once | kar-yt-mod2 |
| kar-lc-abuse | One person keeps posting abuse in YouTube chat | - | Click More next to the message, then Hide user | YouTube does not tell them. It hides their comments on your channel as well | kar-yt-mod2 |
| kar-lc-held | YouTube holds messages that nobody else can see | Moderation is set to Basic or Strict | Pick Show or Hide on each one. Left alone, it stays hidden | Settings, Community moderation, Content controls has the setting | kar-yt-mod2 |
| kar-lc-busy | Nobody can watch the chat while you play | There is no moderator | YouTube Studio: Settings, Community moderation, User management. Add someone you trust | Do it before the stream | kar-yt-mod2 |
| kar-lc-raid | Twitch raid floods the chat with insults | A hate raid | Turn on followers-only mode. Use /clear to empty the chat | Ban and report the accounts. In the stream settings, allow raids only from teammates and channels you follow | kar-sl-raid |

[[TABLE:kar-press|Photo, video and press crews]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| kar-vc-line | Your feed distorts in the video crew's camera, and the PA hums | Line level into a camera made for mic level, and its power supply is noisy | Put a passive DI box between a spare aux output and the camera | A press box (mult box) does the same for many crews | kar-psw-mult |
| kar-vc-quiet | Press box gives the crews almost nothing | A mic is plugged straight into a passive box | Feed it line level from the desk | The box drops the level by 40 dB or so. The crews get mic level | tlk-press |
| kar-vc-noise | Every crew has the same buzz | One bad plug or cable is feeding noise back | Listen to one output and plug the crews in one at a time | Keep spare cables and adapters in a bag by the box | tlk-press |
| kar-vc-level | Crews keep asking for more or less level | They have nothing to set their levels to | Send tone to the box at +4 dB and let everyone set up on it | - | tlk-press |
| kar-vc-forest | Ten mics are taped to the lectern at a launch | Every crew brought its own | Give them one feed from a mult box | Put it near the lectern, in the open, where crews can reach it | kar-bb-press tlk-press |

For streams that drop or sound wrong online, go to [streaming](/stream/).
