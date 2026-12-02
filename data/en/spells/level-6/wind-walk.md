---
id: wind-walk
title_en: Wind Walk
section: spells/level-6
source_url: https://bg3.wiki/wiki/Wind_Walk
source_revision: 328438
source_lastmod: '2026-11-28T13:24:24Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells that last until long rest
- Spells
- Level 6 Spells
- Transmutation spells
- Actions
uids:
- Shout_WindWalk
properties:
  Cost: Action + Level 6 Spell Slot
  Details: 'Range: 9 m (30 ft)'
---

# Wind Walk

**Wind Walk** is a [level 6 transmutation spell](../spells.md). It allows spellcasters to transform a group of allies into a cloud of mist. This form offers damage Resistance, Advantage on some Saving Throws, and the ability to Fly.

## Description

Transform yourself and all nearby party members into tiny clouds of mist to avoid attacks.

You become [Resistant](../../core-rules/damage.md) to non-magical damage, gain [Advantage](../../core-rules/advantage.md) on [Constitution](../../core-rules/abilities/constitution.md), [Dexterity](../../core-rules/abilities/dexterity.md), and [Strength](../../core-rules/abilities/strength.md) [Saving Throws](../../core-rules/saving-throws.md), and become [Tiny](https://bg3.wiki/wiki/Creature_Size) in size.

While transformed, you won't be able to attack, cast spells, or talk.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 6 Spell Slot](../spells.md)
- **Details**: Range: 9 m (30 ft)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Shout_WindWalk`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Gaseous Form

**[Gaseous Form](../../conditions/gaseous-form-condition.md)**

Duration: Until [long rest](../../core-rules/resting.md)

- Transformed into a cloud of mist.
- [Resistant](../../core-rules/damage.md) to all non-magical damage.
- Has [Advantage](../../core-rules/advantage.md) on [Constitution](../../core-rules/abilities/constitution.md), [Dexterity](../../core-rules/abilities/dexterity.md), and [Strength](../../core-rules/abilities/strength.md) [Saving Throws](../../core-rules/saving-throws.md).
- Becomes [Tiny](https://bg3.wiki/wiki/Creature_Size) in size.
- Cannot attack, cast spells, or speak.
- The target's Strength and Dexterity scores are set to 10 while in this form.
- Immune to [Bleeding](../../conditions/bleeding.md).

### Creature: Gaseous Form (creature)

| [STR](../../core-rules/abilities/strength.md) **10** | [DEX](../../core-rules/abilities/dexterity.md) **10** | [CON](../../core-rules/abilities/constitution.md) **10** |
|---|---|---|
| Armour Class | Armour Class | 10 |
| Size | Size | Tiny |

- **[Dismiss Gaseous Form](https://bg3.wiki/wiki/Dismiss_Gaseous_Form)**: Dismiss your gaseous shape and turn back into your original form.

- **[Fly](../../features/actions/fly-class-action.md) (Movement Speed (Half cost))**: Fly to a target position

- **[Ethereal](https://bg3.wiki/wiki/Ethereal)**: Affected entity is incorporeal and can't be [Shoved](../../features/actions/shove.md), [Thrown](../../features/actions/throw.md), or used as an [Improvised Melee Weapon](../../features/actions/improvised-melee-weapon.md)

## How to learn

Classes:

- Class level 11: [Druid](../../classes/druid.md)
