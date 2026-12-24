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

[[TABLE:sync|Tempo sync]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| sy-drift | Visuals start in time and drift | Tapped tempo is a little off | Late: raise it a touch. Early: lower it | Press Resync on the first beat of the phrase | res-bpm |
| sy-off | Tempo is right, the beat is in the wrong place | Phase | Press Resync on the one | Use Nudge to slide it with no jump | res-bpm |
| sy-midi | MIDI clock is on and nothing follows | It is waiting for a start signal | Press stop and play on the sender | Check clock output is on in the sender | res-midi |
| sy-link-none | Link apps do not find each other | They are not on the same network | Same Wi-Fi or same switch | On a Mac, check the app's network permission | link vdmx |
| sy-link-tempo | Tempo changes and nobody touched it | In Link anyone can change it for everyone | Ask who else has Link on | Turn Link off in the app that should not be in charge | link |
| sy-link-bar | Link: beats match, bars do not | Apps use different loop lengths | Set the same length in both | Stop and start one. Most Link apps wait for the next bar or loop | link |
| sy-pio-none | Resolume shows no Pioneer players | Pioneer DJ TCNet is off in the View menu, or the wrong network card | View menu, turn it on. Then Preferences, General, pick the interface | In the Bridge app pick the same card on both tabs | res-pio |
| sy-pio-wifi | Resolume finds no players, and Wi-Fi is on as well | Laptop has more than one network running | Turn Wi-Fi off. One cable only | Allow it through the firewall | res-pio |
| sy-pio-clip | Player is linked, video does not follow | Clip has sound, or the title does not match | Use a clip with no sound track | Check the title on the player against the clip | res-pio |
| sy-pio-lock | You cannot start another clip on that layer | It is locked to the DJ's track until that ends | Use another layer | - | res-pio |
| sy-beat | A light or video system gets no beat from the decks | Decks only send beats while playing a track analyzed in rekordbox | Play an analyzed track | Tap it in | djl-beat res-bpm |
| sy-osc | OSC does nothing in Resolume | Wrong port or address | Resolume listens on 7000 unless someone changed it | Set the sender to the computer's address and that port | res-osc |
| sy-osc-local | OSC works on one computer and not from another | Wrong address, or not on the same network | Put both on the same network | Type the address and port by hand | res-osc vdmx |

Tapping is not a failure. Resolume's own guide says ears and the Tap button are the best way when you do not know the set.[^res-bpm] It also says fully timecoded shows are very rare.[^res-smpte]
