## Lights flickering or doing their own thing

[[TABLE:flicker|Flicker and ghosts]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| fl-term | Lights twitch at random, worse at the end of the line | No terminator on the last fixture | Put a 120 ohm terminator in the last DMX out | Shorten the line | ent-dmx etc-dmx |
| fl-mic | Flicker on a line made of microphone cable | Wrong cable. DMX needs 120 ohm cable | Swap in DMX cable | Label it so it does not come back | ent-dmx etc-dmx |
| fl-cable | One line flickers on and off, or drops out | Loose pin or a damaged cable | Swap the cable before the first bad fixture | Swap a suspect with a cable from between two good fixtures. If the fault moves, it is likely the cable | ent-dmx |
| fl-long | Flicker starts when you add fixtures | Line is too long, or has over 32 on it | Take some off | Add a splitter | ent-dmx |
| fl-two | Lights flicker or jump between two looks | Two sources are sending to the same universe | Turn one off | On the node, turn merge on. ENTTEC nodes take two sources, no more | ent-sacn ent-dmx |
| fl-stuck50 | A light will not go below a level, whatever you do | Another source is holding it up. The highest one wins | Find the other source and take it to zero | On sACN, give your desk the higher priority | ent-sacn |
| fl-prio | Somebody else's desk has the rig and yours does nothing, on sACN | Their priority is higher. The range is 1 to 200 and the usual is 100 | Ask them to release it | Set yours higher, once you both agree | ent-sacn |
| fl-rdm | Old fixtures flicker on a new node | The node sends RDM. Old fixtures cannot make sense of it | Turn RDM off on that port | Put old fixtures on their own line | ent-dmx |
| fl-speed | One make of fixture flickers, the rest do not | It cannot keep up with the DMX speed | Turn the output speed or frame rate down | ETC gear has Max, Fast, Medium and Slow. Go down one at a time | etc-dmx etc-dmxspeed ent-dmx |
| fl-opendmx | Flicker only from an Open DMX type of USB adapter | The computer makes the timing itself and it varies | Close other programs | Use an interface that makes its own timing | ent-dmx |
| fl-splitter | Everything behind one splitter flickers | Splitter | Go round it for a minute | Replace it | etc-dmx |
| fl-direct | One fixture still acts up on its own with a good cable | The fixture's own DMX input may be damaged | Take it out of the chain. Join the cables across | Service | etc-dmx ent-dmx |
| fl-ground | Flicker between gear on two different power feeds | The two ends may not agree on ground | Put an optical isolator between them | Ask the electrician about the two feeds. Never lift the earth | etc-dmx hse-inde |
| fl-jerky | Fades step instead of gliding | Network is too busy | Send to each node's own address, not to everybody | Get Wi-Fi out of the path | ent-sacn |
| fl-frozen | Lights freeze on the last look when the whole rig runs | Network or node is overloaded | Send to each node's own address, so it gets only its own universes | Look for a slow 100 Mbit link in the middle | ent-sacn |
| fl-storm | Nodes cannot be found, or data comes slowly, on a managed switch | Storm control is throwing the lighting data away | Use a plain switch | Whoever runs the network turns storm control off, or raises its limit, on the lighting ports | ent-sacn |
| fl-twitch-cs | Lights twitch or lag on sACN with a ChamSys desk on a managed network | Two devices may both be running the multicast | Turn IGMP snooping off in the desk, where it can be | Type the nodes' addresses into Setup, DMX I/O | cs-sacn |
| fl-wrongdim | A lamp flickers on a wall dimmer | It may be the wrong lamp for a dimmer | Full or off | Swap the lamp for one made to dim | epi-uk |

## Strobes and people

Photosensitive epilepsy affects about 3 in every 100 people who have epilepsy.[^epi-uk] The Epilepsy Society says 3 to 30 flashes a second is the common range for a trigger.[^epi-uk] Epilepsy Action says 10 to 25 a second is the most likely, and that some people react from 3 up to 60.[^epi-act]

A flickering fault can land in that range by accident. If a light is flickering and you cannot fix it, turn it off.

If somebody says a light is making them feel ill, tell them to cover one eye with a palm and turn away.[^epi-act] The same page says not to close your eyes. Then stop the strobe. If somebody is having a seizure, get your first aider.

Rules on strobes and warning signs differ by country and by license. Look at yours.

## UV and blinders

[[TABLE:ov-uvbl|UV lights and blinders]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| ov-ul-close | UV or black light is close to dancers or staff | Strong UV fixtures come with a distance to keep from eyes and skin | Find the distance in the manual and keep people past it | ADJ says 1 m (3.3 ft) for one and 3.3 m (11 ft) for another | ov-uv24 ov-uvcan |
| ov-ul-glass | UV light has a cracked cover or a missing filter | That glass or filter takes out the harmful part | Turn it off. Do not use it | The wrong lamp is a danger too. Follow the maker on parts | ov-hseg ov-uvcan |
| ov-bl-face | Blinders are pointed straight at faces | Makers say never look straight into them. They can set off a seizure | Tell the crew and the act not to look into them | Flashing them is strobing. British guidance says four flashes a second at most, and a warning at the door | ov-blind1 ov-blind3 ov-hseg |
| ov-bl-hot | Halogen blinder was left on full | Some are built for short bursts | Take it down now | Prolight, for its DB1300: a minute on full, then three minutes off | ov-blind2 |
