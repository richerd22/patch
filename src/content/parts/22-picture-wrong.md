## The picture is wrong

If the wall shows a clean test pattern, the wall is fine and the fault is in what you send it. If the test pattern is wrong too, leave the laptop alone.

[[TABLE:picture|Any screen]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| pw-soft | Laptop picture is soft or the text is fuzzy | Laptop is not at the screen's own resolution | Set the laptop to the screen's native resolution | On a Mac, use the screen's default size, not a scaled one | ext-edid eps-blur apple-disp |
| pw-640 | Picture is huge and low quality, stuck at a small size | The laptop could not read the screen's details and fell back | Unplug and replug the video cable | Take out splitters and switchers and try direct | ext-edid eps-nosig |
| pw-split | Two screens on one splitter, one looks wrong | The laptop reads details from only one of them | Set a resolution both can show | Use one output for each screen | ext-edid |
| pw-stretch | Circles are ovals | Wrong aspect setting | Press Aspect on the remote | Check the composition is the same shape as the screen | eps-part |
| pw-cut | Edges are cut off, or only part of the picture shows | Zoom, blanking, or a resolution that does not match | Turn off zoom on the projector. Press Esc on its remote | Check the laptop's resolution, then Blanking | eps-part |
| pw-mirror | It shows the desktop, or the presenter's screen | Mirror and extend are the wrong way round | Windows key and P. Mac: Displays | Send output again from the video app | ms-disp2 res-out |
| pw-swap | Output is on the wrong screen | The system numbers screens in any order | Identify Displays in Resolume, or Identify in Windows | Pick the right one in the output menu | res-out ms-disp2 |
| pw-flick-win | Windows laptop screen flickers | Display driver or one app | Open Task Manager. If it flickers too, it is the driver | Windows key, Ctrl, Shift and B resets the graphics driver | dl-win |
| pw-spark | Sparkles, snow or lines on HDMI | Cable is loose, extended, or next to a power cord | Move it away from the power cord. Push both ends in | Take off any extension. Try a shorter cable | eps-noise eps-nosig |
| pw-fps | Video stutters | The computer cannot keep up | Turn on Show FPS in Resolume. Under 30 is too much work | Fewer layers. Check it is using the strong graphics card | res-out vdmx |
| pw-tear | Frame rate reads higher than the screen's refresh rate | Output is not locked to the screen, so the computer does work nobody sees | Check the count against the screen's refresh rate | - | res-out |
| pw-washed | Blacks do not look black | Sender and receiver disagree on the HDMI black level | Change the color space and range on the capture card's input | Match the signal format on the projector | res-cap eps-bright |

[[TABLE:projector|Projectors]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| pj-keystone | Picture is a trapezoid | Projector is not square to the screen | Move it in front of the middle of the screen | Use keystone or Quick Corner | eps-rect |
| pj-blur | Projector is blurry | Focus, or a dirty lens | Focus it | Clean the lens. Check it is not too near or too far | eps-blur |
| pj-blur-key | Projector went blurry after keystone was changed | Too much keystone | Turn keystone down and move the projector | Focus it again | eps-blur eps-rect |
| pj-dim | Projector is dim | Wrong color mode, or the light source is old | Change the color mode | Look at the lamp hours in the Info menu | eps-bright eps-col |
| pj-tint | Colors are wrong | Loose cable, wrong signal format, or an old lamp | Push the cable in at both ends | Color mode, then lamp hours | eps-col eps-bright |
| pj-match | Two projectors side by side do not match | Different settings, or not calibrated lately | Set Color Mode to Multi-Projection on both | Run the light source calibration on both | eps-bright |
| pj-ghost | An old picture is still faintly there | Afterimage | On an Epson: Management menu, Refresh Mode, Start | - | eps-after |
| pj-locked | Projector ignores its own buttons | Buttons are locked | Use the remote | Unlock them. The way is in its manual | eps-noimg |

[[TABLE:ledwall|LED walls]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| lw-test | Wall shows solid colors, one after another | It is in self-test | In NovaLCT, Screen Control, set self-test to Normal and send | Look for a test pattern in a box before the sender | dak-hub2 |
| lw-section | A whole block of the wall is the wrong color | A receiver card lost its settings, or a bad network cable | Send the receiver card settings to that block again | Swap the cable into that card | dak-sect |
| lw-line | Lines or marks on part of the wall | Receiver card is not sitting right, or has the wrong file | Send the settings again | The wall's technician reseats the card | dak-lines |
| lw-red | One module is solid red, solid black, or has white lines | Receiver card is loose | Wall technician, with the power off at the breaker | Replace the card | dak-red |
| lw-garble | Wall is checkered or scrambled after a part was swapped | The new card has the wrong settings | Load the wall's own settings file | For tonight only, import a settings file from another card | dak-check |
| lw-shift | Picture is in the wrong place or cut up | Network cables are in the wrong ports on the sender | Check each one is in its proper port | Set up the sender and receiver cards again for this wall | dak-hub2 |
| lw-off | Part of the content is off the edge | Sender is set to the graphics card's size, not the wall's | Set the source size to the wall | Put the output at 0,0 | dak-hub2 |
| lw-wash | Wall looks washed out | Gamma, brightness or color temperature | Check those three on the sender | The wall maker's support | dak-hub2 |
| lw-dim | Wall dims by itself, now and then | The light sensor is not getting enough power | Ask who runs the wall if it has a light sensor | They replace the power supply for the card the sensor is on | dak-dim |
| lw-one | One bad tile makes its neighbors look wrong | One module is upsetting the board they share | The wall's technician swaps one tile with a tile from a good block, then turns the wall off for 20 seconds and on | Whichever tile takes the fault with it is the bad one | dak-badmod |
| lw-cam | Wall looks fine by eye, bands or flicker on camera | The camera's shutter and the light pulses do not line up | Change the shutter speed | Change the frame rate | fl-red |
| lw-tile | One tile dead, rest fine | Data cable into it, or the tile | Swap the cable into that tile | Swap the tile | vs-led |

The LED steps come mostly from Daktronics, who write up NovaStar systems in public. NovaStar's own help pages and Brompton's would not open for this guide. Other makes have their own menus and their own steps.
