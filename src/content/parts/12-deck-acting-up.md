## The deck is acting up

[[TABLE:deck|Deck faults]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| dk-loop | Deck repeats a few beats and will not respond | Emergency Loop. The track cannot go on, or the next one cannot start | Bring in another deck | Load any track to clear it | cdj3k-man xdj1000 |
| dk-noload | Cannot load a track onto a playing deck | Load lock is on | Pause it, then load | Set LOAD LOCK to UNLOCK in the Utility settings | cdj3k-man cdj3x |
| dk-noeject | CDJ-3000X will not let go of a track | Eject lock is on | Pause it | Eject/Load Lock in the Utility settings | cdj3x |
| dk-reverse | Track plays backward | The direction lever is on REV | Flip it to FWD | | cdj3k-man |
| dk-slip | Track jumps ahead when you let go of a loop or scratch | Slip mode is on | Press SLIP so it goes off | Loading a track also turns it off | cdj3k-man |
| dk-touch | Touching the top of the wheel does not stop the track | Deck is in CDJ mode, not Vinyl | Press JOG MODE | On Denon DJ, press Vinyl | cdj3k-man engine54 |
| dk-stops | Track stops when you brush the wheel | Vinyl mode. That is what it does | Press JOG MODE | Touch the side of the wheel, not the top | cdj3k-man engine54 |
| dk-brake | Track winds down slowly after pause | VINYL SPEED ADJ. is set to slow | Turn the TOUCH/BRAKE knob clockwise. That is faster | On Denon DJ, the knob is Stop Time | cdj3k-man engine54 |
| dk-tempo-dead | Tempo slider does nothing | Tempo Reset is on, or Beat Sync has the tempo | Press TEMPO RESET so its light goes off | Press BEAT SYNC so it goes off, then move the slider until it catches | cdj3k-man |
| dk-tempo-wild | A tiny move of the slider changes the speed a lot | Tempo range is on WIDE | Press the range button until it says 6 or 10 | | cdj3k-man |
| dk-tempo-stop | Track stops when the slider is at the end | On WIDE, the end is minus 100 per cent | Move the slider back | Change the range | cdj3k-man |
| dk-pitch | Voices go high or low with tempo | Master Tempo is off | Press MASTER TEMPO | | cdj3k-man |
| dk-key | Song plays in the wrong key | Key Sync or Key Shift is on | Press KEY SYNC so it goes off | Touch KEY SHIFT on the screen, then RESET | cdj3k-man |
| dk-latecue | Hot cue fires late | Quantize is waiting for the beat | Press QUANTIZE so it goes off | Fix the beat grid in rekordbox later | cdj3k-man |
| dk-noquant | Quantize, sync or beat loops do nothing | The track was not analyzed | Do it by hand | Analyze it in rekordbox | cdj3k-man |
| dk-cue | Track will not go back to the cue | No cue point set | Pause where you want it and press CUE | | cdj3k-man |
| dk-screen-dark | Screen is dark | Standby. It sleeps after four hours alone | Press anything | Set AUTO STANDBY to OFF | cdj3k-man |
| dk-touchscreen | Touch screen presses the wrong thing | Calibration is off | Use the buttons and the browse knob | TOUCH DISPLAY CALIBRATION in the Utility settings | cdj3k-man |
| dk-touch-start | Touch screen is so far off you cannot reach the menu | Same | On an XDJ-1000MK2, hold OUT while switching on. It goes straight to calibration | Service | xdj1000 |
| dk-settings | Settings go back every night | The deck was turned off too soon after the change | Change them, then wait 10 seconds before power off | | cdj3k-man |
| dk-weird | Deck is stuck or doing something odd | It needs a restart. The maker says this first | Take the stick out properly. Power off. Power on | If it goes on, service | cdj3k-man cdj3x |
| dk-static | Deck or mixer froze after a static shock | Static | Unplug the power lead and plug it in again | On an XDJ-1000MK2, wait a minute before you turn it on | djm750-man djm900n2 xdj1000 |
| dk-noise | Noise or distortion from one deck | Not connected properly to the mixer, or a TV too close | Push its audio cables in at both ends | Move the TV or turn it off | cdj3k-man |
| dk-wave | No waveform scale on a very long track | It is over 15 minutes. That is normal | Play it | | cdj3k-man |
| dk-sizemode | Search takes for ever to reach the next track | Auto Cue is looking through long silence | Wait 10 seconds. It gives up by itself | Turn Auto Cue off | cdj3k-man |
| dk-disc | CD will not read | Dirty or cracked disc | Clean it. Try another | If all discs fail, service | cdjnxs-err cdj2k-err |
| dk-disc-stuck | Disc will not load or come out, E-9101 | The disc drive did not finish loading or ejecting in time | Play from USB | Service, if the code comes back | cdjnxs-err |
| dk-motor | SC6000M platter does not turn | Motor button is off | Press Motor | | engine54 |
| dk-bt | Bluetooth audio to an all-in-one drops out | Distance, something in the way, or its own Wi-Fi | Move the phone closer | On an XDJ-AN, turn Wi-Fi off or set it to 5 GHz | xdjan-man xdjaz |

### Take it out of the set

If a restart does not fix it, stop trying. Move to the other deck, tell the next DJ, put tape on it. After a restart, the manual's next step is the dealer or a service company.[^cdj3k-man]

## Error messages and codes

[[TABLE:error-codes|Deck and rekordbox error messages, as of December 2026]]

| id | Exact text | Product | What it means | What to do | Source |
|---|---|---|---|---|---|
| ec-8302-3000x | E-8302 CANNOT PLAY TRACK | CDJ-3000X | The audio file cannot be read. It may be damaged | Try it in another player | cdj3x |
| ec-8302-az | E-8302 CANNOT PLAY TRACK | XDJ-AZ, XDJ-AN, XDJ-RX3, OPUS-QUAD, OMNIS-DUO | Same | Same | xdjaz xdjan-man xdjrx3 opus2 omnis |
| ec-8302-1000 | E-8302 CANNOT PLAY TRACK(\*\*\*\*) | XDJ-1000MK2 | Same. The brackets hold an extra code the manual does not explain | Same | xdj1000 |
| ec-8304-new | E-8304 or E-8305 UNSUPPORTED FILE FORMAT | CDJ-3000X, XDJ-AZ, XDJ-AN, XDJ-RX3, OPUS-QUAD, OMNIS-DUO, XDJ-1000MK2 | The deck does not play that kind of file | Load something else | cdj3x xdjaz xdjan-man xdjrx3 opus2 omnis xdj1000 |
| ec-7201-nxs | E-7201 CANNOT READ DISC | CDJ-2000NXS | The disc's contents list cannot be read | Clean or change the disc | cdjnxs-err |
| ec-7201-2000 | E-7201 TOC READ ERROR | CDJ-2000 | Same | Same | cdj2k-err |
| ec-8301-nxs | E-8301 CANNOT READ DISC | CDJ-2000NXS | A disc that cannot be played | Change the disc | cdjnxs-err |
| ec-8302-nxs | E-8302 CANNOT PLAY TRACK(\*\*\*\*) | CDJ-2000NXS | A file on disc, SD or USB cannot be read | Try it in another player | cdjnxs-err |
| ec-8303-nxs | E-8303 CANNOT PLAY TRACK | CDJ-2000NXS | Same | Same | cdjnxs-err |
| ec-8304-nxs | E-8304 or E-8305 UNSUPPORTED FILE FORMAT | CDJ-2000NXS | Wrong format | Replace the file | cdjnxs-err |
| ec-83-2000 | E-8301, E-8302 or E-8303 PLAYER ERROR | CDJ-2000 | A disc that cannot be played | Change the disc | cdj2k-err |
| ec-8304-2000 | E-8304 DECODE ERROR | CDJ-2000 | A file that cannot be played | Replace the file | cdj2k-err |
| ec-8305-2000 | E-8305 DATA FORMAT ERROR | CDJ-2000 | Wrong format | Replace the file | cdj2k-err |
| ec-8306-2000 | E-8306 NO FILE | CDJ-2000 | The track is in the playlist and has been deleted from the stick or card | Load another. Export the stick again later | cdj2k-err |
| ec-9101 | E-9101 MECHANICAL TIMEOUT | CDJ-2000NXS | The disc drive did not finish loading or ejecting in time | Service, if it comes back | cdjnxs-err |
| ec-onelib | rekordbox OneLibrary (Device Library Plus) not found! | XDJ-AN | The stick has only the old library | Convert it in rekordbox | xdjan-man |
| ec-dlp | rekordbox Device Library Plus not found! | OMNIS-DUO | Same | Same | omnis |
| ec-agent | Communication with rekordboxAgent failed. | rekordbox 6 | An anti-virus or VPN program is blocking part of rekordbox | Turn the VPN off. Allow rekordbox and rekordboxAgent | rb-ts6 |
| ec-memory | Analysis Failed. There is not enough memory available. | rekordbox 6 and 7 | The laptop is out of memory | Close the browser and everything else. Load again | rb-c-trouble-shooting-7 rb-ts6 |
| ec-nonsecure | Non-secure connection | rekordbox 7.2.20 and 6.8.8 on | A deck without the security fix is on the link network | Check it is one of yours, then OK | rb-c-trouble-shooting-7 |
| ec-smartscreen | Windows protected your PC | rekordbox installer | Windows does not know the file yet | More info. Check the publisher is AlphaTheta Corporation. Then Run anyway | rb-c-trouble-shooting-7 |
| ec-copying | Copying music files | rekordbox 7 | 50 or more files are missing from where they were | File, Display All Missing Files, relocate or delete | rb-c-trouble-shooting-7 |

A code that is not here, or one that comes back after you do what it says, is one for the shop that sold the deck or a service station. That is what the manuals say too.[^xdj1000][^cdjnxs-err]
