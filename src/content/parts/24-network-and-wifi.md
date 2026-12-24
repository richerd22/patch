## The network, and Wi-Fi in a full room

Decks, lights, video, sound and the stream may all share one network. When three of those fail together, start here.

[[TREE:net-tree|Two boxes cannot see each other]]

| id | Ask | Yes | No | Source |
|---|---|---|---|---|
| nt-light | Is there a light on the switch at both cables? | > nt-wifi Go on | Check the cable is in at both ends, then swap it. Check the switch has power | dc-trb |
| nt-wifi | Is Wi-Fi off on the laptop? | > nt-range Go on | Turn it off. A laptop on both can send out of the wrong one | ent-sacn ng-loop res-ndi |
| nt-range | Are both addresses in the same range? On most small networks the first three numbers match | > nt-ping Go on | Give the laptop an address in the same range as the other box, with the same mask | ndi-net ent-sacn |
| nt-ping | Does the other box answer a ping? | > nt-fw The two can reach each other. Go on | Connect the two directly with one cable. If that works, the switch or its settings are the fault | ndi-net ent-sacn |
| nt-fw | Does it work with the laptop's firewall off for one minute? | Turn the firewall on again and add an exception for the app | Check the app's own network setting. Pick the right adapter in it | ent-sacn ndi-net cs-inv |

[[TABLE:network|Network faults]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| nw-all | Everything on the network went slow or died at once | It may be a loop. Both ends of one cable are in the same switch | Unplug the last cable anybody plugged in | Look for a cable that starts and ends at the same switch | ng-loop |
| nw-two | Laptop on Wi-Fi and on cable at once, and the network misbehaves | Two routes at once | Turn Wi-Fi off | Or unplug the cable | ng-loop res-ndi |
| nw-self | Laptop has an address that starts 169.254 | Nothing gave it one, so it made up its own | If the gear has 169.254 addresses too, leave it. They can talk | If not, set an address by hand in the gear's range | rfc3927 |
| nw-dupe | Two boxes on one network, and neither works steadily | Same address on both | Unplug one. If the other settles, that is it | Give one a different address, then connect both | rfc3927 madrix-net ent-sacn |
| nw-public | Windows laptop is invisible to everything | Windows has the network marked Public | Set it to Private | Check the firewall | ndi-mdns cs-priv |
| nw-crack | Dante audio cracks or drops now and then | Bad cable, or a switch saving power | Swap the cable | Turn off Energy Efficient Ethernet, also called Green Ethernet, on the switch | dc-trb dc-clock |
| nw-mute | A Dante device mutes itself | Its clock has come loose from the leader | Dante Controller, bottom right. Red icon, click it | Look for a 100 Mb link where it should be gigabit | dc-clock |
| nw-orange | Dante Controller shows orange icons | A device that was there has gone | Check its power and its cable | Check nobody changed the switch | dc-trb |
| nw-managed | It worked on a plain switch and not on the house one | The house switch is set up for something else | Try a plain switch | Whoever runs it looks at VLAN, QoS and IGMP | dc-trb ent-igmp ent-sacn |
| nw-storm | Lights are jerky, or nodes are not found, on a managed switch | Storm control is holding traffic back | Try a plain switch | Its admin turns storm control off, or raises the limit, on the lighting ports | ent-sacn ent-igmp |
| nw-share | Decks, lights and video are all on one switch | PRO DJ LINK is meant to have a network to itself | A separate switch for the decks and mixer | Only the booth's DJ gear and the DJ's own devices go on it. Keep it off the venue's Wi-Fi | rb-c-trouble-shooting-7 |
| nw-company | A work laptop does not find NDI sources | Its network type is set by its owner and cannot be changed on the laptop | Use another laptop | Its network administrator has to allow it | ndi-mdns |

[[TABLE:wifi|Wi-Fi]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| wf-full | Wi-Fi was fine at soundcheck and is useless now | The room filled with phones. Over 30 on one access point already counts as high density | Use a cable for anything the show needs | The venue plans for about 25 devices on each radio, says Meraki | cis-poe obs-conn |
| wf-24 | Slow and patchy | It is on 2.4 GHz, with Bluetooth and other networks | Join the 5 GHz or 6 GHz band | The venue sets 2.4 GHz to 20 MHz wide | app-wifi cis-poe |
| wf-many | Lots of network names from one venue, all slow | Each name takes air time. Three is the most Meraki advises | Tell the venue. Three names or fewer | Names with the same kind of login can become one | cis-poe |
| wf-wide | Many access points and still slow | Channels are too wide, so they step on each other | Ask whoever runs it to set 20 MHz channels | Access points near each other go on different channels | cis-poe app-wifi |
| wf-nonet | Connected to Wi-Fi, no internet | The laptop's address ran out, a VPN is in the way, or the line is down | Restart the laptop. That renews its address | Turn off the VPN. If another network works, ask whoever runs this one | app-wifi2 |
| wf-name | It does not join or stay on reliably | Each band has a different name | Same name for every band | Set the channel to automatic | app-wifi |
| wf-control | Tablet loses the desk or mixer during the set | Everyone on one access point takes turns | Run what the show depends on over a cable | Ask the venue for fewer devices on each access point | cis-poe ent-sacn |
| wf-art | Lights over Wi-Fi are choppy | Art-Net works best on a cable | Run a cable | If you cannot, keep it off anything the show depends on | vdmx ent-sacn |

Which Wi-Fi channels are legal, and how loud they can be, depends on the country.[^app-wifi] A router set up for another country may use channels that are not allowed where you are.

[[TABLE:pp-net|Login pages, routers, hotspots and card readers]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| pp-captive | Joined the venue or hotel Wi-Fi and the login page never shows | The network wants you to log in or accept terms first | iPhone: Settings, Wi-Fi, tap the network and wait for the login page | Tap the More Info button next to the name, then Join Network | pp-ap-captive |
| pp-reboot | Wi-Fi works, internet is dead for everybody | The link to the internet provider needs a fresh start | Ask first. Then unplug the router, then the modem, and wait 30 seconds | Modem in first. When its lights stop blinking, the router. Give it a few minutes | pp-ms-wifi |
| pp-resetbtn | Someone held the router's reset button and the Wi-Fi name is gone | That was a factory reset. It wipes every setting | The default login is on the label under a TP-Link router | It needs the internet settings again, or a saved backup file | pp-tp-reset |
| pp-tworouters | You added your own router and half the gear cannot see the other half | Two routers make two private networks | Put everything that has to talk on one router | Set the second to access point mode, or the first to bridge mode | pp-net-two pp-net-fix |
| pp-wifidrop | Wi-Fi keeps dropping. The cable is fine | Interference, a bad spot for the router, or crowded channels | Move the router up high, away from microwaves, fridges and Bluetooth gear | Join the 5 GHz band | pp-tp-drop |
| pp-tablet | Setting up a router for a tablet mixer | Hundreds of phones will try to join it | Hide the network name, set a password, use 5 GHz | Put it above people's heads. One engineer uses a stand at about 7 feet (2 m) | pp-psw-tab |
| pp-hotspot | iPhone hotspot does not show up on the laptop | It is switched off, or the carrier does not allow it | Settings, Personal Hotspot, Allow Others to Join. Stay on that screen | Turn on Maximize Compatibility if you have it. Or use a USB cable | pp-ap-hot |
| pp-nocall | No phone signal in the basement and you need to call | No coverage down there | Join the venue Wi-Fi. iPhone: Settings, Cellular, Wi-Fi Calling | Move, or go outside | pp-ap-wcall pp-goo-net |
| pp-streamset | You plan to play the whole set from streaming on venue Wi-Fi | One lost connection and you have no tracks | Put the tracks you cannot do without on the machine or a stick, as files | A backup on a second device or drive | pp-vdj-wed |
| pp-reader | Card reader will not connect. Square, over Bluetooth | Flat battery, too far away, or Bluetooth is stuck | Bring it within 10 feet (3 m). Turn the phone's Bluetooth off and on | Charge it 20 minutes, then hold its button for 20 seconds | pp-sq-rd |
| pp-readerlost | Taking card payments offline and somebody wants to reset the app | Payments not yet uploaded live on that device | Do not sign out, delete the app or factory reset. Those payments are lost for good | Get it online. Square gives you 72 hours from the first one | pp-sq-rd |

[[TABLE:ports|Ports and addresses]]

| id | Protocol | Port | Address range or group | How it travels | Source |
|---|---|---|---|---|---|
| pt-artnet | Art-Net | UDP 6454 | Often 2.x.x.x, mask 255.0.0.0. ENTTEC nodes fall back to 192.168.0.10 | Broadcast or unicast | avo-ts ent-sacn |
| pt-sacn | sACN (E1.31) | UDP 5568 | 239.255.0.0 to 239.255.249.255 | Multicast | avo-ts ent-sacn |
| pt-kinet | KiNET | 6038 | - | - | ent-sacn |
| pt-rdmnet | RDMnet | UDP 5569 | - | - | avo-ts |
| pt-citp | CITP | UDP 4809, then TCP | 224.0.0.180 | Multicast to find, TCP to talk | avo-ts |
| pt-titan | Avolites TitanNet | TCP 808 | - | TCP. SLP finds it, on UDP 427 | avo-ts |
| pt-prolink | PRO DJ LINK | UDP 50000, 50001, 50002 | The mixer gives itself an address if it gets none | Broadcast to find, then some direct. Worked out by others, not published by the maker | djl-net djl-beat djl-stat |
| pt-mdns | mDNS, also Bonjour. NDI uses it to find sources | UDP 5353 | 224.0.0.251 | Multicast. Stays on one network | ndi-mdns ietf-mdns |
| pt-osc | OSC into Resolume | 7000, can be changed | The computer's own | Sent to that address. Some senders find it over Bonjour | res-osc |
| pt-llocal | Self-given address | - | 169.254.1.0 to 169.254.254.255 | Stays on one network | rfc3927 |

Avolites' own list is long and is kept on their page.[^avo-ts] Use it if a firewall has to stay on.
