# Editor window

Open the window with **Tools > Cartoon VFX Maker > Open**. It works in the Editor and does not need Play Mode.

The window has a toolbar, an effect list, a preview, a timeline, a properties panel and a status bar. The smallest supported size is 1300 × 726.

![The six parts of the editor window: toolbar, effect list, preview, timeline, properties and status bar](assets/images/editor-parts.png)

## Toolbar

| Button | What it does |
|---|---|
| **New** | Starts a new document from the effect selected in the list |
| **Open** | Shows the recent documents and a file browser |
| **Save** | Saves the document into your project |
| **Duplicate** | Copies the current document into a new unsaved document |
| **Undo** / **Redo** | Steps through your edits |
| **Export** | Opens the export window |

The document name sits in the middle. A dot next to it means unsaved changes, and the word after the name says **Not saved yet**, **Unsaved changes** or **Saved**.

## Effect list

The list has a search box, a row of category chips and the effects.

### Search

Type in the search box. Matching is by name first, then by id, then by category and a few common words. Search `fire` and you also get Flame Pillar, a Fire effect, and Burning, a Status effect with fire words. Clear the box to see the whole list again.

### Categories

The first chip is **All**, then the 16 categories, then **My library**. Click a chip to filter the list. If the window is narrow, some chips hide behind **+N more**; click it to show them all, and **Show less** to fold them back.

**My library** shows only your own presets and saved documents.

### Rows

Each effect row shows a small picture, the effect name and its id. The button on the right of a row adds that effect as a new layer on top of the stack.

Click a row to give the selected layer that effect. The current effect keeps its timing and transform.

### Sections in the list

| Section | What it holds |
|---|---|
| Effects | The shipped effects of the selected category |
| **Combos** · layered effects | Six ready-made documents of several layers, made of Vol. 1 effects (shown when Vol. 1 is installed) |
| My presets | Documents you saved as a preset |
| My documents | Documents you saved into the project |

A combo opens as a new layered document with its layers timed and its marker already placed. A preset opens the same way. A document row opens that document; if the current document has unsaved changes, Unity asks first.

The header of the presets section has a **Save as preset** button. It stores the current layer stack, so you can start from it later. Pressing the small button on a preset row asks once, and deletes the preset when you press it again within three seconds.

![The effect list with the Combos section and the Sword Strike combo open](assets/images/combos.png)

## Preview

The preview shows the frame under the playhead of the whole document, plus the path the effect travels.

| Control | What it does |
|---|---|
| **−** / **+** | Steps down or up through the zoom levels |
| **Fit** | Fits the whole canvas in the view and moves the picture back to the centre |
| **Dark**, **Light**, **Checker** | Changes the backdrop behind the effect |
| **Origin** | Shows or hides the origin cross |
| **Grid** | Shows or hides a 32 px grid |
| **Body** | Shows or hides a simple body shape, so you can see the effect at a character's size |

The mouse wheel over the preview zooms. Zoom levels are 25%, 50%, 75%, 100%, 125%, 150%, 200%, 250%, 300%, 400%, 600% and 800%.

When the zoomed picture is larger than the view, drag with the left or the middle mouse button to move it. The picture stops at its edges, so you cannot push it out of reach. The label under the view adds **drag to move** when moving is possible. **Fit** puts it back.

The top line of the preview says the canvas size, the frame rate and the frame count. The bottom right says the zoom, the size on screen and whether you can drag. Small blue dots in the picture trace the path the effect travels.

## Timeline

The transport row steps through the document.

| Button | What it does |
|---|---|
| First frame | Jumps to frame 0 |
| Previous / Next | Steps one frame back or forward |
| Play / Pause | Starts and stops playback |
| Last frame | Jumps to the last frame |

The counter shows **Frame n / last** and the time in seconds. **Loop** repeats the preview and is also saved into the document: a looping document exports a looping clip.

Click or drag on the ruler to move the playhead.

### Layers

Every layer has one row.

| Part | What it does |
|---|---|
| Eye | Hides or shows the layer |
| Name | Selects the layer |
| Trash | Removes the layer |
| Bar | The layer's start and length on the document timeline |

Drag the middle of a bar to move the layer in time. Drag its right end to make it longer or shorter. A document always keeps at least one layer.

### Keys

Under the selected layer, each animated property gets its own lane, with a diamond per key. Position X, Position Y and Angle can be animated.

- Click the diamond next to a value in the properties panel to set a key at the playhead.
- Drag a diamond in its lane to move the key to another frame.
- When a key is selected, the row shows **Linear**, **Step** and **Ease**, and a trash button. Pick an easing for that key.
- **Clear** on a key lane removes every key of that property.

![A key selected on the Angle lane, with Linear, Step and Ease in the timeline bar](assets/images/angle-key.png)

### Markers

A marker is a named moment of the effect. It becomes an animation event when you export.

- Click **+ Marker** or press M to place a marker at the playhead. The marker belongs to the selected layer and shows as a flag in its marker lane.
- Markers are named `hit`, `hit 2`, `hit 3` and so on. Type a new name in the field to rename the selected marker.
- Drag a flag in the marker lane to move the marker.
- The trash button in the marker row deletes it.

The marker row also says where the marker fires, for example `f6`, `f6 · ×3` when the marker fires three times in a looping effect, or `not played` when the marker sits outside the layer's length.

Markers belong to a layer. When that layer is hidden, the row says **layer hidden · not exported**, and the marker is not written into the clip. The export window warns about these markers before you export.

## Properties

The top of the panel says which layer is selected, its effect name and its id. Hidden layers say **hidden** after the id. The two small buttons duplicate the layer and delete it.

The values are grouped.

### Transform

| Value | Range | Notes |
|---|---|---|
| Position X | −128 to 128 px | Across the canvas |
| Position Y | −128 to 128 px | Up the canvas |
| Angle | −180 to 180° | Turns the effect around the origin |
| Flip X | on or off | Mirrors the effect |

Position X, Position Y and Angle have a diamond. It is coloured while that property has keys and filled while a key sits on the playhead. When a property is animated, editing it changes the value at the playhead and sets a key on that frame.

### Timing

| Value | Range | Notes |
|---|---|---|
| Start | 0 to the last frame | Where the layer begins on the document |
| Length | 1 frame to the whole document | How long the layer is shown |
| Speed | 0.25× to 3× | Slows down or speeds up the layer's own animation |
| Doc length | 1 to 240 frames | The length of the whole document |
| Frame rate | 8 to 60 fps | The frame rate of the document and of the exported clip |
| Offset | 0 s to the effect length | Skips into the effect, so a looping effect starts at another moment |

### Color

**Look** shows one swatch for the default look and one for each of the three extra looks, plus a **+** swatch for your own colours. Pick a swatch to change the whole layer at once. The **+** opens Hue, Saturation and Brightness sliders.

**Seed** changes the small random details: where dust clumps, how a flash splits, how a line bends. Type a whole number from 0 to 4294967295, or press the dice button for a new one.

### Silhouette

**Body** shows a simple shape behind the effect so you can judge its size against a character: None, Hero, Slime, Beast, Box or Ball. You can also point the field at your own PNG inside the project and press Enter.

The body is a guide in the Editor only. It is not exported and it is not part of the prefab.

### Effect settings

These belong to the effect and are the same for every effect:

| Value | Range | What it changes |
|---|---|---|
| Outline width | 0 to 6 | The thickness of the cartoon line |
| Line taper | 0 to 1 | 0 is an even line, 1 is a heavier line under big shapes |
| Line tint | 0 to 1 | Blends the line into the colour around it |
| Line on light | 0 to 1 | How much the line takes part in flashes and glows |
| Line fades out | on or off | The line melts into the shadow as the effect breaks up |
| Rim light | 0 to 6 | A lit edge on the upper left |
| Glow | 0 to 1 | The soft halo around the bright parts |
| Spread | 0.6 to 1.1 | How far the parts travel |
| Thickness | 0.6 to 1.3 | How heavy the parts are |

Changing **Speed** changes the frame count, because a faster effect needs fewer frames.

## Documents

| Action | How |
|---|---|
| New document | **New** or Ctrl+N |
| Open a document | **Open**, or Ctrl+O |
| Save | **Save**, or Ctrl+S |
| Duplicate the document | **Duplicate**, or Ctrl+D |
| Undo, redo | **Undo** and **Redo**, or Ctrl+Z and Ctrl+Y |

Documents are saved as `.vfx.json` files in `Assets/Cartoon VFX Maker User/Documents`. If a file with that name exists, the tool adds a number: `Impact Burst.vfx.json`, `Impact Burst 2.vfx.json`.

A new document takes the name of the effect you pick, as long as it was never saved and holds a single layer. Once saved, or with more than one layer, the name stays.

The **Open** menu lists your recent documents. A document that no longer exists says **Missing · click to remove**. **Browse files…** opens a file picker.

When the window or the Editor closes with unsaved changes, Unity asks whether to save, cancel or discard. The window also remembers your session: the document, the selected layer, the playhead, the undo history and the body switch come back when you open it again.

## Shortcuts

The window must have the focus. Keys go to the text field while you type in one; press Enter to finish the value and the shortcuts work again.

| Keys | Action |
|---|---|
| Space | Play or pause |
| ← / → | Step one frame back or forward |
| Home / End | First frame or last frame |
| M | Add a marker at the playhead |
| Delete or Backspace | Delete the selected marker, then the selected key, then the selected layer |
| Esc | Close the Open menu and cancel a drag |
| Ctrl+N | New document |
| Ctrl+O | Open menu |
| Ctrl+S | Save |
| Ctrl+D | Duplicate the document |
| Ctrl+Z | Undo |
| Ctrl+Shift+Z or Ctrl+Y | Redo |

On macOS, use Cmd instead of Ctrl.

## Status bar

The status bar reports what just happened, for example `Added layer 2 · Hit Spark`, `Saved Double Slash.vfx.json` or `Press again to delete preset "Big Hit"`. The right side repeats the main shortcuts.
