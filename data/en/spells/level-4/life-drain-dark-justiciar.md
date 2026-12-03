---
id: life-drain-dark-justiciar
title_en: Life Drain (Dark Justiciar)
section: spells/level-4
source_url: https://bg3.wiki/wiki/Life_Drain_(Dark_Justiciar)
source_revision: 430870
source_lastmod: '2026-11-28T13:28:53Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 4 Spells
- Necromancy spells
- Constitution saving throws
- Actions
- Sources of Necrotic damage
- Bugs
uids:
- Target_SHA_Justiciar_LifeDrain
properties:
  Cost: Action
  'Damage: 2~16': 2d8 Necrotic
  Details:
  - 'CON Save (DC 14) (On Save: Target takes half damage but isn''t Life Drained)'
  - 'Melee: 1.5 m (5 ft)'
  - 'Recharge: Per turn'
---

# Life Drain (Dark Justiciar)

> This article is about the Life Drain spell used by [Dark Justiciars](https://bg3.wiki/wiki/Dark_Justiciar). For the action used by [Wraiths](https://bg3.wiki/wiki/Wraith), see [Life Drain](https://bg3.wiki/wiki/Life_Drain).

**Life Drain** is a [level 4 necromancy spell](https://bg3.wiki/wiki/Spells). It cannot be learned by party members.

## Description

Deals 2d8 [Necrotic](https://bg3.wiki/wiki/Necrotic) damage and reduces maximum hit points by 5. The target dies if their maximum hit points is zero.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 2~16**: 2d8 [Necrotic](https://bg3.wiki/wiki/Necrotic)
- **Details**
  - [CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 14) (On Save: Target takes half damage but isn't Life Drained)
  - Melee: 1.5 m (5 ft)
  - Recharge: Per turn

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_SHA_Justiciar_LifeDrain`

Spell flags

[IsEnemySpell](https://bg3.wiki/wiki/IsEnemySpell_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Life Drain

**[Life Drain](https://bg3.wiki/wiki/Life_Drain_(condition))**

Duration: 4 turns

- Hit point maximum reduced by 2d8. Creature will die if its hit point maximum is reduced to 0.

## How to learn

Used by creatures: [Justiciar Crusader](https://bg3.wiki/wiki/Justiciar_Crusader), [Justiciar Crusader Nightmist](https://bg3.wiki/wiki/Justiciar_Crusader_Nightmist), and [Justiciar Crusader Owltalon](https://bg3.wiki/wiki/Justiciar_Crusader_Owltalon)

## Bugs

- On a successful save, the spell deals 1d8 damage, instead of dealing half of 2d8 damage like most other spells.
