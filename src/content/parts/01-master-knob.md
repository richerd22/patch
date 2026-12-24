## Start at the master knob

[[TREE:walk-back|Walk it back, one stage at a time]]

| id | Ask | Yes | No | Source |
|---|---|---|---|---|
| walk-meter | Is the mixer's master meter moving? | > walk-master The sound reaches the master. Look after it. | > walk-channel The sound stops before the master. Look before it. | djma9-man djmv5-man |
| walk-master | Is the master level knob up and the output not muted? | > walk-amps Past the mixer, then. | Turn the master up slowly. Release any mute. | yam-live1 xone23-man |
| walk-amps | Do the amps or powered speakers have power lights? | > walk-cable They have power. Check what feeds them. | Check the plug, the power strip and its switch, then the strip's own breaker. If that has gone, too much may be plugged into the strip. Find out who looks after the power. | yam-live1 |
| walk-cable | Is the cable from the mixer output seated at both ends, in the master output and not the booth or record output? | Swap that cable for one you know works. If there is still nothing, look at the amps. | Turn the amps or powered speakers off, seat the cable, turn them back on. | yam-live1 |
| walk-channel | Is the channel meter moving? | > walk-fader The source is fine. It stops inside the mixer. | > walk-source Nothing is coming into the channel. | xone23-man djma9-man |
| walk-fader | Is the channel fader up, and the crossfader on that channel's side or set to THRU? | Turn the EQ knobs to the middle and the master up slowly. | Raise the fader. Move the crossfader, or set its assign switch to THRU. | xone23-man djma9-man |
| walk-source | Is the input switch on that channel set to the thing that is playing? | > walk-play Right input. Check the source itself. | Switch it. Line, phono and USB are different inputs on the same channel. | djma9-man xone23-man |
| walk-play | Is the deck or laptop really playing, with its own meter or waveform moving? | > walk-srccable It plays, but the mixer hears nothing. | Load another track. If the laptop shows no audio device, pick the mixer in the software's audio settings. | rb-faq5 cdj3k-man |
| walk-srccable | Does the same cable work with another deck or on another channel? | The first deck's output is the suspect. Play from the other deck and carry on. | Replace the cable. | yam-live1 cdj3k-man |

[[TABLE:master-knob|The same walk, flat]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| master-down | Meters are moving on the mixer, nothing from the PA | Master knob or fader is down, or the master is muted | Bring the master up slowly | Check for a master mute, then the volume on the amps or powered speakers | yam-live1 xone23-man |
| master-att | The PA is much quieter than the meters suggest | An output attenuator may be set in the mixer's menu. On a DJM-A9 it is [ATT.] under [MASTER OUT] | Open the Utility settings and read the [ATT.] value | Ask whoever looks after the PA before you change it. It may be there to stop distortion | djma9-man djmv5-man djm250-man |
| wrong-output | Master is up, meters are up, the PA is silent | The PA cable may be in the monitor or booth output, or the two were swapped | Follow the cable from the mixer's master output by hand | Swap it back with the amps off | yam-live1 |
| channel-input | One channel dead, the rest fine | The input selector on that channel is on the wrong input | Set the selector to the source in use | Wipe and reseat the plugs, then try the source on another channel | djma9-man djm250-man |
| channel-trim | Channel meter barely moves | Input level or trim is down | Turn the trim up until the peaks sit around 0 dB | If the trim changes nothing, check the source is on the right input type, line or phono | xone23-man djma9-man |
| crossfader-side | Channel meter moves, the master meter does not | Crossfader is over on the other side | Move the crossfader to the center | Set the crossfader assign switch for the channel to THRU | xone23-man djma9-man |
| eq-killed | Channel plays, very faint or missing a whole band | EQ knobs left all the way down | Put the EQ knobs in the center | Check the filter or color knob is centred too | xone23-man djma9-man |
| source-stopped | No channel meter at all, the deck looks like it is playing | The cable between the deck and the mixer | Reseat both ends | Swap the cable with the deck next to it | cdj3k-man yam-live1 |
| power-loose | A box has no lights at all | A detachable power cable has worked loose | Push the power cable home at the back of the unit | Check the strip's switch and its own small breaker | yam-live1 |
| turn-off-on | A deck or mixer is doing something that makes no sense | You cannot tell from outside. The maker says a restart may bring it back | If nothing is playing through it, turn it off and on again. For a mixer, amps off first | If it comes back, stop using it and get it serviced | cdj3k-man djma9-man bd-stage |

### How to use it

Sound goes source, cable, channel, master, cable, amp, speaker. Start at the master because it splits that line in half and the meter there tells you which half is broken. Meter moving means the fault is after the mixer. Meter still means it is before.

Bill Whitlock's method for chasing noise uses the same order. Start at the input to the power amps and work back toward the source.[^whit-ground]

Yamaha's first question is whether the fault is local or global. One or two dead channels is local. A dead PA is global.[^yam-live1] Do not take the PA apart over one dead channel.

### Two rules while you are in there

Turn the amps or powered speakers off before you plug or unplug anything that feeds them. The pop from a live cable can damage speakers.[^yam-live1]

Change one thing at a time and put it back if it did nothing.

### Then ask what changed

If it worked an hour ago, ask what has moved since. A cable, an input switch, a DJ, an update. Look at the last thing touched before you look at the oldest box in the rack.

For how a booth is wired in the first place, see [The Show File](https://showfile.cold.fyi/).
