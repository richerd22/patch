## Turntables and timecode

[[TABLE:turntables|Turntable faults]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| tt-hum | Turntable hums | The ground wire is off | Connect the ground wire to the mixer | Move power leads and lights away from the audio cable. See [hum and buzz](/hum-and-buzz/) | plx-man plxcrss |
| tt-nosound | No sound from one turntable | Headshell is loose, or a plug is loose or dirty | Channel down. Take the headshell off, wipe the contacts, screw it back tight | Push the audio plugs home, and wipe them first | plx-man plxcrss |
| tt-quiet | Turntable is very quiet and thin | Channel is on LINE, or the turntable's own switch is on PHONO and the mixer wants LINE | Set the mixer channel to PHONO | On a turntable with a PHONO/LINE switch, match it to the mixer | plx500 plx-man |
| tt-loud | Turntable is far too loud and distorted | Line level is going into a phono input | Set the turntable's switch to PHONO, or the mixer channel to LINE | The maker says not to plug it into a phono input while the switch is on LINE | plx500 plx-man |
| tt-skip | Needle jumps | Stylus pressure is wrong | Set the balance weight to the pressure the cartridge maker gives | Set anti-skating to match. Then arm height | plx-man plxcrss |
| tt-dust | Needle jumps and there is dust on the tip | Dust on the stylus | Lift the arm. Brush the tip softly | Clean the record too | plx-man plxcrss |
| tt-stuck | Needle stops moving in one groove | Scratch in the record, or something is touching the arm | Lift it past the spot | Move whatever is touching the arm | plx-man plxcrss |
| tt-notouch | Needle will not come down on the record | Arm is out of balance | Balance the arm so it floats level, then set the pressure | | plx-man plxcrss |
| tt-swap | Left and right are swapped | Wires on the headshell are crossed, or the RCA plugs are | Swap the RCA plugs | Check the four headshell wires by color | plx-man plxcrss |
| tt-one | One side only | A bad connection at the cartridge or in the cable | Channel down. Take the headshell off and put it back | Check the audio plugs, then try another headshell | plx-man techtools-tc |
| tt-nopower | Turntable is dead | Power lead or switch | Push the lead in at both ends | Check the switch. On the PLX-CRSS12 it is on the back | plx-man plxcrss |
| tt-static | Turntable acts oddly for no reason | Static, or some other outside influence | Turn it off, wait a minute, turn it on | | plx-man |
| tt-cold | Turntable misbehaves after coming in from the cold | Water has condensed inside | Leave it off for an hour or two in the warm room | | plxcrss |

[[TABLE:ffb-arm|Set up a tonearm from zero]]

| id | Step | Do this | Check | Source |
|---|---|---|---|---|
| ffb-a1 | 1. Get ready | Turntable off, anti-skating at 0, stylus cover off, cue lever down. Hold the headshell while you unlock the arm | The weight sits on the back of the arm with the numbers toward the front | ffb-attf mdl-mk7 |
| ffb-a2 | 2. Balance | Turn the weight until the arm floats level by itself | It drifts neither up nor down | ffb-attf |
| ffb-a3 | 3. Zero | Lock the arm. Turn only the number ring to 0 and keep the weight still | 0 lines up with the center line on the arm | ffb-attf mdl-mk7 |
| ffb-a4 | 4. Tracking force | Turn the whole weight counterclockwise to the grams your cartridge maker gives. The ring turns with it | An AT-VM95E wants 2.0. See [cartridges](/gear-by-model/) for others | ffb-attf |
| ffb-a5 | 5. Anti-skating | Set it to the same number as the force | Technics says to change it to suit how you scratch | plx-man mdl-mk7 |
| ffb-a6 | Slipmat | On an SL-1200/1210 MK7, printed side up. The clear slip sheet goes under it and changes the feel | New platter: take the magnet cover off its underside before you fit it | mdl-mk7 |
| ffb-a7 | 7-inch with a big hole | Put the 45 adapter on the spindle | Speed on 45 | mdl-lp120x mdl-mk7 |

[[TABLE:dvs|Timecode faults]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| dv-circle | Traktor scope circle is not round | Balance weight is wrong, or anti-skating is at zero as well | Set the weight | Set anti-skating to the same number, then press the reset button on the scope | techtools-tc |
| dv-onechan | Traktor sees the record, with the left or right channel missing | Only one side of the signal is arriving | Check the cartridge connections | Check the audio cable and plugs | techtools-tc |
| dv-tiny | Scope shows a tiny dot in the middle with the needle on the record | The input is set for a CD or line signal | Set that input to vinyl or phono | Then calibrate again | techtools-tc |
| dv-huge | Scope is wrong and you are on CD timecode | The input is set for vinyl | Set that input to CD or line | Then calibrate again | techtools-tc |
| dv-music | Scope shows no circle and a normal record is on | It is ordinary music, not timecode | Put the timecode record on | Calibrate again | techtools-tc |
| dv-skip | Traktor says it is skipping | Dirty needle | Clean the needle | Check the arm's weight, and the record for scratches | techtools-tc plx-man |
| dv-wait | Traktor says it is waiting for the signal | The needle is up. That is normal | Put the needle down | If it is down, check the cable | techtools-tc |
| dv-off | Scratch control is switched off in Traktor | The chosen sound card is not one that works with timecode | Preferences, Audio Setup. Pick one that is made to work with Traktor Scratch | | techtools-tc |
| dv-back | Track plays backward with the record going forward | The cables were changed after it was calibrated | Calibrate again | Check the cables, then calibrate once more | techtools-tc |
| dv-start | Timecode was fine last night and is off tonight | It has not been calibrated since the app started | Calibrate each deck with the needle down | Do it again any time you change a cable or an input | techtools-tc |
| dv-rb-enable | rekordbox ignores the control record | DVS is not turned on | Preferences, DVS. Tick Enable DVS function | Choose REL or ABS on the deck, not INT | rb-faq5 |
| dv-djay-win | djay on Windows: timecode does nothing | DVS in djay needs the ASIO driver | Settings, Audio Devices. Switch the driver from WASAPI to ASIO | Update the ASIO driver | djay-drop |
| dv-djay-buf | djay on a Mac: timecode stutters | Buffer may be too small | Settings, DVS. Raise the buffer size | Close other apps | djay-drop |
| dv-crss | PLX-CRSS12 will not play right without the arm | Needle mode, or the clamp is not sitting right | Press NEEDLE MODE for Digital Vinyl | Check the Magvel Clamp. Take out a thick rubber mat | plxcrss |
| dv-crss-feel | PLX-CRSS12 platter feels too heavy or too light | The dial | Turn the dial toward LIGHT or HEAVY | Fit the clamp again | plxcrss |
| dv-rumble | CDJ-3000 drifts out of sync in Traktor when the bass is heavy | The jog wheel picks up rumble from the bass | Traktor Preferences, Pioneer CDJ-3000, turn Nudging Sensitivity down | At 0% the wheel hardly answers. Find a setting in between | ni-crash |

The Traktor scope notes come from a 2009 article by the author of a Traktor manual, on another site. Menus and button names may have changed since.

## If you have five minutes and one dead turntable

Channels down. Swap the headshells. That one move tells you if the fault is on the arm or behind it. Then swap the RCA plugs at the mixer. If the fault follows the plugs, it is the turntable. If it stays on the channel, it is the mixer.

If neither fixes it, play timecode from one turntable, or put that deck in internal mode and use the app's own controls.
