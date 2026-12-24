## Lasers

Do not look into the laser to see if it is working. Do not run a laser you have not been trained on. If a beam is somewhere it should not be, hit the emergency stop first and talk afterwards. Kvant's manual says never to hesitate over it.[^kvant-club]

[[TABLE:lasers|Laser faults]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| ls-dark | Laser has power and gives no light | A safety stop may be active. If so, it is doing its job | Tell the laser operator | They find out what tripped it before it runs again | kvant-club |
| ls-estop | Went dark in the middle of the show | Somebody pressed the emergency stop, or its cable came out | Ask who pressed it and why | Only the operator restarts it, after the reason is gone | kvant-club |
| ls-blip | Laser stayed off after the power blinked | On Kvant units a power loss of over two seconds stops it on purpose | Tell the operator | It needs a person to start it again. That is the design | kvant-club |
| ls-delay | Operator started it and nothing came out right away | There is an emission delay | Wait | Stay out of the beam path while you do | kvant-club |
| ls-chain | Every laser in the rig went off together | They share one emergency stop. One fault stops them all | Tell the operator | The operator checks each one | kvant-club |
| ls-door | Laser stops when a door opens or somebody steps on a platform | A door switch or pad may be wired into the safety loop | Tell the operator. Shut the door, clear the pad | Only the operator restarts it. Leave the switch alone. It is there for that door | unity-raw kvant-club |
| ls-low | Beam is at head height | Aim may have moved, or somebody loaded the wrong show | Emergency stop | The operator sets it again. Kvant and Unity both say 3 meters above the floor or more | kvant-club unity-raw |
| ls-mirror | Beam bounces off a mirror, glass or a bottle shelf | A reflective surface in the path | Emergency stop | Cover or move the surface, or mask the beam. Operator only | kvant-club |
| ls-still | One bright dot is not moving | The scanner may have failed. The power is all in one place | Emergency stop | Service. Do not run it again tonight | unity-raw kvant-club |
| ls-crowd | Beams go into the crowd | Audience scanning. It needs training, the right projector and measured levels | Stop it unless the operator can show you all three | Your country may not allow it at all | kvant-club fda-laser |
| ls-hot | Laser shuts off after a while | It may be too hot. The fans need clear air | Tell the operator. Look for drapes or lights close to it | The maker asks for at least 20 cm of space all round | kvant-club |
| ls-camera | Camera or phone acts up after a laser show | The beam may have damaged it | Keep cameras out of the beam | Get the camera looked at | kvant-club |
| ls-eye | Somebody took a beam in the eye | Possible eye injury. A show laser can do it in an instant | Stop the show laser. First aider | See a doctor. The UK advice to wait and see is for small consumer lasers. Note the time and which laser | uk-ukhsa unity-raw |
| ls-outside | Laser is going out of a window or into the sky | Danger to pilots and drivers | Emergency stop | Never aim one at aircraft. In the US that is a federal offense | unity-raw kvant-club fda-laser |
| ls-control | Laser is armed and safe, but does not follow the desk | Control cable, address or mode | Check the network or DMX cable with the laser stopped | See [lights not responding](/lights-not-responding/) | kvant-club ent-dmx |

## The numbers on the label

[[TABLE:laser-class|Laser classes]]

| id | Class | What it means | Source |
|---|---|---|---|
| lcl-1 | 1 | Safe in normal use | uk-ukhsa |
| lcl-1m | 1M | Safe for the bare eye. Not through binoculars or a lens | uk-ukhsa |
| lcl-2 | 2 | Visible. Safe for a short look, because you blink. Do not stare | uk-ukhsa |
| lcl-2m | 2M | As 2, but not through a lens | uk-ukhsa |
| lcl-3r | 3R | Up to 5 mW visible. Low risk, but it can hurt an eye | uk-ukhsa |
| lcl-3b | 3B | Up to 500 mW. The beam is a hazard to eyes even for an instant | uk-ukhsa |
| lcl-4 | 4 | Over 500 mW. Hazard to eyes and skin, and a fire risk. Even the scattered spot can be a hazard | uk-ukhsa |

## Who is allowed

[[TABLE:laser-who|Laser rules by place]]

| id | Place | Rule | Source |
|---|---|---|---|
| lw-us | United States | A show projector over 5 mW visible, class IIIb or IV, needs an FDA variance. So does the show itself. The show cannot start until the letter comes | fda-laser fda-51 |
| lw-us-sell | United States, buying one | Dealers and buyers need the variance before the projector is delivered | fda-51 |
| lw-uk | United Kingdom | Employer must assess the risk, put controls in place and train people for class 3B and 4 | uk-ukhsa |
| lw-label | Anywhere | The label may be wrong. The UK government warns of laser pointers marked class 2 that measured 3B or even 4 | uk-ukhsa |
| lw-else | Anywhere else | Not checked here. The rules differ by country. Ask your radiation or workplace safety authority before you book the laser | unity-raw |

## If you inherit a laser in the ceiling

Find out who the operator is, where the emergency stop is, and where the paperwork is. If nobody can answer all of those, it stays off. Take the keys out when no operator is there. Unity's manual recommends that a professional operator keeps them.[^unity-raw]
