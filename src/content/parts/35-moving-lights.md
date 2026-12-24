## Moving lights, pars and dimmers

The light itself: moving heads, LED pars, strobes, dimmer packs, wireless DMX and batteries. If the whole rig is dead, start with [Lights not responding](/lights-not-responding/).

Anything overhead stays shut and stays up until the show is over. From the floor you can use the desk, the fixture's menu if you can reach it, and its power. Opening a fixture, changing a lamp or a fuse is a job for the venue's technician, with the power off.

[[TREE:mv-tree|One light is misbehaving]]

| id | Ask | Yes | No | Source |
|---|---|---|---|---|
| mv-t1 | Is the light's display lit? Press a button, it may be asleep | > mv-t2 Look at what it says | > mv-t5 Check its power | mv-eleltt mv-ingram |
| mv-t2 | Is a word or code flashing, or a warning triangle showing? | Find the maker in the [message table](/moving-lights/#mv-codes) | > mv-t3 Test it without the desk | mv-merr mv-ingram |
| mv-t3 | If you can reach it from the floor: does it move and light from its own menu with DMX unplugged? | > mv-t4 Look at the signal | Power it off for 30 seconds, then on. If it is the same, leave it dark and send it for service | mv-eleltt |
| mv-t4 | Do its address and mode match the desk? | Check its dimmer channel is above zero, then the cable. [Lights not responding](/lights-not-responding/#ln-half) | Set them to match | mv-eleltt |
| mv-t5 | Is the outlet live and the power plug seated and locked? | Leave it dark. The fuse is for the venue's technician, unplugged and on the ground | Fix the power first | mv-eleltt mv-ispot150 |

[[TABLE:mv-moves|Moving heads: movement and resets]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| mv-frozen | One head is frozen and ignores the desk | It has locked up, or the signal is not reaching it | Cut its power for 30 seconds, then power it on and let it home | Within reach of the floor: unplug its DMX and run it from its own menu. If it answers there, the fault is before it | mv-eleltt |
| mv-panerr | Pan or tilt error after power-up | It did not find its home position. Sensor, magnet, motor, or something blocked the head | Look from the floor for something in its way, then reset it | If it comes back, take the head out of the show and book service | mv-eleu mv-rpointe |
| mv-lock | Head on the ground will not turn, straight after load-in | A transport lock may still be on | Power off. Release both the pan and the tilt lock, then power on | Already hanging: turn it off and leave it for the venue's technician | mv-rforte mv-sharpy |
| mv-resets | Elation Proteus Hybrid or ADJ Vizi Beam Hybrid 2R keeps trying to reset | It found a motor error. It tries up to three times | Let it finish, then read the display | With three or more errors it goes to standby until repaired | mv-eleu mv-vb2r |
| mv-hypno | Blizzard Hypno resets over and over at power-up | Its channel mode may differ from the others | Set the channel mode to match | Unplug its DMX and power it on. If it starts normally, the problem comes in on the DMX | mv-hypno |
| mv-lost | ADJ Pocket Pro points at the wrong place after a knock | It can slip on one axis when bumped | Power it off and on so it finds home again | ADJ Vizi Beam 5R: turn on the FEED setting in its menu | mv-adjslip mv-vb5r |
| mv-wander | MAC 500 effect loses its place | The wheel or its sensor needs adjusting, or the voltage setting is wrong | Stop using that effect tonight | A Martin technician | mv-mac500t |
| mv-jumpy | Chauvet Q-Spot 160-LED head jumps or will not move | Sensor, wiring, belt, motor or a board inside | Turn the light off | Service. Every cause on Chauvet's list is inside the case | mv-chled160 |
| mv-safe | Head still works but moves slowly, with a feedback error | On the MAC 500, a safe mode that keeps it from losing its place | Use it slowly for the night | Service | mv-mac500 |
| mv-grind | High End SolaPix 19 hung upside down grinds and comes home to the wrong place | A ring and spacer in the pan post may be missing. Other faults can look the same | Turn it off | Only a High End technician can fit them | mv-solapix |
| mv-wiggle | Cyberlight LED mirror wiggles at power-up and cannot be controlled | Its calibration was done wrong | Turn it off for tonight | A technician calibrates it on the bench | mv-cybw |
| mv-drop | High End Lonestar head swings to its stop when power is cut | One side of the head is heavier | Nothing. The maker says it does no damage | Record a shutdown cue that parks tilt first | mv-lone |
| mv-addr001 | High End TurboRay goes back to address 001 after a power cycle | A software fault | Set the address again for tonight | Update every TurboRay, reset defaults, then set addresses | mv-turbo |
| mv-stuckup | Elation fixture stuck on Update Wait after a firmware update | The update stalled | Power off fully for 30 seconds, then on, once | Send the update again with another cable, no hub | mv-eleltt |

[[TABLE:mv-lamp|Lamps, heat and brightness]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| mv-hot | Lamp was turned off by mistake and will not come back | It is too hot to light again | Wait. The MAC 500 needs 8 minutes and then strikes by itself | Do not keep sending lamp on and off | mv-mac500 mv-sharpy |
| mv-noignite | Lamp never lights and an error shows | The lamp is worn out or missing, or its supply has failed | Leave it dark. The Robe Pointe has already tried three times | The venue's technician checks the lamp, with the light down, unplugged and cold | mv-rpointe mv-ch300 |
| mv-500e | MAC 500 E lamp will not strike after a power cut | The ballast has not registered that the lamp is off | Send lamp off, then lamp on. It strikes after 8 minutes | - | mv-mac500t |
| mv-ballast | Elation Proteus Hybrid shows Ballast Fault | Heat, voltage or the lamp | Lamp off for 3 to 5 minutes | Still there: turn the fixture off to reset the ballast, then call support | mv-eleu |
| mv-lampoff | Lamp goes out in the middle of the show | On these two lights, too much heat turns the lamp off | Let it cool with the lamp off | The venue's technician checks the fans and vents after the show | mv-rpointe mv-ch300 |
| mv-manual | ADJ Vizi Beam Hybrid 2R cooled down and the lamp stayed off | After a heat shutdown it will not restrike by itself | Turn the lamp on again by hand | - | mv-vb2r |
| mv-lamplife | Elation Proteus Hybrid flashes Replace The Lamp | The lamp has run 1,500 hours, its limit | Note which light it is and tell the venue's technician | It shuts down after about 300 more hours. For the ADJ Hydro Beam X2 see [messages](/moving-lights/#mv-e37) | mv-eleu |
| mv-dead1800 | Proteus Hybrid or Hydro Beam X2 ignores DMX and only a few menus work | Lamp hours ran out and it put itself to sleep | Leave it dark | The venue's technician fits a new lamp and resets the lamp hours | mv-eleu mv-hx2 |
| mv-dimheat | Martin ERA 800 gets dimmer as the night goes on | It is hot and cutting its own output | Use it less. Turn down what you can | Full output returns by itself when it cools | mv-ingram |
| mv-dim | One light is dimmer than its twins | Dirty lens or optics, or a dimmer setting in its menu | Check the dimmer setting on its panel | Cleaning is for the venue's technician, with the light down, off and cool | mv-chled160 mv-col1 |
| mv-filter | Robe Esprite or Pointe says the air filters need cleaning | A timer ran out. It counts hours, it does not measure dirt | Carry on tonight | The venue's technician cleans the filters, then resets the counter | mv-resp mv-rpointe |
| mv-fan | A fan error is showing | A fan has failed. On the Chauvet Maverick Storm 2 a loose fan wire shows the same | Turn that light off | On the Robe Pointe the lamp shuts off by itself | mv-storm2 mv-rpointe |
| mv-cold | FIXTURE COLD on a Martin Atomic 3000 LED | Its boards are below -20 C. Effects may act oddly or be disabled | Tell the technician and plan without it | Some Martin MAC heads show COLD while they heat themselves up | mv-atomled mv-merr |
| mv-smell | First time on, a new Robe Esprite smells or smokes a little | Robe says some smoke or smell is normal at first start-up | Watch it | If it keeps going, power off and call the dealer | mv-resp |
| mv-condens | Lights just came in from the cold | Damp inside can cause damage | Robe says leave them off until they reach room temperature | - | mv-resp |

[[TABLE:mv-led|Color, gobos and LED fixtures]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| mv-wheel | Gobo or color wheel is stuck or on the wrong one | The wheel did not find its home position | Reset the fixture from its menu or the desk | Stop using that wheel and use the rest | mv-merr mv-ch300 |
| mv-onecolor | One LED, a group of LEDs, or all of them stay dark | On the Chauvet COLORado 1-Tri IP: a failed LED board, driver or main board | Check it from its own menu, so you know it is not the desk | Service | mv-col1 |
| mv-colorwrong | Colors look off on one Elation LED fixture | Lost or drifted color calibration | Swap it to a spot where it shows least | Recalibrate from its menu before the next show. Some updates clear the calibration | mv-eleltt |
| mv-allout | Chauvet Q-Spot 160-LED gives no light at all | Dimmer at zero, or an LED, driver or main board fault | Raise the dimmer channel and check the dimmer setting on its panel | Service | mv-chled160 |
| mv-flickled | LED fixture flickers | The DMX signal, most often | Run it from its own menu. If the flicker stops, look at the DMX chain | Try another dimming curve. Raise the LED refresh rate for cameras | mv-eleltt |
| mv-csflash | ETC ColorSource flashes white or a color for an instant | A preset is still active behind the DMX | Unplug its DMX, tap mode until the preset is off, plug DMX back. Only if you can reach it from the floor | Update to 1.7.1 or later | mv-csflash |
| mv-poscut | Clay Paky Sharpy closes its beam by itself | It can be set to close when pan or tilt loses position | Reset the head | Look at System Errors in its Information menu | mv-sharpy |
| mv-nodmxdark | Sharpy goes dark a few seconds after the desk stops | Safety Black Out is on. It acts after 3 seconds with no DMX | Get the DMX back | - | mv-sharpy |
| mv-strobehot | Atomic 3000 LED strobe stops, with BEAM TMP CUTOFF, PSU TEMP CUT OFF, UI TEMP CUT OFF or SAFETY LOOP | It got too hot | Rest it and let the fans run | Once cool, a reset clears the first three. SAFETY LOOP resets itself | mv-atomled |

[[TABLE:mv-panel|The display and power]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| mv-dark | Martin ERA 800 display is black but the light works | It sleeps after 60 seconds with no activity | Press a button | Hanging: send Display ON on its control channel | mv-ingram |
| mv-flash | Display is flashing, with no error | On the Martin ERA 800 and Futurelight PLB-420 it means no DMX. ADJ staff say the same of most ADJ lights | Check the cable into that light | - | mv-ingram mv-plb420 lw2-mydng |
| mv-locked | Menu asks for a passcode | Somebody locked the panel | Look in the manual for that model's code | Chauvet Maverick Storm 2 BeamWash: 0920 | mv-storm2 |
| mv-nopower | Light is completely dead | No power, a loose plug, or a blown fuse | Try another outlet, then another power cable | The fuse is for the venue's technician, unplugged. Same type and rating | mv-eleltt mv-ispot150 |
| mv-fuse2 | Elation fixture blows its replacement fuse straight away | A deeper fault | Stop. Do not fit another | Service | mv-eleltt |
| mv-breaker | Breaker trips when the lights come on | Too much on one circuit, or a short in a cable | Move some lights to another circuit | Stay at or under 80% of the breaker's rating | mv-ispot150 |
| mv-offmenu | You need to set an address with no power | Some fixtures have a battery for the display | Maverick Storm 2 BeamWash: hold MENU for about 15 seconds | Some Elation Fuze heads wake their display at a button press | mv-storm2 mv-eleltt |
| mv-battmsg | Robe Esprite says Recharge The battery | The small display battery is low | Leave the fixture powered for about 6 hours | Battery Faulty is one for service | mv-resp |
| mv-support | You are about to call Chauvet or another maker | They will ask for the basics first | Have the serial number, the controller and how many are on the DMX line | Say how many share the power, and what you already swapped | mv-chtalk |

[[TABLE:mv-wireless|Wireless DMX]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| mv-wtest | Wireless lights do nothing | It could be the radio or the light | Run one DMX cable to a light you can reach from the floor. If it works, the radio is the fault | Read the link light, [table below](/moving-lights/#mv-links) | lw2-ss3 |
| mv-nolink | LumenRadio CRMX Outdoor receiver will not link | It still belongs to another transmitter | Hold the receiver's link button over 3 seconds until its RF Link light goes out | Press the transmitter's link button once. It searches for 10 seconds | mv-crmx |
| mv-lostlink | CRMX Outdoor receiver was linked, now RF Link is flashing fast | It lost the signal | Check the transmitter is on and its antenna is fitted | Clear the path between them. People, water and snow all block it | mv-crmx mv-wmicro |
| mv-unall | Every wireless light dropped at once | Someone may have held the transmitter's button. That unlinks all receivers that are on | Power them all on and link them again | It takes 3 seconds on CRMX Outdoor, 5 on the Chauvet W-DMX Micro T-1 | mv-crmx mv-wmicro |
| mv-steal | Your lights follow someone else's desk | They linked to another transmitter while unlinked | Unlink them, then link to yours | Turn on only the ones you mean to link | mv-wmicro mv-apucrmx |
| mv-somew | Some wireless lights answer, some do not | The quiet ones may be out of range | Move them closer or clear the line of sight | Check each address | mv-apucrmx |
| mv-dfi | Chauvet D-Fi lights do nothing | Channel or direction is wrong | Set hub and lights to the same channel, 1 to 16 | Hub at the desk shows green to transmit. Hub at a light shows red to receive | mv-dfi2 |
| mv-wifly | ADJ WiFly receiver light is not green | Its channel does not match the sender | Set the same switches on both | Keep it inside 500 feet with a clear view | mv-wifly |
| mv-wnoise | Wireless works, then drops in and out | Other radio gear, or things in the way | Change the frequency or channel if yours allows it | Go to a cable for the lights that matter | lw2-ss3 |
| mv-linkdata | Link light is good, no control | No DMX is reaching the transmitter | Look at its DATA or DMX light. If off, check the cable into it | Then the address on the light | mv-wmicro mv-crmx |

[[TABLE:mv-links|What the wireless lights mean]]

| id | Unit | Light | Meaning | Source |
|---|---|---|---|---|
| mv-lk1 | LumenRadio CRMX Outdoor receiver | RF Link on | Linked, with signal | mv-crmx |
| mv-lk2 | LumenRadio CRMX Outdoor receiver | RF Link off | Not linked | mv-crmx |
| mv-lk3 | LumenRadio CRMX Outdoor receiver | RF Link flashing fast | Linking, or linked and the signal is lost | mv-crmx |
| mv-lk4 | LumenRadio CRMX Outdoor receiver | Signal bar amber | 20% signal quality | mv-crmx |
| mv-lk5 | LumenRadio CRMX Outdoor receiver | Signal bar red | Link problem | mv-crmx |
| mv-lk6 | LumenRadio CRMX Outdoor transmitter | RF Link flashing slowly | It is unlinking its receivers | mv-crmx |
| mv-lk7 | Chauvet W-DMX Micro T-1 receiver | LINK off | No active link | mv-wmicro |
| mv-lk8 | Chauvet W-DMX Micro T-1 receiver | LINK blinking | Lost its link. Transmitter is off or out of range | mv-wmicro |
| mv-lk9 | Chauvet W-DMX Micro T-1 | DATA off | No data. Check the DMX cable at the transmitter | mv-wmicro |
| mv-lk10 | W-DMX UglyBox MKII as receiver | Almost always on, a short blink off | Linked, but no DMX present | mv-ugly |
| mv-lk11 | Thomann WDMX TRX | DATA green or red | Green is DMX. Red is RDM | mv-wdmxth |
| mv-lk12 | Chauvet D-Fi Hub 2 | Status red or green | Red is receive. Green is transmit. It blinks while signal passes | mv-dfi2 |
| mv-lk13 | ADJ WiFly transceiver | Green, yellow, red | Green is receiving. Yellow is sending. Red is power | mv-wifly |

[[TABLE:mv-batt|Battery lights]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| mv-bflat | Freedom Par Q9 will not turn on, even on its charger | It is fully flat | Leave it charging a few minutes, then try | - | mv-q9 |
| mv-bshort | Freedom Par Q9 is running low before the end | Its battery lights show about 100, 80, 60, 40 or 20% | Turn it down, or put it on its charger | Rated up to 12 hours, from a 3 hour charge. Turn it off at 10% | mv-q9 |
| mv-bold | A full charge no longer lasts | The battery is worn out | Use it for short spots | Get a new battery through the maker | mv-exrb mv-qa5 |
| mv-bhot | Battery light is hot, swollen, smoking or smells | The battery is failing. Lithium batteries can catch fire | Stop charging it. Keep people away from it | If it smokes, treat it as a fire | mv-q9 |
| mv-bcharge | Freedom Par Q9 gets very hot while plugged in | It is running at full output while charging | Turn it off, or turn it down | Charge it switched off | mv-q9 |
| mv-bcase | Loading battery lights into a charging case | Lithium batteries are a fire risk, and more so shut in | Lid open, lights switched off | Do not leave it unattended | mv-chg8 |
| mv-bstore | Putting battery lights away for weeks | Batteries lose charge and age on the shelf | Chauvet says store at 40 to 60% | ADJ says at least 50%, and charge every 6 months | mv-q9 mv-exrb |

[[TABLE:mv-dimmers|Dimmer packs and racks]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| mv-d1ch | One channel of a dimmer pack is dead | Its fuse, or the lamp on it | Use a light on a channel that works | The venue's technician checks the fuse after the show, unplugged. Same type and rating | mv-dmx4 mv-dds |
| mv-dlampblow | A lamp blew and took a Leviton DDS 6000 channel fuse with it | Leviton says a dying lamp can do that. It is normal | Leave that channel off for the show | The venue's technician fits both, unplugged. If it blows again, look for a short or too much load | mv-dds |
| mv-dled | LED or moving light flickers or acts odd on a dimmer pack | It has an electronic power supply. A dimmer can damage it | Take it off the pack and give it plain power | Chauvet DMX-4: set that channel to switch mode first | mv-dmx4 mv-resp |
| mv-dstuck | ETC SmartPack does nothing the desk asks | No DMX, or a fault in the pack | Run the lamps from its own test menu | Lamps work in test: look at the DMX | mv-spout |
| mv-dfull | All channels came up full on a Leviton DDS 6000 | Its lamp test. It runs when no signal is found and switch 8 is down | Get the DMX back | The manual has the switch settings | mv-dds |
| mv-dair | Leviton Topaz pack shut down, amber airflow light on | Fan stopped, airflow blocked or a module missing | See if something outside the pack is blocking the air | It resets itself once air moves. If not, the venue's technician looks at the fan and modules | mv-topaz |
| mv-dc | Flashing C on an ETC SmartPack | A power cube went over 90 C | Turn the pack off and let it cool | Dust in the fan is cleaned by the venue's technician, with the feed breaker off | mv-spc |
| mv-dot | Overtemp on an ETC Sensor rack | A dimmer module is too hot | Turn that channel down and leave the rack closed | Call a qualified technician. Modules can burn you and an open slot can be deadly | mv-sensot |
| mv-dphase | ETC rack shows Phase Off | One leg of its power is missing | Find who looks after the building's power | See [Power](/power/) | mv-cem3 |
| mv-dnodmx | ETC rack shows No DMX Port A or B | No signal on that port | Check the DMX cable into the rack | Check the line is terminated | mv-cem3 |

[[TABLE:mv-over|Overhead: mirror balls, clamps and safety bonds]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| mv-ohbad | A light hangs crooked, a clamp looks loose, or a safety bond is off | It may fall | Clear the floor under it. Stop the head moving and turn it off | Get the rigger or venue tech. Nobody goes up during the show | mv-resp mv-plb420 |
| mv-ohbond | A safety bond is kinked, frayed or its hook will not close | It is worn out | Keep people out from under that light | Take the bond out of service. Doughty says one that has caught a load is thrown away | mv-bond |
| mv-ballstop | Mirror ball stopped turning | It may be the motor. AVSL says its small one is not for users to open or repair | Leave it up and light it still | Hand the motor to a qualified repairer after the show | mv-mball3 |
| mv-ballload | Bigger mirror ball going up | The motor has a weight limit | Read the limit on the motor. It includes chain and fixings on some | It also needs a separate safety attachment | mv-mball mv-mball2 |

[[TABLE:ov-pixel|LED strip and pixel strip]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| ov-px-color | LED strip shows the wrong color. Red comes out green | Strips are wired in different color orders | WLED: Config, LED Preferences, Hardware Setup. Change the color order | Try BRG first, then the others | ov-adacfg |
| ov-px-none | LED strip does not light at all | The controller has the wrong pin, or is on the wrong end | Check the data wire goes to the end marked IN | Check the pin number in LED Preferences | ov-adacfg |
| ov-px-half | Only half the LED strip lights | The controller has the wrong count | Fix the length in LED Preferences | - | ov-adacfg |
| ov-px-after | LED strip works up to one point, then is dead or wrong | One pixel failed. Every one after it goes too | Swap that section for a spare | The rest of the strip is not damaged | ov-adabest |
| ov-px-hot | LED strip controller gets hot or keeps restarting | Power and ground may be swapped | Unplug it right away | Check those two wires before it goes on again | ov-adacfg |
| ov-px-flick | LED strip is unreliable on a long wire | The data signal is weak by the time it arrives | Put the controller within a meter or two of the first pixel | A 3.3 V controller needs a level shifter for a 5 V strip | ov-adabest |

[[TABLE:ov-uplight|Uplighters running by themselves]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| ov-up-music | Uplighter changes with the music and nobody asked it to | It is in sound mode | Menu on the light. Leave Snd and pick a fixed color or a DMX mode | - | ov-frpar |
| ov-up-lost | Wireless uplighter starts a color show when the desk is off | DMX Loss is set to Auto | Menu, DMX Loss. Choose Hold or Black | - | ov-frh1 |
| ov-up-remote | Uplighter ignores its little remote | Infrared is off, or something is in the way | Point it straight at the light | Chauvet Freedom Par: Menu to SET, then ON | ov-frpar |

[[TABLE:mv-codes|Messages on the display]]

| id | Maker and model | Message | What the maker says | What to do | Source |
|---|---|---|---|---|---|
| mv-e1 | Martin MAC series | LER, LAER or LAMP ERROR | No light seen after lamp on, or it went out suddenly | Leave it dark. Service | mv-merr |
| mv-e2 | Martin MAC series | SLER or SAFETY LOOP | A lamp hatch is open, or the heat cutout has opened | Leave it off and let it cool. Service if it stays | mv-merr |
| mv-e3 | Martin MAC series | FBEP or FBET | Pan or tilt has not matched its sensor for over 10 seconds | Check nothing blocks the head. Reset | mv-merr |
| mv-e4 | Martin MAC series | PAER or TIER | The pan or tilt alignment circuit is not working and timed out | Reset it once, then service | mv-merr |
| mv-e5 | Martin MAC series | C1ER, G1ER, FG1E, R1ER | A color or gobo wheel's magnetic sensing failed and it timed out | Reset. Stop using that wheel | mv-merr |
| mv-e6 | Martin MAC series | DRER or DRIVER CURR ERR | A driver shut down because the current was too high | Service | mv-merr |
| mv-e7 | Martin MAC series | MALE or MAINS LOW | The mains voltage is too low | Look at the power, not the light | mv-merr |
| mv-e8 | Martin MAC series | VOLT or MAIN VOLT ERROR | Mains voltage is out of range | Turn it off. Get the power checked | mv-merr |
| mv-e9 | Martin MAC series | NCPT, NCUI, NCPU and others starting NC | One board cannot reach another | Service | mv-merr |
| mv-e10 | Martin MAC series | CSER or CHECKSUM ERROR | The software is not working right and must be loaded again | Load it after the show | mv-merr |
| mv-e11 | Martin MAC series | EFHA | Effect hatch open | Turn it off. The venue's technician deals with it | mv-merr |
| mv-e12 | Martin MAC 500 | Hot | Lamp on was sent within 8 minutes of lamp off | Wait. It strikes by itself | mv-mac500 |
| mv-e13 | Martin MAC 500 | LERR | Lamp did not light within 10 minutes | Leave it dark. The venue's technician checks the lamp and voltage setting | mv-mac500 |
| mv-e14 | Martin MAC 500 | AUTO | It cannot tell which protocol is in use, as no data arrives | Check the desk is sending and the cable is in | mv-mac500 |
| mv-e15 | Martin MAC One | LDTW | The LED driver is warm. A warning, and it still works | Carry on. The venue's technician checks for dirt or a slow fan after the show | mv-macone |
| mv-e16 | Martin Atomic 3000 LED | BETW, PUTW, UITW | Above its normal operating temperature | Use it less. The warning clears as it cools | mv-atomled |
| mv-e17 | Martin Atomic 3000 LED | BETC, PUTC, UITC | Too hot. Light shut down and fans at full | Let the fans run until it is cool, then reset | mv-atomled |
| mv-e18 | Martin ERA 800 | Red triangle | It has a message waiting | Press Enter to read it | mv-ingram |
| mv-e19 | Martin ERA 800 | Temp | LED temperature error | Rest it | mv-ingram |
| mv-e20 | Martin ERA 800 | CPU1 to CPU8 | One control board has an error. CPU1 is the display, CPU2 is pan and tilt | Service | mv-ingram |
| mv-e21 | Robe Pointe | Lamp Error | Three tries to light the lamp failed | Leave it dark. Lamp or its driver | mv-rpointe |
| mv-e22 | Robe Pointe | Overheated | The head got too hot and the lamp was switched off | Let it cool | mv-rpointe |
| mv-e23 | Robe Pointe | Temper.Sensor Error | It lost its head temperature sensor, so the lamp is off | Service | mv-rpointe |
| mv-e24 | Robe Pointe | Pan Error 1 or 2, Tilt Error 1 or 2 | Head is not at home after a reset | Check from the floor for an obstruction. Reset, then service | mv-rpointe |
| mv-e25 | Robe Pointe | Lamp Fan 1 or 2 Error, Front Fan 1 or 2 Error | A fan is faulty and the lamp is off | Service | mv-rpointe |
| mv-e26 | Robe Esprite | Overheated | The LED engine is too hot and the light is closed | Let it cool. The venue's technician checks the air filters later | mv-resp |
| mv-e27 | Robe Esprite | Pan/Tilt EMS Cal. Error | The motion stabilizer is not calibrated | Calibrate it from the menu, off show | mv-resp |
| mv-e28 | Robe Esprite | Internal Error 1 or 2 | Boards are not talking to each other | In Information, Software versions, a failed board shows N/A. Tell service | mv-resp |
| mv-e29 | Robe Esprite | White 1 Short Error, up to White 8 | Some white LEDs are shorted or disconnected | Service | mv-resp |
| mv-e30 | Elation Proteus Hybrid | PAN Er or TILT Er | Not at home after a reset. Also shown if the head was blocked | Clear the way and reset | mv-eleu |
| mv-e31 | Elation Proteus Hybrid | Ballast Fault_ and a number | Lamp or input voltage, heat, or a sensor | Lamp off 3 to 5 minutes | mv-eleu |
| mv-e32 | Elation Proteus Hybrid | Humidity Warning or Excess Humidity | Humidity at 70%, or over 85% | Tell the technician | mv-eleu |
| mv-e33 | ADJ Vizi Beam Hybrid 2R | 01Er, 03Er, 05Er, 06Er | Pan, tilt, color wheel, fixed gobos | Reset once. Under three errors it keeps working | mv-vb2r |
| mv-e34 | ADJ Vizi Beam CMY | CPU-B, CPU-C, CPU-D, CPU-E Error | Lost contact with pan/tilt, effects, color or fans | Service | mv-vbcmy |
| mv-e35 | ADJ Vizi Beam CMY | Lamp Ignite Error | The lamp did not light | Leave it dark. Service | mv-vbcmy |
| mv-e36 | ADJ Vizi Beam CMY | Lamp Life Error | End of lamp life | Leave it dark. The venue's technician fits a new lamp | mv-vbcmy |
| mv-e37 | ADJ Hydro Beam X2 | Replace The Lamp Soon | 15% or 10% of lamp life is left | Press ENTER to go on. Order a lamp | mv-hx2 |
| mv-e38 | ADJ Hydro Beam X2 | Replace The Lamp Immediately | 5% or less left. It stops taking DMX | Leave it out until the lamp is changed | mv-hx2 |
| mv-e39 | Chauvet Legend 300E Spot | Lamp Startup Fail | Lamp did not start | Leave it dark. Service checks lamp, socket and ballast | mv-ch300 |
| mv-e40 | Chauvet Legend 300E Spot | Lamp too Hot Low Power | Over 105 C around the lamp. Running at low power for safety | Use it less. Service checks the fans | mv-ch300 |
| mv-e41 | Chauvet Legend 300E Spot | Lamp Too Hot Power Off | Over 110 C around the lamp. Lamp off for safety | Leave it off. Service checks the fans | mv-ch300 |
| mv-e42 | Chauvet Legend 300E Spot | Pan Reset Error or Tilt Reset Error | Head did not get home | Look from the floor for something in its way. Then service | mv-ch300 |
| mv-e43 | Chauvet Maverick Storm 2 BeamWash | LED_HOT | The LEDs are too hot | Turn it off. Service checks the fans | mv-storm2 |
| mv-e44 | Chauvet Maverick Storm 2 BeamWash | X_cm, X_op, Y_cm, Y_op | A pan (X) or tilt (Y) position sensor board, or its driver | Service | mv-storm2 |
| mv-e45 | Chauvet Maverick Storm 2 BeamWash | CPU-A, CPU-B, CPU-C | Display board, pan/tilt driver or zoom driver damaged, or its software did not load | Load the software again off show, then service | mv-storm2 |
| mv-e46 | Chauvet Rogue Outcast 1 BeamWash | Thermistor Open or Short | A temperature sensor is bad or not connected | Factory reset, update, then service | mv-out1 |
| mv-e47 | Ayrton Cobra | Err channel is, then a part name | That part has an error | Others can work as usual. Contact the dealer, Ayrton does not allow self repair | mv-cobra |
| mv-e48 | Futurelight PLB-420 | Err channel, then a part name such as PAN | That part's sensor, magnet or motor has a fault | Only that part is lost. Service | mv-plb420 |
| mv-e49 | ETC CEM3 dimmer rack | DMX Error Port A or B | The DMX is damaged or invalid | Check wiring and termination | mv-cem3 |
| mv-e50 | ETC CEM3 dimmer rack | Fan Fail | The rack fan is not drawing the current it should | Technician | mv-cem3 |

On Martin MAC fixtures an error flashes one second on, one second off. With more than one, the first flashes three times before the next.[^mv-merr] The ADJ Vizi Beam CMY and Elation Proteus Hybrid manuals say their codes can change without notice.[^mv-vbcmy] [^mv-eleu]
