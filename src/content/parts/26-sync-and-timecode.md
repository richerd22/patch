## Sync and timecode

First work out which kind you have. SMPTE is a noise on an audio cable. MIDI clock comes over a MIDI cable or a virtual MIDI port. Link and PRO DJ LINK come over the network. Each fails in its own way.

[[TABLE:timecode|Timecode]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| tc-none | Timecode is playing, the display does not move | Wrong input or no signal | Listen to the cable. It should sound like a screech | Pick the right audio input and slot in the software | res-smpte ma3-tcs |
| tc-jump | It runs but jumps once a second | Frame rate is set wrong | Match the frame rate to the incoming signal, not to your clip | Try 25, then 29.97 | res-smpte |
| tc-room | A laptop mic is picking up timecode from a speaker | That does not work | Use a cable into the line input | - | res-smpte |
| tc-pa | The room can hear a screech | Timecode channel is going to the PA | Pull that channel down | Send only the music channel to the speakers, and the timecode channel to the computer | res-smpte |
| tc-clip | Resolume: SMPTE is not offered on a clip | The clip has a sound track | Use a clip without sound | SMPTE in is in Arena, not Avenue | res-smpte |
| tc-nothing | Resolume: timecode runs and nothing shows | The clip is not active in its layer. Timecode does not trigger it | Trigger the clip | Check its offset | res-smpte |
| tc-wrongshow | The wrong show starts | Two shows use the same start hour | Give each show its own hour | Check the clip's offset | res-smpte |
| tc-late | Video is a little late the whole time | Delay along the way | Set a delay in frames, minus to go earlier | On a very big stage the sound reaches most of the crowd after the picture. Allow for it | res-smpte |
| tc-ma-slot | grandMA3 does not get timecode | The socket is not joined to a slot, or is set to Out | Menu, Connector Configuration. Set it to In and pick the slot | Slot settings are not in the show file. Set them on every desk | ma3-tcs |
| tc-ma-run | grandMA3 keeps running after timecode stops | After Roll is set | Look at After Roll in the slot | Set it to how long the time should run on by itself | ma3-tcs |
| tc-ma-bits | grandMA3: timecode stopped being received after a change | User bits were changed | Set them back | Ask whoever sends the timecode | ma3-tcs |
| gf-wo-none | WATCHOUT: volume bar is red or empty | Level too low, cable too long, or the wrong input | Raise the level at the source, or use a shorter cable | Check device type, device and channel. Channel 1 is the first input | gf-wo-ltc |
| gf-wo-invalid | WATCHOUT: signal is there, timecode reads INVALID | The sound of the timecode is damaged | Take out anything that filters or resamples it | Watch the Bi-phase mark and Invalid frame counters | gf-wo-ltc |
| gf-wo-nostart | WATCHOUT: timecode is good and nothing plays | No timeline is set to follow it | Add one under Timelines to Lead | Check Target Director points at a Director it can reach | gf-wo-ltc |
| gf-wo-offset | WATCHOUT: runs a steady bit early or late | A fixed delay, not drift | Set the offset on that timeline | - | gf-wo-ltc |
| gf-mif-dark | Rosendahl mif 4: no FPS light is lit | No timecode is coming in | Check the cable into LTC IN | Short presses on the left key step through LTC, MTC, USB and GEN. Pick the one you are using | gf-mif5 gf-mif4 |
| gf-mif-err | Rosendahl mif 4 shows ERROR 01 or ERROR 02 | Incoming MIDI timecode jumps or drifts too much to follow. 01 is the MIDI input, 02 is USB | It stops and starts again by itself. Look at the computer that sends it | Computers can send unsteady MIDI timecode, says Rosendahl | gf-mif7 gf-mif6 |
| gf-mif-2997 | Rosendahl mif 4 lights 30 and your show is 29.97 | It shows 29.97 as 30 running a little slow | Look at the CAL display. 0.9990 means 29.97 | With the DF light on as well, it is drop frame | gf-mif5 |

[[TABLE:sync|Tempo sync]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| sy-drift | Visuals start in time and drift | Tapped tempo is a little off | Late: raise it a touch. Early: lower it | Press Resync on the first beat of the phrase | res-bpm |
| sy-off | Tempo is right, the beat is in the wrong place | Phase | Press Resync on the one | Use Nudge to slide it with no jump | res-bpm |
| sy-midi | MIDI clock is on and nothing follows | It is waiting for a start signal | Press stop and play on the sender | Check clock output is on in the sender | res-midi |
| sy-link-none | Link apps do not find each other | They are not on the same network | Same Wi-Fi or same switch | On a Mac, check the app's network permission | link vdmx |
| sy-link-tempo | Tempo changes and nobody touched it | In Link anyone can change it for everyone | Ask who else has Link on | Turn Link off in the app that should not be in charge | link |
| sy-link-bar | Link: beats match, bars do not | Apps use different loop lengths | Set the same length in both | Stop and start one. Most Link apps wait for the next bar or loop | link |
| gf-tr-nolink | Traktor has no LINK button | Link is not picked as the clock source | Preferences, External Sync, External Clock Source, choose LINK | Then click LINK in the Master Control panel | gf-tr-adv |
| gf-tr-tempo | Traktor in Link: the tempo will not move from a deck | Its Master Clock is always in charge while Link is on | Change tempo in the Master Clock | Everyone else in the session follows it | gf-tr-adv |
| gf-tr-drift | Traktor drifts slowly away from a Link session | Sync Mode is TempoSync | Press the deck's SYNC twice | Set Sync Mode to BeatSync under Transport. The beatgrids have to be right | gf-tr-adv |
| gf-tr-bar | Traktor and Link: beats match, bars do not | Traktor does not line up the first beat of a bar by itself | Start your track on its first beat when the bar under LINK is empty | Map Reset Downbeat in the Controller Manager | gf-tr-adv |
| gf-tr-clock | Traktor sends no MIDI clock | It is on in Preferences and not started | Press Start/Stop in the Master Control panel. It lights blue | Tick Enable MIDI Clock under External Sync. The Generic MIDI device needs the right Out-Port | gf-tr-adv gf-tr-send |
| gf-tr-extlink | Traktor ignores incoming MIDI clock | Link is on, and Link wins | Turn Link off | Traktor can still send MIDI clock with Link on | gf-tr-adv |
| gf-link-order | djay takes its tempo from the lighting app | In Link nobody is in charge. Any app can change the tempo | Turn Link on in the DJ app first, then in the lighting app | That tip is from a forum, not a manual | gf-alg-link link |
| sy-pio-none | Resolume shows no Pioneer players | Pioneer DJ TCNet is off in the View menu, or the wrong network card | View menu, turn it on. Then Preferences, General, pick the interface | In the Bridge app pick the same card on both tabs | res-pio |
| sy-pio-wifi | Resolume finds no players, and Wi-Fi is on as well | Laptop has more than one network running | Turn Wi-Fi off. One cable only | Allow it through the firewall | res-pio |
| sy-pio-clip | Player is linked, video does not follow | Clip has sound, or the title does not match | Use a clip with no sound track | Check the title on the player against the clip | res-pio |
| sy-pio-lock | You cannot start another clip on that layer | It is locked to the DJ's track until that ends | Use another layer | - | res-pio |
| gf-pdl-number | Lights or video follow the wrong deck | Player numbers do not match the mixer channels | Check PLAYER No. on each deck | It can only be changed with sticks, cards and computers out and the LINK cable off | gf-prolink |
| gf-pdl-reboot | Decks lost the network after the switch or router lost power | The network was cut after they connected | Turn the decks off | Start the router and switch, wait until they are fully on, then connect the decks | gf-prolink |
| gf-pdl-two | Two rooms, one network, decks see the wrong rig | Two PRO DJ LINK systems share it | Give each room its own router | Check nobody has plugged a cable from the switch back into itself | gf-prolink |
| sy-beat | A light or video system gets no beat from the decks | Decks only send beats while playing a track analyzed in rekordbox | Play an analyzed track | Tap it in | djl-beat res-bpm |
| sy-osc | OSC does nothing in Resolume | Wrong port or address | Resolume listens on 7000 unless someone changed it | Set the sender to the computer's address and that port | res-osc |
| sy-osc-local | OSC works on one computer and not from another | Wrong address, or not on the same network | Put both on the same network | Type the address and port by hand | res-osc vdmx |

Tapping is not a failure. Resolume's own guide says ears and the Tap button are the best way when you do not know the set.[^res-bpm] It also says fully timecoded shows are very rare.[^res-smpte]
