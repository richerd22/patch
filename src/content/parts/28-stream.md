## The stream

Two faults look the same to a viewer. Dropped frames are the network. An "encoding overloaded" message is the computer. The fixes have nothing in common.

[[TABLE:stream|Stream faults]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| st-drop | OBS shows dropped frames, or the stream disconnects | The upload cannot keep up, or is not steady | Plug in a network cable | Lower the video bitrate. Start at 75 per cent of your upload speed | obs-conn |
| st-encode | OBS says encoding overloaded, picture is choppy | The graphics card has too much to do | Close whatever else uses it | Drop to 30 frames, or a smaller output size | obs-enc |
| st-key | Encoder will not start the stream on YouTube | Old or wrong stream key | Copy a new key from the Live Control Room | Paste it into the encoder and start again | yt-ts |
| st-one | One viewer says it is broken | Their side | Ask them to try another device or connection | Follow the same steps yourself and see if you get it too | yt-ts |
| st-many | Many viewers in different places say it is broken | Your encoder or your upload | Look at the picture in the encoder | Good there means the upload. Run a speed test | yt-ts |
| st-server | Drops only on one platform | The path to that server | Pick another server in Settings, Stream | Test on a different service to compare | obs-conn |
| st-noaudio | YouTube says there is no audio stream | Encoder is sending no audio | Turn audio on in the encoder | Check the mixer feed is the picked device | yt-lat |
| st-quiet | Picture is live, stream is silent | The audio source is muted or is the wrong device | Look for a moving meter in OBS | Settings, Audio, pick the interface the mixer feeds | obs-aud |
| st-codec | YouTube says the format is wrong | Encoder is not on H.264 and AAC | Set H.264 video and AAC audio | Audio at 44.1 kHz, 128 Kbps | yt-lat |
| st-bitrate | YouTube says the bitrate is wrong | It does not match the resolution you picked | Use the bitrate on YouTube's list for that size | Or lower the resolution | yt-lat |
| st-interlace | Comb lines on the stream | Interlaced video. YouTube does not take it | Set the camera or encoder to progressive | De-interlace in the app | yt-lat |
| st-channels | YouTube complains about audio channels | More than two channels | Send mono or stereo only | Pick one audio stream | yt-lat |
| st-daily | YouTube will not start another stream today | There is a daily limit for each channel | Go back to a stream that is already set up | Wait, or ask YouTube for a higher limit | yt-lat |
| st-blackdc | OBS on a Windows laptop: display capture is black | Laptop has two graphics cards and OBS is on the wrong one | Windows Settings, System, Display, Graphics. Add OBS, choose Power Saving | For window or game capture choose High Performance | obs-laptop |
| st-macblack | OBS on a Mac: screen capture is black | No permission for screen recording | OBS Studio menu, Review App Permissions | macOS 13 or later: use macOS Screen Capture as the source | obs-mac obs-dc |
| st-vpn | Stream is not steady and a VPN is running | The VPN | Turn it off | Turn off "network boost" programs too | obs-conn |
| st-antivirus | Stream drops at random on Windows | Antivirus or firewall | Turn it off for a minute to test, then add an exception for OBS | Update the network driver | obs-conn |
| st-window | OBS window capture went blank | The window's title changed or it closed | Pick the window again | Set the match priority to "same type" | obs-black |
| st-srt | SRT link breaks up | Latency is too low for the distance | Raise latency. OBS says at least 2.5 times the round trip | Check one end is caller and the other listener | srt-doc |
| st-dynamic | You cannot fix the network tonight | - | Settings, Advanced, Network. Turn on "Dynamically change bitrate" | Quality goes down when the line is bad. It should not drop | obs-conn |

Music rights are a different problem from a fault. A platform can mute or stop a stream for what is playing. YouTube's and Twitch's rights pages would not open for this guide, so there is no row for it.
