## Projectors, LED walls and TVs by maker

Find the maker, then the lights. Count the flashes and write down each light's color before you unplug anything. It is the first thing the technician will ask.

A wrong input, a sleeping laptop and other faults that have no maker are in [picture wrong](/picture-wrong/). Players and media servers are in [video software](/video-software/). The same color can mean two things on two models from one maker, so match the model where the row names one.

[[TREE:prj-tree|A projector shows a warning light]]

| id | Ask | Yes | No | Source |
|---|---|---|---|---|
| prj-t-temp | Is the light called Temp or Temperature, or does the screen say it is too hot? | > prj-t-air It is hot | > prj-t-lamp Not heat | prj-op1 prj-vsps prj-ep485 |
| prj-t-air | Is something blocking a vent, or is the filter gray with dust? | Turn it off. Clear it. Let it cool with nothing against it, then try once more | The room may be too hot, or a fan has died. If it comes back, stop and call service | prj-ep485 prj-vshot prj-necpa2 |
| prj-t-lamp | Is the light called Lamp, Light or Laser? | > prj-t-lamp2 Light source | > prj-t-shut Something else | prj-op1 prj-ep485 |
| prj-t-lamp2 | Does the projector use a lamp you can buy, and not a laser? | The lamp is old, broken or badly seated. Let it cool. The person trained on it changes it | A laser is not a part you change. One restart, then service | prj-ep485 prj-ep30 |
| prj-t-shut | Is a cover, filter door or lens loose? | Turn it off. Close or lock it, then start again | Write the lights down. Unplug it. Call service | prj-snfhz85 prj-vivled |

[[TABLE:prj-eps|Epson and Panasonic projectors]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| prj-ep-hot | Epson with lamp, such as 475Wi or 1775W: Temp light flashes orange | It is getting too hot and still runs | Clear the vents and the air filter | If it goes on, replace the filter | prj-ep485 prj-ep1775 |
| prj-ep-off | Epson with lamp, such as 475Wi: power and Temp lights both red, projector off | It overheated and turned itself off | Leave it off five minutes. Clean the vents and filter | If it happens again, unplug it and call Epson | prj-ep485 |
| prj-ep-lamp | Epson with lamp, such as 475Wi: Lamp light flashes red | The lamp is burned out, broken or not seated | Let it cool, unplugged | The person trained on it reseats or changes the lamp | prj-ep485 |
| prj-ep-old | Epson with lamp: Lamp light flashes orange | The lamp is near its end | Plan a new lamp now | Epson says not to go on using it | prj-ep485 prj-ep2040 |
| prj-ep-fan | Epson with lamp, such as 475Wi: power red, Temp flashes red | A fan or a sensor has failed | Off. Unplug it | Epson service | prj-ep485 |
| prj-ep-win | Epson BrightLink 475Wi or 485Wi: Lamp and Temp lights both flash orange | Something is in front of the projection window | Take it away. Wipe the sensor | Unplug it and call Epson | prj-ep485 |
| prj-ep-hc | Epson Home Cinema 2040 or 2045: Temp steady orange, Status flashes blue, power light off | It overheated and shut down | Leave it off about five minutes | Clear vents and filter | prj-ep2040 |
| prj-ep-las | Epson large laser, EB-PU 30000 lumen type: Laser light orange, projector off | A laser fault | Off. Unplug it | Epson service | prj-ep30 |
| prj-ep-lens | Epson large laser: Laser and Temp lights both steady orange | No lens, or the lens is not read | The technician takes the lens out and refits it | Epson service | prj-ep30 |
| prj-ep-shut | Epson large laser: Laser light flashes blue, no picture | The shutter is closed | Press Shutter on the remote | - | prj-ep30 |
| prj-ep-flt | Epson large laser: Filter light orange | Too little air through it | Clear the vents. Clean or change the filter | Flashing orange is an early reminder. Steady with the picture gone is a shut down | prj-ep30 |
| prj-ep-110 | Epson 20000 lumen laser: picture dim, Laser light flashes orange fast | It runs on 110 volts, at about 55 percent | It needs a 220 volt supply for full light | An electrician decides if the room has one | prj-ep20 |
| prj-ep-word | Epson: you need more than lights to tell service | The status display has it | Look in the status screen for source, resolution and inside temperature | Take a photo of it | prj-epdisp |
| prj-pan-code | Panasonic PT-RQ7: a letter and number on the side or on screen | U is something around it. F is a part. H is a clock or sensor | Write it down. U202 to U256, U300 and U302 to U356 are heat | If the code stays after main power off and on, call the dealer | prj-panrq7 |
| prj-pan-heat | Panasonic PT-RQ7: U200, U201, U300 or U301 | Air going in or coming out is too hot | Clear the exhaust side. Cool the room | U2 is the warning, U3 is the shut off that follows | prj-panrq7 |
| prj-pan-volt | Panasonic PT-RQ7: U081 | Mains is under 90 volts | Take other loads off that circuit | An electrician if it stays | prj-panrq7 |
| prj-pan-f | Panasonic PT-RQ7: F200 to F307, F400 to F518 | Fans are F2 and F3. The light source is F4 and F5 | Main power off and on once | Dealer | prj-panrq7 |
| prj-pan-h | Panasonic PT-RQ7: H001 | The clock battery is empty | It still projects. Tell the dealer | Timers may run at the wrong hour | prj-panrq7 |
| prj-pan-u04 | Panasonic PT-D12000 type: U04 or U70 | U04: the filter is blocked. U70: the filter is missing | Clean it or fit it | - | prj-pan12k |
| prj-pan-lmp | Panasonic PT-D12000 type: U51 to U54 | One of the four lamps did not light. The last number says which | Let it cool, then turn it on again | Dealer, if it stays dark | prj-pan12k |
| prj-pan-15 | Panasonic PT-D12000 type: U15 and a dimmer picture | The room is at 40 C or more, so it holds back the light | Cool the room or the booth | - | prj-pan12k |

[[TABLE:prj-bar|Barco, Christie, NEC and Sony projectors]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| prj-bar-red | Barco UDX: standby button blinks red | An error | Read the message in its menu or on the touch panel | One restart, then service | prj-budx32 |
| prj-bar-shut | Barco UDX: on, no picture, the shutter button is red | The shutter is closed | Press it. White means open | - | prj-budx32 |
| prj-bar-src | Barco UDX: LIGHT is red | It finds no light source | Turn it off | Service | prj-budx32 |
| prj-bar-wht | Barco UDX: button blinks white | Slow is starting up. Fast is a firmware update | Wait | Never cut the power during fast white | prj-budx32 |
| prj-chr-yel | Christie HS or GS: status light flashes yellow | A warning. It keeps running | Read the message in the menu | Filter first | prj-chhs prj-chgs |
| prj-chr-red | Christie HS or GS: status light flashes red and it has turned off | An error | Clear the vents. Check the filter is in right | Christie service | prj-chhs prj-chgs |
| prj-chr-mag | Christie HS, GS or APS: the shutter light is magenta | The shutter is closed | Press Shutter | - | prj-chhs prj-chgs prj-chaps |
| prj-chr-blu | Christie HS or GS: status light flashes blue | It is cooling down | Leave the power on until it is steady blue | - | prj-chhs prj-chgs |
| prj-nec-lock | NEC PA1004UL or PA804UL: buttons do nothing, STATUS turns orange | The panel is locked, or the remote's ID does not match | Try the remote, then the panel | Unlock in the menu, or set Control ID to match | prj-necpa2 |
| prj-nec-eco | NEC PA1004UL or PA804UL: picture dim, LIGHT and TEMP both orange | It is too hot and has forced itself into Eco | Cool the room. Clear the vents | - | prj-necpa2 |
| prj-nec-red | NEC PA1004UL or PA804UL: POWER blinks red fast | Outside its temperature range | Unplug it. Clear the exhaust | Leave it about an hour | prj-necpa2 |
| prj-nec-lens | NEC PA1004UL or PA804UL: STATUS blinks orange | It wants a lens calibration | Hold the ZOOM/L-CALIB button on the projector for two seconds | Do it when nobody needs the picture | prj-necpa2 |
| prj-sny-2 | Sony VPL-PHZ51 or CWZ10: WARNING flashes twice, the other light is steady red | The top cover is loose | Close the top cover | Knocked or dropped: Sony service | prj-snphz51 prj-sncwz |
| prj-sny-3 | Sony laser projector: WARNING flashes three times, the other light is steady red | The light source did not start | Unplug it until all lights are out, then try again | Sony service | prj-snphz51 prj-sncwz prj-snfhz85 |
| prj-sny-hot | Sony laser projector: both lights flash red, twice | Too hot | Clean the filter. Clear the vents. Cool the room | - | prj-snphz51 prj-sncwz prj-snfhz85 |
| prj-sny-fhz | Sony VPL-FHZ85: two flashes, or eight | Two: side cover or air filter. Eight: the lens | Off. Fit it properly | - | prj-snfhz85 |
| prj-sny-gtz | Sony VPL-GTZ380: WARNING flashes six times | It felt a knock or a fall | Look it over. Any damage: leave it off and call Sony | No damage: unplug it until the lights are out, then start it | prj-sngtz |
| prj-oth-other | Your model is not here | Makers change the pattern between models | Search the model number and the word indicator | If the pattern is not in the manual, unplug it and call | prj-ep30 prj-snfhz85 |

[[TABLE:prj-bnq|Optoma, BenQ, ViewSonic, Acer, Canon, Vivitek, Maxell]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| prj-op-lamp | Optoma lamp projector: lamp light steady red, power flashes red | The lamp has failed | Turn it off and let it cool | A new lamp, fitted by somebody trained | prj-op1 |
| prj-op-fan | Optoma: temperature light flashes, or "FAN LOCKED" | A fan has stopped | Off. Unplug it | Optoma service | prj-op1 prj-op2 |
| prj-op-hot | Optoma: temperature light steady, or "TEMPERATURE TOO HIGH" | Too hot | Clear the air in and out | The manual's limit for the room is on the same message | prj-op1 prj-op2 |
| prj-vs-ps | ViewSonic PS502W: temperature light flashes, or stays on | Flashing is a fan. Steady is heat | Clear the vents and let it cool | Fan: service | prj-vsps |
| prj-vs-off | ViewSonic: turns off by itself in the show | Heat | 50 cm of free space round it. Clean the filters | High Altitude Mode above 1,500 meters | prj-vshot |
| prj-ac-hot | Acer: TEMP light steady, or blinking | Steady is too hot. Blinking is a stuck fan | Clear the vents. Let it cool | Fan: service | prj-acer |
| prj-bq-light | BenQ LU935: LIGHT is orange while the picture is on | The light source has reached its set life | It still works. Plan for service | - | prj-bqlu |
| prj-bq-wheel | BenQ LU935: POWER green and LIGHT red | A color wheel did not start | Turn it off | BenQ service | prj-bqlu |
| prj-bq-temp | BenQ LU935: POWER green and TEMP red | Too hot | Clear the vents. Cool the room | Power red or flashing red with a TEMP light: a fan. Service | prj-bqlu |
| prj-cn-lens | Canon LX-MU800Z or LX-MU600Z: POWER red, STATUS flashes red | The lens or a cover | Off. Check the lens and the cover are fixed | Service if it comes back | prj-canon |
| prj-cn-four | Canon LX-MU800Z or LX-MU600Z: STATUS flashes four times, or LIGHT six times | Four is a fan. Six is the laser | Off for five minutes or more, then on | Service if it comes back | prj-canon |
| prj-viv-n | Vivitek laser: lights blink in numbers | POWER six times is a fan. LIGHT then counts which one | Unplug it. Wait one minute. Try once | Still blinking: service | prj-vivled |
| prj-viv-temp | Vivitek laser: TEMP light on | Too hot. LIGHT blinks one to five for the place | Unplug it. Clear the vents | Still on after a minute: service | prj-vivled |
| prj-viv-open | Vivitek laser: POWER blinks seven times | The case is open. With one LIGHT blink, the lens | Close it, lens locked | Service | prj-vivled |
| prj-viv-flt | Vivitek laser: FILTER light on, picture fine | It asks for a new air filter | Change it | - | prj-vivled |
| prj-mx-pow | Maxell MP-WU8801 or MP-WU8701: POWER orange, or blinking green | Orange is standby. Blinking green is starting | Wait for steady green | Any other light: the maker's full manual | prj-maxell |
| prj-pj-unp | A laser projector fails once and is fine after a restart | Could be heat, voltage or a real fault | Note the time, the lights and the room temperature | Call before the next show, not during it | prj-vivled prj-canon |

[[TABLE:prj-nova|LED wall: the box in the rack]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| prj-nv-inb | NovaStar VX1000: an input button flashes blue | The layer uses that input and nothing arrives on it | Wake the source. Check its cable | Pick an input that is steady blue | prj-vx1kc |
| prj-nv-vx6 | NovaStar VX6s: an input button flashes | That input is chosen and has no source | Source on, cable in | Choose another input | prj-vx6 |
| prj-nv-frz | NovaStar VX6s: the wall is stuck on one frame | Freeze is on | Display Control, then Normal | The FN button may be set to Freeze or Black Out | prj-vx6 |
| prj-nv-test | NovaStar VX1000: the TEST button does nothing | Freeze or black out is on | Turn it off first | - | prj-vx1kc |
| prj-nv-lock | NovaStar VX1000 or VX6s: buttons do nothing | They are locked | Hold the knob and ESC together. Three seconds on the VX1000 | - | prj-vx1kc prj-vx6 |
| prj-nv-rst | Processor: somebody wants to press factory reset | It loses the screen setup | Stop. Find the file for this wall first | The company that built the wall has it | prj-vx6 prj-brom |
| prj-br-blk | Brompton Tessera: wall black, Blackout button lit | Blackout is on | Press Blackout | Check Freeze too | prj-brom |
| prj-br-hot | Brompton Tessera: Overtemp light blinks | Hot and still running | Give it air now | Steady on: it has shut itself down | prj-brom |
| prj-br-rst | Brompton Tessera: thinking about the Reset button | A short press restarts it. Ten seconds wipes it | Do not hold it | The wipe deletes every project file | prj-brom |
| prj-br-yel | Brompton panels: one panel's rear light blinks yellow | Somebody turned on Beacon to find it | Turn Beacon off in the software | - | prj-brom |
| prj-rg-lock | RGBlink Venus X1Pro: "Buttons are locked!" | Panel lock | Hold MENU for five seconds | - | prj-rgx1 |
| prj-rg-red | RGBlink Venus X1Pro: an input button flashes red | It is in preview, or there is no signal | Check that source | Pick another input | prj-rgx1 |
| prj-rg-blk | RGBlink Venus X1Pro: the wall is black, the BLACK button is lit | Black is on | Press BLACK again | The button can be set to freeze or a test pattern | prj-rgx1 |
| prj-mg-frz | Magnimage LED-540: stuck picture, or none | Freeze, or the wrong input | Function menu, Freeze, Off | Check brightness and contrast are not at zero | prj-mag500 |
| prj-hu-lock | Huidu HDP601: buttons do nothing | Key lock | The lock is in the System menu | The supplier, if the menu will not open | prj-huvp |
| prj-hu-blk | Huidu HDP601: wall is black, box is on | The Black key | Press Black again | Then check the input | prj-huvp |

[[TABLE:prj-cards|LED wall: the lights on the cards behind it]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| prj-rc-off | Colorlight 5A-75B: no red light on one card | No power to it | Tell the wall technician which cabinet | - | prj-cl75b |
| prj-rc-sig | Colorlight 5A-75B: red is on, the signal light does not flash | No data from the box in the rack | The network cable to that cabinet, or the cabinet before it | Swap the cable with a good one | prj-cl75b |
| prj-rc-find | Colorlight 5A-75B: the light flashes very fast on one cabinet | The software is pointing at it | Turn off highlight in the software | - | prj-cl75b |
| prj-rc-test | Colorlight 5A-75B: is it the panel or the signal | - | The test button on the card shows plain colors | Colors are good: the fault is the data. Colors are bad: the panel | prj-cl75b2 |
| prj-ln-green | Linsn wall is black after somebody clicked in LedSet | The software turned the screen off | Click the same button, now called Turn on | Look at the green light on the sending card. It should come back | prj-linset |
| prj-hu-both | Huidu control card: both lights off | No power | The 5 volt supply. Technician | - | prj-huunify |
| prj-hu-red | Huidu control card: red on, green off | No signal, or wrong settings | Check the network cable | Settings in the player software | prj-huunify |
| prj-hu-fw | Huidu control card: red flashes, green off | Its firmware is broken | It has to be written again from a computer | Supplier | prj-huunify |
| prj-hu-zero | Huidu wall black, card lights healthy | Brightness at zero, a schedule, or an empty program | Look at brightness and the schedule | Then the program list | prj-huunify |

[[TABLE:prj-sign|TVs and signs: turned off, wrong input, locked]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| prj-tv-15 | Screen goes off after about fifteen minutes | No signal, so it saves power | Wake the source | Turn off "No Signal Power Off" in its menu | prj-lgs1 prj-ssg prj-panpd |
| prj-tv-4h | Screen goes off in the middle of the night with a good picture | It turns off if nobody touches the remote | LG: turn off No IR Power Off | Samsung: turn off Auto Power Off | prj-lgs1 prj-ssg |
| prj-tv-sched | Screen turns on and off at set hours | A timer in the screen | Look for Schedule or On/Off Timer | Philips: the light blinks amber and red when a schedule is set | prj-phq prj-ssg |
| prj-tv-blink | Samsung sign: black, the power light blinks about once a second | It is saving power. The computer sleeps | Move the mouse | Check the computer is on | prj-ssg |
| prj-tv-src | Samsung sign: jumps to another input by itself | Auto Source Switching | System, Auto Source Switching, Off | Or set the input you want as Primary | prj-ssg |
| prj-ph-inp | Philips Q-Line sign: jumps to another input | Auto Signal Detection or Failover | Set it to Off to choose by hand | - | prj-phq |
| prj-tv-opt | Samsung sign or box: "Not Optimum Mode" | The computer sends a size or rate it cannot show | Lower the resolution or refresh rate | Use the size printed in the manual | prj-ssg prj-ssled |
| prj-tv-test | Samsung sign: is it the screen or the source | - | Off. Pull all video cables. On. It should say No Cable Connected | It says so: the screen is good | prj-ssg |
| prj-sm-lock | Samsung sign: the remote does next to nothing | Safety Lock On | It wants a four digit PIN | Ask whoever set it. Samsung service if it is lost | prj-ssg |
| prj-lg-lock | LG sign: the remote or the keys are dead | IR Operation Lock or Local Key Lock | Power may still work. That is one of its settings | The person with the password opens the menu | prj-lgs1 |
| prj-lg-usb | LG sign: the USB stick is ignored | USB Lock is on | Admin, Lock Mode, USB Lock | Then the file type | prj-lgs1 |
| prj-ph-lock | Philips Q-Line sign: the remote does nothing | A cable in the IR IN socket, or the remote is locked | Look for a plug in IR IN. It turns the front sensor off | Hold INFO six seconds to unlock | prj-phq |
| prj-ph-red | Philips Q-Line sign: the light blinks red | It has found a failure | Unplug it for a minute | Service | prj-phq |
| prj-ph-none | Philips Q-Line sign: no light at all | The main switch on the back | Turn it on | The cable and the outlet | prj-phq |
| prj-pa-lock | Panasonic TH-CQ1U type screen: the remote or the buttons do nothing | RC control lock or Button lock | Try the other one, remote or buttons | Setup menu: set the lock to Unlocked | prj-panpd |
| prj-sn-pro | Sony BRAVIA pro screen: no menus, only one input | Pro mode. It is set up to be left alone | Ask for the four digit PIN | Without it nobody can change the mode | prj-snlock prj-snhg |
| prj-sn-wake | Sony BRAVIA pro screen: turns on and changes input by itself | Wake-up on signal | Pro settings, turn it off for that HDMI | - | prj-snhg |
| prj-ht-vol | Samsung hotel TV: the volume stops half way, or jumps at power on | Hotel mode sets a top and a start volume | Ask the building for the hotel menu | Max Volume, Power On Volume | prj-sshg |
| prj-ht-src | Samsung hotel TV: always starts on the wrong input | Power On Source in hotel mode | Change it in the hotel menu | Turn it off and on so it keeps the change | prj-sshg |
| prj-ht-key | Samsung hotel TV: the keys on the set are dead | Panel Button Lock in hotel mode | Use the remote | Unlock it in the hotel menu | prj-sshg |
| prj-ht-lg | LG commercial TV, LV640S type: volume has a ceiling, some keys do nothing | Public Display Mode | The installer's menu has it, with Key Management and Volume | Turn the mode Off and all its rules stop | prj-lgcom |
| prj-tv-usb | A clip on a USB stick plays on the laptop, not on the screen | The type of file | Use an MP4 | Look at the format list of that model | prj-lgs1 |
| prj-tv-burn | A logo stays on the screen like a ghost | A still picture for too long | Show moving video, or turn it off for a while | Turn on the screen saver or the pixel shift | prj-ssg prj-phq prj-lgs1 |
| prj-tv-oled | LG OLED sign: marks or ghost lines | A still picture for too long | Advanced Settings, OLED Panel Settings, Clear Panel Noise | Leave it alone while it runs, and five minutes after | prj-lgs2 |
| prj-tv-energy | Samsung sign: too dim, or its brightness changes with the hour | Eco Solution or a brightness schedule | System, Eco Solution | Look for a light sensor setting | prj-ssg |

[[TABLE:prj-touch|Touch screens and whiteboards]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| prj-tc-usb | Picture is good, touch does nothing | Touch needs a USB cable from the screen to the computer | Plug it in | Another cable, five meters or less | prj-ssg prj-vstr prj-sm800 |
| prj-tc-bq | BenQ touch screen: touch works on one input and not on another | Each HDMI has its own touch USB socket | HDMI 1 goes with TOUCH-USB1, 2 with 2, 3 with 3 | HDMI 4 and VGA go with TOUCH-USB4 | prj-bqtou |
| prj-tc-off | Touch lands beside your finger | The picture does not fill the screen, or it needs aligning | Get rid of black bars. Match the resolution | Orient or calibrate | prj-smgx prj-bqcal |
| prj-tc-dirt | Touch is slow, wrong or dead in one spot | Dirt on the glass, or strong light on the screen | Clean it. Turn lamps and spotlights away | Restart it | prj-smgx prj-vstr prj-ssg |
| prj-tc-sm | SMART Board 800: the Ready light is red | It has power and does not reach the computer | Check the USB cable, five meters or less | Flashing green: install or start the SMART driver | prj-sm800 |
| prj-tc-smoff | SMART Board GX Plus: no light at all | The switch beside the power plug | Turn it on | Test the outlet with something else | prj-smgx |
| prj-tc-smb | SMART Board GX Plus: power light blue, screen blank | The computer sleeps, or the wrong input | Wake the computer. Open the home screen | Another video cable | prj-smgx |
| prj-tc-vs | ViewSonic ViewBoard: shuts down in the talk | Sleep mode, or the power | Plug the video cable in again to wake it | Another outlet | prj-vstr |
