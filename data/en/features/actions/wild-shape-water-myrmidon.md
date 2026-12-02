---
id: wild-shape-water-myrmidon
title_en: 'Wild Shape: Water Myrmidon'
section: features/actions
source_url: https://bg3.wiki/wiki/Wild_Shape:_Water_Myrmidon
source_revision: 414560
source_lastmod: '2026-11-28T13:25:08Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
- Wild Shape actions
- Bugs
uids:
- Shout_WildShape_Myrmidon_Water
properties:
  Cost: Bonus Action + 2 Wild Shape Charges
---

# Wild Shape: Water Myrmidon

**Wild Shape: Water Myrmidon** is a [Combat Wild Shape](combat-wild-shape.md) form available to [Circle of the Moon](../../classes/subclasses/circle-of-the-moon.md) Druids.

## Description

Take the shape of a Water Myrmidon.

Your water myrmidon shape has a starting health of 90 [hit points](../../core-rules/hit-points.md) that increases every two druid levels. It can cast [Hiemal Strike](hiemal-strike.md), [Healing Vapours](https://bg3.wiki/wiki/Healing_Vapours), and [Explosive Icicle](https://bg3.wiki/wiki/Explosive_Icicle).

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md) + 2 [Wild Shape Charges](../other/wild-shape-charge.md)

## At higher levels

The hit points of the Water Myrmidon form increase with druid level, as shown in the table below:

| Druid level | Hit points |
|---|---|
| 10 | 90 |
| 12 | 108 |

## Technical details

UID

`Shout_WildShape_Myrmidon_Water`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), UnavailableInDialogs

## Condition: Wild Shape: Water Myrmidon

**[Wild Shape: Water Myrmidon](../../conditions/wild-shape-water-myrmidon-condition.md)**

Duration: Until [long rest](../../core-rules/resting.md)

- Wild shaped into a Water Myrmidon

### Creature: Water Myrmidon

| [STR](../../core-rules/abilities/strength.md) **18** (+4) | [DEX](../../core-rules/abilities/dexterity.md) **14** (+2) | [CON](../../core-rules/abilities/constitution.md) **16** (+3) |
|---|---|---|
| Hit Points | Hit Points | 127 |
| Armour Class | Armour Class | 18 |

- **[Dismiss Wild Shape](https://bg3.wiki/wiki/Dismiss_Wild_Shape)**: Dismiss your Wild Shape and change back to your original form.

- **[Elemental Warp](https://bg3.wiki/wiki/Elemental_Warp) (Bonus Action)**: Surrounded by silver mist, you teleport to an unoccupied space you can see.

- **[Explosive Icicle](https://bg3.wiki/wiki/Explosive_Icicle) (Action)**: Hurl three tridents forged of glistening ice that pierce targets and create ice surfaces on impact.

- **[Fly](fly-class-action.md) (Movement Speed (Half cost))**: Fly to a target position

- **[Healing Vapours](https://bg3.wiki/wiki/Healing_Vapours) (Action)**: Exude water vapour with your general elemental dampness, healing nearby creatures for 2d8 [Hit Points](../../core-rules/hit-points.md).

- **[Hiemal Strike](hiemal-strike.md) (Action)**: Pierce a creature with your frost-rimed trident and [Chill](https://bg3.wiki/wiki/Chilled_(Condition)) it.

- **[Lunar Mend](lunar-mend.md) (Bonus Action + Level 1 Spell Slot)**: Expend [spell slots](../../spells/spells.md) to regain [Hit Points](../../core-rules/hit-points.md) while wild shaped. You regain 1d8 [Hit Points](../../core-rules/hit-points.md) per spell slot level.

- **[Ethereal](https://bg3.wiki/wiki/Ethereal)**: Affected entity is incorporeal and can't be [Shoved](shove.md), [Thrown](throw.md), or used as an [Improvised Melee Weapon](improvised-melee-weapon.md)

## How to learn

Classes:

- Class level 10: [Circle of the Moon](../../classes/subclasses/circle-of-the-moon.md)

This spell is a variation of:<br>[Wild Shape](wild-shape.md)

## Notes

- This shape consumes 2 Wild Shape charges, and comes equipped with a [Trident of the Depths](../../equipment/weapons/trident-of-the-depths.md) that adds +1d6 [Cold](../../core-rules/damage-types/cold.md) to every attack.
- There is no reason to use the normal main hand attack over [Hiemal Strike](hiemal-strike.md) which deals additional damage and has a chance to [Chill](../../conditions/chilled.md) targets.
- [Healing Vapours](https://bg3.wiki/wiki/Healing_Vapours) can only be used in combat.

## Bugs

- Although `Water_Myrmidon_Wildshape` character stats specify Strength as this form's spellcasting ability, an engine bug prevents character stats from overriding class descriptions – ignoring `SpellCastingAbilityInheritanceType`. Instead, the game uses the [spellcasting modifier](../../core-rules/abilities.md) of the last spellcasting class added. For multiclassed Druids, this causes the form's spells to scale off the ability score of their newest spellcasting class, not necessarily Strength or Wisdom.
