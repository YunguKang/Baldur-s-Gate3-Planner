---
id: banishing-smite
title_en: Banishing Smite
section: spells/level-5
source_url: https://bg3.wiki/wiki/Banishing_Smite
source_revision: 404547
source_lastmod: '2026-11-28T13:25:08Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Spells
- Level 5 Spells
- Abjuration spells
- Actions
- Bonus actions
- Sources of Force damage
- Bugs
uids:
- Projectile_Smite_Banishing_Container
properties:
  Cost: Action
  Cost on hit: Bonus Action + Level 5 Spell Slot
  'Damage: 5~50': Normal weapon damage + 5d10 Force
  Details:
  - Attack Roll
  - 'Range: Normal weapon range'
  - Concentration
---

# Banishing Smite

**Banishing Smite** is a [level 5 abjuration spell](../spells.md). It allows spellcasters to imbue their weapon with power, dealing force damage and possibly [Banishing](../../conditions/banished.md) the target.

## Description

Possibly [Banish](../../conditions/banished.md) your target to another plane of existence.

Targets with 50 [Hit Points](../../core-rules/hit-points.md) or more can't be Banished.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Cost on hit**: [Bonus Action](../../core-rules/resources.md) + [Level 5 Spell Slot](../spells.md)
- **Damage: 5~50**: Normal weapon damage+ 5d10 [Force](../../core-rules/damage-types/force.md)
- **Details**
  - [Attack Roll](../../core-rules/attacks.md)
  - Range: Normal weapon range
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Projectile_Smite_Banishing_Container`

## Variants

- [Banishing Smite (Melee)](https://bg3.wiki/wiki/Banishing_Smite_(Melee))
- [Banishing Smite (Ranged)](https://bg3.wiki/wiki/Banishing_Smite_(Ranged))

## Condition: Banished

**[Banished](../../conditions/banished.md)**

Duration: 2 turns

- Banished from this plane of existence.
- Can't be targeted.
- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md)

## How to learn

Classes:

- Class level 9: [The Hexblade](../../classes/subclasses/the-hexblade.md)
- Class level 10: [Bard](../../classes/bard.md) (via [Magical Secrets](../../features/other/magical-secrets.md))

## Notes

- There is no [saving throw](../../core-rules/saving-throws.md) for any aspect of this spell.
- If the target is left with 1–49 [hit points](../../core-rules/hit-points.md) after taking damage from Banishing Smite, it is [Banished](../../conditions/banished.md) for 2 turns.
- This spell can only be learned by [Hexblade](../../classes/subclasses/the-hexblade.md) [warlocks](../../classes/warlock.md) or [bards](../../classes/bard.md) (via [Magical Secrets](../../features/other/magical-secrets.md)) despite being a [paladin spell](https://bg3.wiki/wiki/Paladin_spells) in D&D 5e, as [paladins](../../classes/paladin.md) do not get access to level 5 spells until 17th level in D&D 5e.
- See the [smite](../other/smite.md) page for additional information on smites.

## Bugs

- Although there is no benefit from doing so, upcasting Banishing Smite (Ranged) to level 6 incorrectly spends a level 5 spell slot.
