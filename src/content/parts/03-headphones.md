## Nothing in the headphones

[[TABLE:headphones|Nothing in the headphones]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| hp-cue-off | No sound in the headphones, PA is fine | The channel's cue button is not on | Press the cue button on the channel you want. It should light | Turn the headphone level up slowly | djma9-man xone23-man |
| hp-mix-master | You hear what the room hears, not the next track | The cue/master knob is turned all the way to master | Turn it toward cue | Check the cue button is lit on the right channel | djma9-man xone23-man ni-hp |
| hp-mix-cue | You hear the next track but not the room | The cue/master knob is all the way to cue | Bring it back toward the middle | On a mixer with a master cue button, press it | djma9-man xone23-man |
| hp-level | Cue is lit, still silent | Headphone level is at zero | Turn it up from zero with the headphones off your ears | Check the plug is pushed all the way in | djuced-hp xone23-man |
| hp-ab | Cue is lit, headphones silent, two-headphone mixer | CUE A feeds PHONES A and CUE B feeds PHONES B. The wrong one is pressed | Press the cue button for the socket you are in | Move the plug to the other socket | djma9-man |
| hp-split | Cue in one ear, the room in the other | Split cue is on. On a DJM the button is MONO SPLIT | Turn the split button off | On a DJM-A9 the default for each socket is also set in the Utility menu | djma9-man |
| hp-one-ear | One ear dead, split is off | A half-seated plug, the adapter or the headphones | Reseat the plug, then try without the adapter | Try another pair | ni-hp djuced-hp |
| hp-dead | Nothing at all, every setting looks right | Dead headphones or adapter | Try another pair in the same socket | Try the headphones on a phone. If they work, the mixer's socket may be the fault | ni-hp |
| hp-trim | Cue is lit but very faint | The channel trim is down. Cue is taken before the fader, not before the trim | Raise the trim until the meter peaks around 0 dB | Check the cue/master knob | xone23-man djma9-man |
| hp-traktor | Traktor: no headphone signal | Output Monitor is not set to the headphone outputs | Preferences > Output Routing, set Output Monitor left and right to the headphone channels | Turn on the headphones button for that deck in the Mixer layout. Check MIX and VOL | ni-hp |
| hp-djuced | DJUCED: no headphone signal | Headphones not assigned to their own outputs | Audio tab: Master to Outputs 1-2, Headphones to Outputs 3-4 | Reset the audio settings to default | djuced-hp |
| hp-djay | djay: no headphones icon in the toolbar | Pre-cueing is not available on this setup. It needs a second output, or a split cable, and a PRO subscription | Settings > Audio Devices, check Pre-Cueing | With one stereo output, choose Split Output and use a DJ split cable | djay-audio |
| hp-in-master | The room hears your cue | Speakers are plugged into the wrong output pair, or surround sound software on Windows is mixing the outputs up | Check the speakers are on the master output | On Windows with a Hercules controller, install its ASIO driver and pick ASIO, not WASAPI | numark-mtp djuced-lat |
| hp-fx | DJUCED: echo or reverb is in the room but not in your headphones | DJUCED adds those effects after the fader. Cue is taken before it | Turn on the master cue and bring the cue/master knob toward master | Leave it. The effect is working | djuced-pfx |
| hp-both-cues | Two tracks in the headphones at once | Cue is still on for the channel that is playing | Turn off the cue button on the channel that is out in the room | Turn the cue/master knob back toward cue | djma9-man |

### Four things, in order

Cue button. Cue/master knob. Headphone level. Plug. Native Instruments and Hercules both list the cue button and the level too, in their own order, along with the output settings in the software.[^ni-hp][^djuced-hp]

### On controllers

The headphones are a second pair of outputs on the same USB sound card. In DJUCED they are 3 and 4. If the software only sees two outputs there is nothing to send the cue to.[^djuced-hp]

Hearing damage is the other risk at this jack. Allen & Heath prints a warning next to the level knob.[^xone23-man] Turn it down before you change channels.
