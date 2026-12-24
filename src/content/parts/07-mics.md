## Microphones, wired and wireless

[[TABLE:mics|Microphone faults]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| mi-dead-wired | Wired mic is dead | The mic's own switch, a mute, or the gain at zero | Check the switch on the handle, then the channel's mute | Turn the gain to about half and watch the channel meter | ifix-sm58 |
| mi-mic-button | Mic is plugged into the DJ mixer and nothing comes out | The mic section is off, or its level is down | Press MIC so it lights, then raise the level knob for that input | Check which input it is in. MIC 1 and MIC 2 have separate knobs | djma9-man |
| mi-cable | Mic cuts out when the cable moves | Broken cable | Swap the XLR cable | If a new cable does it too, swap the mic. A wire inside it has gone | ifix-sm58 |
| mi-phantom-needed | Condenser mic is silent, ordinary mic works on the same lead | No phantom power | Mic off or level at minimum, then turn phantom on | On a DJM-A9 a phantom button that will not light is locked in the Utility settings. Only MIC 1 has it | djma9-man |
| mi-phantom-pop | Loud bang when phantom power is switched | It was switched with the channel open | Turn the mic off or its level to minimum first. Every time | Turn phantom off before plugging or unplugging a mic | djma9-man |
| mi-line-speaker | Mic straight into a powered speaker is very faint | The input is set to line level | On QSC K.2 and KW speakers, set that input to MIC. The setting is in the menu | QSC K.2 and KW inputs do not give phantom power. Use a dynamic mic | qsc-k2led qsc-kwled |
| mi-eon-gain | Mic into a JBL EON700 is very faint | The channel is at line level by default | Main menu, GAIN, pick the channel, turn it up | Check the channel is not muted. The light under its knob flashes slowly in red | jbl-eon |
| mi-feedback | Howl or screech | The mic is hearing the speaker | Turn the mic down | Move the mic away from the speaker and closer to the mouth. Turn off mics nobody is using | shure-fb |
| mi-cup | Howls only when one person has it | Their hand is around the grille | Ask them to hold the handle | Cut 800 Hz to 2 kHz on that channel if they will not | shure-fb |
| mi-monitor | Howls when they turn round | The mic is pointing into a monitor | Keep the tail of the mic toward the monitor | Turn the monitor down, or move it | shure-fb |
| mi-distort | Voice is distorted | Too much gain on the first stage | Turn the gain down and the fader up | On a wireless mic, lower the gain on the transmitter | ifix-sm58 shure-blx |
| mi-duck | Music drops every time the mic picks something up | Talkover is on | Press TALKOVER so it goes off | On a JBL EON700, look for DUCKING in the main menu. It lowers the music coming in over Bluetooth | djma9-man jbl-eon |
| mi-booth-gone | Booth monitor goes quiet when the mic is on | The mixer is set to mute the booth with the mic open | It is a setting. Utility, MUTE WHEN MIC ON | It is off from the factory, so somebody turned it on. Ask why before you change it | djma9-man |
| mi-fx | Voice sounds like a robot or a megaphone | A mic effect is on | Press the lit MIC FX button to turn it off | Check MIC REVERB, and that Beat FX is not assigned to the mic | djma9-man |
| mi-left-on | Low buzz or room noise under the music | Mic left on | Turn the mic channel off | Turn its level to minimum as well | xone23-man ifix-sm58 |
| mi-wl-nolink | Wireless mic is on, receiver shows no signal | The two are not on the same frequency | Shure QLX-D: sync them again with the receiver's sync button. Shure BLX: set the same group and channel on both by hand | Read the band on both labels. A G50 transmitter cannot talk to a J50 receiver | shure-qlxd shure-blx |
| mi-wl-batt | Wireless mic dead, or its light flashes red | Battery. On a Shure BLX, fast red flashing with the mic still on means it is locked | Put new batteries in, the right way round | Try another transmitter with the same receiver | shure-blx shure-drop |
| mi-wl-batt-lies | Battery meter said full and it died | The battery type setting does not match what is in it | Set the type to match what is in it. Alkaline, NiMH and lithium are separate settings | A Shure BLX has no such setting in its guide. Its red light gives about an hour on alkalines and no warning on rechargeables | shure-slxd shure-qlxd shure-blx |
| mi-wl-drop | Wireless mic drops out in one part of the room | Something is between the antenna and the mic, or the antenna is behind the rack | Get the antennas where they can see the mic | Move them away from metal, people and other gear | shure-drop shure-qlxd |
| mi-wl-noise | Bursts of noise with the mic off | Something else is on that frequency | Turn the transmitter off and look at the receiver's RF meter. If it still shows signal, that is interference | Scan for a clear channel, then sync | shure-qlxd shure-drop |
| mi-wl-two | Two wireless mics fight each other | Both transmitters are on one channel | Give each receiver its own channel in the same group | Turn one system off and see if the other clears | shure-qlxd shure-drop shure-slxd |
| mi-wl-overload | Red RF light on the receiver | The transmitter is too close, or several systems are packed together | Move the transmitter away from the receiver | Spread the systems out | shure-qlxd |
| mi-wl-audio-rf | Wireless sound drops but the RF meter stays up | It is not a radio fault | Swap the mic head, headset or its cable | Swap the cable from receiver to mixer | shure-drop |
| mi-wl-locked | Transmitter will not switch off or change channel | Controls are locked | Look for a padlock on the screen, or lights that flash quickly | Unlock it as that model's guide says | shure-qlxd shure-blx |
| mi-wl-fail | Shure QLX-D receiver shows FAIL | Encryption keys do not match | Do an IR sync | Sync again after any change to the encryption setting | shure-qlxd |
| mi-wl-level | Wireless mic is far too loud or too quiet at the mixer | The receiver's mic/line switch does not match the input | Set the switch on the back to match the mixer input | Then set gain on the receiver | shure-qlxd |

### Which half is broken

Look at the receiver when it drops. If the RF light goes when the sound goes, it is radio. If RF stays up, the fault may be in the mic, the headset or a cable.[^shure-drop]

Then turn every other wireless system off. If the bad one clears up, the frequencies may be clashing, or something else on the air is getting in.[^shure-drop]

### Phantom power

Phantom is 48 V that the mixer puts on the mic's XLR socket for a condenser mic. Pioneer DJ says to leave it off unless a condenser mic that needs it is plugged in.[^djma9-man]

## Where a wireless mic is allowed to be

[[TABLE:mic-frequencies|Wireless mic frequencies, as of December 2026]]

| id | Region | Band | Licence | What shares it | Source |
|---|---|---|---|---|---|
| mf-us-uhf | USA | 470-608 MHz | No licence up to 50 mW. Part 74 licence holders can use it too | TV stations | cfr-15236 cfr-74802 |
| mf-us-vhf | USA | 54-72, 76-88 and 174-216 MHz | No licence up to 50 mW | TV stations | cfr-15236 |
| mf-us-614 | USA | 614-616 MHz | No licence, 20 mW | Guard band below the 600 MHz wireless service | cfr-15236 |
| mf-us-657 | USA | 657-663 MHz | No licence, 20 mW | Gap between the two halves of the 600 MHz wireless service | cfr-15236 |
| mf-us-653 | USA | 653-657 MHz | Part 74 licence only | Gap between the two halves of the 600 MHz wireless service | cfr-74802 cfr-15236 |
| mf-us-900 | USA | 941.5-944, 944-952, 952.85-956.25 and 956.45-959.85 MHz | Part 74 licence only | Links between studios and transmitters, in 944-952 MHz | cfr-74802 wiki-wmic |
| mf-us-1435 | USA | 1435-1525 MHz | Part 74 licence only | Nobody gets a frequency to themselves | cfr-74802 |
| mf-us-600 | USA | 617-652 and 663-698 MHz | Not allowed since July 2020 | The 600 MHz wireless service | wiki-wmic |
| mf-us-24 | USA | 2400-2483.5 MHz | No licence | Wi-Fi, among others | cfr-15247 shure-uklic |
| mf-ca-tv | Canada | 54-72, 76-88, 174-216 and 470-608 MHz | No licence. 50 mW in the lower three, 250 mW in 470-608 | TV stations | ised-rss210 |
| mf-ca-gap | Canada | 614-616 and 653-663 MHz | No licence, 20 mW | The standard gives you no protection from other users | ised-rss210 |
| mf-eu-823 | European Union | 823-832 MHz | Set aside for audio gear in every member state. The decision does not say whether you need a licence. Ask the national regulator | Mobile phones on both sides | eu-2014641 |
| mf-eu-1785 | European Union | 1785-1805 MHz | Same as above | Mobile phones on both sides | eu-2014641 |
| mf-eu-more | European Union | At least 30 MHz more, chosen by each state | Differs by country. Ask the national regulator | TV, where the state picked 470-790 MHz | eu-2014641 |
| mf-uk-ch38 | UK | 606-614 MHz, channel 38 | Shared licence, for a fee | Other mic users. Nobody coordinates it for you | shure-uklic wiki-wmic |
| mf-uk-uhf | UK | 470-694 MHz except channel 38, between TV channels | Licence per frequency, per place, per day | TV stations | shure-uklic wiki-wmic |
| mf-uk-863 | UK | 863-865 MHz | No licence. Room for 3 or 4 mics | Any other licence-free audio | shure-uklic |
| mf-uk-173 | UK | 173.7-175.1 MHz | No licence | The source does not say. Room for 3 or 4 mics | wiki-wmic |
| mf-uk-823 | UK | 823-832 and 1785-1805 MHz | No licence since May 2026, per Wikipedia. Not checked with the regulator | Mobile phones on both sides | wiki-wmic eu-2014641 |
| mf-au | Australia | 520-694 MHz on unused TV channels | Class licence, up to 100 mW, per Wikipedia. Not checked with the regulator | TV stations | wiki-wmic |
| mf-24-all | Most of the world | 2.4 GHz | No licence, says Shure | Wi-Fi. About eight systems at most | shure-uklic |

The law is per country, and a wireless mic may be able to tune to frequencies that are not allowed where you are.[^shure-blx] The band is on the label of the transmitter and the receiver.[^shure-qlxd] 2.4 GHz is shared with Wi-Fi and does not reach as far as the lower bands.[^shure-uklic] If the regulator's own page and this table disagree, the regulator is right.
