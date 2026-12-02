---
id: selunes-dream
title_en: Selûne's Dream
section: spells/level-0
source_url: https://bg3.wiki/wiki/Selûne's_Dream
source_revision: 382808
source_lastmod: '2026-11-28T13:25:02Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Cantrips
- Evocation spells
- Constitution saving throws
- Actions
- Sources of healing
uids:
- Target_GOB_CureWounds_SeluneAmulet
properties:
  Cost: Action
  'Healing: 1~8': 1d8 Healing
  Details:
  - CON Save (DC 10)
  - 'Melee: 1.5 m (5 ft)'
  - 'Recharge: Long rest'
---

# Selûne's Dream

**Selûne's Dream** is a [cantrip (Evocation)](../spells.md). It heals an ally, but may also put them to sleep. **Selûne's Dream** is in game only as a once per [Long Rest](../../core-rules/resting.md) action granted by the [Amulet of Selûne's Chosen](../../equipment/amulets/amulet-of-selunes-chosen.md).

## Description

An ally you touch regains 1d8 [Hit Points](../../core-rules/hit-points.md), but possibly falls [asleep](../../conditions/sleeping.md).

No effect on undead and constructs.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Healing: 1~8**: 1d8 [Healing](../../core-rules/healing.md)
- **Details**
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 10)
  - Melee: 1.5 m (5 ft)
  - Recharge: [Long rest](../../core-rules/resting.md)

## Technical details

UID

`Target_GOB_CureWounds_SeluneAmulet`

Spell flags

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Sleeping

**[Sleeping](../../conditions/sleeping.md)**

Duration: 2 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 10)

- A sleeping creature cannot move or act.
- Moreover, the creature automatically fails [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- [Attack Rolls](../../core-rules/attacks.md) against it have [Advantage](../../core-rules/advantage.md), and any attack that hits the creature is a [critical hit](../../core-rules/critical-hit.md) if the attacker is within 1.5 m (5 ft) of the creature.
- Removed by taking damage, becoming [Wet](../../conditions/wet.md), receiving [Help](../../features/actions/help.md) or being [Shoved](../../features/actions/shove.md).

## How to learn

Granted by items:

- [Amulet of Selûne's Chosen](../../equipment/amulets/amulet-of-selunes-chosen.md)
