## The decks are not linked

[[TABLE:link|Link faults]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| ln-cable | One deck cannot see the others | The ethernet cable is not in that deck, or not all the way in | Push the cable all the way into LINK | Swap the cable | cdj3k-man xdj1000 |
| ln-hub-off | No deck can see any other | The network switch has no power | Turn the switch on, or plug it in | If the mixer has enough LAN ports, plug the decks straight into it | cdj3k-man xdj1000 |
| ln-number | Two decks show the same player number | Set by hand to the same number | Set PLAYER No. to AUTO, or to a different number | Match the number to the mixer channel its audio goes to | cdj3k-man |
| ln-wrongdeck | A deck's number is not the mixer channel it plays on | The player number was not set to match the audio cable | Change the player number to match the channel | Or swap the audio cables | cdj3k-man |
| ln-junk | Link does not work well | Something else is on the switch | Unplug everything that is not a deck, the mixer or the DJ's laptop | Use a separate switch for the decks only | cdj3k-man rb-c-trouble-shooting-7 |
| ln-toomany | A fifth deck will not join | Four is the limit when any deck is a model from before 2020. Six when all are newer | Unplug one | Play that deck from its own stick. It does not need link for that | cdj3k-man |
| ln-slowswitch | Link does not work well, and nothing extra is plugged in | The switch or the cables are below what the maker asks for | Use a 1 Gbps switch or faster | Use shielded CAT5e cable, or the ones that came with the decks | cdj3k-man |
| ln-pulled | Deck plays the same few beats over and over | Emergency Loop. The track cannot go on, or the next one cannot start | Play from another deck | Put the cable or stick back, then load a new track to clear it | cdj3k-man cdj3x xdj1000 |
| ln-laptop | rekordbox shows no LINK button | It is in PERFORMANCE mode | Switch to EXPORT mode | Turn off the laptop's Wi-Fi so only the cable is left | rb-ts6 |
| ln-firewall | rekordbox is in EXPORT mode and still does not link | A firewall or security program is blocking it | Allow rekordbox, ProDJ Link System Manager, ProDJ Link NFS Server and edb_streamd | Turn off Internet Sharing | rb-ts6 |
| ln-usbdriver | Laptop on USB does not link | The Link Export driver is not installed | Use an ethernet cable instead | Install the driver | xdj1000 cdj3k-man |
| ln-router | Link fails when there is a router on the network | Things were switched on in the wrong order | Turn the router on first, then the decks | Take the router out | rb-ts6 |
| ln-nonsecure | rekordbox shows a "Non-secure connection" screen | A deck on the network has not had the 2026 security fix | Check the model and player number shown are really in your booth. If they are, OK carries on | If you see one you do not know, Cancel and find what is plugged in | rb-c-trouble-shooting-7 rb-vuln2 |
| ln-az | XDJ-AZ will not link to a player | PRO DJ LINK has to be switched on in its settings. It takes two players at most | Turn it on in the Utility settings | Turn its Wi-Fi off. Connect through a switch with shielded CAT5e cable | xdjaz |
| ln-mixeds | CDJ-3000X cannot see an old stick in another deck | It reads only OneLibrary, over link too | Convert the stick in rekordbox | Play it from the deck it is in | cdj3x rb-c-trouble-shooting-7 |
| ln-denon | Denon DJ players do not see each other | Link port not connected | Look at the Link light. Off means no network | Two players: cable straight between them. More: all into a Denon DJ mixer or a router | engine54 |
| ln-denon4 | A fifth Denon DJ player will not join | Four is the limit | Play it from its own drive | | engine54 |
| ln-brands | Pioneer DJ and Denon DJ decks do not share tracks | Two different systems. Each maker's manual covers only its own | A stick in each deck | Sync by ear | engine54 cdj3k-man |
| ln-sync | SYNC does nothing | The track was never analyzed, or no deck is the master | Press MASTER on the deck to follow | Beatmatch by hand. Analyze it in rekordbox later | cdj3k-man |

### What the cable does

Each deck still plays its own stick without it. The cable lets the decks share the audio files, the rekordbox data and the sync.[^cdj3k-man] So a missing cable shows up as "I cannot see my playlist on this one", not as silence.

Follow each cable with your hand from the deck to the switch.

### Do not unplug it during a set

When a deck plays a track from another deck's stick, the audio comes down that cable. Do not pull the cable or the stick while anyone is using it.[^cdj3k-man] Take sticks out before cables.[^cdj3k-man]

### Keep it to the booth

The decks should be alone on their switch. The maker says to keep them off the venue's Wi-Fi and off any public network.[^rb-c-trouble-shooting-7]
