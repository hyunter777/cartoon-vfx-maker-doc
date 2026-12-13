# Effect list

Every effect of the package, taken from the effect catalog. Names are what the editor shows; ids are what the documents store, so an id stays the same in every version.

- 60 effects, 44 one-shot and 16 looping.
- Every effect has a default look and three extra looks. A look only changes colours.
- Looping effects repeat without a seam. A one-shot effect ends and disappears.

Categories appear in the list in the order below.

![The effect list filtered to the Fire category](assets/images/category-fire.png)

## Smoke (3)

| Effect | Id | Type | Looks |
|---|---|---|---|
| Smoke Puff | `smoke-classic` | One-shot | Soot, Candy, Poison |
| Magic Smoke | `smoke-violet` | One-shot | Azure, Rose, Emerald |
| Landing Dust | `dust-ground` | One-shot | Snow, Ash, Clay |

## Impact (7)

| Effect | Id | Type | Looks |
|---|---|---|---|
| Impact Burst | `impact-burst` | One-shot | Azure, Magenta, Lime |
| Hit Spark | `hit-spark` | One-shot | Gold, Ruby, Volt |
| Critical Hit | `crit-hit` | One-shot | Royal, Toxic, Frost |
| Blunt Hit | `blunt-hit` | One-shot | Dust, Bubblegum, Soot |
| Parry | `parry` | One-shot | Steel, Aqua, Crimson |
| Shield Block | `shield-block` | One-shot | Holy, Arcane, Nature |
| Ground Slam | `ground-slam` | One-shot | Sand, Magma, Snow |

## Slash (8)

| Effect | Id | Type | Looks |
|---|---|---|---|
| Smear Slash | `smear-slash` | One-shot | Flame, Shadow, Leaf |
| Double Slash | `double-slash` | One-shot | Sky, Sun, Ink |
| Spin Slash | `spin-slash` | One-shot | Fire, Violet, Sky |
| Claw Swipe | `claw-swipe` | One-shot | Ink, Violet, Wind |
| Thrust | `thrust` | One-shot | Sky, Rose, Ink |
| Uppercut | `uppercut` | One-shot | Fire, Sky, Rose |
| Hammer Smash | `hammer-smash` | One-shot | Thunder, Magma, Forest |
| Dagger Flurry | `dagger-flurry` | One-shot | Steel, Rose, Wind |

## Explosion (5)

| Effect | Id | Type | Looks |
|---|---|---|---|
| Cel Explosion | `cel-explosion` | One-shot | Blue Fire, Toxic, Plum |
| Small Explosion | `small-explosion` | One-shot | Frost, Toxic, Violet |
| Comic Pow | `cartoon-pow` | One-shot | Blue, Pink, Green |
| Plasma Explosion | `plasma-explosion` | One-shot | Solar, Reactor, Rose |
| Firework | `firework-burst` | One-shot | Ocean, Gold, Lime |

## Fire (4)

| Effect | Id | Type | Looks |
|---|---|---|---|
| Fireball | `fireball` | Loop | Blue, Toxic, Shadow |
| Fire Breath | `fire-breath` | Loop | Blue, Toxic, Shadow |
| Flame Pillar | `flame-pillar` | One-shot | Blue, Toxic, Shadow |
| Fire Ring | `fire-ring` | One-shot | Blue, Toxic, Shadow |

## Lightning (5)

| Effect | Id | Type | Looks |
|---|---|---|---|
| Lightning Strike | `lightning-strike` | One-shot | Blue, Violet, Red |
| Chain Lightning | `chain-lightning` | One-shot | Gold, Violet, Green |
| Zap Hit | `zap-hit` | One-shot | Blue, Violet, Red |
| Electrified | `electrified` | Loop | Gold, Violet, Green |
| Ball Lightning | `ball-lightning` | Loop | Blue, Gold, Green |

## Arcane (5)

| Effect | Id | Type | Looks |
|---|---|---|---|
| Magic Circle | `magic-circle-cast` | One-shot | Azure, Ember, Jade |
| Spell Charge | `spell-charge` | Loop | Violet, Ember, Jade |
| Portal | `portal` | Loop | Azure, Ember, Jade |
| Arcane Orb | `arcane-orb` | Loop | Azure, Ember, Jade |
| Star Fall | `star-fall` | One-shot | Azure, Violet, Jade |

## Ice (4)

| Effect | Id | Type | Looks |
|---|---|---|---|
| Frost Nova | `frost-nova` | One-shot | Mint, Amethyst, Rose |
| Ice Shatter | `ice-shatter` | One-shot | Mint, Amethyst, Rose |
| Ice Spikes | `ice-spikes` | One-shot | Mint, Amethyst, Rose |
| Freeze | `freeze` | One-shot | Mint, Amethyst, Rose |

## Holy (3)

| Effect | Id | Type | Looks |
|---|---|---|---|
| Heal | `heal` | One-shot | Gold, Pink, Sky |
| Holy Pillar | `holy-pillar` | One-shot | Sky, Pink, Green |
| Divine Shield | `divine-shield` | Loop | Sky, Pink, Green |

## Shadow (2)

| Effect | Id | Type | Looks |
|---|---|---|---|
| Dark Explosion | `dark-explosion` | One-shot | Blood, Ghost, Abyss |
| Curse | `curse` | One-shot | Blood, Ghost, Abyss |

## Nature (2)

| Effect | Id | Type | Looks |
|---|---|---|---|
| Poison Cloud | `poison-cloud` | Loop | Violet, Rust, Teal |
| Tornado | `tornado` | Loop | Sand, Dusk, Blizzard |

## Water (2)

| Effect | Id | Type | Looks |
|---|---|---|---|
| Splash | `splash` | One-shot | Lagoon, Swamp, Lava |
| Wave Crash | `wave-crash` | One-shot | Lagoon, Swamp, Lava |

## Projectile (4)

| Effect | Id | Type | Looks |
|---|---|---|---|
| Muzzle Flash | `muzzle-pistol` | One-shot | Blue, Green, Violet |
| Magic Missile | `magic-missile` | One-shot | Blue, Fire, Green |
| Laser Bolt | `laser-bolt` | Loop | Blue, Green, Violet |
| Plasma Shot | `plasma-shot` | Loop | Blue, Violet, Pink |

## Status (3)

| Effect | Id | Type | Looks |
|---|---|---|---|
| Stunned | `stunned` | Loop | Pink, Sky, Violet |
| Haste | `haste` | Loop | Gold, Green, Pink |
| Burning | `burning` | Loop | Blue, Toxic, Shadow |

## Pickup (2)

| Effect | Id | Type | Looks |
|---|---|---|---|
| Collect Burst | `collect-burst` | One-shot | Pink, Sky, Green |
| Loot Beam | `loot-beam` | Loop | Gold, Sky, Green |

## UI (1)

| Effect | Id | Type | Looks |
|---|---|---|---|
| Level Up | `level-up` | One-shot | Sky, Green, Pink |

## Combos (6)

A combo is a document of two layers that are timed together, with one event marker. Open it from the **Combos** section of the effect list; it opens as a new unsaved document, so your current document is safe.

| Combo | Layers | Event |
|---|---|---|
| Sword Strike | Double Slash, then Hit Spark 3 frames later | `hit` |
| Heavy Landing | Hammer Smash with Landing Dust from frame 4 | `impact` |
| Blast and Smoke | Small Explosion, then Smoke Puff from frame 5 | `boom` |
| Spell Release | Magic Circle, then Magic Missile from frame 8 | `release` |
| Thunder Hit | Lightning Strike, then Zap Hit 3 frames later | `strike` |
| Guard Break | Shield Block, then Critical Hit from frame 5 | `block` |

Every combo is one-shot, even when it holds a looping effect. A combo whose layers stand on the floor also takes its document floor from that effect, so Heavy Landing and Guard Break place correctly on the ground.

## Finding an effect

The library search also looks at categories, so a search is a quick way to browse:

| Search | Finds |
|---|---|
| `fire` | Fireball, Fire Breath, Fire Ring, Firework, then Flame Pillar and Burning through their category words |
| `hit` | Hit Spark, Critical Hit, Blunt Hit, Zap Hit |
| `slash` | Smear Slash, Double Slash, Spin Slash first, then the rest of the Slash category |

Name matches come before category matches. A document stores the id of every layer, so it always knows which effect it uses.
