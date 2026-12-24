## It sounds wrong

[[TABLE:sounds-wrong|It sounds wrong]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| sw-master-red | Distorted in the whole room, mixer in the red | Master output too hot | Turn the master down until the peaks sit around 0 dB | Then turn the PA up at the amps or processor, by whoever runs it | djma9-man djmv5-man |
| sw-channel-red | One channel distorted, others clean | Trim too high on that channel | Turn the trim down until peaks sit around 0 dB | Lower the output of the source if the trim is already low | djma9-man xone23-man |
| sw-green-dirty | Meters look fine, still distorted | Distorted before it reached the mixer, or after it | Listen in the headphones. Dirty there means the source or the file | Clean there means the amps, the processor or a speaker | cdj3k-man mnm-blow |
| sw-line-phono | Loud, harsh and bassy from a CD player or laptop | A line-level source in a phono input | Set the input switch to line, or move the plug to the line input | Trim down first. It will be loud | xone23-man |
| sw-phono-line | Turntable is distorted and the trim does nothing | The turntable has its own phono stage and is plugged into PHONO | Move it to a LINE input | Or set the turntable's PHONO/LINE switch to PHONO | djma9-man djm250-man |
| sw-vocals-gone | Music plays but the vocals are missing or far away | A stereo signal went into one mono balanced input, so left and right cancel | Unplug one side. If the vocal comes back, that is it | Split left and right to two inputs, or two speakers | jbl-phase |
| sw-aux-cable | A phone on a mini-jack cable into a powered speaker sounds hollow | Same thing. A stereo plug fits a balanced socket and is wired differently | Use a cable that splits to two mono plugs | Go through a mixer channel instead | jbl-phase |
| sw-no-highs | One speaker is dull, no cymbals | Dead tweeter or horn in that box | Listen close to that box and then to its twin | Swap the feed between the two. If the dullness stays with the box, it needs service | mnm-blow yam-live1 |
| sw-low-rattle | Rattle or scraping on bass notes | A damaged woofer or a loose coil | Turn that box down and listen at low level | If it is dirty at low level too, stop using the box | mnm-blow |
| sw-too-quiet | Clean but too quiet with the mixer at full | An output attenuator, or the amps are turned down | On a DJM check [MASTER OUT] [ATT.] in the Utility settings | Check the amp volume, then ask who set the processor | djma9-man yam-live1 |
| sw-crush | Gets louder, then stops getting louder and pumps | A limiter is holding it | Turn the mixer down until the pumping stops | Do not change the limiter. Find who set it | djma9-man xone23-man |
| sw-mono | Stereo effects do nothing, everything is in the middle | An output is set to mono | On a DJM-A9 check MONO/STEREO under [MASTER OUT] | Leave it if the room is run in mono on purpose. Ask first | djma9-man |
| sw-bt-phone | Audio on a Mac turned thin and quiet over Bluetooth | An app opened the headphones' microphone and Bluetooth dropped to its two-way mode | Quit the app that is using the microphone | Reselect the headphones in Sound | apple-bt |
| sw-record-red | The recording is distorted, the room was fine | Recording level too high | Turn the recording level down until the meter stops hitting red | Record again. A clipped file stays clipped | rb-faq5 |
| sw-enhance | Windows laptop sounds processed or pumps | Audio enhancements are on | Settings > Sound, pick the device, set Audio enhancements to Off | Restart the DJ software | ms-nosnd |
| sw-slow | Music sounds slow and torn up on a controller | USB buffer too small for the computer | Raise the USB buffer size or latency in the software | Close everything else that is running | numark-mtp motu-win |
| sw-fx-return | The effects unit is distorted, the dry sound is clean | The effects unit's own level is too high | Turn down the output on the effects unit | Then the send level into it | djma9-man |
| sw-late-night | It sounds duller and quieter than at doors, meters unchanged | Your ears. They compress when it is loud for long | Step out for a few minutes and listen again | Do not chase it with the master. The cones are hot too | xone23-man |

### Red is not loud

The red lights mean the signal has run out of room. Turning up past there adds distortion and no volume.[^xone23-man] The maximum volume is set by the amps and speakers.

The makers do not agree on a target. AlphaTheta says peaks around 0 dB on its DJMs.[^djma9-man] Allen & Heath says average around 0 with beats lighting +3 to +6 on the Xone:23.[^xone23-man] Go by the mixer in front of you.

### Source, mixer or PA

Headphones settle it. They tap the sound inside the mixer, before the PA. If it is wrong in the headphones, nothing after the mixer is to blame.

For what the speakers are doing, see [The Stack](https://stack.cold.fyi/).
