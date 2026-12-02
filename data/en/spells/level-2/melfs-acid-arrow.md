---
id: melfs-acid-arrow
title_en: Melf's Acid Arrow
section: spells/level-2
source_url: https://bg3.wiki/wiki/Melf's_Acid_Arrow
source_revision: 373507
source_lastmod: '2026-11-28T13:22:03Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Spells
- Level 2 Spells
- Evocation spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Actions
- Sources of Acid damage
uids:
- Projectile_AcidArrow
properties:
  Cost: Action + Level 2 Spell Slot
  'Damage: 6~24': 4d4 Acid + 2d4 Acid (Delayed)
  Details:
  - Attack Roll
  - 'Range: 18 m (60 ft)'
  - 'Creates Area: Acid'
---

# Melf's Acid Arrow

**Melf's Acid Arrow** is a [level 2 evocation spell](../spells.md). It allows spellcasters to shoot a magical arrow that deals Acid damage to a target on impact and at the end of its next turn.

## Description

Shoot a green arrow that bursts in a spray of acid. Deals 4d4 [Acid](../../core-rules/damage-types/acid.md) damage immediately and 2d4 [Acid](../../core-rules/damage-types/acid.md) damage at the end of the target's next turn.

If the spell misses, the target still takes half the initial damage, but no damage at the end of its next turn.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 2 Spell Slot](../spells.md)
- **Damage: 6~24**: 4d4 [Acid](../../core-rules/damage-types/acid.md)+ 2d4 [Acid](../../core-rules/damage-types/acid.md) (Delayed)
- **Details**
  - [Attack Roll](../../core-rules/attacks.md)
  - Range: 18 m (60 ft)
  - Creates Area: Acid

## At higher levels

[Upcasting](../../core-rules/upcasting.md): Casting this spell at a higher level deals an extra 2d4 [Acid](../../core-rules/damage-types/acid.md) damage (1d4 [Acid](../../core-rules/damage-types/acid.md) on impact and at the end of target's turn) for each spell slot level above 2nd.

## Technical details

UID

`Projectile_AcidArrow`

Spell flags

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## Condition: Melf's Acid Arrow

**[Melf's Acid Arrow](https://bg3.wiki/wiki/Melf's_Acid_Arrow_(condition))**

Duration: 1 turn

- Affected entity takes 2d4 [Acid](../../core-rules/damage-types/acid.md) damage at the end of their turn.

## Area: Acid

**[Acid](../../core-rules/surfaces/acid-surface.md)**AoE: 2 m (7 ft) Radius Reduces [Armour Class](../../core-rules/armour-class.md) by 2. Type: [Surface](../../core-rules/areas.md) Condition: Acid **[Acid](../../conditions/acid-condition.md)**Duration: Whilst on surface • Reduces [Armour Class](../../core-rules/armour-class.md) by 2.

## How to learn

Classes:

- Class level 3: [Wizard](../../classes/wizard.md) and [Circle of the Land](../../classes/subclasses/circle-of-the-land.md) (Swamp)
- Class level 7: [Eldritch Knight](../../classes/subclasses/eldritch-knight.md)
- Class level 8: [Arcane Trickster](../../classes/subclasses/arcane-trickster.md)

Granted by items:

- [Markoheshkir](../../equipment/weapons/markoheshkir.md) (Recharge: [Short rest](../../core-rules/resting.md))
- [Melf's First Staff](../../equipment/weapons/melfs-first-staff.md) (Recharge: [Long rest](../../core-rules/resting.md))

Other ways to learn:

- [Wizards](../../classes/wizard.md) with a [Level 2 Spell Slot](../spells.md) can [transcribe](../../core-rules/transcribing-scrolls.md) a [Scroll of Melf's Acid Arrow](https://bg3.wiki/wiki/Scroll_of_Melf's_Acid_Arrow) to their spellbooks.

## Notes

The incantation for Melf's Acid Arrow is **Dissolvē**, the Latin command *"Dissolve!"*
