---
id: conjure-woodland-being
title_en: Conjure Woodland Being
section: spells/level-4
source_url: https://bg3.wiki/wiki/Conjure_Woodland_Being
source_revision: 328316
source_lastmod: '2026-11-28T13:24:24Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells that last until long rest
- Spells
- Level 4 Spells
- Conjuration spells
- Actions
- Summoning actions
- Sources of Bludgeoning damage
- Sources of Piercing damage
uids:
- Target_ConjureWoodlandBeings
properties:
  Cost: Action + Level 4 Spell Slot
  Details: 'Range: 18 m (60 ft)'
---

# Conjure Woodland Being

**Conjure Woodland Being** is a [level 4 conjuration spell](../spells.md). It summons a [Dryad](https://bg3.wiki/wiki/Dryad_(Conjure_Woodland_Being)) to fight alongside the caster.

## Description

Conjure a [dryad](../../creatures/dryad.md) to fight alongside you. She can use [Nature's Step](https://bg3.wiki/wiki/Nature's_Step), [Entangle](../level-1/entangle.md) enemies, and [Summon](https://bg3.wiki/wiki/Fallen_Lover) a wood woad.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 4 Spell Slot](../spells.md)
- **Details**: Range: 18 m (60 ft)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_ConjureWoodlandBeings`

Spell flags

CannotTargetCharacter, CannotTargetItems, [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Creature: Dryad (Conjure Woodland Being)

| [STR](../../core-rules/abilities/strength.md) **10** | [DEX](../../core-rules/abilities/dexterity.md) **14** (+2) | [CON](../../core-rules/abilities/constitution.md) **11** | [INT](../../core-rules/abilities/intelligence.md) **14** (+2) | [WIS](../../core-rules/abilities/wisdom.md) **15** (+2) | [CHA](../../core-rules/abilities/charisma.md) **18** (+4) |
|---|---|---|---|---|---|
| Duration | Duration | Duration | Until [long rest](../../core-rules/resting.md) | Until [long rest](../../core-rules/resting.md) | Until [long rest](../../core-rules/resting.md) |
| Hit Points | Hit Points | Hit Points | 22 | 22 | 22 |
| Armour Class | Armour Class | Armour Class | 13 | 13 | 13 |

- **[Strengthened Shillelagh](https://bg3.wiki/wiki/Strengthened_Shillelagh) (Bonus Action)**: Your [staff](../../equipment/weapons/quarterstaff.md) or [club](../../equipment/weapons/club.md) becomes magical: it deals 4d8[Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage, and uses your [Spellcasting Ability](../../core-rules/abilities.md) for [Attack rolls](../../core-rules/attacks.md).

- **[Entangle](https://bg3.wiki/wiki/Entangle_(Dryad)) (Action)**: Create a vine surface, slowing down creatures, possibly [Entangling](https://bg3.wiki/wiki/Entangled_(Condition)) them.

- **[Fallen Lover](https://bg3.wiki/wiki/Fallen_Lover) (Action)**: Summon a [Wood Woad](../../creatures/wood-woad.md) bound to your tree to fight alongside you. (Recharge: [Short rest](../../core-rules/resting.md).)

- **[Spike Growth](../level-2/spike-growth.md) (Action)**: Shape a piece of ground into hard spikes. A creature walking on the spikes takes 2d4 [Piercing](../../core-rules/damage-types/piercing.md) damage for every 1.5 m (5 ft) it moves. The spikes are [Difficult Terrain](../../conditions/difficult-terrain.md), halving a creature's [Movement Speed](../../core-rules/resources.md).

## How to learn

Classes:

- Class level 7: [Druid](../../classes/druid.md)

## Notes

- A [Wood Woad](../../creatures/wood-woad.md) summoned by the Dryad remains intact and under player control if the Dryad is killed.
- Each caster can only have one active instance of this spell, and each Dryad can only have one actively summoned [Wood Woad](../../creatures/wood-woad.md); casting it again despawns the previous one.
