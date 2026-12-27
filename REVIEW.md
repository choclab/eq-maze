# The Amazing Maze! • Maintenance review

Reviewed the application imported in `adf2c77`. The original board artwork, cursor, notes and credit links remain in place.

## Findings and changes

| Area | Original behaviour | Revised behaviour |
| --- | --- | --- |
| Drawing | A canvas resize erased the line, including after opening Info. | A transparent ink layer uses the selected image’s coordinates. Resizing scales both layers together. |
| Input | An additional pointer could interrupt a stroke. | One pointer owns a stroke until release, cancellation or capture loss. Arrow keys and Space also draw. |
| Layout | The menu toggle sat outside a clipped sidebar. Controls could overlap the board or run off narrow screens. | Header and timer have their own space. Compact screens start with the list and tools closed. |
| Maze choice | Click-only rows and a repeated maze 13 thumbnail for maze 14. | Named buttons, current selection state, corrected previews and a message for missing files. Stale image loads cannot replace a newer choice. |
| Timer | Tick counting allowed drift and delayed the alert by one second. | The countdown uses an end time and alerts at zero. Clear cancels the pending tick. |
| Accessibility | No main landmark or top-level heading. Hidden controls remained reachable. | Landmarks, visible focus, labelled toggles, hidden states, keyboard drawing and a modal help dialog. |
| Startup | Thumbnails requested 13 distinct full-size boards, about 11.79 MB. | The default board and thumbnail sheet total about 0.91 MB, a reduction of roughly 92% in board image bytes. |

## Scripts and data

The application uses inline JavaScript and local assets. No injected tracking script, third-party JavaScript, network upload or persistent student data storage was found. Credit links leave the page only when followed. Personal work should stay out of this public repository.

## Verification

Tested in headless Chromium through a local HTTP server and by opening the file offline.

- Loaded all 14 boards and verified each selected image, including the final points variant.
- Drew with a mouse, resized the viewport, changed panel visibility and entered and exited fullscreen. Compared the ink layer before and after.
- Tested keyboard movement, simulated touch drawing, and the help dialog’s Escape key.
- Advanced a simulated clock to 00:01 and 00:00, checked a single alert, then verified Clear prevented a later alert.
- Checked 1280 × 800, 768 × 1024, 375 × 812 and 320 × 568 layouts, plus 812 × 375 landscape. An axe-core scan of the initial desktop and phone views reported no violations.

A visual board still requires spatial interpretation. Automated checks do not establish full screen-reader usability. Physical iPad, Safari and classroom interactive display testing remain outstanding.

## Maintenance

The preview sheet uses 14 rows, in board order, each 120 × 85 pixels. After changing a source board, regenerate it from the repository root with ImageMagick in Bash.

```bash
montage img/maze{1..14}.png -tile 1x14 -geometry 120x85+0+0 -background white -strip -quality 82 img/previews.jpg
```

## Classroom feature checks

- Verified undo restores the previous ink and that new strokes use the selected opacity. Undo stores paths, colours, widths and opacity rather than saving full canvas snapshots.
- Decoded exported PNGs from both the extracted project and the single-file build. Checked 3508 × 2480 output and colour at a known point on the route.
- Paused at 48 seconds, advanced the simulated clock 90 seconds, resumed and verified 45 seconds remained three seconds later.
- Checked that a shuffle changed boards and reset stroke history. Confirmed 130 and 100 points combined for the same team, a second team could score −10, undo restored 130 and reset cleared the scoreboard.
- Scanned the scoreboard at 320 pixels wide with axe-core. No violations were reported in that view.

The initial image transfer figure above applies to the normal project. The standalone build deliberately embeds all boards to work without separate image files.
