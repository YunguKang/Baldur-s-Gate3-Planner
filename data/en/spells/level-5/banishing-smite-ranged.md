---
id: banishing-smite-ranged
title_en: Banishing Smite (Ranged)
section: spells/level-5
source_url: https://bg3.wiki/wiki/Banishing_Smite_(Ranged)
source_revision: 416296
source_lastmod: '2026-11-28T13:25:08Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 5 Spells
- Abjuration spells
- Ranged weapon attacks
- Actions
- Bonus actions
- Sources of Force damage
uids:
- Projectile_Smite_Banishing
properties:
  Cost: Action
  Cost on hit: Bonus Action + Level 5 Spell Slot
  'Damage: 5~50': Normal weapon damage + 5d10 Force
  Details:
  - Ranged Weapon Attack Roll
  - 'Range: Normal weapon range'
  - Concentration
---

# Banishing Smite (Ranged)

> For the melee version of this spell, see [Banishing Smite (Melee)](banishing-smite-melee.md).

**Banishing Smite (Ranged)** is a [level 5 abjuration spell](../spells.md). This spells allows spellcasters to imbue their weapon with power, dealing force damage and possibly [Banishing](../../conditions/banished.md) the target.

## Description

Possibly [Banish](../../conditions/banished.md) your target to another plane of existence.

Targets with 50 [Hit Points](../../core-rules/hit-points.md) or more can't be Banished.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Cost on hit**: [Bonus Action](../../core-rules/resources.md) + [Level 5 Spell Slot](../spells.md)
- **Damage: 5~50**: Normal weapon damage+ 5d10 [Force](../../core-rules/damage-types/force.md)
- **Details**
  - Ranged Weapon [Attack Roll](../../core-rules/attacks.md)
  - Range: Normal weapon range
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Projectile_Smite_Banishing`

Spell flags

[HasHighGroundRangeExtension](../technical/hashighgroundrangeextension-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsConcentration](../technical/isconcentration-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md), [RangeIgnoreVerticalThreshold](../technical/rangeignoreverticalthreshold-spell-flag.md)

## Condition: Banished

**[Banished](../../conditions/banished.md)**

Duration: 2 turns

- Banished from this plane of existence.
- Can't be targeted.
- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md)

## How to learn

This spell is a variation of:<br>[Banishing Smite](banishing-smite.md)

## Notes

- This spell can only be learned by [Bards](../../classes/bard.md) via [Magical Secrets](../../features/other/magical-secrets.md) at level 10 and [Warlocks](../../classes/warlock.md) via [The Hexblade](../../classes/subclasses/the-hexblade.md) subclass at level 9, as Paladins do not get access to level 5 spells until level 17 in D&D 5e.
- There is no [saving throw](../../core-rules/saving-throws.md) for any aspect of this spell.
- If the target is left with 1-49 [Hit Points](../../core-rules/hit-points.md) after the damage from the smite is applied, it is then [Banished](../../conditions/banished.md) for 2 turns.
- See [Smite](../other/smite.md) for additional functionality information.
