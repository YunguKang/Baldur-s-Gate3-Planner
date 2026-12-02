---
id: wild-shape-fire-myrmidon
title_en: 'Wild Shape: Fire Myrmidon'
section: features/actions
source_url: https://bg3.wiki/wiki/Wild_Shape:_Fire_Myrmidon
source_revision: 414567
source_lastmod: '2026-11-28T13:25:08Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
- Wild Shape actions
- Bugs
uids:
- Shout_WildShape_Myrmidon_Fire
properties:
  Cost: Bonus Action + 2 Wild Shape Charges
---

# Wild Shape: Fire Myrmidon

**Wild Shape: Fire Myrmidon** is a [Combat Wild Shape](combat-wild-shape.md) form available to [Circle of the Moon](../../classes/subclasses/circle-of-the-moon.md) Druids.

## Description

Take the shape of a Fire Myrmidon.

Your fire myrmidon shape has a starting health of 90 [hit points](../../core-rules/hit-points.md) that increases every two druid levels. It can cast [Scorching Strike](scorching-strike.md), [Myrmidon's Immolation](https://bg3.wiki/wiki/Myrmidon's_Immolation), and [Cinderous Swipe](https://bg3.wiki/wiki/Cinderous_Swipe).

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md) + 2 [Wild Shape Charges](../other/wild-shape-charge.md)

## At higher levels

The hit points of the Fire Myrmidon form increase with druid level, as shown in the table below:

| Druid level | Hit points |
|---|---|
| 10 | 90 |
| 12 | 108 |

## Technical details

UID

`Shout_WildShape_Myrmidon_Fire`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), UnavailableInDialogs

## Condition: Wild Shape: Fire Myrmidon

**[Wild Shape: Fire Myrmidon](../../conditions/wild-shape-fire-myrmidon-condition.md)**

Duration: Until [long rest](../../core-rules/resting.md)

- Wild shaped into an Fire Myrmidon

### Creature: Fire Myrmidon

| [STR](../../core-rules/abilities/strength.md) **13** (+1) | [DEX](../../core-rules/abilities/dexterity.md) **18** (+4) | [CON](../../core-rules/abilities/constitution.md) **15** (+2) |
|---|---|---|
| Hit Points | Hit Points | 123 |
| Armour Class | Armour Class | 18 |
| Size | Size | Small |

- **[Cinderous Swipe](https://bg3.wiki/wiki/Cinderous_Swipe) (Action)**: Create a blooming cone of fire as you swipe at a foe.

- **[Elemental Warp](https://bg3.wiki/wiki/Elemental_Warp) (Bonus Action)**: Surrounded by silver mist, you teleport to an unoccupied space you can see.

- **[Fly](fly-class-action.md) (Movement Speed (Half cost))**: Fly to a target position

- **[Dismiss Wild Shape](https://bg3.wiki/wiki/Dismiss_Wild_Shape)**: Dismiss your Wild Shape and change back to your original form.

- **[Lunar Mend](lunar-mend.md) (Bonus Action + Level 1 Spell Slot)**: Expend [spell slots](../../spells/spells.md) to regain [Hit Points](../../core-rules/hit-points.md) while wild shaped. You regain 1d8 [Hit Points](../../core-rules/hit-points.md) per spell slot level.

- **[Myrmidon's Immolation](https://bg3.wiki/wiki/Myrmidon's_Immolation) (Action)**: Ignite with incandescent, primordial flames that [Hasten](https://bg3.wiki/wiki/Hastened_(Condition)) you.

- **[Scorching Strike](scorching-strike.md) (Action)**: Lash out with a blazing strike and possibly [Burn](../../conditions/burning.md) your target.

- **[Hellish Rebuke](https://bg3.wiki/wiki/Hellish_Rebuke_(passive_feature))**: React to your next attacker with flames that deal 2d10 [Fire](../../core-rules/damage-types/fire.md).

- **[Ethereal](https://bg3.wiki/wiki/Ethereal)**: Affected entity is incorporeal and can't be [Shoved](shove.md), [Thrown](throw.md), or used as an [Improvised Melee Weapon](improvised-melee-weapon.md)

## How to learn

Classes:

- Class level 10: [Circle of the Moon](../../classes/subclasses/circle-of-the-moon.md)

This spell is a variation of:<br>[Wild Shape](wild-shape.md)

## Notes

- This shape consumes 2 Wild Shape charges, and comes equipped with a [Scimitar of Cinder](../../equipment/weapons/scimitar-of-cinder.md) that adds + 1d6 [Fire](../../core-rules/damage-types/fire.md) to every attack.
- There is no reason to use the normal main hand attack over [Scorching Strike](scorching-strike.md) which deals additional damage and has a chance to [Burn](../../conditions/burning.md) targets.

## Bugs

- Although `Fire_Myrmidon_Wildshape` character stats specify Dexterity as this form's spellcasting ability, an engine bug prevents character stats from overriding class descriptions – ignoring `SpellCastingAbilityInheritanceType`. Instead, the game uses the [spellcasting modifier](../../core-rules/abilities.md) of the last spellcasting class added. For multiclassed Druids, this causes the form's spells to scale off the ability score of their newest spellcasting class, not necessarily Dexterity or Wisdom.
