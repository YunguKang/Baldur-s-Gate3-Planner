---
id: umbral-ally
title_en: Umbral Ally
section: spells/level-3
source_url: https://bg3.wiki/wiki/Umbral_Ally
source_revision: 355862
source_lastmod: '2026-11-28T13:28:52Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Bonus actions
- Summoning actions
uids:
- Target_CreateShadow_Wraith
properties:
  Cost: Bonus Action
  Details:
  - 'Range: 3 m (10 ft)'
  - 'Targets: Small or Medium corpse'
---

# Umbral Ally

**Umbral Ally** is a [level 3 spell](../spells.md). This spell allows a [Wraith](../../creatures/wraith-creature.md) to summon a [Shadow](../../races/shadow.md). It cannot be learned by party members.

## Description

Transform a nearby corpse into a shadow that fights by your side.

The target must be a Medium or Small corpse.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Details**
  - Range: 3 m (10 ft)
  - Targets: Small or Medium corpse

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_CreateShadow_Wraith`

Spell flags

[HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsEnemySpell](../technical/isenemyspell-spell-flag.md)

## Creature: Shadow

| [STR](../../core-rules/abilities/strength.md) **6** (-2) | [DEX](../../core-rules/abilities/dexterity.md) **16** (+3) | [CON](../../core-rules/abilities/constitution.md) **13** (+1) | [INT](../../core-rules/abilities/intelligence.md) **6** (-2) | [WIS](../../core-rules/abilities/wisdom.md) **10** | [CHA](../../core-rules/abilities/charisma.md) **8** (-1) |
|---|---|---|---|---|---|
| Hit Points | Hit Points | Hit Points | 24 | 24 | 24 |
| Armour Class | Armour Class | Armour Class | 13 | 13 | 13 |
| Movement Speed | Movement Speed | Movement Speed | 10 m (33 ft) | 10 m (33 ft) | 10 m (33 ft) |

- **[Dark Currents](../../features/actions/dark-currents.md) (Movement Speed)**: Dissolve into the ground and emerge from the shadows at a different location. (Recharge: Per turn.)

- **[Necrotic Claws](../../features/actions/necrotic-claws-shadow.md) (Action)**: Lash out with cursed claws.

- **[Strength Drain](../../features/actions/strength-drain.md) (Action)**: Claw a foe's heart and possibly leech its [Strength](../../core-rules/abilities/strength.md) by 3. The target dies if its Strength is reduced to 0.

## How to learn

Used by creatures: [Wraith](../../races/wraith.md)
