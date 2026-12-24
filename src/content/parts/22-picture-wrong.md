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

[[TABLE:ov-proj|Projector: heat, fan, lamp and position]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| ov-pj-flip | Projector picture is upside down or backwards | It is set for a different position | Installation menu. Epson: Projection. BenQ: Projector Position | Choose front or rear, table or ceiling | ov-epsup ov-bqtk |
| ov-pj-hot | Projector says it is too hot, or shut itself off from heat | Dirty filter, blocked vents or a hot room | Clear the space round the vents. Clean the filter | BenQ: off, 45 minutes to cool, then try. If the warning is back, call the dealer | ov-epfilt ov-sonyfan ov-bqtk |
| ov-pj-filter | Projector says clean the filter | Dust | Turn it off and unplug it. Use a small vacuum or a very soft brush | Message still there after cleaning: new filter | ov-epfilt |
| ov-pj-fan | Projector fan is loud | Full brightness, a hot room, a blocked filter, or High Altitude Mode | Choose ECO if the picture can be dimmer | High Altitude Mode is for above 1,500 m. BenQ says not to use it lower | ov-sonyfan ov-epeco ov-bqtk |
| ov-pj-sun | Projector picture is washed out by sun or house lights | The room's light is beating the projector | Cut the light from windows, lamps and overhead | Make the picture smaller. The same light on less screen is brighter | ov-bqlum |
| ov-pj-remote | Projector remote does nothing | Flat batteries, something in the way, or too far | New batteries, and a clear line to the projector | BenQ says within 8 m (26 ft) and 30 degrees | ov-bqtk |
| ov-pj-off | Projector turns itself off between acts | It had no signal or was on mute, and a timer ran out | Keep a picture going to it | BenQ: Auto Power Off. Epson: Sleep Mode and A/V Mute Timer | ov-bqtk ov-epeco |
| ov-pj-lamp | Projector says replace the lamp | The lamp has done its hours | Press OK to clear the message | At "Out of lamp usage time" it needs a new lamp. BenQ leaves that to service people | ov-bqtk |
| ov-pj-center | Projector picture is not centered on the screen | A position setting | Epson: Image Shift or Screen Position in the menus | Position, in the Image menu | eps-part |

[[TABLE:ov-wall|LED wall: dots, brightness and phones]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| ov-lw-dead | LED wall has dead dots | An LED or its module failed | The wall crew swaps the module | No spare: they move the bad one to the edge | ov-dakdead |
| ov-lw-bright | LED wall is too bright for the room | Indoor walls are almost never run at full | Ask the wall operator to bring it down | One maker finds most indoor walls run at 30 to 40 percent | ov-digiled |
| ov-lw-moire | LED wall shows wavy lines on phones and cameras | The wall's dots and the camera's sensor are two grids that clash | Put people well in front of the wall and focus on them | Move the camera back and zoom in. Open the iris | ov-pana |

[[TABLE:ov-tv|TV as a screen]]

| id | Symptom | Likely cause | First try | Next try | Source |
|---|---|---|---|---|---|
| ov-tv-demo | Samsung TV plays ads, or its settings keep resetting | It is in store demo mode | Settings, General & Privacy, System Manager, Usage Mode, Home Mode | It may ask for a PIN. The default is 0000 | ov-samdemo |
| ov-tv-off | Samsung TV turns itself off | Auto Power Off, after no signal or four hours without a button | Press OK when the countdown shows | Settings, General, Eco Solution, Auto Power Off | ov-samoff |
| ov-tv-lg | LG TV turns itself off | Four hours without a button, or a sound bar telling it to | Turn off "Auto Power Off after 4 Hours" | Turn off the sound bar's own timer | ov-lgoff |
| ov-tv-edge | TV cuts off the edges of the picture | Overscan. The TV enlarges the picture | Set Aspect, Picture or Format to 1:1, Just Scan or Screen Fit | Set the input's mode or label to PC | ov-nvover |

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
