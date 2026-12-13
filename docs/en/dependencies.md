# Requirements and setup

## Unity

| Item | Value |
|---|---|
| Unity version | 6000.0.47f1 or newer |
| Render pipeline | Tested with URP 2D |
| Play Mode | Not needed to author or export |
| Extra packages | None required |

The editor window is a dockable Editor window built with UI Toolkit, and the export writes ordinary sprites, clips and prefabs. Nothing in the workflow needs a scene, a camera or Play Mode.

## Installation

1. Import the package into your project.
2. Wait for the compile to finish.
3. Open **Tools > Cartoon VFX Maker > Open**.

If the menu is missing, the Editor assembly did not compile. Check the Console for errors from another package or script, because a project that does not compile also hides this menu.

## Packages

The tool works in a plain project.

- **2D Sprite** (`com.unity.2d.sprite`) is optional. With it, exported frames keep stable sprite ids, so a clip you made by hand still finds its sprites after a re-export. Without it, Unity's own slicing is used and the result looks the same.
- The glow shader and the glow material ship with the package, so no shader package is needed.
- The editor uses UI Toolkit events, so no input package is needed.

## Folders

| Folder | What it holds |
|---|---|
| `Assets/CartoonVfxMaker/Core` | Documents, the renderer and the drawing kit shared by every volume. No Unity dependency |
| `Assets/CartoonVfxMaker/Editor` | The editor window, the export and the preview tools |
| `Assets/CartoonVfxMaker/Runtime` | `ToonVfxEvents`, `ToonVfxOneShot`, the glow shader and its material |
| `Assets/CartoonVfxMaker/Vol1/Effects` | The 60 effects of Vol. 1 |
| `Assets/CartoonVfxMaker/Vol1/Demo` | The demo scene and 60 exported effects |
| `Assets/Cartoon VFX Maker User` | Your documents and presets, created the first time you save |

The user folder is created for you. Add it to version control if you want to share documents with your team.

## Assembly definitions

The package ships five assemblies.

| Assembly | Kind | References |
|---|---|---|
| `CartoonVfxMaker.Core` | Plain C# | None, not even the engine |
| `CartoonVfxMaker.Runtime` | Runtime | None |
| `CartoonVfxMaker.Vol1` | Plain C# | Core |
| `CartoonVfxMaker.Editor` | Editor only | Core, Runtime, and 2D Sprite when it is installed |
| `CartoonVfxMaker.Demo` | Runtime, demo only | Runtime |

If your project uses assembly definitions, add a reference to `CartoonVfxMaker.Runtime` from the assembly that uses `ToonVfxEvents` or `ToonVfxOneShot`. Assemblies without definitions see the runtime types automatically.

## The demo scene

`Assets/CartoonVfxMaker/Vol1/Demo/Cartoon VFX Demo.unity` plays the exported effects on three targets. It needs no setup and no other package.

The demo holds one exported prefab for every effect in the package, with its glow sheet where the effect gives light, so it is also a good place to look at what an export produces.

## Updating

1. Save your documents.
2. Import the new package over the old one.
3. Open the editor window. Your documents and presets stay in `Assets/Cartoon VFX Maker User`.
4. Export an effect again if you want the improvements in that effect.

An export with a name that already exists updates those files in place, so your scenes keep their references.

Later volumes install beside Vol. 1 in their own `Vol2`, `Vol3` folder and share the editor. Their effects appear in the same window.
