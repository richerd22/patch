## It sounds wrong

[[TABLE:sounds-wrong|It sounds wrong]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| sw-master-red | Distorted in the whole room, mixer in the red | Master output too hot | Turn the master down until the peaks sit around 0 dB | If the room is now too quiet, talk to whoever runs the PA. The amps and speakers set the top volume, not the mixer | djma9-man djmv5-man xone23-man |
| sw-channel-red | One channel distorted, others clean | Trim too high on that channel | Turn the trim down until peaks sit around 0 dB | If the EQ is turned up, bring it back to the middle | djma9-man xone23-man |
| sw-green-dirty | Meters look fine, still distorted | Distorted before it reached the mixer, or after it | Listen in the headphones. Dirty there means the source or the file | Clean there points to the amps, the processor or a speaker | djma9-man mnm-blow |
| sw-line-phono | Loud and distorted from a CD player or laptop | A line-level source in a phono input | Set the input switch to line, or move the plug to the line input | Set the trim again afterwards, by the meter | xone23-man |
| sw-phono-line | Turntable is distorted and the trim does nothing | The turntable has its own phono stage and is plugged into PHONO | Move it to a LINE input | Or set the turntable's PHONO/LINE switch to PHONO | djma9-man djm250-man |
| sw-vocals-gone | Music plays but the vocals are missing or far away | A stereo signal went into one mono balanced input, so left and right cancel | Look for one stereo cable going into one balanced input. That is the wrong cable | Split left and right to two inputs, or two speakers | jbl-phase |
| sw-aux-cable | A phone on a mini-jack cable into a powered speaker, and the voices are gone | Same thing. A stereo plug fits a balanced socket and is wired differently | Use a cable that splits left and right to two plugs, one for each input | Or send left to one speaker and right to another | jbl-phase |
| sw-no-highs | One speaker is dull, no cymbals | The tweeter in that box may be blown | Listen close to that box and then to its twin | Swap the feed between the two. If the dullness stays with the box, it needs service | mnm-blow yam-live1 |
| sw-low-rattle | Rattle or scraping on bass notes | A torn cone, a burned coil, or something loose such as the grille | Turn that box down and listen at low level | If it is dirty at low level too, stop using the box | mnm-blow |
| sw-too-quiet | Clean but too quiet with the mixer at full | An output attenuator, or the amps are turned down | On a DJM check [MASTER OUT] [ATT.] in the Utility settings | Check the amp volume, then ask who set the processor | djma9-man yam-live1 |
| sw-crush | You push the level and it stops getting louder | A limiter may be holding it | Turn the mixer down | Do not change the limiter. Find who set it | djma9-man xone23-man |
| sw-mono | Stereo effects do nothing, everything is in the middle | An output is set to mono | On a DJM-A9 check MONO/STEREO under [MASTER OUT] | Leave it if the room is run in mono on purpose. Ask first | djma9-man |
| sw-bt-phone | Audio on a Mac turned thin and quiet over Bluetooth | An app opened the headphones' microphone and Bluetooth dropped to its two-way mode | Quit the app that is using the microphone | Reselect the headphones in Sound | apple-bt |
| sw-record-red | The recording is distorted, the room was fine | Recording level too high | Turn the recording level down until the meter stops hitting red | Record again. A clipped file stays clipped | rb-faq5 |
| sw-enhance | Windows laptop sounds odd whatever you play | Audio enhancements may be on | Settings > Sound, pick the device, set Audio enhancements to Off | Run the audio troubleshooter in the Get Help app | ms-nosnd |
| sw-slow | Music sounds slow and torn up on a controller | USB buffer too small for the computer | Raise the USB buffer size or latency in the software | Close everything else that is running | numark-mtp motu-win |
| sw-fx-return | The effects unit is distorted, the dry sound is clean | The effects unit's own level is too high | Turn down the output on the effects unit | Then the send level into it | djma9-man |
| sw-late-night | It sounds quieter than at doors, meters unchanged | Your ears. They compress when it is loud for long | Believe the meters, not your ears | Do not chase it with the master. The cones may be hot too, and that adds distortion | xone23-man |

### Red is not loud

The red lights mean the signal has run out of room. Turning up past there adds distortion and no volume.[^xone23-man] The maximum volume is set by the amps and speakers.

The makers do not agree on a target. AlphaTheta says peaks around 0 dB on its DJMs.[^djma9-man] Allen & Heath says average around 0 with beats lighting +3 to +6 on the Xone:23.[^xone23-man] Go by the mixer in front of you.

### Source, mixer or PA

Headphones settle it. They tap the sound inside the mixer, before the PA. If it is wrong in the headphones, nothing after the mixer is to blame.

For what the speakers are doing, see [The Stack](https://stack.cold.fyi/).

### Recording the set

[[TABLE:ms-rec|Recording is silent, distorted, split or lost]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| ms-rec-rbsil | rekordbox recorded the set and the file is silent | The recording level is at zero, or the wrong input is picked | Turn up the recording level knob and watch its meter | Preferences, Audio, Input channels, Input Record. Pick your mixer | rb-faq5 |
| ms-rec-rbstop | rekordbox stopped recording in the middle of the set | It stops by itself after 20 seconds of silence | Start it again | Preferences, Recordings. Set the start and stop to the button | sw2-rb-man |
| ms-rec-rbsplit | rekordbox cut the recording into many files, or never split it | The silence settings do not fit the music | Too many files: lower Silence Level Threshold | Then make When silence continues for longer. Do the opposite if it never splits | rb-faq5 |
| ms-rec-ser | Serato recording is silent or distorted | Wrong recording input, or the level is in the red | Pick MIX in the REC panel | Set the level so the meter sits high in the yellow | sw2-serato-g4m |
| ms-rec-serlost | Serato recording is gone after closing the program | It was never saved | Look for the Recording temp folder | Next time type a name and press SAVE before you close it | sw2-serato-g4m |
| ms-rec-nomic | The MC is missing from the recording | The mixer is set to leave the mic out of REC OUT | DJM-A9: Utility, MIC TO REC OUT, EXCLUDE MIC to OFF | Recording over USB: pick REC OUT with MIC | djma9-man |
| ms-rec-line | Mixer into a handheld recorder is badly distorted | A line signal is going into a mic input | Set the recorder's input to line | Zoom H4essential: use TRS plugs, not XLR. Zoom H5: turn PAD on | ms-dr40xp ms-h4ess ms-h5 |
| ms-rec-hot | Recorder still distorts with its input turned down | The signal is too hot before it gets there | Turn down the output that feeds the recorder | On a Zoom H5 check PAD as well | ms-dr40xp ms-h5 |
| ms-rec-level | What level to record a set at | Makers differ | Loudest part of the night at about -12 dB on a Zoom H5 | Audacity's manual says peaks around -6 dB | ms-h5 ms-aud-rec |
| ms-rec-wont | Handheld recorder will not start | HOLD is on, the card is locked or full, or it is only paused | Slide HOLD off, then check the lock tab on the SD card | Tascam DR-40XP: a blinking REC light means paused | ms-h5 ms-dr40xp |
| ms-rec-two | One long set came out as two or more files | The recorder starts a new file at 2 GB | Keep every part. The sound runs on into the next file | On a Zoom H4essential there is no gap between them | ms-h4ess ms-h5 ms-dr40xp |
| ms-rec-dead | Recorder lost power and the file will not play | The take was cut off before it was finished | Zoom H4essential: play it on the recorder, which repairs it | Zoom H5: PROJECT, REBUILD, for a multi-file project | ms-h4ess ms-h5 |
| ms-rec-phantom | About to plug a mixer into a recorder's XLR sockets | Phantom power may be on | Switch phantom off on the recorder first | - | ms-dr40xp |
| ms-rec-mac | Mac records a flat line from the mixer | The app has no permission to use audio inputs | Quit it. System Settings, Privacy & Security, Microphone, on | Open the app and try again | ms-ap-rec |
| ms-rec-skip | Audacity recording has little gaps in it | The disk cannot keep up | Record to the laptop's own drive, not a USB one | Close everything else and minimize the window | ms-aud-rec |
| ms-rec-crash | Audacity crashed in the middle of recording | It may still have it | Open it again and press Recover Selected | Save the project straight away. Discard cannot be undone | ms-aud-crash |
| ms-rec-phone | Recording the mixer on an iPhone or iPad | It needs a mixer that sends sound over USB, or an audio interface | DJM-REC and one USB cable, on a mixer that app lists | Update the mixer's firmware first | ms-djmrec |
