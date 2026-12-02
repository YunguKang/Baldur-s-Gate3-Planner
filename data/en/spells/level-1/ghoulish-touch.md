---
id: ghoulish-touch
title_en: Ghoulish Touch
section: spells/level-1
source_url: https://bg3.wiki/wiki/Ghoulish_Touch
source_revision: 344229
source_lastmod: '2026-11-28T13:27:13Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Spells
- Level 1 Spells
- Necromancy spells
- Actions
- Sources of Necrotic damage
- Bugs
uids:
- Target_MAG_Myrkulites_GhoulTouch
properties:
  Cost: Action
  'Damage: 2~12': 2d6 Necrotic
  Details:
  - Attack Roll
  - 'Melee: 1.5 m (5 ft)'
  - 'Recharge: Long rest'
---

# Ghoulish Touch

**Ghoulish Touch** is a [level 1 necromancy spell](https://bg3.wiki/wiki/Spells). This spell is only found granted by [Ring of Exalted Marrow](https://bg3.wiki/wiki/Ring_of_Exalted_Marrow). It allows the user to attack a target and possibly [Paralyse](https://bg3.wiki/wiki/Paralysed) them.

## Description

Lash out with deadly claws and possibly [Paralyse](https://bg3.wiki/wiki/Paralysed) the target.

Elves and undead cannot be Paralysed by this attack.*[See: Bugs]*

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 2~12**: 2d6 [Necrotic](https://bg3.wiki/wiki/Necrotic)
- **Details**
  - [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - Melee: 1.5 m (5 ft)
  - Recharge: [Long rest](https://bg3.wiki/wiki/Long_rest)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_MAG_Myrkulites_GhoulTouch`

Spell flags

[IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Paralysed

**[Paralysed](https://bg3.wiki/wiki/Paralysed)**

Duration: 2 turns

[CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 13)

- Affected entity can't move or take [Actions](https://bg3.wiki/wiki/Resources#Action), [Bonus Actions](https://bg3.wiki/wiki/Resources#Bonus_Action), or [Reactions](https://bg3.wiki/wiki/Resources#Reaction).
- Attacks against the entity are always [critical hits](https://bg3.wiki/wiki/Critical_hit) if the attacker is within 3 m (10 ft).
- Attack rolls against the entity have [Advantage](https://bg3.wiki/wiki/Advantage).
- Affected entity automatically fails all [Strength](https://bg3.wiki/wiki/Strength) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).

## How to learn

Granted by items:

- [Ring of Exalted Marrow](https://bg3.wiki/wiki/Ring_of_Exalted_Marrow) (Recharge: [Long rest](https://bg3.wiki/wiki/Long_rest))

## Bugs

- Contrary to the tooltip, elves and undead can be paralysed.
