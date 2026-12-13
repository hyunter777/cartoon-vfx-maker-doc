# Cartoon VFX Maker

Cartoon VFX Maker is a Unity editor tool for cartoon effects. Pick an effect, tune it, and export a sprite sheet, an animation clip and a prefab into your project. You do not need art files and you do not need Play Mode.

The editor window shows the effect as a layered document. Each layer is one effect. You can move layers, time them, change their colours, add animation keys and place event markers. The picture in the window is the picture that is exported.

![The editor window with three layers: the effect list, the preview, the timeline and the properties](assets/images/overview.png)

## What is in Vol. 1

Cartoon VFX Maker comes in volumes. Each volume adds its own effects to the same editor. Vol. 1 holds:

| Item | Count |
|---|---|
| Effects | 60 |
| Effect categories | 16 |
| One-shot effects | 44 |
| Looping effects | 16 |
| Ready-made combos | 6 |
| Demo scene | 1 |

Every effect has one default look and three extra looks. A look is a set of colours, not a new effect, so you can switch looks without losing your timing.

| Category | Effects |
|---|---|
| Smoke | 3 |
| Impact | 7 |
| Slash | 8 |
| Explosion | 5 |
| Fire | 4 |
| Lightning | 5 |
| Arcane | 5 |
| Ice | 4 |
| Holy | 3 |
| Shadow | 2 |
| Nature | 2 |
| Water | 2 |
| Projectile | 4 |
| Status | 3 |
| Pickup | 2 |
| UI | 1 |

The full list with names and ids is on the [effect list](effects.md) page.

A document can hold several layers at once. That is how the combos work: a slash and a spark, a hammer and dust, an explosion and smoke. Layer timing and markers travel with the document, so a combo exports as one clip with its events.

## Start here

1. Check the [requirements](dependencies.md). The tool is tested with Unity 6000.0.47f1 and URP 2D.
2. Open **Tools > Cartoon VFX Maker > Open**.
3. Follow the [quick start](quick-start.md) to make and export an effect in about five minutes.
4. Read the [editor window](editor.md) page for every control.
5. Read [prefabs and runtime](runtime.md) to play the effect in a game and to receive its events.

## Pages

| Page | What it covers |
|---|---|
| [Quick start](quick-start.md) | Open, pick, tune, export, place in a scene |
| [Requirements and setup](dependencies.md) | Unity and pipeline versions, packages, folders |
| [Editor window](editor.md) | Library, preview, timeline, properties, shortcuts |
| [Export](export.md) | Export settings, written files, frame sizes, HDR intensity |
| [Prefabs and runtime](runtime.md) | Prefab layout, one-shot player, marker events, sorting |
| [Effect list](effects.md) | Every effect and combo with id and looks |
| [FAQ](faq.md) | Sharpness, sorting, glow, Bloom, events, sizes |
| [Release notes](changelog.md) | Version history |
| [Support and licenses](support-license.md) | Where to ask, third-party notices |

## Two windows

**Tools > Cartoon VFX Maker > Open** opens the editor window. Use it for everything: layers, keys, markers, documents and export.

**Tools > Cartoon VFX Maker > Quick Export** opens a single-effect window. It shows the effect list and the style controls, and exports the selected effect with one click. Use it when one effect is enough and you do not want a document.

Both windows read the same effect list and use the same renderer, so an effect looks the same in each one.
