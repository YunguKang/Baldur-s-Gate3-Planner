---
id: branding-smite
title_en: Branding Smite
section: spells/level-2
source_url: https://bg3.wiki/wiki/Branding_Smite
source_revision: 416734
source_lastmod: '2026-11-28T13:23:26Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Spells
- Level 2 Spells
- Evocation spells
- Spells that gain benefits at higher levels
- Actions
- Bonus actions
- Sources of Radiant damage
- Bugs
- Light Emitting
uids:
- Target_Smite_Branding_Container
properties:
  Cost: Action
  Cost on hit: Bonus Action + Level 2 Spell Slot
  'Damage: 2~12': Normal weapon damage + 2d6 Radiant
  Details:
  - Attack Roll
  - 'Range: Normal weapon range'
  - Concentration
---

# Branding Smite

> See also: [Legacy of Avernus: Branding Smite](https://bg3.wiki/wiki/Legacy_of_Avernus:_Branding_Smite)

**Branding Smite** is a [level 2 evocation spell](../spells.md). It causes a spellcaster's weapon to gleam with astral radiance, allowing them to mark targets with light, preventing them from turning [Invisible](../../conditions/invisible.md).

## Description

Your weapon gleams with astral radiance as you strike and possibly mark your targets with light, preventing it from turning [Invisible](../../conditions/invisible.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Cost on hit**: [Bonus Action](../../core-rules/resources.md) + [Level 2 Spell Slot](../spells.md)
- **Damage: 2~12**: Normal weapon damage+ 2d6 [Radiant](../../core-rules/damage-types/radiant.md)
- **Details**
  - [Attack Roll](../../core-rules/attacks.md)
  - Range: Normal weapon range
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

Deals an additional 1d6 [Radiant](../../core-rules/damage-types/radiant.md) damage per level.

## Technical details

UID

`Target_Smite_Branding_Container`

Spell flags

[HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsLinkedSpellContainer](https://bg3.wiki/wiki/IsLinkedSpellContainer_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Variants

- [Branding Smite (Melee)](https://bg3.wiki/wiki/Branding_Smite_(Melee))
- [Branding Smite (Ranged)](https://bg3.wiki/wiki/Branding_Smite_(Ranged))

## Condition: Branding Smite

**[Branding Smite](https://bg3.wiki/wiki/Branding_Smite_(condition))**

Duration: 10 turns

- Cannot turn [Invisible](../../core-rules/conditions.md).

## How to learn

Classes:

- Class level 3: [The Hexblade](../../classes/subclasses/the-hexblade.md)
- Class level 5: [Paladin](../../classes/paladin.md)

## Notes

- See [Smite](../other/smite.md) for additional functionality information.
- This spell, unlike most other Smite spells, works with ranged weaponry.
- [Zariel tieflings](../../races/tiefling.md) get a special version called [Legacy of Avernus: Branding Smite](https://bg3.wiki/wiki/Legacy_of_Avernus:_Branding_Smite) that can only be cast once per [Long Rest](../../core-rules/resting.md), but doesn't consume a spell slot on hit.
- This spell differs from [Branding Smite (Melee)](https://bg3.wiki/wiki/Branding_Smite_(Melee)) in that it has a small 1 m (3 ft) radius in which it can be used to target the ground and still cause damage and apply [Branding Smite](https://bg3.wiki/wiki/Branding_Smite_(condition)) to a single target which may be [Invisible](../../conditions/invisible.md) and thus not directly targetable.

## Bugs

- Branding Smite cast with a [Level 4 Spell Slot](../spells.md) incorrectly lists tooltip damage using the [Level 2 Spell Slot](../spells.md) of the spell.
- The spell container for Branding Smite does not correctly display the current spell slot level for Warlocks.
- This spell lacks a restriction against targeting items, and due to the small radius and its target limit of 1 it is possible to target a creature but have [Branding Smite](https://bg3.wiki/wiki/Branding_Smite_(condition)) applied to an item within the radius.
