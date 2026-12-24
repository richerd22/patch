## Everything stopped at once

[[TREE:all-stopped|Everything stopped. Which kind is it?]]

| id | Ask | Yes | No | Source |
|---|---|---|---|---|
| st-alarm | Is a fire alarm sounding or flashing? | Stop. This is the system doing its job. Get people out as the venue's plan says. The sound stays off until the person in charge says the alarm is dealt with. | > st-lights No alarm. | lfb-clubs raleigh-shunt |
| st-lights | Are the room lights and the bar still on? | > st-sound The building has power. | The whole building or a whole phase has lost power. That is for the venue manager. See the power chapter. | hse-elec |
| st-sound | Is it only the sound that stopped, with the mixer or decks dark too? | > st-limiter Something has cut the sound supply. | > st-booth The mixer still has lights. | fs-sentry |
| st-limiter | Is there a meter on the wall with red lights or a reset light on it? | Noise limiter. It cut the power because it was too loud for too long. Turn the amps off and the master down. The person the venue names resets it. It may refuse for a while. | > st-breaker No meter. | fs-sentry |
| st-breaker | Did it go off when something was plugged in or switched on? | A breaker or RCD has tripped. Unplug the last thing. The venue's electrician or named person resets it, once. If it goes again, it stays off. | > st-estop Not obviously. | lii-1910334 hse-inde |
| st-estop | Has somebody pressed a red button behind the bar or in the booth? | A sound shut-off. Find out who pressed it and why. The venue manager has it reset. | Ask the venue manager. Do not go looking inside panels. | raleigh-shunt |
| st-booth | Are the amps lit? | > st-meter The amps have power. | The amp rack has lost power or been switched off. Check its power switch, then the venue's named person for the breaker. | qsc-pl |
| st-meter | Is the mixer's master meter moving? | Look at the clip lights on the amps. Steady means they have muted themselves, usually for heat. Turn down and get air to them. | Nothing is reaching the master. Go to [chapter 1](/master-knob/). | qsc-pl djma9-man |


[[TABLE:stopped|Everything stopped at once]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| es-alarm | Sound and effect lights cut, alarm sounding | The fire alarm is wired to cut the sound so people can hear it | Evacuate as the plan says | The sound comes back when the venue says so. Never before | lfb-clubs raleigh-shunt nyc-rule |
| es-alarm-stays | Alarm was a false one, it is silent now, sound is still dead | Some systems need a person to reset the breaker by hand after the alarm is cleared | Find the venue manager | They may need the alarm contractor or an electrician | raleigh-shunt |
| es-limiter | Decks, mixer and amps all died in the loudest part | A noise limiter took the power away | Turn the amps off and the master down before power comes back | The venue's named person resets it, after checking it is safe | fs-sentry |
| es-limiter-wait | Limiter's reset button does nothing | It has a waiting time. The further over the limit, the longer | Wait. Then the venue's named person tries again | Check nothing is still making noise near it | fs-sentry |
| es-limiter-again | Limiter trips again and again | You are still over. Short peaks add up too | Turn down and watch the meter. Stay in the green | It hears the whole room, not only the PA. Ask where the limit is set | fs-sentry |
| es-limiter-tamper | Limiter shows MIC TAMPER and there is no power | Something is over its microphone, or it is disconnected | Tell the venue manager | Their installer deals with it. Leave it alone | fs-sentry |
| es-breaker | One rack or one side of the booth went dark | A breaker tripped. Overload or a fault | Unplug what was added last. Tell the venue | Reset by the person the venue names, once, after finding out why | lii-1910334 |
| es-breaker-again | Breaker trips again when it is reset | It is a fault, or too much on one circuit | Leave it off | Electrician. Resetting it over and over is banned in US workplaces | lii-1910334 |
| es-rcd | Power goes the moment one box is plugged in | That box is leaking current to earth. The RCD or GFCI caught it | Leave that box unplugged and mark it | It goes to a repairer. The RCD stays in the circuit | hse-inde |
| es-estop | Sound cut, no alarm, no overload | Someone pressed a sound shut-off button | Ask the bar and the door | The venue manager gets it reset at the panel | raleigh-shunt |
| es-amps | Mixer is lit, room is silent | Amp rack lost power, or was turned off | Look at the amp lights | Switch amps on last, with the master down | qsc-pl fs-sentry |
| es-amps-hot | Sound stops, comes back, stops | Amps overheating | Turn down. Clear the vents | Get a fan on the rack. Service it if its own fan is not turning | qsc-pl hse-inde |

### Why the sound is wired to the alarm

People do not hear a fire alarm over a PA. Fire services in the UK ask for sound systems that shut down by themselves when the alarm goes.[^lfb-clubs][^notts-lic] Some US places make it law, with a button by the booth or the bar as well.[^raleigh-shunt][^nyc-rule] Where the sound cannot be cut by itself, somebody has to have the job of stopping the show.[^notts-lic]

If it goes off, nobody in the booth decides that it was only the haze.

### What a noise limiter is doing

It has a microphone and a clock. Go over the set level for longer than the set time and it takes the mains away. On one common model the time is 10 to 70 seconds, set to about 20 at the factory.[^fs-sentry] It hears the whole room. Other types hold the level down and do not cut anything, and some keep a log of every time they acted.[^dateq-d3]

Covering the microphone does not work either. Some models notice and switch off.[^fs-sentry]

### When the power comes back

Amps off first, before anyone resets anything. Master down. Then power, then mixer and decks, then amps last.[^fs-sentry]

## Who is allowed to touch it

[[TABLE:who-to-call|Who to call]]

| id | Fault | Who may touch it | What you can do | Source |
|---|---|---|---|---|
| wc-breaker | Breaker tripped | The person the venue names, once the cause is known | Unplug the last thing. Say what happened | lii-1910334 |
| wc-breaker2 | Breaker trips again, burning smell, hot plug, scorch marks | Electrician | Unplug if it is safe. Keep people away | hse-inde lii-1910334 |
| wc-rcd | RCD or GFCI trips | A competent electrician or repairer checks the box that set it off | Leave that box out | hse-inde |
| wc-shock | Tingle or shock off a mic, mixer or rack | Electrician, at once. It is an emergency | Do not touch it again. Turn that supply off at its normal switch if you can reach it safely | hse-inde |
| wc-damaged | Damaged power lead or plug | Nobody uses it until it is repaired and tested | Take it out and label it | lii-1910334 hse-inde |
| wc-alarm | Fire alarm sounding | The venue's responsible person and the fire service | Stop the show. Leave | lfb-clubs |
| wc-interlock | Sound still cut after the alarm is cleared | Venue manager, then the fire alarm contractor or electrician | Wait | raleigh-shunt |
| wc-limiter | Noise limiter tripped | The person the venue names | Amps off, master down | fs-sentry |
| wc-limiter-level | Noise limiter is set too low | The installer, with the venue and whoever set the condition | Ask. It is not a tonight job | dateq-d3 fs-gear |
| wc-amp | Amp keeps shutting off | Service technician | Unplug it | qsc-pl |
| wc-estop | Sound shut-off button pressed | Venue manager, or whoever they name | Find out why | raleigh-shunt |
| wc-panel | Anything behind a panel cover | Electrician | Nothing | hse-inde |
