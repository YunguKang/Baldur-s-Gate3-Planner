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

**Wild Shape: Water Myrmidon** is a [Combat Wild Shape](https://bg3.wiki/wiki/Combat_Wild_Shape) form available to [Circle of the Moon](https://bg3.wiki/wiki/Circle_of_the_Moon) Druids.

## Description

Take the shape of a Water Myrmidon.

Your water myrmidon shape has a starting health of 90 [hit points](https://bg3.wiki/wiki/Hit_points) that increases every two druid levels. It can cast [Hiemal Strike](https://bg3.wiki/wiki/Hiemal_Strike), [Healing Vapours](https://bg3.wiki/wiki/Healing_Vapours), and [Explosive Icicle](https://bg3.wiki/wiki/Explosive_Icicle).

## Properties

- **Cost**: [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action) + 2 [Wild Shape Charges](https://bg3.wiki/wiki/Wild_Shape_Charge)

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

**[Wild Shape: Water Myrmidon](https://bg3.wiki/wiki/Wild_Shape:_Water_Myrmidon_(condition))**

Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest)

- Wild shaped into a Water Myrmidon

### Creature: Water Myrmidon

| [STR](https://bg3.wiki/wiki/Strength) **18** (+4) | [DEX](https://bg3.wiki/wiki/Dexterity) **14** (+2) | [CON](https://bg3.wiki/wiki/Constitution) **16** (+3) |
|---|---|---|
| Hit Points | Hit Points | 127 |
| Armour Class | Armour Class | 18 |

- **[Dismiss Wild Shape](https://bg3.wiki/wiki/Dismiss_Wild_Shape)**: Dismiss your Wild Shape and change back to your original form.

- **[Elemental Warp](https://bg3.wiki/wiki/Elemental_Warp) (Bonus Action)**: Surrounded by silver mist, you teleport to an unoccupied space you can see.

- **[Explosive Icicle](https://bg3.wiki/wiki/Explosive_Icicle) (Action)**: Hurl three tridents forged of glistening ice that pierce targets and create ice surfaces on impact.

- **[Fly](https://bg3.wiki/wiki/Fly_(class_action)) (Movement Speed (Half cost))**: Fly to a target position

- **[Healing Vapours](https://bg3.wiki/wiki/Healing_Vapours) (Action)**: Exude water vapour with your general elemental dampness, healing nearby creatures for 2d8 [Hit Points](https://bg3.wiki/wiki/Hit_points).

- **[Hiemal Strike](https://bg3.wiki/wiki/Hiemal_Strike) (Action)**: Pierce a creature with your frost-rimed trident and [Chill](https://bg3.wiki/wiki/Chilled_(Condition)) it.

- **[Lunar Mend](https://bg3.wiki/wiki/Lunar_Mend) (Bonus Action + Level 1 Spell Slot)**: Expend [spell slots](https://bg3.wiki/wiki/Spells#Spell_slots) to regain [Hit Points](https://bg3.wiki/wiki/Hit_Points) while wild shaped. You regain 1d8 [Hit Points](https://bg3.wiki/wiki/Hit_points) per spell slot level.

- **[Ethereal](https://bg3.wiki/wiki/Ethereal)**: Affected entity is incorporeal and can't be [Shoved](https://bg3.wiki/wiki/Shove), [Thrown](https://bg3.wiki/wiki/Throw), or used as an [Improvised Melee Weapon](https://bg3.wiki/wiki/Improvised_Melee_Weapon)

## How to learn

Classes:

- Class level 10: [Circle of the Moon](https://bg3.wiki/wiki/Circle_of_the_Moon)

This spell is a variation of:<br>[Wild Shape](https://bg3.wiki/wiki/Wild_Shape)

## Notes

- This shape consumes 2 Wild Shape charges, and comes equipped with a [Trident of the Depths](https://bg3.wiki/wiki/Trident_of_the_Depths) that adds +1d6 [Cold](https://bg3.wiki/wiki/Cold) to every attack.
- There is no reason to use the normal main hand attack over [Hiemal Strike](https://bg3.wiki/wiki/Hiemal_Strike) which deals additional damage and has a chance to [Chill](https://bg3.wiki/wiki/Chilled) targets.
- [Healing Vapours](https://bg3.wiki/wiki/Healing_Vapours) can only be used in combat.

## Bugs

- Although `Water_Myrmidon_Wildshape` character stats specify Strength as this form's spellcasting ability, an engine bug prevents character stats from overriding class descriptions – ignoring `SpellCastingAbilityInheritanceType`. Instead, the game uses the [spellcasting modifier](https://bg3.wiki/wiki/Abilities#Save_DCs) of the last spellcasting class added. For multiclassed Druids, this causes the form's spells to scale off the ability score of their newest spellcasting class, not necessarily Strength or Wisdom.
