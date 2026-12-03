---
id: rolans-magic-missile
title_en: Rolan's Magic Missile
section: spells/level-1
source_url: https://bg3.wiki/wiki/Rolan's_Magic_Missile
source_revision: 422461
source_lastmod: '2026-11-28T13:28:06Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Evocation spells
- Actions
- Sources of Force damage
uids:
- Projectile_LOW_Rolan_MagicMissile
properties:
  Cost: Action + Level 3 Spell Slot
  'Damage: 10~25': 5d4 + 5 Force
  Details: 'Range: 18 m (60 ft)'
---

# Rolan's Magic Missile

> See also: [Magic Missile](magic-missile.md)

**Rolan's Magic Missile** is a [level 1 evocation spell](../spells.md). This spell is a variant of the [Magic Missile](magic-missile.md) spell, unique to [Rolan](../../creatures/rolan.md). It cannot be learned by party members.

## Description

Hurl a concentrated dart of magical force that can [Daze](../../conditions/dazed.md) the target.

This spell never misses.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 3 Spell Slot](../spells.md)
- **Damage: 10~25**: 5d4 + 5 [Force](../../core-rules/damage-types/force.md)
- **Details**: Range: 18 m (60 ft)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Projectile_LOW_Rolan_MagicMissile`

Spell flags

[HasHighGroundRangeExtension](../technical/hashighgroundrangeextension-spell-flag.md), [HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md), [RangeIgnoreVerticalThreshold](../technical/rangeignoreverticalthreshold-spell-flag.md)

## Condition: Dazed

**[Dazed](../../conditions/dazed.md)**

Duration: 3 turns

- Has [Disadvantage](../../core-rules/advantage.md) on [Wisdom](../../core-rules/abilities/wisdom.md) [Saving Throws](../../core-rules/saving-throws.md), can't take [Reactions](../../core-rules/resources.md), and loses the [Dexterity](../../core-rules/abilities/dexterity.md) bonus to their [Armour Class](../../core-rules/armour-class.md).
- Removed if an ally [Helps](../../features/actions/help.md) this creature.

## How to learn

Used by creatures: [Rolan](../../creatures/rolan.md)

## Notes

- This spell cannot be learned by a playable character. It is only available to [Rolan](../../creatures/rolan.md).
