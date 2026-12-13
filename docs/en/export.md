# Export

Click **Export** in the editor toolbar, or use **Tools > Cartoon VFX Maker > Quick Export** for a single effect. Both write the same kind of files into your project.

The export window is small and has five settings.

![The export window with an effect name, a folder, a frame size and the glow layer](assets/images/export-window.png)

## Settings

| Setting | Default | What it does |
|---|---|---|
| **Effect name** | The document name | Names the folder and every file that is written |
| **Folder** | `Assets/Cartoon VFX` | The project folder that receives the effect folder. **Choose…** opens a folder picker inside Assets |
| **Frame size** | 256 px | The side of one frame, in pixels: 128, 256, 512 or 1024 |
| **Glow layer** | on | Also writes the light of the effect as a soft glow sheet |
| **HDR intensity** | 1 | How strongly the glow sheet shines, from 1 to 8 |

The window also reads the document back to you before you export: how many layers it has, how many frames at which frame rate, how many marker events will be written, and the folder that will be created.

If the settings cannot be exported, the reason appears in the window instead of the Export button:

- the name is empty,
- the name holds characters that a file name cannot hold,
- the folder is outside Assets,
- the frames do not fit into a 4096 px texture at that frame size. Choose a smaller frame size.

## HDR intensity

**HDR intensity** decides how much light the glow sheet gives.

- **1** is the normal setting. The glow is visible on its own, with or without HDR, exactly like an export without this setting.
- **2 to 8** makes the glow brighter than white so a camera that uses HDR and a Bloom post effect picks it up and spreads it. Raise the value until the bloom reads well, and stop before the shape of the effect disappears.
- Above 1, the effect folder also receives `<Name>_glow.mat`, a material for this effect only. The shared glow material that ships with the package is never changed, so other effects keep their own look.

Leave it at 1 when the game does not use HDR and Bloom.

## What is written

Everything goes into one folder: `Folder/Effect name`.

| File | What it is |
|---|---|
| `<Name>.png` | The sprite sheet with every frame of the document |
| `<Name>_glow.png` | The light of the effect, one frame per sheet frame. Written only when **Glow layer** is on and a layer gives light |
| `<Name>.anim` | The animation clip, one key per frame, at the document's frame rate |
| `<Name>.controller` | An animator controller with that clip as its only state |
| `<Name>.prefab` | A ready object: the sprite renderer, the animator, and the Glow child |
| `<Name>_glow.mat` | Only when **HDR intensity** is above 1 |

If an effect gives no light at all, no glow sheet is written and the prefab has no Glow child. Exporting the same name again updates these files in place, so scenes and prefabs that already use them keep their references.

### The sheet

Frames are laid out in a grid with a 4 px gap between them, in a texture no larger than 4096 px. The sprites are named `<Name>_00`, `<Name>_01` and so on, so a clip or a script can find them later.

The sheet imports as a multiple sprite with these settings:

| Setting | Value |
|---|---|
| Pixels per unit | frame size ÷ 3 world units, so a 256 px frame is 3 units wide |
| Filter mode | Bilinear |
| Mip maps | off |
| Wrap mode | Clamp |
| Compression | Compressed HQ |
| Mesh type | Full rect |

The pivot sits at the centre of the frame. Effects that stand on the floor, such as Ground Slam or Flame Pillar, get their pivot on that floor line instead, so placing the prefab on the ground looks right without extra offsets.

### The clip

The clip holds one sprite key per document frame and runs at the document's frame rate. A looping document loops the clip. A one-shot document ends on an empty sprite, so the effect disappears on the last frame instead of freezing.

Markers become animation events on the clip. Each event calls `OnToonVfxEvent` with the marker name on the exported object. See [prefabs and runtime](runtime.md) for the receiving side.

### The prefab

The prefab is a root object with a sprite renderer and an animator, plus a child named **Glow** when there is light.

- The root draws the effect itself and plays the clip.
- The Glow child adds the glow sheet on top with an additive material, one sorting order above the root.
- A one-shot prefab also gets `ToonVfxOneShot`, and its animator keeps animating off screen so the effect always finishes.
- A prefab with marker events gets `ToonVfxEvents`, so the events have a receiver.

The prefab keeps whatever you changed after a re-export: its sorting layer, its scale and any script you added. A missing Glow child or event receiver is added once.

## Choosing a frame size

| Frame size | Good for |
|---|---|
| 128 px | Small and medium effects, small on screen, low memory |
| 256 px | The default. A good balance for most games |
| 512 px | Large effects, boss attacks, or a game shown at a high resolution |
| 1024 px | Only when one frame must cover the screen |

The world size stays the same at every frame size: one frame is 3 world units wide at scale 1 in the editor window export, and Quick Export has its own **World size** field. A bigger frame size gives you more pixels for the same size in the scene, which is what keeps edges crisp when the camera zooms in. A smaller frame size uses less texture memory.

The frame count also matters. A long document at 512 px may not fit into a 4096 px texture, and the export window tells you before you export. Either lower the frame size or shorten the document.

## Hidden layers

Markers belong to a layer. A marker on a hidden layer is not exported, because the layer itself is not rendered. The export window shows a warning with the number of such markers:

> 2 markers sit on a hidden layer and will not be exported. Show the layer to send its events.

Show the layer, or move the marker to a visible layer, if you want that event in the game.

## Quick Export

**Tools > Cartoon VFX Maker > Quick Export** opens a window with the effect list, a preview with Play and Stop, the style controls, and the export settings.

It exports the selected effect on its own, without a document: name, folder, frame size, largest texture size, world size and glow layer. Use it for a quick single effect. Use the editor window when you need layers, keys or markers.
