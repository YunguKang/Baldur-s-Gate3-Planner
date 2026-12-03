---
id: lethal-leech
title_en: Lethal Leech
section: features/actions
source_url: https://bg3.wiki/wiki/Lethal_Leech
source_revision: 291508
source_lastmod: '2026-11-28T13:26:17Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Class actions
- Dexterity saving throws
- Actions
- Sources of Piercing damage
uids:
- Target_SurgeryAttack_Leech_Surgeon
properties:
  Cost: Action
  'Damage: 8~64 + modifiers': 8d8 + Dexterity modifier Piercing
  Details:
  - 'DEX Save (DC 18) (On Save: Target still takes half damage.)'
  - 'Range: 2.5 m (8 ft)'
---

# Lethal Leech

**Lethal Leech** is one of [Malus Thorm](../../creatures/malus-thorm.md)'s class actions that allows him to draw blood from his target with his artificial leech, dealing piercing damage and potentially causing [Bleeding](../../conditions/bleeding.md). Malus must have his [assistant](https://bg3.wiki/wiki/Sister_Geanne) hand him the tool first.

## Description

Suckle a foe with hundreds of piercing teeth, making them [Bleed](../../conditions/bleeding.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 8~64 + modifiers**: 8d8 + [Dexterity modifier](../../core-rules/abilities/dexterity.md) [Piercing](../../core-rules/damage-types/piercing.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 18) (On Save: Target still takes half damage.)
  - Range: 2.5 m (8 ft)

## Technical details

UID

`Target_SurgeryAttack_Leech_Surgeon`

Spell flags

[IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Bleeding

**[Bleeding](../../conditions/bleeding.md)**

Duration: 2 turns

- Takes 2 [Slashing](../../core-rules/damage-types/slashing.md)[DRS](../../core-rules/damage-mechanics.md) damage at the start of each turn and has [Disadvantage](../../core-rules/advantage.md) on [Constitution](../../core-rules/abilities/constitution.md) [Saving Throws](../../core-rules/saving-throws.md).
- Removed by healing.

## How to learn

Granted by spells:

- [Hand Me My Leech](hand-me-my-leech.md)

Used by creatures: [Malus Thorm](../../creatures/malus-thorm.md)
