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
| st-noaudio | YouTube says there is no audio stream | Encoder is sending no audio | Turn audio on in the encoder | In OBS, check the right audio device is picked | yt-lat obs-aud |
| st-quiet | Picture is live, stream is silent | The wrong audio device is picked, or audio is off | In OBS, pick the interface the mixer feeds | Check the encoder has audio turned on | obs-aud yt-lat |
| st-codec | YouTube says the format is wrong | Encoder is not on H.264 and AAC | Set H.264 video and AAC audio | Audio at 44.1 kHz, 128 Kbps | yt-lat |
| st-bitrate | YouTube says the bitrate is wrong | It does not match the resolution you picked | Use the bitrate on YouTube's list for that size | Or lower the resolution | yt-lat |
| st-interlace | Lines or other marks on the stream | Interlaced video. YouTube does not take it | Set the camera or encoder to progressive | Resolume can de-interlace a live input | yt-lat res-cap |
| st-channels | YouTube complains about audio channels | More than two channels | Send mono or stereo only | Send one audio stream, not several | yt-lat |
| st-daily | YouTube will not start another stream today | There is a daily limit for each channel | Wait. The limit counts 24 hours | YouTube's help has a page on raising the limit | yt-lat |
| st-blackdc | OBS on a Windows laptop: display capture is black | Laptop has two graphics cards and OBS is on the wrong one | Windows Settings, System, Display, Graphics. Add OBS, choose Power Saving | For window or game capture choose High Performance | obs-laptop |
| st-macblack | OBS on a Mac: screen capture is black | No permission for screen recording | OBS Studio menu, Review App Permissions | macOS 13 or later: use macOS Screen Capture as the source | obs-mac obs-dc |
| st-vpn | Stream is not steady and a VPN is running | The VPN | Turn it off | Turn off "network boost" programs too | obs-conn |
| st-antivirus | Stream drops at random on Windows | Antivirus or firewall | Turn it off for a minute to test, then add an exception for OBS | Update the network driver | obs-conn |
| st-window | OBS window capture went blank | The window it was set to is gone, or its title changed | Pick the window again | Set the match priority to fall back to a window of the same type | obs-black |
| st-srt | SRT link breaks up | Latency is too low for the distance | Raise latency. OBS says at least 2.5 times the round trip | Check one end is caller and the other listener | srt-doc |
| st-dynamic | You cannot fix the network tonight | The line cannot keep up | Settings, Advanced, Network. Turn on "Dynamically change bitrate" | Quality goes down instead of frames being dropped. OBS marks it as beta | obs-conn |

## Music rights and going live

[[TABLE:ov-music|The stream was muted, blocked or cut off for music]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| ov-mu-yt | YouTube put up a still picture, or a copyright warning, in the middle of a live | It matched the music to somebody's recording | Stop that track now. The stream can carry on | Left playing, YouTube interrupts or ends the stream | ov-ytlive |
| ov-mu-ytend | YouTube ended the live stream | A copyright match, or a strike | Open the YouTube Studio dashboard and look for strikes | Fix what is listed there to get live back | ov-ytlive |
| ov-mu-ig | Instagram or Facebook muted or blocked the live | Recorded music. More full tracks make it more likely | Act on the warning when it shows. It comes early to give you time | Bands playing live are allowed. Keep a picture going, not only sound | ov-igblog |
| ov-mu-tw | Will Twitch mute or ban a DJ set | Twitch has a DJ Program you have to join | Join in the Creator Dashboard, then play only tracks in its catalog | It covers the live set only. Recordings and highlights are not kept | ov-twdj |
| ov-mu-mix | DJ stream that will not be taken down for music | Mixcloud Pro pays the artists out of the subscription | Set up Mixcloud Live. It needs Mixcloud Pro | - | ov-mxobs ov-mxblog |

[[TABLE:ov-phone|Phone streams and upright video]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| ov-ph-crop | Instagram live from a laptop is not upright | Instagram recommends 9:16, and the canvas is wide | Set the canvas to 720 by 1280 | 30 frames, 2,250 to 6,000 kbps | ov-igprod |
| ov-ph-yt | YouTube will not let you go live from a phone | Under 50 subscribers, not verified, or live was only just turned on | Turn live on the day before. The first one can take 24 hours | A live restriction in the last 90 days also stops it | ov-ytvert |
| ov-ph-ig | Instagram will not let you go live | The account is private, or has under 1,000 followers | Make the account public | A new account may have to wait | ov-igup |
| ov-ph-fb | Facebook will not let you go live | Account under 60 days old, or page under 100 followers | Use an older account and a page with followers | - | ov-fbspec |
| ov-ph-both | Twitch stream has to be wide and upright at once | One canvas makes one shape | OBS 32 or newer, the Aitum Vertical plugin and Enhanced Broadcasting | It needs at least 12.5 Mbps upload for 1080p | ov-elgvert |

[[TABLE:ov-live|Key, sound and backup]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| ov-li-igkey | Instagram stream key worked before and not today | It is a new key each time | Copy the new one from Live Producer | Add it as Custom RTMP | ov-igprod |
| ov-li-fbkey | Facebook shows no picture from the encoder | Wrong server address or key, or an old key | Copy both again from the Facebook page | A key that is not a persistent one lasts seven days | ov-haivfb |
| ov-li-fbend | Facebook live stopped by itself | Over 8 hours, or a setting was changed while live | Start a new broadcast | Leave the encoder settings alone once you are live | ov-fbspec |
| ov-li-slow | Upload is too slow for the size you picked | The bitrate is more than the connection carries | Run a speed test, then pick a smaller size | YouTube, H.264 at 30 frames: at least 5 Mbps for 1080p, 3 for 720p | ov-ytbackup |
| ov-li-left | Viewers hear only the left side | One channel in a stereo source | OBS: Advanced Audio, Downmix to Mono | Check that both meters move | ov-obsaud |
| ov-li-loud | Stream sound is too low or distorts | The level going into OBS | Set it at the mixer first, then in OBS | Speech belongs at the top of the yellow. Red is close to clipping | ov-obsaud |
| ov-li-sync | Sound comes before the picture on the stream | The capture card's sound runs ahead of its video | OBS: Edit, Advanced Audio Properties, Sync Offset. Adjust in small steps | Plugable says about 470 ms for theirs | ov-plugsync |
| ov-li-backup | Second encoder as a backup for YouTube | YouTube takes a main and a backup feed | Send both at once. Same key, backup server address | Both must have the same settings | ov-ytbk ov-yterr |

Twitch's and Mixcloud's rights pages would not open for this guide. The Twitch row rests on a third-party guide and the Mixcloud one on its blog.
