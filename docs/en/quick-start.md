# Quick start

This page takes about five minutes. You open the window, pick an effect, tune it, export it and place it in a scene.

## 1. Open the window

Choose **Tools > Cartoon VFX Maker > Open**. The editor window opens.

On a new project it starts with an Impact Burst document (with only Vol. 2 installed, a Bullet Impact document; with only Vol. 3, a Bird document). When you open the window again, it brings back the document you worked on last.

![The editor window right after opening, with the Impact Burst document](assets/images/first-open.png)

The main area has four parts:

- the effect list on the left,
- the preview in the middle,
- the timeline under the preview,
- the properties on the right.

## 2. Pick an effect

Type a word in the search box, or click a category chip, then click a row in the list. The selected layer takes that effect.

For example, type `slash` and click **Double Slash**.

Press the play button in the timeline, or the space bar, to watch it. Press the space bar again to stop.

![The search box with "slash" typed and Double Slash selected](assets/images/search-slash.png)

## 3. Tune it

All edits are instant and undoable.

| What | Where |
|---|---|
| Move or turn the effect | **Position X**, **Position Y** and **Angle** under Transform |
| Shift its start or length on the timeline | **Start** and **Length** under Timing, or drag its bar in the timeline |
| Change colours | A swatch under **Look** in the Color group |
| Make the light stronger | **Glow** under Effect settings |
| Change the shape | **Seed** and the other Effect settings |

Drag a slider to change a value. Type a number and press Enter when you need an exact value.

![The properties panel with the Transform, Timing, Color, Silhouette and Effect settings groups](assets/images/properties.png)

## 4. Export

Click **Export** in the toolbar. The export window opens.

1. Set **Effect name**, for example `Double Slash Blue`.
2. Leave **Folder** as `Assets/Cartoon VFX` or choose another folder inside Assets.
3. Keep **Frame size** at 256 px and **Glow layer** on.
4. Leave **HDR intensity** at 1.
5. Click **Export**.

The window shows a reading of the document before you export: layer count, frame count, event count and the folder that will be written.

![The export window with a name, a folder and a frame size](assets/images/export-window.png)

## 5. Put the prefab in a scene

The export writes a prefab next to the other files. Drag it from the Project window into the scene.

- A one-shot effect plays when the object is enabled and then removes itself.
- A looping effect plays for as long as the object is active.

Press Play. The effect plays in the Game view.

![The exported Fireball prefab in the Hierarchy with its Glow child, and its folder in the Project window](assets/images/prefab-hierarchy.png)

To spawn the effect from code, load the prefab and instantiate it:

```csharp
using UnityEngine;

public sealed class SpawnEffect : MonoBehaviour
{
    [SerializeField] private GameObject effectPrefab;

    public void Play(Vector3 position)
    {
        Instantiate(effectPrefab, position, Quaternion.identity);
    }
}
```

The prefab plays on its own when it appears, so you do not have to start it.

## Where your work is kept

| What | Where |
|---|---|
| Documents you save | `Assets/Cartoon VFX Maker User/Documents` |
| Presets you save | `Assets/Cartoon VFX Maker User/Presets` |
| Recent documents | `UserSettings/CartoonVfxMaker/recent-files.json` |
| Exported effect files | the folder you pick in the export window |

Press Ctrl+S to save the document, or click **Save** in the toolbar. A dot next to the document name shows unsaved changes.

Next: read the [editor window](editor.md) page for every control, or the [export](export.md) page for the settings in detail.
