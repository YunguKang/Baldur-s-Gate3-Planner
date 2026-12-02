---
id: exposing-bite
title_en: Exposing Bite
section: features/actions
source_url: https://bg3.wiki/wiki/Exposing_Bite
source_revision: 335567
source_lastmod: '2026-11-28T13:21:56Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Melee unarmed attacks
- Actions
- Sources of Piercing damage
- Bugs
uids:
- Target_Bite_Wolf_Dire_Wildshape
properties:
  Cost: Action
  'Damage: 1~4 + modifiers': 1d4 + Strength modifier Piercing
  Details:
  - Melee Unarmed Attack Roll
  - 'Melee: 1.5 m (5 ft)'
  - 'Recharge: Short rest'
---

# Exposing Bite

**Exposing Bite** is a special attack used by some [dire wolves](https://bg3.wiki/wiki/Dire_Wolf), including in [Wild Shape: Wolf](https://bg3.wiki/wiki/Wild_Shape:_Wolf) form. It deals less damage but guarantees that the next melee attack against the target is a [critical hit](https://bg3.wiki/wiki/Critical_hit).

## Description

Nip at a target and distract it. If your attack hits, the next attack against the target from within 2 m (7 ft) will be a [Critical Hit](https://bg3.wiki/wiki/Critical_Hit).

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 1~4 + modifiers**: 1d4 + [Strength modifier](https://bg3.wiki/wiki/Strength#Strength_modifier_chart) [Piercing](https://bg3.wiki/wiki/Piercing)
- **Details**
  - Melee Unarmed [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - Melee: 1.5 m (5 ft)
  - Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest)

## At higher levels

- At level 4, this attack deals an additional 1d6 [Piercing](https://bg3.wiki/wiki/Piercing) damage.
- At level 8, this additional damage becomes 1d8 [Piercing](https://bg3.wiki/wiki/Piercing).
- At level 12, this additional damage becomes 1d10 [Piercing](https://bg3.wiki/wiki/Piercing).

## Technical details

UID

`Target_Bite_Wolf_Dire_Wildshape`

Spell flags

[IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Condition: Exposing Bite

**[Exposing Bite](https://bg3.wiki/wiki/Exposing_Bite_(condition))**

Duration: 2 turns

- Creature is distracted. The next attack against the creature from within 2 m (7 ft) is guaranteed to be a critical hit.

## How to learn

Used by creatures: [D'hak](https://bg3.wiki/wiki/D%27hak), [Ur'uth](https://bg3.wiki/wiki/Ur%27uth), and [Wild Shape: Wolf](https://bg3.wiki/wiki/Wild_Shape:_Wolf)

## Bugs

- This condition is removed after any attack roll against the affected creature within 3 m (10 ft), but the critical hit only applies if it is made within 2 m (7 ft). This means the effect is wasted when attacking an affected creature with an [extra reach](https://bg3.wiki/wiki/Extra_reach) weapon from maximum range.
