# The Amazing Maze!

A partner activity for practising clear directions, careful listening and teamwork. One player guides a partner through an illustrated maze using spoken instructions. The partner draws the route with a mouse, touchscreen, stylus or keyboard.

**7 themes · 14 boards · Team scoreboard · PNG export · Works offline**

## Open the activity

1. On GitHub, choose **Code → Download ZIP** and extract the folder.
2. Open **index.html** in a current browser. Keep **img/** and **pencil.png** alongside it.
3. **Flying High** opens first. Choose **Mazes** to change the board or hide the list. On a small screen, try landscape orientation and close **Tools** for more drawing space.

No sign-in, installation or build step is needed. For static hosting, copy `index.html`, `pencil.png` and the complete `img/` folder together. Preserve filenames and capitalisation.

## Run a partner lesson

**Learning intention** — Give directions that tell a partner which way to travel, how far to move and when to stop.

1. **Model** a short instruction. Try “Move right two finger widths. Stop. Now move diagonally down towards the balloon.”
2. **Pair up.** The guide describes a route from start to finish. The drawer follows one instruction at a time and can ask for clarification. Students can keep their eyes open throughout.
3. **Compare** the route with the board. On a points board, use the printed values to work out the score together. Enter your bonus points and deductions under **Scores**. The calculator starts at 100 points.
4. **Swap roles.** Replay the same board with more precise directions. Ask which instruction made the biggest difference and why.

### Choose a board

Every theme has a standard version and a version with points.

| Theme | Standard | With points |
| --- | --- | --- |
| Flying High | 1 | 2 |
| Under the Sea | 3 | 4 |
| Bridge to Bananas | 5 | 6 |
| Slipping Past Snakes | 7 | 8 |
| Haunted House | 9 | 10 |
| Spider’s Web | 11 | 12 |
| Never Smile at a Crocodile | 13 | 14 |

## Controls

| Control | What it does |
| --- | --- |
| **Mazes** | Show or hide the board list. Choose **Shuffle maze** for a different board. Switching clears your drawing, undo history and unrecorded points. |
| **Tools** | Set colour, thickness and opacity for new strokes. Save a PNG, clear the board or enter fullscreen where supported. |
| **Undo** | Remove the last drawing stroke. Press again to work backwards. |
| **Scores** | Calculate the round score or record it against a team name. |
| **Info** | Open the rules and artwork credits. Press Escape or choose Close to return. |
| **Start timer** | Start or restart a 1, 2, 3 or 5 minute countdown. Use **Pause** and **Resume** to keep the remaining time. The alert leaves the drawing visible. |
| **Clear** | Erase the route and reset the timer to 00:00. |

**Keyboard drawing** — Tab to the drawing board. Use the arrow keys to position the circle at the start. Hold Shift for larger steps. Press Space to lower the pen, move with the arrows, then press Space to lift it. Moving focus away lifts the pen.

The activity relies on visual artwork. A partner can describe the scene and landmarks or take the drawing role. Turning the device or hiding the menu preserves the route. Refreshing or closing the page discards it.

## Keep score across rounds

1. Use **Scores** to enter whole-number bonuses and deductions. Blank fields count as zero. For example, 100 + 40 − 10 gives **130 points**. Negative totals are allowed.
2. For a single round, just read the total. For a competition, enter a team name and select **Add round to scoreboard**. The app adds rounds for the same name, ignoring case, and ranks teams by total points.
3. **Undo last round** reverses the most recent entry. **Reset scores** clears the entire competition after confirmation.

Scores survive a maze change and **Clear**. They are held in memory only. Reloading or closing the page loses them. Pause the clock before scoring if needed.

## Save a drawing

Choose **Tools → Save PNG** to download the full-resolution board and ink, without the toolbar or team names. If your browser restricts local export, select the exact PNG requested from the **img** folder. The numbered PNGs at the top level are different files.

For a self-contained edition, run `python3 standalone.py` from the repository folder. The generated `Amazing-Maze-Offline.html` embeds all 14 boards, the pencil and menu previews. Copy it to a device and open it directly. No Python installation is needed to play.

## Files and credits

The numbered PNGs inside `img/` are the playable boards. The separate numbered PNGs at the repository root are retained for reference. The app loads a small preview sheet and the selected board. If a board fails to load, check its filename under `img/` and select it again.

Original activity credited in [ReadMe.txt](ReadMe.txt) to [Clickable for the Classroom](https://www.teacherspayteachers.com/store/clickables-for-the-classroom). Individual Flaticon credits are available under **Info**. No additional licence is granted here.

See [REVIEW.md](REVIEW.md) for the maintenance notes and test checklist.
