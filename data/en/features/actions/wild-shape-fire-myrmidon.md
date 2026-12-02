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

**Wild Shape: Fire Myrmidon** is a [Combat Wild Shape](https://bg3.wiki/wiki/Combat_Wild_Shape) form available to [Circle of the Moon](https://bg3.wiki/wiki/Circle_of_the_Moon) Druids.

## Description

Take the shape of a Fire Myrmidon.

Your fire myrmidon shape has a starting health of 90 [hit points](https://bg3.wiki/wiki/Hit_points) that increases every two druid levels. It can cast [Scorching Strike](https://bg3.wiki/wiki/Scorching_Strike), [Myrmidon's Immolation](https://bg3.wiki/wiki/Myrmidon%27s_Immolation), and [Cinderous Swipe](https://bg3.wiki/wiki/Cinderous_Swipe).

## Properties

- **Cost**: [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action) + 2 [Wild Shape Charges](https://bg3.wiki/wiki/Wild_Shape_Charge)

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

**[Wild Shape: Fire Myrmidon](https://bg3.wiki/wiki/Wild_Shape:_Fire_Myrmidon_(condition))**

Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest)

- Wild shaped into an Fire Myrmidon

### Creature: Fire Myrmidon

| [STR](https://bg3.wiki/wiki/Strength) **13** (+1) | [DEX](https://bg3.wiki/wiki/Dexterity) **18** (+4) | [CON](https://bg3.wiki/wiki/Constitution) **15** (+2) |
|---|---|---|
| Hit Points | Hit Points | 123 |
| Armour Class | Armour Class | 18 |
| Size | Size | Small |

- **[Cinderous Swipe](https://bg3.wiki/wiki/Cinderous_Swipe) (Action)**: Create a blooming cone of fire as you swipe at a foe.

- **[Elemental Warp](https://bg3.wiki/wiki/Elemental_Warp) (Bonus Action)**: Surrounded by silver mist, you teleport to an unoccupied space you can see.

- **[Fly](https://bg3.wiki/wiki/Fly_(class_action)) (Movement Speed (Half cost))**: Fly to a target position

- **[Dismiss Wild Shape](https://bg3.wiki/wiki/Dismiss_Wild_Shape)**: Dismiss your Wild Shape and change back to your original form.

- **[Lunar Mend](https://bg3.wiki/wiki/Lunar_Mend) (Bonus Action + Level 1 Spell Slot)**: Expend [spell slots](https://bg3.wiki/wiki/Spells#Spell_slots) to regain [Hit Points](https://bg3.wiki/wiki/Hit_Points) while wild shaped. You regain 1d8 [Hit Points](https://bg3.wiki/wiki/Hit_points) per spell slot level.

- **[Myrmidon's Immolation](https://bg3.wiki/wiki/Myrmidon%27s_Immolation) (Action)**: Ignite with incandescent, primordial flames that [Hasten](https://bg3.wiki/wiki/Hastened_(Condition)) you.

- **[Scorching Strike](https://bg3.wiki/wiki/Scorching_Strike) (Action)**: Lash out with a blazing strike and possibly [Burn](https://bg3.wiki/wiki/Burning_(Condition)) your target.

- **[Hellish Rebuke](https://bg3.wiki/wiki/Hellish_Rebuke_(passive_feature))**: React to your next attacker with flames that deal 2d10 [Fire](https://bg3.wiki/wiki/Fire).

- **[Ethereal](https://bg3.wiki/wiki/Ethereal)**: Affected entity is incorporeal and can't be [Shoved](https://bg3.wiki/wiki/Shove), [Thrown](https://bg3.wiki/wiki/Throw), or used as an [Improvised Melee Weapon](https://bg3.wiki/wiki/Improvised_Melee_Weapon)

## How to learn

Classes:

- Class level 10: [Circle of the Moon](https://bg3.wiki/wiki/Circle_of_the_Moon)

This spell is a variation of:<br>[Wild Shape](https://bg3.wiki/wiki/Wild_Shape)

## Notes

- This shape consumes 2 Wild Shape charges, and comes equipped with a [Scimitar of Cinder](https://bg3.wiki/wiki/Scimitar_of_Cinder) that adds + 1d6 [Fire](https://bg3.wiki/wiki/Fire) to every attack.
- There is no reason to use the normal main hand attack over [Scorching Strike](https://bg3.wiki/wiki/Scorching_Strike) which deals additional damage and has a chance to [Burn](https://bg3.wiki/wiki/Burning) targets.

## Bugs

- Although `Fire_Myrmidon_Wildshape` character stats specify Dexterity as this form's spellcasting ability, an engine bug prevents character stats from overriding class descriptions – ignoring `SpellCastingAbilityInheritanceType`. Instead, the game uses the [spellcasting modifier](https://bg3.wiki/wiki/Abilities#Save_DCs) of the last spellcasting class added. For multiclassed Druids, this causes the form's spells to scale off the ability score of their newest spellcasting class, not necessarily Dexterity or Wisdom.
