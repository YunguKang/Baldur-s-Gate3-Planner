---
id: mystic-carrions-vile-curse
title_en: Mystic Carrion's Vile Curse
section: spells/level-6
source_url: https://bg3.wiki/wiki/Mystic_Carrion's_Vile_Curse
source_revision: 280121
source_lastmod: '2026-11-28T13:28:21Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 6 Spells
- Necromancy spells
- Wisdom saving throws
- Actions
- Sources of Necrotic damage
uids:
- Target_LOW_FatherCarrion_GreaterCurse
properties:
  Cost: Action
  'Damage: 2~20': 2d10 Necrotic (Conditional)
  Details:
  - WIS Save
  - 'Range: 18 m (60 ft)'
---

# Mystic Carrion's Vile Curse

**Mystic Carrion's Vile Curse** is a [level 6 necromancy spell](../spells.md). This spell allows the user to curse a foe. It cannot be learned by party members.

## Description

Bestow [Mystic Carrion's Poisoned Curse](../../conditions/mystic-carrions-poisoned-curse.md) on a foe.

The curse will worsen over time unless the target can succeed a [Saving Throw](../../core-rules/saving-throws.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 2~20**: 2d10 [Necrotic](../../core-rules/damage-types/necrotic.md) (Conditional)
- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md)
  - Range: 18 m (60 ft)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_LOW_FatherCarrion_GreaterCurse`

Spell flags

[HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## Condition: Mystic Carrion's Poisoned Curse

**[Mystic Carrion's Poisoned Curse](../../conditions/mystic-carrions-poisoned-curse.md)**

Duration: 3 turns

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Affected entity has been cursed by Mystic Carrion. It is [Poisoned](../../conditions/poisoned.md).
- It must succeed a Constitution [Saving Throw](../../core-rules/saving-throws.md) at the end of its turn or become afflicted by [Mystic Carrion's Blinding Curse](../../conditions/mystic-carrions-blinding-curse-condition.md) and receive 2d10 [Necrotic](../../core-rules/damage-types/necrotic.md) damage.

## How to learn

Used by creatures: [Mystic Carrion](../../creatures/mystic-carrion.md)
