## No sound

[[TABLE:no-sound|No sound]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| ns-new-dj | Next DJ plugs in, nothing comes out | The channel's input selector is still on the last source | Set the selector to the input they plugged into: line, phono, digital or USB | Raise the trim until the channel meter peaks around 0 dB | djma9-man djmv5-man |
| ns-everything | Nothing from any channel | Master down, master muted, or the PA has no power | Raise the master fader slowly and release any mute | Check every box has a power light, then the cables between mixer and amps | yam-live1 |
| ns-one-side | Only the left or only the right side plays | A cable. Yamaha calls cables the first suspect | Reseat both ends of the cable to the dead side, with the amps off | Swap left and right at the mixer output. If the dead side moves, the mixer's output is bad. If it stays, the fault is after the mixer | yam-live1 ms-ww |
| ns-side-stays | Swapped left and right at the mixer, the dead side did not move | The cable to the amp, the amp channel or the speaker on that side | Put in a cable you know works. Then check the volume on that amp or powered speaker | Check the amp is not in protect, then swap the speaker cables at the amp with it switched off | yam-live1 ms-ww |
| ns-speakon | One speaker dead after someone moved it | Speaker connector not turned until it locks | Turn the amp off, push the Speakon in and twist until it locks | Try the cable from the other side | yam-live1 |
| ns-laptop-itself | Music comes out of the laptop, not the PA | The laptop is still set to its own speakers | In the DJ software, pick the mixer or interface as the audio device | On a Mac: System Settings, Sound, Output. On Windows: the speaker icon, then the arrow beside the volume slider | apple-audio ms-nosnd rb-faq5 |
| ns-hdmi | Laptop sound vanished when the projector or screen was plugged in | The computer may be using the display as its sound output, and the display may have no speakers | Pick the audio interface again as the output | Set it as the default device in the system sound settings | ms-nosnd |
| ns-rekordbox | rekordbox plays, no sound | Wrong audio device, or a mixer mode that does not match the setup | [Preferences] > [Audio] > [Audio], check the device | In PERFORMANCE mode check [Mixer Mode] and [Output channels] on the same tab | rb-faq5 |
| ns-usb-mixer | Laptop is on the mixer by USB, waveforms move, channel meter does not | The channel is not switched to USB, or the software is sending to another device | Set the channel's input selector to the USB port the laptop is in | Select the mixer in the software's audio settings. Plug in direct, not through a hub | djma9-man djmv5-man |
| ns-djay-route | djay plays from the wrong output, or one deck only in the left or right | Mixer mode was changed by hand and no longer matches the hardware | Settings > Audio Devices > Reset to Defaults | Reselect the output device | djay-audio |
| ns-vdj-asio | VirtualDJ says "Error in ASIO Sound Driver" | Sound settings do not match the sound card | Connect the sound card before starting VirtualDJ, then check CONFIG > Sound Setup | On Windows, set the default playback device back to the built-in card. Being the default can stop a card running as ASIO | vdj-asio |
| ns-controller-master | Controller, channel fader up, no sound | The master gain on the controller is down | Turn up the master gain | Check the speakers are on the master output pair | numark-mtp |
| ns-booth-only | Room is fine, the booth monitor is silent | Booth level is down, or the booth output is attenuated in the menu | Turn up the booth level knob | On a DJM, check [BOOTH OUT] [ATT.] in the Utility settings, then the monitor's own power and volume | djma9-man |
| ns-dirty-plug | Sound comes back when the plug is wiggled | Dirt on the plug, or a worn RCA | Wipe the plug and socket and reseat | Move to a balanced output if the mixer has one. RCA grounds wear loose under heavy use | djma9-man yam-live1 |
| ns-aux-monitor | A stage monitor on an aux send is silent, the PA is fine | The aux send is down on the channel or at its master | Set the channel's aux send to 12 o'clock and bring up the aux master slowly | Check the aux is pre-fader, then swap aux output cables | yam-live1 |
| ns-loud-tab | Windows laptop, one app silent | That app is muted in the volume mixer | Open the volume mixer from the speaker icon and look for a muted slider | Check the device is enabled under More sound settings | ms-nosnd |

### One side only

Test with something playing in the center at a low master level. Swap one thing, listen, then decide. If the dead side moves when you swap left and right at the mixer, the fault is before the plugs you swapped: the mixer. If it stays, it is after them: the cable to the amp, the amp, the speaker cable or the speaker on that side.[^ms-ww] Yamaha's guide reads the first swap the other way round.[^yam-live1] The signal can only move with the plug, so this page does not follow it there.

### When it is the whole room

If every light on every amp went out together, or a siren is going, stop walking the mixer. It may be the power, the fire system, or a sound level limiter, which can be wired to cut the mains.[^fs-sentry] None of those are fixed at the booth.

### Silent disco

[[TABLE:ms-sd|Silent disco headphones]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| ms-sd-one | One pair of headphones is silent, the others work | It is off, turned down or on a channel nobody is sending | Check its power, its volume and its channel | Swap it for a charged pair | ms-soundoff ms-sil-batt |
| ms-sd-all | Every pair of headphones is silent | The transmitter is off, or nothing is reaching it | Look for the transmitter's power light, then check its channel | Check the mixer's volume and the cable between the two | ms-soundoff ms-silact |
| ms-sd-wrong | Headphones play the other DJ, or nothing at all | They are on the other channel | Switch the channel on the headphones and match the LED color | Check that each transmitter is on. Each one works on its own | ms-silact ms-sil-fuzz |
| ms-sd-cut | Silent disco sound cuts out across the room | The transmitter is low, off to one side or behind metal | Put it in the middle of the room, higher than the crowd | Push both ends of its audio cable home | ms-silact ms-sil-fuzz |
| ms-sd-edge | Headphones cut out only at the far end | Too far from the transmitter | Move the transmitter closer to the middle | On a Retekess TA003 or TA004, check it is on the high setting | ms-silact ms-ret-faq |
| ms-sd-fuzz | Static or fuzz in all the headphones | Something is blocking the radio, or other radio gear is close | Raise the transmitter and move it off metal | Move it away from the wireless mic receivers and other transmitters | ms-sil-fuzz |
| ms-sd-batt | Headphones fade or switch off late in the night | Battery is flat | Swap the pair for a charged one | Switch off the pairs nobody is wearing | ms-sil-batt |
| ms-sd-txbatt | Retekess TA003 or TA004: all headphones die at once | The transmitter ran on its battery and that is flat | Charge the transmitter | It runs about 5 hours on battery. The headphones run about 8 | ms-ret-faq |
| ms-sd-pair | Retekess TA003 or TA004: how to pair more headphones | There is no pairing | Press TUNE on the headphones until the channel matches | - | ms-ret-faq |
