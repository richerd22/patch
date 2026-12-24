## The door, the bar and the building

The things that stop a night away from the booth: scanners, tills, radios, cameras, alarms, air, beer and water. Mains, gas, lifts, fire systems and refrigeration are for qualified people. The rows say what is happening and who to call.

[[TREE:dbb-red|The ticket scanner went red]]

| id | Ask | Yes | No | Source |
|---|---|---|---|---|
| dbb-red-used | Does it say already scanned, already used or redeemed? | > dbb-red-time Look at when | > dbb-red-gate Go on | dbb-skid dbb-rascan |
| dbb-red-time | Was the first scan a moment ago, on your own scanner? | You scanned it twice. Let them in, and watch the screen after each scan | Ask how many tickets they hold and look the booking up by name. They may be showing one that is used | dbb-skid |
| dbb-red-gate | Does it say wrong gate, or is a ticket filter on? | The ticket is fine and this scanner is set to refuse that type. Send them to the right line or switch the type back on | > dbb-red-event Go on | dbb-rascan dbb-skid |
| dbb-red-event | Is the ticket for tonight and for this event? | Scan it again, then search the name or the order number | It is the wrong ticket. Ask if they have another one on the phone | dbb-skid dbb-rascan |

[[TABLE:dbb-tickets|Tickets and the guest list]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| dbb-tk-none | Ticket will not scan, the QR code or barcode does nothing | Phone screen is too dim, there is glare on it, or the scanner is at the wrong distance | Have them turn the brightness up. Move the scanner closer, then further away | Type in the number under the code, or search the name | dbb-tickit dbb-cm dbb-rascan |
| dbb-tk-dark | Too dark at the door to scan printed tickets | The camera cannot see the code | Turn on the flashlight in the scanning app | Resident Advisor says it drains the battery much faster. Skiddle says not. Start with a full charge | dbb-rawalk dbb-skid |
| dbb-tk-used | Ticket says already scanned or redeemed | Scanned twice by accident, or somebody came in on it | Look at the time of the first scan | Ask how many tickets they have and check the others in the booking | dbb-skid |
| dbb-tk-same | Two people show the same ticket code | The first one in used it. Scanners with no internet do not know about each other's scans | Look up the time of the first scan | Get the scanners back online so they share what they scanned | dbb-skid dbb-pretix |
| dbb-tk-invalid | Skiddle RapidScan: red screen, buzz, ticket is invalid | It is for another event, the phone is set to other ticket types, or it is not a real ticket for this one | Scan it once more, then read the event on the ticket | See if they have tickets for other events on the same phone | dbb-skid |
| dbb-tk-gate | RA Scan says Incorrect gate | This phone is set to refuse that ticket type | Send them to the line for that ticket | Gates tab, tick the ticket type again | dbb-rascan |
| dbb-tk-phone | Guest's phone is dead or cracked, or they cannot find the ticket | - | Search their name, the order number or the barcode number in the scanning app | Skiddle says to check ID when you go by name | dbb-rascan dbb-skid |
| dbb-tk-undo | RA Scan: checked in the wrong person | - | Do not press Resume Scanning. Tap the name, then Undo Scan | Too late for that: find them in Search and tap Undo Scan | dbb-rascan |
| dbb-tk-offline | No internet at the door. Can we still scan tickets? | Some apps keep the ticket list on the phone, some ask a server each time | RA Scan and Skiddle RapidScan carry on if the event was loaded while online | The TicketSource phone app needs a connection. Try mobile data | dbb-rascan dbb-skid dbb-tsource |
| dbb-tk-late | Ticket bought tonight does not show on the scanner | The scanner has not fetched the new sales | Get it online and let it sync | Tickit: swipe down on the Search screen | dbb-tickit dbb-tsource |
| dbb-tk-logout | RA Scan warns about unsynced scans when you log out | Scans made offline are still on this phone | Cancel. Get back on Wi-Fi or mobile data | Log out when the count is zero. Log out before that and those check-ins are lost for good | dbb-rascan |
| dbb-tk-pending | RA Ticket Scanner says pending upload and the number does not go down | The phone is struggling to reach the internet | Sync the device | Advanced, then local sync: the scanners share over a Wi-Fi router with no internet | dbb-rawalk |
| dbb-tk-code | RA Scan will not take the access code | Codes run out 7 days after they are made, and capitals matter | Type it again, capitals and all | Have someone make a new code in RA Pro | dbb-rascan |
| dbb-tk-gone | TicketSource app: tonight's event has gone from the list | It leaves the list once its finish time has passed, or this login has no access to it | Scan them in from the Scan menu in the web dashboard | Ask the account administrator for access | dbb-tsource |
| dbb-tk-event | Eventbrite: nowhere to check people in | You are in the app for buying tickets | Use Eventbrite Organizer instead | Check In at the bottom, then the orange scan button. These steps are from an event organizer's sheet, not from Eventbrite | dbb-evglo |
| dbb-tk-dice | DICE Access has no internet | - | Use its backup mode, which lets you check tickets by hand | - | dbb-dice |
| dbb-tk-frozen | Rented ticket scanner from CM.com is frozen | - | Close the scanning app fully and open it again | Hold the power button and restart the scanner | dbb-cm |
| dbb-tk-laser | CM.com scanner uses its slow camera and not the laser | Wrong scan mode | Menu, Scan Mode, Scanner | - | dbb-cm |
| dbb-tk-mute | Zebra ticket scanner makes no beep | Volume is down or it is muted | Volume button on the right side | The bell icon should have no line through it | dbb-cm |
| dbb-tk-list | Name is not on the guest list and the promoter says let them in | - | Older RA Ticket Scanner app: tap Add, fill in the name, submit | It counts as guest list. They are not charged | dbb-rawalk |

Scanners should be logged in with the event open before doors, on good internet. That is when the ticket list lands on the phone.[^dbb-rascan] A Windows version of the TicketSource scanner works with no internet at all, but use it on one door only: two laptops cannot tell each other what they scanned.[^dbb-tsource]

[[TABLE:dbb-cards|Card machines and tills]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| dbb-cc-sqdown | Square declines every card and the internet is fine | Square itself may have a problem | Look at issquareup.com | If it is down: Settings, Hardware, Network, Wi-Fi off. The till goes offline and stores the cards | dbb-sqfail |
| dbb-cc-sqpend | Square has offline payments waiting and somebody wants to sign out or reset it | The payments are only on that device | Do not sign out, delete the app, switch mode or location, or factory reset. The payments would be lost for good | A restart is fine. Switch it on again and get it online | dbb-sqfail |
| dbb-cc-sq24 | Square Reader or Stand stops taking offline cards after a day | Readers and Stands take offline cards for 24 hours, then they have to connect | Connect to the internet with the reader attached | Upload inside 72 hours from the start or the payments expire | dbb-sqoff |
| dbb-cc-sqpair | Square Reader will not pair or keeps dropping | Low battery, metal in the way, too far, or it belongs to another phone | Charge it. One short press should show green lights | Hold its button 20 seconds until the red lights stop flashing. That restart loses nothing | dbb-sqbt |
| dbb-cc-sqroot | Square on Android says This device is not supported | Developer options are on, or the phone is rooted | Turn Developer options off, restart, pair again | Use another phone | dbb-sqbt |
| dbb-cc-zpair | Zettle Reader 2 will not connect to the phone | Bluetooth is off, or the reader is too far away | Bluetooth on, within 15 m, then Settings, Card readers in the app | Forget card reader, then pair it again | dbb-zet2 |
| dbb-cc-zcharge | Zettle Reader 2 is in the dock and not charging | Dirty contacts, a bad cable, or the dock for the older reader | Try another cable. It needs Dock 2 | Clean the 5 gold contacts with a soft cloth and alcohol. No metal tools | dbb-zet2 |
| dbb-cc-zfreeze | Zettle Reader 2 shows Watchdog reset or BLE8XX, or it is frozen | - | Frozen: hold power for up to 3 seconds, then start it | Error message: hold power and 9 together for 5 seconds | dbb-zet2 |
| dbb-cc-zdamage | Zettle Reader 2 says Reader Damaged | A knock or drop set off its protection | Take it out of use and contact Zettle | - | dbb-zet2 |
| dbb-cc-zsleep | Zettle Reader 2 turns itself off between customers | It sleeps to save the battery | Press the power button, or start a payment | - | dbb-zet2 |
| dbb-cc-sumup | SumUp Air will not connect, or shows error 1001 | The Bluetooth link is stuck | Off the charger, Bluetooth off on the phone, reader off | Hold its power button until Release for BT and a beep. Wait for a second beep, then Bluetooth on | dbb-r2oair |
| dbb-cc-toast | Toast shows a yellow Offline Mode banner | About 40 seconds with no connection to the internet, the network or Toast | Look at status.toasttab.com. Keep taking orders and cards | Do not unplug, switch off, restart the router, log out or delete the app | dbb-toast |
| dbb-cc-toastcap | Toast is offline at closing and you want to cash up | Checks cannot be closed offline. Staff may not be able to clock out either | Leave Capture on the Close Out Day screen alone | Collect the cash, keep the signed slips and write down when people left | dbb-toast |
| dbb-cc-clover | Clover Mini or Flex has no internet | It stores cards. The default is up to 7 days | Take small payments and get it online soon. A stored card can still be declined | Refused: the owner may have set a limit or switched it off | dbb-clover |
| dbb-cc-shop | Shopify POS went offline in the middle of the night's sales | - | Do not sign out or switch the device off. Offline orders may be lost | No refunds, gift cards, tips or discount codes until it is back | dbb-shopfeat |
| dbb-cc-stripe | Stripe Terminal reader has no internet | The app or the reader can store payments and send them later | Insert or tap. Swiping is not allowed offline | In the European Economic Area the card goes in and the PIN is typed | dbb-stripeoff |
| dbb-cc-wise | Stripe's WisePOS E is on and will not take a payment | It cannot reach Stripe | Swipe in from the left edge, Settings, Diagnostics | Stripe connectivity has to pass. If it fails, the network is the problem | dbb-stwp |
| dbb-cc-wisedock | WisePOS E is docked and has no Ethernet | The cables went in after the reader | Take the reader out, check both cables are in, put it back | Run Diagnostics | dbb-stwp |
| dbb-cc-wisemid | WisePOS E restarts at midnight, in the middle of the night's sales | It restarts every day at midnight for card security rules | Wait for it, then connect the till app again. The restart drops that link | Leave it on and on power, so updates do not start when you open | dbb-stwp |
| dbb-cc-double | Customer sees a card charge and Square has no such sale | The payment was cancelled or broken off. The bank is still holding the money | Check Transactions. Not there means it is pending, not taken | It should drop off after a few business days. The bank decides when | dbb-sqfail |
| dbb-cc-refund | Customer wants a refund and the till is offline | Shopify cannot do returns offline | Take the details and do it when the till is back | Square: the payment has to upload first | dbb-shopfeat dbb-sqoff |
| dbb-cc-call | A phone call stops a payment on the Square app | A call or a text can interrupt the app | Look in Transactions. Did the payment go through? | Not there: finish the call and take it again | dbb-sqfail |

Nobody tells you about a declined card while you are offline. You find out when the till is back, and the loss is yours.[^dbb-sqoff][^dbb-toast] Insert the card and have them type the PIN when you can.[^dbb-toast] Set a maximum per offline sale before the night: Square, Clover and Toast all have one.[^dbb-sqoff][^dbb-clover][^dbb-toastcc] How long you may stay offline is in [Internet is down and the bar cannot take cards](/odd-nights/#on-cards).

[[TABLE:dbb-printers|Receipt printers and the cash drawer]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| dbb-pr-toast | Toast printer will not print, or the till says Please reboot printer | A cable or network fault | Unplug power and Ethernet, wait 30 seconds, plug both in | Push the Ethernet cable home at both ends, or swap it | dbb-toaprt |
| dbb-pr-ip | Two Toast printers are dead after a power cut | Both came back with the same network address | Compare the IP addresses in Device Setup, Printer Setup | Same address on two of them: follow Toast's steps for Printer Error Detected | dbb-toaprt |
| dbb-pr-blank | Toast receipt printer feeds blank paper | Roll is in backwards, or it is the wrong paper | Curved side of the roll down, paper feeding from the bottom | Scratch it with a fingernail. Thermal paper marks | dbb-toaprt |
| dbb-pr-jam | Toast printer stops halfway, clicks or does not cut | Paper or a scrap in the cutter, or the roll is nearly out | Open it, clear the scraps, seat the roll | Close the cover until it snaps | dbb-toaprt |
| dbb-pr-square | Square does not find the receipt printer | No paper, no power, wrong network, or it is paired to another till | Paper in, power on. Wi-Fi and Ethernet printers have to be on the till's network | A USB or Bluetooth printer serves one till only | dbb-sqprint |
| dbb-pr-reset | Square Terminal or Register shows a black screen with a countdown | You held the power button too long. At zero it factory resets | Let go now | To restart, let go as soon as you see Restart, then tap it | dbb-sqprint |
| dbb-pr-drawer | Cash drawer will not open with Square | The cable, or receipts are not switched on for the printer | Reseat the cable at both ends | Printer profile on, with Receipts ticked. Restart the app | dbb-sqdraw |
| dbb-pr-stand | Square Stand restarts when the cash drawer opens | Drawer or printer is connected two ways | One way each: the drawer by USB or through the printer, not both | - | dbb-sqdraw |
| dbb-pr-key | Shopify POS: cash drawer is shut and the till is offline | - | Use the key that came with it | Bluetooth, USB and network printers can still print and open it with no internet | dbb-shopfeat |

[[TABLE:dbb-radios|Two-way radios]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| dbb-rd-hear | Radio is on and nobody can hear me | Different channel or privacy code, or you are too far away | Same channel and same code on every radio | Hold the talk button all the way down. Move closer | dbb-clp dbb-uv5r dbb-hyt502 |
| dbb-rd-silent | Baofeng UV-5R lights up on a call and has no sound | Volume is down, or its code does not match | Turn the volume up | Match the CTCSS or DCS code, or switch it off | dbb-uv5r |
| dbb-rd-static | Motorola CLP radio: loud static or crackle | Radios are too close together, too far apart, or the battery is low | Keep them at least 1.5 m (5 ft) apart | Charge or swap the battery | dbb-clp |
| dbb-rd-hiss | Baofeng UV-5R hisses all the time | Squelch is at 0, which leaves the speaker open | Menu 0, SQL. The default is 3 | - | dbb-uv5r |
| dbb-rd-others | Strangers are talking on our radio channel | Somebody else is on the same frequency | Change channel on every radio | Set a code on all of them. It hides other people, it does not remove them | dbb-hyt502 dbb-ctcss |
| dbb-rd-secret | Can other people hear us on the radio? | A privacy code is a filter, not encryption | Say nothing you would not say aloud | Real privacy needs radios with encryption | dbb-ctcss |
| dbb-rd-vox | Radio transmits by itself, or the channel is always busy | Voice control (VOX) is on and the music sets it off | Turn VOX off | Or turn its sensitivity down | dbb-uv5r |
| dbb-rd-cut | Motorola T82 beeps and cuts me off while I talk | It stops after 60 seconds of holding the button | Let go and press again | - | dbb-t82 |
| dbb-rd-chirp | Motorola T82 chirps every so often | Low battery | Charge it or swap the battery | - | dbb-t82 |
| dbb-rd-keys | Baofeng UV-5R buttons do nothing | Keypad lock is on. The side keys still work | Hold the # key about two seconds | - | dbb-uv5r |
| dbb-rd-dead | Two-way radio will not turn on | Flat battery, or it is not seated | Take the battery off and put it back | Charge it. Clean the contacts | dbb-uv5r dbb-hyt502 |
| dbb-rd-digital | Hytera radios are on the same channel and cannot reach each other | One is on a digital channel, one on analog | Put all of them on the same type | The frequency and signaling have to match too | dbb-hyt502 |
| dbb-rd-wet | Motorola CLP radio fell in a drink or a bucket | It resists splashes only with the dust cover or an earpiece plugged in | Switch it off and take the battery out | Dry it with a cloth. Do not use it until it is dry right through | dbb-clp |
| dbb-rd-license | Do we need a license for the door radios? | It depends on the country and the radio | United States: GMRS needs a license, held by a person. It covers them and close family, not staff | Other personal radio services there need none unless their own rules say so | dbb-uv5ecfr dbb-frslii |

[[TABLE:dbb-door|Search, ID, counting and the metal detector]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| dbb-dr-id | Door staff want to keep a guest's ID | In the UK a door license gives no power to seize it | Look at it with the guest's permission | No permission: you can refuse entry | dbb-siaid |
| dbb-dr-bag | Can door staff put their hands in a bag? | United Kingdom: yes, once the person agrees | Ask first, then follow the venue's search instructions | They may say to use a wand | dbb-siabag |
| dbb-dr-count | Nobody knows how many people are inside | - | Count in and out at every door | Staff count toward the limit too, says a UK fire service | dbb-avonf dbb-siaspec |
| dbb-dr-arch | Walk-through metal detector alarms with nobody in it | Moving metal or electrical gear nearby, or it is rocking | Garrett PD 6500i: get doors, bins, barriers and people away from it | Turn off nearby gear one piece at a time, or move the arch | dbb-gar |
| dbb-dr-floor | Metal detector alarms when people walk near it on a stage or deck | The floor moves | Garrett: hard, level floor that does not shake. No wood or metal platforms outdoors | - | dbb-gar |
| dbb-dr-optic | Garrett PD 6500i says RX OPTIC FAIL | Something covers the sensor openings inside the side panels | Clear them. They are about 30 inches (76 cm) off the floor | - | dbb-gar |
| dbb-dr-bal | Garrett PD 6500i says BAL FAIL | A large piece of metal is close by | Move the metal, or move the arch | Still there: the supplier. The next checks are inside it | dbb-gar |
| dbb-dr-sys | Garrett PD 6500i alarms, flashes and says SYSTEM FAILURE | The self test found a fault that stops it working properly | Tell the supervisor and search by hand | Call the supplier or Garrett | dbb-gar |
| dbb-dr-person | Guest sets off the walk-through metal detector | Metal on them | Step out, take the metal off | Walk through again, or scan with the hand wand. If they object for a medical reason, search another way | dbb-gar |

A guest with a pacemaker does not get a hand wand over it. See [Guest has a pacemaker](/guests-and-access/#acc-hc-pace).

[[TABLE:dbb-cctv|Security cameras]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| dbb-cv-rec | Reolink recorder is not recording | Hard disk not found, no schedule, or it is full and may not overwrite | Is the disk listed with the right size? | Check the schedule, and switch Overwrite on | dbb-reorec |
| dbb-cv-off | No picture from the Reolink recorder on the phone, or Connection Failed | Recorder has no power or no network | Green light on the front? Light at its network port? | Other cable, other router port. Restart recorder and router | dbb-reooff |
| dbb-cv-time | Security camera shows the wrong time | It cannot reach the internet to set its clock | Reolink: get the camera online, then sync again | - | dbb-reotime |
| dbb-cv-ask | Someone asks for CCTV footage of themselves | In the UK and the EU people have that right | Ask for the date, the time and how to know them. Save the clip before it is overwritten | The answer is due inside one month. In the UK it is normally free | dbb-govcctv dbb-edpbvid |
| dbb-cv-others | Other guests are in the CCTV clip somebody asked for | You may not be allowed to share it | Blur the others out | UK: if you cannot, offer to show it to them on site | dbb-govcctv dbb-edpbvid |
| dbb-cv-police | Police ask for the security camera footage | - | EU: national law decides when you hand it over. Send them to the person in charge | EU: sending a clip nobody asked for needs a good reason, such as real suspicion of a crime | dbb-edpbvid |

[[TABLE:dbb-alarm|Burglar alarm and door entry]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| dbb-al-set | Burglar alarm beeps fast at closing and will not set | A zone is open, such as a door or a window | Read the zone on the keypad and close it | Honeywell Galaxy 2: a constant tone means the zones are shut. Two beeps mean it is set | dbb-galg2 |
| dbb-al-esc | Someone is still in the building while the alarm sets | - | Galaxy 2: press esc on the same keypad before it finishes | - | dbb-galg2 |
| dbb-al-alert | Honeywell Galaxy 2 says Alert! and beeps now and then | A fault while the alarm is off | Type your PIN, press ent and read it with the A> and B< keys | If it will not clear, call the installer | dbb-galg2 |
| dbb-al-after | Burglar alarm went off last night and will not set tonight | It has not been reset. Some users cannot do that | Look at the alarm on the keypad with your code | Ask the installer who may reset it | dbb-galg2 |
| dbb-en-icon | Aiphone IX or IXG intercom has no door release button | The door station is not in the address book, or its relay is not set for the door | Check the address book and the relay output setting | Upload the settings to all stations and test. Then Aiphone support, who can fix the keys | dbb-aiph |
| dbb-en-open | Door entry buzzer does not open the door | Power, cable, network or a setting | One door, one user, every time or now and then? Write it down first | Check power and cable, then one setting at a time. | dbb-secwh |

[[TABLE:dbb-fire|Exits, fire doors and alarms]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| dbb-fr-wedge | Fire door is wedged open | - | Take the wedge out. Smoke spreads through a door like that | A door that has to stand open needs a holder that lets go when the alarm sounds | dbb-poa |
| dbb-fr-block | Fire exit is blocked by cases, chairs, bins or a parked car | - | Clear it now, inside and outside | A keep clear notice on the outside of the door | dbb-avonf dbb-poa |
| dbb-fr-locked | Fire exit is locked while people are in the building | - | Unlock it now. It has to open from inside with no key or code | Put a person on the door instead | dbb-poa acc-hsedrv |
| dbb-fr-sign | Exit sign is dark or covered by a banner or screen | - | Uncover it. Report a dead one | Signs have to be lit from inside where the lights go down | dbb-poa |
| dbb-fr-emlight | Do the emergency lights work? | Most run on batteries | Look for broken units before the night. Do the full test when nobody needs them straight after it | One US state's guide: 30 seconds each month, 90 minutes each year, written down | dbb-ksem dbb-poa |
| dbb-fr-look | Fire alarm is going. Is it real? | - | Get everybody out first, every time | No fire in sight: one UK fire service has two people look, if it is safe, and one at the panel. Any sign of fire: out, and call | dbb-nottreset |
| dbb-fr-again | Fire alarm went off, was silenced, and the night goes on | A silenced panel may not notice another fire | A trained person resets it, or the alarm company | Write it in the logbook: where and why | dbb-nottreset |
| dbb-fr-brigade | Fire alarm sounds and nobody knows if the fire service is coming | Some do not turn out to an alarm on its own. One big UK service may not by day, for most business buildings | Call your local emergency number if there is any sign of fire. Say it is a fire | Ask your own fire service what it does | dbb-gn54 dbb-nottreset |
| dbb-fr-steam | Fire alarm keeps going off for nothing | Steam, cooking or spray close to a detector | Find out which detector it was | Tell the alarm company. The fix is moving the cause or the detector type | dbb-nottreset |

Haze has its own page: [Haze and fire alarms](/haze-and-fog/).

[[TABLE:dbb-gaslift|Gas, heaters and the lift]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| dbb-gs-smell | Smell of gas or rotten eggs in the building | A gas leak | No flames, no switches on or off, no phone near it. Doors and windows open, people out | Call the gas emergency line from outside. Do not go in a cellar | dbb-ctgas dbb-sgn dbb-gni |
| dbb-gs-co | Carbon monoxide alarm sounds | A gas appliance may be faulty | Appliances off, doors and windows open, everyone out at once | Call the gas emergency line. Get medical help at once. You may not know that it has affected you | dbb-ngas |
| dbb-ht-in | Patio heater is burning indoors or in a tent | It is made for outdoor use only | Shut it off and get people out | Fire and carbon monoxide are both dangers. Headache, nausea or dizziness: get medical help at once | dbb-tssa dbb-propat dbb-ngas |
| dbb-ht-move | Patio heater is in the way of an exit | - | Shut it off, let it cool, then move it | One guide says at least 5 feet (1.5 m) from exits, away from where people walk | dbb-tssa dbb-propat |
| dbb-ht-smell | Smell of gas at a patio heater | A leak | Do not light it | Someone trained checks the hose and fittings before it is used | dbb-propat dbb-tssa |
| dbb-ht-store | Patio heater goes inside overnight | - | Take the gas cylinder off first | Cylinders stay outdoors, upright, in a locked cage | dbb-tssa |
| dbb-lf-stuck | People are stuck in the lift (elevator) | It stopped between floors | Talk to them. Say help is coming, stay inside, stay away from the doors | Call the lift company and say people are trapped. Do not open any doors | dbb-schie dbb-nyctrap |
| dbb-lf-ill | Someone stuck in the lift is ill or panicking badly | - | Call your local emergency number | Call the lift company too, and say how many people are in there. Keep talking to them | dbb-livew dbb-schie |
| dbb-lf-me | I am stuck in the lift | - | Press the alarm or help button and wait. There is plenty of air | Do not pry the doors or climb out. Stand or sit at the back | dbb-schie dbb-livew dbb-nyctrap |
| dbb-lf-key | Someone has the key that opens the lift doors | It is for a rescue by trained people | Do not use it to keep a faulty lift going | People have fallen down the shaft that way, and one died | dbb-hselift |
| dbb-lf-why | Lift will not move, nobody inside | Something in the door track, or a switch at stop | Look for a glass or a bit of trash that stops the door closing | Check the stop switch is at run. Then the lift company | dbb-schie |

[[TABLE:dbb-air|Too hot, dripping or stuffy]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| dbb-ac-hot | Air conditioning is on and the room is still hot | Dirty filter, blocked air, or a door is standing open | Shut doors and windows. Clear anything in front of the units | Clean the filters | dbb-daik dbb-mitsu |
| dbb-ac-wait | Air conditioner does nothing after a restart or a power cut | It waits about 3 minutes to protect itself | Give it 3 minutes before you press anything else | - | dbb-daik dbb-mitsu |
| dbb-ac-drip | Air conditioner drips on the booth or the decks | Very humid room, dirty filter or a blocked drain | Move the gear. Nothing electrical belongs under it | Close doors to wet air. Then call for service | dbb-daik dbb-mitsu |
| dbb-ac-mist | Mist or fog comes out of the air conditioner | Cold air meets damp air | Leave it. The Daikin manual calls it normal | - | dbb-daik |
| dbb-ac-lamp | Daikin air conditioner stopped and its lamp flashes | Dirty filter or something blocking the air | Clean the filters. Breaker off, clear the units, breaker on | Still flashing: call the shop that sold it | dbb-daik |
| dbb-ac-burn | Burning smell from the air conditioner | Fault | Switch it off, then its breaker | Leave it off. Call the dealer | dbb-daik dbb-mitsu |
| dbb-ac-stuffy | Room is stuffy | Not enough fresh air. A CO2 reading that stays over 1,500 ppm says so | Let outside air in. High windows make fewer drafts | Hold the meter at head height, more than 50 cm from anyone | dbb-hseco2 dbb-hsetemp |
| dbb-ac-fans | Fans are on and the air is no better | Fans move air. They do not bring fresh air in | Open something to the outside | Fans help once the room is ventilated | dbb-hsetemp |

[[TABLE:dbb-cold|Coolers and ice]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| dbb-co-warm | Bar fridge or cooler is warm | Door is not sealing, it is packed too full, or the coil is dirty | Close it. Take some stock out so air can move | Look at the door seal and the vents. The rest is for a refrigeration technician | dbb-truets dbb-true |
| dbb-co-read | True cooler display goes up and down | It shows air or coil temperature, not the drinks | Measure a drink | During defrost some show def | dbb-true |
| dbb-co-off | True cooler was unplugged and will not start | It needs a pause | Wait 5 minutes before you switch it back on | - | dbb-true |
| dbb-co-food | Fridge was off. Is the food still good? | A closed fridge stays cold about 4 hours, a full freezer about 48 | Keep the doors shut | US FDA: throw out meat, milk and leftovers that were above 40 F (4 C) for 4 hours | dbb-fdaemer |
| dbb-ic-error | Hoshizaki IM ice machine shows E1, E2 or EE | It stopped itself: freezing fault, harvest fault or other | Write the code down | Call a Hoshizaki service agent | dbb-hosim |
| dbb-ic-none | Ice machine is not making ice | No water, dirty filter, or it is set to off or wash | Ice-O-Matic: switch to ICE, water on, bin not full | A breaker that trips again is a job for a technician | dbb-iom |
| dbb-ic-slow | Ice machine is too slow on a hot night | The room is too hot, or it needs cleaning | Get hot gear and boxes away from it | Hoshizaki IM: wash the air filter in warm water with a mild cleaner | dbb-iom dbb-hosim |
| dbb-ic-glass | Bar staff scoop ice with a glass | Bits of glass can end up in the ice | Use a scoop or tongs, never a glass or bare hands | Wash the scoop every day and keep it out of the machine | dbb-wlice dbb-dcice |

[[TABLE:dbb-beer|Beer, cellar gas and the glass washer]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| dbb-be-foam | Draft beer is all foam | The keg or the line is too warm, or the keg was just moved | A keg that was moved has to rest. True says 1 to 2 hours, Micro Matic a full day in the cold | Look for a kinked line. Keep to the pressure your supplier set | dbb-true dbb-micro |
| dbb-be-flat | Draft beer is flat | Gas is off or low, or the glasses are greasy | Is the gas on? | Try a clean glass. Then look for a loose connection | dbb-true |
| dbb-be-cloudy | Draft beer is cloudy | Dirty glass, tap or lines, or it got too cold | Another glass | Have the lines cleaned. Beer that froze stays hazy | dbb-true dbb-micro |
| dbb-be-taste | Draft beer tastes off | Old or dirty lines, or a dirty tap | Clean the tap and lines | One draft beer supplier says every two weeks | dbb-true dbb-micro |
| dbb-ga-alarm | Cellar gas alarm is going | Carbon dioxide or nitrogen is leaking. You cannot see or smell it | Nobody goes in, for any reason | Follow the emergency plan and call your local emergency number | dbb-lancgas dbb-wsvgas dbb-shcell |
| dbb-ga-down | Someone collapsed in the beer cellar | The air may have no oxygen in it | Do not go in after them | Call your local emergency number and say it may be cellar gas | dbb-lancgas dbb-wsvgas |
| dbb-ga-change | Beer gas cylinder is empty and the person who knows is not here | - | Leave it. Only trained staff change them | Tell somebody before you go in a cellar | dbb-lancgas dbb-shcell |
| dbb-ga-hiss | Hissing from the beer gas in the cellar | A leak | Get out, keep others out and start your emergency plan | Do not try to repair it. That is for trained people | dbb-shcell dbb-lancgas |
| dbb-ga-loose | Beer gas cylinder is standing loose, or is used as a door stop | - | Get trained staff to strap it upright | It can fall on a foot, and a damaged one can burst | dbb-shcell |
| dbb-gw-start | Glass washer will not start | Door is not shut, or the switch or plug is off | Shut the door fully | Check the main switch and the water tap | dbb-moyer |
| dbb-gw-dirty | Glass washer leaves glasses dirty | Blocked wash arms, full screen or no detergent | Clean the wash arms and the scrap screen | Fill the detergent. Do not overload the rack | dbb-moyer |
| dbb-gw-floor | Glass washer runs over onto the floor | Trash in the wash pump | Switch it off and dry the floor | Call the service agent | dbb-moyer |
| dbb-gw-glass | Broken glass keeps turning up on the dance floor | - | Collect glasses and bottles more often. Put bottle bins where people drink | Toughened glass or plastic, at least late at night | dbb-middev |

[[TABLE:dbb-water|Toilets, water and pests]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| dbb-wt-over | Toilet is overflowing | It is clogged | Turn the water off at the valve on the wall behind it | Gloves on, then a plunger. Clean up with soapy water, then bleach in room-temperature water. Never mix bleach with another cleaner | dbb-toilbv dbb-ilbl dbb-umdbl |
| dbb-wt-sewage | Sewage is coming up from drains or several toilets | - | Stop serving food. Stop using water anywhere, and keep people out of it | Call a plumber. Gloves and eye protection for the clean-up | dbb-sdsew dbb-toilbv |
| dbb-wt-ceiling | Water is coming through the ceiling | A pipe or the roof | Turn the water off at the main tap. Bucket under it, people away | Near lights or sockets: off at the main switch, if you can reach it dry. A bulging ceiling can come down | dbb-calder |
| dbb-wt-off | Water is off in the whole building | - | Ask your food authority if you may keep serving | Ireland's food authority says it is very difficult to run a food business safely without water | dbb-fsaiwater |
| dbb-wt-boil | Officials say the tap water is not safe to drink | - | Use bottled water if you can get it | US FDA, after a flood: boil it for 1 minute. Cloudy water has to settle or go through a clean cloth first | dbb-fdaemer |
| dbb-wt-hot | No hot water at the hand basins | - | Tell the manager and get it fixed | In Great Britain staff must have warm water, soap and a way to dry their hands | dbb-hsewater |
| dbb-wt-mice | Mouse or rat seen, or droppings behind the bar | They found food and a way in | Throw out anything gnawed. Clean surfaces in two steps, wash then disinfect | Call a pest contractor. Think about closing until they have looked | dbb-lancrod |
| dbb-wt-roach | Cockroaches in the bar | Food, water and gaps to hide in | Take away food and water, seal the gaps, check boxes that come in | Bait before spray. Do not spray the whole room | dbb-epacock |

[[TABLE:dbb-lost|Lost property]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| dbb-lp-phone | Guest lost their phone in the club | - | Ring it, or send a text with a number to call | Ask at every place they went tonight. On a contract: tell the phone company | dbb-nzlost dbb-psni |
| dbb-lp-id | A passport or driving license was left behind | - | Send it back to the office that issued it if nobody comes | Police in Northern Ireland and New Zealand both say so | dbb-nzfound dbb-psni |
| dbb-lp-card | A bank card was left behind the bar | - | Follow what it says on the back of the card | Guest: call the bank at once | dbb-nzfound dbb-nzlost |
| dbb-lp-claim | Someone says the found jacket or phone is theirs | - | Have them prove it before you hand it over | - | dbb-psni |

[[TABLE:dbb-time|Clocks, the time change and New Year]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| dbb-tm-dst | The clocks change during the night | Closing time comes twice, or an hour is missing | Agree which clock the night runs on, before doors | US: 2:00 becomes 3:00 in March. In November 2:00 becomes 1:00 and the hour repeats | dbb-nistdst |
| dbb-tm-win | Windows laptop shows the wrong time after the clocks change | Automatic time or daylight saving is off | Settings, Time & language, Date & time | Set time automatically on, and Adjust for daylight saving time on | dbb-mstime |
| dbb-tm-phone | iPhone or iPad did not change with the clocks | Automatic time is off, or it has not fetched the new rules | Settings, General, Date & Time, Set Time Automatically | If it says updated time zone information is available, restart it | dbb-aptime |
| dbb-tm-alarm | Burglar alarm panel has the wrong time | Its clock is set by hand | Honeywell Galaxy 2: menu 41, Time/Date, by someone with access | - | dbb-galg2 |
| dbb-tm-nye | New Year countdown: whose clock is right? | Every device is a little off | Open time.gov on the laptop that runs the countdown. It shows how far off that device is | - | dbb-timegov |
| dbb-tm-secs | Windows clock shows no seconds for the countdown | They are hidden by default | Settings, Time & language, Date & time, Show seconds in system tray clock | - | dbb-mstime |
| dbb-tm-stream | Countdown on the live stream is late | A stream is always behind the room | Count from a local clock. Never from a stream on the screen | YouTube: most viewers are under 10 seconds behind on low latency, under 5 on ultra low | dbb-ytlat |
