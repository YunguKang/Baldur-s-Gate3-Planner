---
id: carrying-capacity
title_en: Carrying capacity
section: core-rules
source_url: https://bg3.wiki/wiki/Carrying_capacity
source_revision: 445165
source_lastmod: '2026-11-16T20:50:08Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Gameplay mechanics
---

# Carrying capacity

**Carrying capacity** is the measurement of how much weight a character can carry.

- Nearing this value applies penalties to movement and other abilities;
  - Exceeding 80% of this value will cause [Encumbered](../conditions/encumbered.md).
  - Exceeding 93.33% (repeating, of course) of this value will cause [Heavily Encumbered](../conditions/heavily-encumbered.md).
  - Exceeding 100% of this value (without reducing the limit) is not generally intended, though it is sometimes possible with [Containers](../items/other/containers.md).
- Initially calculated as (40+10×Strength)kg or equivalently (80+20×Strength)lb, and will update accordingly whenever Strength changes.
  - This value can then be multiplied by the **single highest modifier** in the table below; multiple effects do *not* stack, except in the case of [Vaprak's Greed](../features/passive/vapraks-greed.md) and [Human Versatility](../features/passive/human-versatility.md).
    - For instance, a character with 27 Strength and [Bull's Strength](https://bg3.wiki/wiki/Bull's_Strength_(condition)) will have 2.00×(40+(10×27))kg=620kg (or 1240 lbs) of carrying capacity; additionally being a Human, becoming [Reduced](https://bg3.wiki/wiki/Reduced) or [Enlarged](https://bg3.wiki/wiki/Enlarged), or gaining [Elixir of The Colossus](https://bg3.wiki/wiki/Elixir_of_The_Colossus_(condition)) or [Aspect of the Beast: Bear](../features/passive/aspect-of-the-beast-bear.md) will not further change this value.
    - As a result, Humans are effectively immune to carrying capacity reductions.

| Effect | Modifier | Source | Duration |
|---|---|---|---|
| [Reduced](https://bg3.wiki/wiki/Reduced) | x0.75 | [Oil of Diminution](../items/consumables/oil-of-diminution.md) | Duration: 2 turns |
| [Reduced](https://bg3.wiki/wiki/Reduced) | x0.75 | [Sethan](../equipment/weapons/sethan.md) ([Sethan: Reduce](../spells/level-2/sethan-reduce.md)) | Duration: 5 turns |
| [Reduced](https://bg3.wiki/wiki/Reduced) | x0.75 | [Reduce](https://bg3.wiki/wiki/Reduce) | Duration: 10 turns |
| [Enlarged](https://bg3.wiki/wiki/Enlarged) | x1.25 | [Enlarge](../spells/level-2/enlarge.md) | Duration: 10 turns |
| [Enlarged](https://bg3.wiki/wiki/Enlarged) | x1.25 | [Enlarge (duergar)](../spells/level-0/enlarge-duergar.md) | Duration: 10 turns |
| [Enlarged](https://bg3.wiki/wiki/Enlarged) | x1.25 | [Bigboy's Chew Toy](../equipment/weapons/bigboys-chew-toy.md) ([Whossa Large Fellow?](../spells/level-2/whossa-large-fellow.md)) | Duration: 10 turns |
| [Elixir of The Colossus](https://bg3.wiki/wiki/Elixir_of_The_Colossus_(condition)) | x1.25 | [Elixir of the Colossus](../items/consumables/elixir-of-the-colossus.md) | Duration: Until [long rest](resting.md) |
| [Human Versatility](../features/passive/human-versatility.md) | x1.25 | [Human](../races/human.md) Passive Racial feature. | Permanent |
| [Vaprak's Greed](../features/passive/vapraks-greed.md) | x1.25 | [Giant (barbarian subclass)](../classes/subclasses/giant-barbarian-subclass.md) passive. | While using the Subclass |
| [Vaprak's Greed](../features/passive/vapraks-greed.md) + [Human Versatility](../features/passive/human-versatility.md) | x1.50 |  | Special case |
| [Bull's Strength](https://bg3.wiki/wiki/Bull's_Strength_(condition)) | x2.00 | [Enhance Ability: Bull's Strength](../spells/level-2/bulls-strength.md) | Duration: Until [long rest](resting.md) |
| [Bull's Strength](https://bg3.wiki/wiki/Bull's_Strength_(condition)) | x2.00 | [The Mighty Cloth](../equipment/armour/the-mighty-cloth.md) | While Equipped |
| [Aspect of the Beast: Bear](../features/passive/aspect-of-the-beast-bear.md) | x2.00 | [Wildheart](../classes/subclasses/wildheart.md) animal aspect choice. | While Selected |
| [Astral Gravity](https://bg3.wiki/wiki/Astral_Gravity) | x3.00 | (situational) | While in the [Astral Plane](https://bg3.wiki/wiki/Astral_Plane) |
