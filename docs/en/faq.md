# FAQ

## The exported effect looks soft

Three things decide sharpness.

1. **Frame size.** The sheet holds one frame per document frame. A 256 px frame stretched over half the screen looks soft; export again at 512 px or 1024 px for that case.
2. **Size in the scene.** One frame is 3 world units wide at scale 1, whatever the frame size, unless you set another world size in Quick Export. If you scale the prefab up, you also scale the pixels up. Export a larger frame size instead of scaling.
3. **Import settings.** The sheet imports with bilinear filtering and no mip maps. For a crisp look, select the `.png` file and set **Filter Mode** to **Point (no filter)**. Keep **Mip maps** off.

A pixel-perfect camera helps too. Camera settings are outside this tool.

## The effect draws behind the character, or in front of it

Sorting is decided by the sprite renderers. Set the root's **Sorting Layer** and **Order in Layer** on the exported prefab. See [Sorting](runtime.md#sorting) for the steps, including the Glow child.

If the effect flickers against another sprite, both sit on the same layer with the same order. Give one of them a different order.

## The glow does not show

| Check | Fix |
|---|---|
| **Glow layer** was off when you exported | Export again with it on |
| The prefab has no Glow child | The effect gives no light, or the glow was off at export. Export again |
| The Glow child sits behind the effect | Set its **Order in Layer** one above the root |
| The material has a low **Strength** | Raise it towards 2 |
| The picture around it is dark | The glow is added light, so it barely shows against black. Check it with the **Light** backdrop in the preview |

## How do I make the glow react to Bloom?

Set **HDR intensity** above 1 in the export window, then use a camera with HDR on and a Bloom override in a volume. Values from 2 to 4 are a good start. At 1 the glow still looks bright on its own but stays inside the normal colour range, so Bloom ignores it.

See [HDR intensity](export.md#hdr-intensity).

## My marker event never arrives

| Check | Why |
|---|---|
| The layer with the marker is visible | A hidden layer and its markers are not exported |
| The prefab has `ToonVfxEvents` | The export adds it only when at least one event is written |
| Your listener is on the prefab root | The animation event looks for the receiver on the animated object, not on a child |
| The clip holds the event | Select the `.anim` file and open its **Events** list |

The export window warns you before exporting when markers sit on hidden layers.

## The number of frames changed after I edited the speed

**Speed** makes the layer animation faster or slower, so a faster layer needs fewer frames. The frame count follows the speed. **Doc length** sets the length of the whole document, and **Start** and **Length** move a layer inside it.

## How do I change the size of the effect in the scene?

Scale the prefab, or export a different frame size. The frame size changes the pixel density, not the size in the scene: one frame stays 3 world units wide at scale 1 in the editor window export. Scaling the prefab changes the size but stretches its pixels, so export a bigger frame for a big effect.

## Why is there no Glow child on some prefabs?

Some effects give no light at all, and a few frames of others are dark. When nothing on any frame gives light, the export writes no glow sheet and no Glow child. That is normal for dust, ground cracks and smoke.

## The editor window is too small

The window needs at least 1300 × 726 px and cannot be made smaller. Use a display with enough resolution, or move the window to a second display.

## Where are my documents kept, and can I commit them?

| What | Where |
|---|---|
| Documents | `Assets/Cartoon VFX Maker User/Documents/*.vfx.json` |
| Presets | `Assets/Cartoon VFX Maker User/Presets/*.vfx.json` |
| Recent list | `UserSettings/CartoonVfxMaker/recent-files.json` |

The documents are plain UTF-8 JSON. Commit the folder so your team gets the same documents and presets. The recent list is a per-user editor setting; do not commit it.

## Why does the effect open on a later frame?

A one-shot effect alone in a new document opens on the frame that the library thumbnail shows, usually about a third of the way in. Frame 0 is often still empty for a hit or an explosion. Move the playhead to frame 0 to see the start, or press the first-frame button.

## Can I put my own sprite behind the effect?

Yes, as a guide: set **Body** to a built-in shape, or point the PNG field at a sprite in your project. The body is a help for judging the size in the Editor. It is not part of the export or the prefab.

## Can several layers become one effect?

Yes. Add a layer with the small button on the right of an effect row, then time it in the timeline. The export composes all visible layers into one sheet, so one prefab plays them together. The six **Combos** are ready-made examples of this.
