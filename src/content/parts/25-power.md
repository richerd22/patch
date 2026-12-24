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
| gf-tl-beep | Tripp Lite UPS gives four short beeps, a pause, then again | It is running on battery | Save your work and turn off what you can | MUTE/TEST silences it. A beep that never stops means the battery is nearly out, and that one cannot be silenced | gf-fa1 |
| gf-tl-fault | Tripp Lite UPS shows FAULT after its self-test and beeps once a minute | Too much is plugged into its battery sockets | Unplug something from the battery sockets and run the test again | Hold MUTE/TEST two seconds to run it | gf-fa1 |
| gf-tl-replace | Tripp Lite UPS shows REPLACE after its self-test | Battery is flat or worn out | Leave it charging for 24 hours and test again | Still there: a new battery, fitted by qualified service | gf-fa1 |
| gf-tl-online | Tripp Lite SmartOnline: OVERLOAD red and a steady alarm | Too much load | Unplug something at once | If you leave it, it goes to bypass. In bypass there is no battery behind you | gf-fa2 |
| gf-tl-short | Tripp Lite SmartOnline: OVERLOAD is flashing | A short in something plugged into it | Take what caused the short off the UPS | - | gf-fa2 |
| gf-tl-bypass | Tripp Lite SmartOnline: BYPASS keeps flashing | Internal fault, overload or heat | Take load off. Clear the vents and check the fan turns | Restart it. If it comes back, the maker | gf-fa2 |

[[TABLE:generator|Generators]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| gn-noout | Generator runs, no power | Overload, its breaker, or a loose cable | Operator looks for loose cables and checks the overload light | Operator stops it, lets it cool and follows its manual. Then the maker's service | cat-gen hf-gen |
| gn-start | Trips when one big thing starts | Start-up surge is over its limit | Connect the biggest load first, then the smaller ones | Check the start-up surge against its limit. Stay under the running watts | hf-gen |
| gn-stops | Stops by itself, with a red light | Low oil, or a carbon monoxide shutoff on some models | If the red light is on the carbon monoxide sensor, everyone leaves the area until it has aired out | Low oil: the operator fills it to the right level | hf-gen |
| gn-indoors | Someone wants it in a doorway or under the stage | Exhaust has carbon monoxide. You cannot see it or smell it | Outside only. This one's manual says at least 20 feet (about 6 m) from people and structures, exhaust pointed away | It can kill in minutes, even with doors and windows open | hf-gen |
| gn-parallel | Someone wants to feed the building from it | It can feed back into the street and electrocute people working on the lines | Do not | Only a qualified electrician, with the generator isolated from the mains | hf-gen iet-temp |
| gn-earth | Tingle from metal on generator power | It may not be earthed as it should be | Stop using it | A licensed electrician. What is needed depends on the set and the local rules | hf-gen iet-temp hse-inde |
| gf-hon-over | Honda EU2200i: red overload light on, green output light off, engine still running | Too much load, or a short in something plugged in. It cuts the output after about four seconds | The operator checks the load, stops the engine and starts it again | Check the cooling air inlet. Keep the load under 2.2 kVA | gf-heu |
| gf-hon-blink | Honda EU2200i: red overload light keeps blinking | A fault in its inverter | It goes to a Honda dealer | - | gf-heu |
| gf-hon-oil | Honda EU2200i stops with the Oil Alert light on | Low oil | Operator checks the oil first | The same light comes on after a carbon monoxide stop | gf-heu |
| gf-hon-co | Honda EU2200i stops and CO ALARM flashes | Carbon monoxide built up around it | Everyone out of that area at once, into fresh air. Anyone who feels ill needs medical help now | It goes to a well-ventilated spot outdoors before it runs again. Do not tent or cover it | gf-heu |
| gf-hon-rain | It starts to rain on the generator | Honda says not to use it in rain or snow. Wet, it can electrocute someone | Operator shuts it down | Do not put a tent or boards over it to keep it running | gf-heu |

[[TABLE:gf-station|Battery power stations]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| gf-eco-over | EcoFlow DELTA Pro: overload icon flashing, sockets dead | Too much plugged in | Take off what overloaded it and restart the unit | Stay within its rated power | gf-ecodp |
| gf-eco-hot | EcoFlow DELTA Pro: high temperature icon flashing | It is too hot to carry on | Check nothing blocks the fan inlet and outlet | It comes back by itself when it has cooled | gf-ecodp |
| gf-eco-cold | EcoFlow DELTA Pro will not charge on a cold night | Battery is too cold | Get it somewhere warmer | Charging comes back above 5 C (41 F), output above -12 C (10 F) | gf-ecodp |
| gf-eco-stays | EcoFlow DELTA Pro alarm is still there after a restart | A fault inside | Stop using it. Do not charge it or run anything from it | EcoFlow | gf-ecodp |
| gf-eco-rain | EcoFlow DELTA 2 Max at an outdoor party and it starts to rain | It is not for use in the rain | Stop using it and get it somewhere dry | If there is water inside, do not use it or turn it on again. Call EcoFlow | gf-ecod2 |

[[TABLE:pp-power|Smoke, hot plugs, water and a dark building]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| pp-smoke | Smoke or a burning smell from a box or a plug | Something electrical is overheating | Only if it is safe, pull the plug or have the power switched off at the panel | Never water. If there is fire, get out, stay out and call your local emergency number | pp-sfrs pp-bucks |
| pp-hotplug | Plug or socket is hot, buzzing or has burn marks | Overload, loose wiring or a fault | Stop using it. Unplug it if that is safe | An electrician looks at it before anyone uses it again | pp-esf-ext pp-sfrs |
| pp-daisy | Extension lead plugged into an extension lead | Not enough sockets | Take the second one out. One lead to one wall socket | Read the rating on the lead. Add up what is on it | pp-esf-ext pp-bucks |
| pp-reel | Cable reel gets warm | It is still wound up, so the heat stays in | Unwind it all the way | Wound, it may carry only 3 or 4 A. The rating is on the front | pp-esf-ext pp-sfrs |
| pp-dim | Lights dim or flicker when the bass hits | Too much on one circuit, or loose wiring | Find out if the lights and the amps share a circuit | It keeps flickering: a qualified electrician checks it without delay | pp-mrapp pp-sfrs |
| pp-out | Whole building or street lost power | - | Amps off, master down. Switch off most of the rest too | Leave one light on, so you see when it is back | pp-dwf-pc fs-sentry |
| pp-leak | Water is dripping near the gear or the sockets | A leak. Power can travel through water and wet floors | Keep everyone off the wet floor | Whoever runs the building has the supply switched off if that is safe. Nothing wet or damp goes back on | pp-esa pp-cald pp-qld |

### Who does what

You can push in a plug, turn off a strip and unplug your own box. A tripped breaker belongs to the person the venue names. In US workplaces it may not be reset until someone has found out it is safe, and resetting it over and over is banned.[^lii-1910334] Repairs are for someone competent.[^hse-inde] The IET says the people working on temporary supplies must be competent, and that somebody should be put in charge of the whole installation.[^iet-temp]

The IET says to press the test button on the RCDs when the supply is set up, and again at intervals such as before each show.[^iet-temp] An RCD is a back-up for when something goes wrong.[^hse-inde]

### Turning it back on

Have the amps off before you plug or unplug anything. Turn the mixer on, then the amps.[^yam-live1]
