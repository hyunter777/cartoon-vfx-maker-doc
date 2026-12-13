# Prefabs and runtime

The export gives you a prefab that already works. Drop it in a scene, or spawn it from code, and the effect plays.

![The exported prefab expanded in the Hierarchy, with the root and the Glow child](assets/images/prefab-hierarchy.png)

## What the prefab holds

| Part | Component | Job |
|---|---|---|
| Root `<Name>` | SpriteRenderer | Draws the effect, using the built-in sprite material so scene lights do not dim it |
| Root `<Name>` | Animator | Plays the clip that swaps the sprites frame by frame |
| Root `<Name>` | `ToonVfxOneShot` | One-shot effects only. Plays on enable and cleans up afterwards |
| Root `<Name>` | `ToonVfxEvents` | Only when the document has markers. Receives the events |
| Child **Glow** | SpriteRenderer | Draws the glow sheet on top of the effect |

The Glow child uses the additive material that ships with the package, so its light adds to whatever is behind it. Its sorting layer copies the root's layer, one order above the root, which keeps the glow above the effect.

A looping effect has no `ToonVfxOneShot`: it plays for as long as the object is active.

## Play a one-shot effect

`ToonVfxOneShot` starts the clip when the object is enabled.

| Member | Type | What it does |
|---|---|---|
| `WhenFinished` | `EndAction` | `Destroy` (default), `Deactivate` or `Nothing` |
| `Play()` | method | Starts the clip again from its first frame |
| `IsPlaying` | `bool` | True while the clip runs |
| `Finished` | `event Action<ToonVfxOneShot>` | Raised once per play, before the end action |

`Deactivate` is the one to use with an object pool: the object returns to the pool instead of being destroyed, and enabling it again plays the effect again.

```csharp
using CartoonVfxMaker;
using UnityEngine;

public sealed class EffectPool : MonoBehaviour
{
    [SerializeField] private GameObject effectPrefab;

    public ToonVfxOneShot Spawn(Vector3 position)
    {
        var instance = Instantiate(effectPrefab, position, Quaternion.identity);
        var oneShot = instance.GetComponent<ToonVfxOneShot>();
        if (oneShot != null)
        {
            oneShot.WhenFinished = ToonVfxOneShot.EndAction.Deactivate;
            oneShot.Finished += finished => Debug.Log("Finished: " + finished.name);
        }
        return oneShot;
    }
}
```

`ToonVfxOneShot` is added by the export, so a prefab that came from the tool already has it. You can also add it by hand: **Add Component > Cartoon VFX Maker > Toon VFX One Shot**.

## Receive marker events

`ToonVfxEvents` sits on the exported object and turns animation events into code. Each event calls:

```csharp
public void OnToonVfxEvent(string marker)
```

`marker` is the marker name you typed in the timeline, for example `hit`. The component then raises two things:

| Member | Type | Use |
|---|---|---|
| `OnMarker` | `UnityEvent<string>` | Wire it in the Inspector, no code needed |
| `Marker` | `event Action<string>` | Subscribe from code |

The events are sent to the object that owns the Animator, so the receiver must be on the exported prefab's root. A child object does not receive them.

### From code

```csharp
using CartoonVfxMaker;
using UnityEngine;

[RequireComponent(typeof(ToonVfxEvents))]
public sealed class HitReaction : MonoBehaviour
{
    private void OnEnable()
    {
        GetComponent<ToonVfxEvents>().Marker += OnMarker;
    }

    private void OnDisable()
    {
        GetComponent<ToonVfxEvents>().Marker -= OnMarker;
    }

    private void OnMarker(string marker)
    {
        if (marker == "hit") Debug.Log("The blow landed.");
        else if (marker.StartsWith("hit ")) Debug.Log("Another blow: " + marker);
    }
}
```

Subscribe in `OnEnable` and unsubscribe in `OnDisable`, otherwise a pooled object collects listeners.

### From the Inspector

1. Select the exported prefab root.
2. In **Toon Vfx Events**, open **On Marker ()**.
3. Click **+** and drag the object that should react into the slot.
4. Pick a method that takes one `string`.

### Testing an event by hand

`OnToonVfxEvent` is public, so you can call it to check a listener without playing the clip:

```csharp
GetComponent<ToonVfxEvents>().OnToonVfxEvent("hit");
```

### When an event does not arrive

| Check | Why |
|---|---|
| Does the prefab have `ToonVfxEvents`? | The export adds it only when the document has at least one marker on a visible layer |
| Is the marker on a visible layer? | A hidden layer is not rendered, and its markers are not exported |
| Does the clip hold the event? | Select the `.anim` file and look at its **Events** list |
| Is your script on the root? | The event looks for the receiver on the animated object |

## Sorting

A sprite renderer sorts by **Sorting Layer** first, then by **Order in Layer**. Both are on the root's `SpriteRenderer`.

![The Sprite Renderer of an exported prefab, with Sorting Layer and Order in Layer under Additional Settings](assets/images/sprite-renderer.png)

The exported root uses order 0 on the default layer, and the Glow child uses order 1 on the same layer. To put an effect above your characters:

1. Create a sorting layer for effects, for example `Effects`, in **Edit > Project Settings > Tags and Layers**.
2. Set the root's **Sorting Layer** to it.
3. Set the Glow child's **Sorting Layer** to the same layer, and its **Order in Layer** to one more than the root.

The Glow child copies the root's layer at export time only. Changing the root's sorting layer afterwards leaves the child on the old layer, so set both.

From code:

```csharp
using UnityEngine;

public sealed class EffectSorting : MonoBehaviour
{
    public void SetLayer(string layerName, int order)
    {
        foreach (var renderer in GetComponentsInChildren<SpriteRenderer>())
        {
            renderer.sortingLayerName = layerName;
            renderer.sortingOrder = order + (renderer.gameObject.name == "Glow" ? 1 : 0);
        }
    }
}
```

Two effects that overlap flicker if they share layer and order. Give them different orders, or sort by the play position.

## The glow material

The package ships one glow material, `Toon Glow Additive.mat`, next to its shader. The Glow child uses it, so every effect shares one material and one draw setup.

The material has a **Strength** value from 0 to 2. Leave it at 1 to get the glow as exported. Lower it to calm the light, raise it to push the glow further.

An export with **HDR intensity** above 1 writes `<Name>_glow.mat` in the effect folder and gives that effect's Glow child its own material instead. The shared material is never changed, so other effects keep their look.

## Tips

- Spawn the effect at the point of contact, not at the character's origin, unless the effect is made to stand on the floor.
- A one-shot effect removes itself, so do not keep a reference to it after the last frame unless you switch it to `Deactivate`.
- The prefab is 3 world units wide at scale 1, unless Quick Export used another **World size**. Scale the object, or change the frame size on export, when your game uses another unit size.
- Keep the exported prefab as your only edit of its sorting and scale: a re-export keeps those changes.
