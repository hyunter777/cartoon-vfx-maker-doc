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
| `Assets/CartoonVfxMaker/Vol2/Effects` | The 60 effects of Vol. 2 (Vol. 2 package) |
| `Assets/CartoonVfxMaker/Vol2/Demo` | The Vol. 2 demo scene and its 60 exported effects |
| `Assets/CartoonVfxMaker/Vol3/Effects` | The 87 effects of Vol. 3 (Vol. 3 package) |
| `Assets/CartoonVfxMaker/Vol3/Demo` | The Vol. 3 demo scene and its 87 exported effects |
| `Assets/Cartoon VFX Maker User` | Your documents and presets, created the first time you save |

The user folder is created for you. Add it to version control if you want to share documents with your team.

## Assembly definitions

The Vol. 1 package ships the five assemblies below. The Vol. 2 package ships the same Core, Runtime and Editor with `CartoonVfxMaker.Vol2` (plain C#, references Core) and `CartoonVfxMaker.Vol2.Demo` (runtime, demo only, references Core and Runtime) in place of the Vol. 1 pair. The Vol. 3 package does the same with `CartoonVfxMaker.Vol3` and `CartoonVfxMaker.Vol3.Demo`.

| Assembly | Kind | References |
|---|---|---|
| `CartoonVfxMaker.Core` | Plain C# | None, not even the engine |
| `CartoonVfxMaker.Runtime` | Runtime | None |
| `CartoonVfxMaker.Vol1` | Plain C# | Core |
| `CartoonVfxMaker.Editor` | Editor only | Core, Runtime, and 2D Sprite when it is installed |
| `CartoonVfxMaker.Demo` | Runtime, demo only | Runtime |

If your project uses assembly definitions, add a reference to `CartoonVfxMaker.Runtime` from the assembly that uses `ToonVfxEvents` or `ToonVfxOneShot`. Assemblies without definitions see the runtime types automatically.

## The demo scene

Every volume has its own demo scene:

| Volume | Scene |
|---|---|
| Vol. 1 | `Assets/CartoonVfxMaker/Vol1/Demo/Cartoon VFX Demo.unity` |
| Vol. 2 | `Assets/CartoonVfxMaker/Vol2/Demo/Cartoon VFX Demo Vol2.unity` |
| Vol. 3 | `Assets/CartoonVfxMaker/Vol3/Demo/Cartoon VFX Demo Vol3.unity` |

Press Play: the buttons at the bottom step through the effects, and **Auto** runs all of them in turn. A demo needs no setup and no other package.

Each demo holds one exported prefab for every effect of its volume, with its glow sheet where the effect gives light, so it is also a good place to look at what an export produces.

## Updating

1. Save your documents.
2. Import the new package over the old one.
3. Open the editor window. Your documents and presets stay in `Assets/Cartoon VFX Maker User`.
4. Export an effect again if you want the improvements in that effect.

An export with a name that already exists updates those files in place, so your scenes keep their references.

Volumes install side by side, each in its own `Vol1`, `Vol2` or `Vol3` folder, and share `Core`, `Editor` and `Runtime`. Import them in any order: the shared folders are the same in every volume of the same release, and their effects appear in the same window. When two volumes come from different releases, import the newer one last so the shared folders are the newest. Vol. 3 1.0.0 brings newer shared folders than Vol. 1 1.0.0 and Vol. 2 1.0.0, so import Vol. 3 after them when you have the choice.
