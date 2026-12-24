## Power

This chapter tells you what happened and who fixes it. It does not tell you how to get round it. Mains can kill.[^hse-inde]

[[TREE:power-tree|Something has no power]]

| id | Ask | Yes | No | Source |
|---|---|---|---|---|
| pw-smell | Is there a burning smell, smoke, heat, or did anyone get a tingle from metal? | Hands off. Keep everyone off it. It is out of service at once. Tell the person responsible for the premises. Someone competent, such as an electrician, checks it before it is used again | > pw-one Go on | hse-inde lii-1910334 |
| pw-one | Is it only one box? | Push its power cable home. Check its switch. Check the socket works | > pw-strip Go on | yam-live1 |
| pw-strip | Is it everything on one strip? | Look at the strip's switch and light. If its breaker is out, too much may be plugged into it. Move some of it to other power first | > pw-room Go on | yam-live1 |
| pw-room | Is it part of the room, with lights on in the rest? | A breaker or RCD may have tripped. It stays off until the cause is known. Tell the person responsible for the premises | It is bigger than your gear. Tell the person responsible for the premises | lii-1910334 hse-inde |

[[TABLE:power|Power faults]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| po-loose | One box is dead, the ones beside it are fine | Power cable worked loose at the back | Push it home | Its switch, then the strip. Then the fuse on the back, only the kind the maker names, changed by someone competent | yam-live1 hse-inde |
| po-strip | A strip and all on it is dead | Its own breaker went. Too much may be on it | Take something off | Spread the gear so each strip is inside its limit | yam-live1 |
| po-trip-load | Breaker trips with a lot of gear on it | Overload. Too much on one circuit | Take load off. Nobody resets it until it is known to be safe | Add up what each box needs, from its manual, with the venue | lii-1910334 yam-live1 |
| po-trip-now | Breaker trips again when it is reset | It may be a fault, not a load | Leave it off. Resetting it over and over is banned in US workplaces | Someone competent, such as an electrician | lii-1910334 hse-inde |
| po-rcd | RCD or GFCI trips when one thing is plugged in | That thing leaks current to earth | Take it out of service at once | Someone competent repairs it. The RCD is never bypassed | hse-inde iet-temp |
| po-rcd-wet | RCD trips outdoors or behind the bar | Water may have got into a connector | Do not touch a wet connector, and plug nothing in with wet hands | Someone competent checks it. Outdoors, connectors have to be made for it or covered | lii-1910334 hse-inde iet-temp |
| po-tingle | You feel a tingle from a mic, mixer or stand | Metal on the outside may be live | Let go. Stop using it. Tell everyone | Out of service until someone competent has checked it. HSE says an audio expert might not be an expert in electrical safety | hse-inde |
| po-lights-hum | Buzz when the lights are dimmed | Dimmers get into the sound, through the air or a shared supply | Turn the dimmers fully up and listen again | Feed the lights and the sound from different distribution circuits | yam-live1 iet-temp |
| po-ext | Long run of extension leads, gear acts up | Voltage drops over the length, and several leads in a row slow the protection down | Use fewer leads in a row | Unwind any lead that is on a reel. A coiled one can overheat | iet-temp hse-inde |
| po-powercon | Someone wants to pull a powerCON with the rig on | It is not made to break a live load | Turn the supply off first | Then unplug | neut |
| po-abroad | Gear from another country, and nobody is sure it will run here | Different mains. Many countries use 220 to 240 V, 50 Hz. The US is 120 V, 60 Hz. Japan is 100 V | Read the rating plate before you plug it in | Gear made only for 110 to 125 V needs a transformer on 230 V. Ask an electrician which one | wiki-volt hse-inde |

[[TABLE:ups|UPS]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| up-short | It lasts less time than it should in a power cut | Battery is not fully charged, or worn out | Leave it plugged in to charge | Ask the maker about a new battery | cyb2 |
| up-over | UPS went off and its breaker button is sticking out | Too much on it | Turn it off. Unplug at least one thing | Wait ten seconds, press the button, turn it on, says CyberPower | cyb2 |
| up-noon | UPS will not turn on | It is not getting mains, or the battery is worn out | Check it is plugged into a socket that works | Wait ten seconds between off and on. The switch is built to stop fast switching | cyb2 |
| up-half | Half of what is on the UPS died | Those plugs were in the surge-only sockets | Look at the labels by the sockets | Move what matters to the battery side | cyb2 |
| up-beep | UPS beeps | It is on battery, overloaded, or the battery is nearly empty | Read its screen | On battery, save your work and turn gear off. On overload, unplug something | cyb2 |

[[TABLE:generator|Generators]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| gn-noout | Generator runs, no power | Overload, its breaker, or a loose cable | Operator looks for loose cables and checks the overload light | Operator stops it, lets it cool and follows its manual. Then the maker's service | cat-gen hf-gen |
| gn-start | Trips when one big thing starts | Start-up surge is over its limit | Connect the biggest load first, then the smaller ones | Check the start-up surge against its limit. Stay under the running watts | hf-gen |
| gn-stops | Stops by itself, with a red light | Low oil, or a carbon monoxide shutoff on some models | If the red light is on the carbon monoxide sensor, everyone leaves the area until it has aired out | Low oil: the operator fills it to the right level | hf-gen |
| gn-indoors | Someone wants it in a doorway or under the stage | Exhaust has carbon monoxide. You cannot see it or smell it | Outside only. This one's manual says at least 20 feet (about 6 m) from people and structures, exhaust pointed away | It can kill in minutes, even with doors and windows open | hf-gen |
| gn-parallel | Someone wants to feed the building from it | It can feed back into the street and electrocute people working on the lines | Do not | Only a qualified electrician, with the generator isolated from the mains | hf-gen iet-temp |
| gn-earth | Tingle from metal on generator power | It may not be earthed as it should be | Stop using it | A licensed electrician. What is needed depends on the set and the local rules | hf-gen iet-temp hse-inde |

### Who does what

You can push in a plug, turn off a strip and unplug your own box. A tripped breaker belongs to the person the venue names. In US workplaces it may not be reset until someone has found out it is safe, and resetting it over and over is banned.[^lii-1910334] Repairs are for someone competent.[^hse-inde] The IET says the people working on temporary supplies must be competent, and that somebody should be put in charge of the whole installation.[^iet-temp]

The IET says to press the test button on the RCDs when the supply is set up, and again at intervals such as before each show.[^iet-temp] An RCD is a back-up for when something goes wrong.[^hse-inde]

### Turning it back on

Have the amps off before you plug or unplug anything. Turn the mixer on, then the amps.[^yam-live1]
