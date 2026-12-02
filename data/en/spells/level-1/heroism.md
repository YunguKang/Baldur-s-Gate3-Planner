---
id: heroism
title_en: Heroism
section: spells/level-1
source_url: https://bg3.wiki/wiki/Heroism
source_revision: 376382
source_lastmod: '2026-11-28T13:22:03Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Enchantment spells
- Spells that gain benefits at higher levels
- Actions
- Sources of Temporary HP
uids:
- Target_Heroism
properties:
  Cost: Action + Level 1 Spell Slot
  Details:
  - 'Melee: 1.5 m (5 ft)'
  - Concentration
---

# Heroism

**Heroism** is a [level 1 enchantment spell](../spells.md). It allows spellcasters to instill courage in themselves or an ally; the affected creature cannot be frightened and gains temporary hit points.

## Description

Make yourself or a target immune to [Frightened](../../conditions/frightened.md) and gain 5 [Temporary Hit Points](../../core-rules/hit-points.md) each turn.

Can only have Temporary Hit Points from one source.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 1 Spell Slot](../spells.md)
- **Details**
  - Melee: 1.5 m (5 ft)
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

[Upcasting](../../core-rules/upcasting.md): Affects an additional target for each spell slot level above 1st.

## Technical details

UID

`Target_Heroism`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IgnorePreviouslyPickedEntities](https://bg3.wiki/wiki/IgnorePreviouslyPickedEntities_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Heroism

**[Heroism](https://bg3.wiki/wiki/Heroism_(condition))**

Duration: 10 turns

- Can't be [Frightened](../../conditions/technical/frightened-status-group.md).
- Receive 5 [temporary hit points](../../core-rules/hit-points.md) per turn.

## How to learn

Classes:

- Class level 1: [Bard](../../classes/bard.md)
- Class level 2: [Paladin](../../classes/paladin.md)

Granted by feats: [Magic Initiate: Bard](../../features/passive/magic-initiate-bard.md)

Granted by items:

- [Absolute's Warboard](https://bg3.wiki/wiki/Absolute's_Warboard) (Recharge: [Long rest](../../core-rules/resting.md))
