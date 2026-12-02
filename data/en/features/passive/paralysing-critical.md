---
id: paralysing-critical
title_en: Paralysing Critical
section: features/passive
source_url: https://bg3.wiki/wiki/Paralysing_Critical
source_revision: 432944
source_lastmod: '2026-11-28T13:25:11Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions defined in other pages
- Passive item features
- Passive features
uids:
- MAG_TWN_Surgeon_ParalyzingCritical_Passive
- Interrupt_MAG_ParalyzingCritical
properties:
  _: 'Recharge: Long rest'
---

# Paralysing Critical

**Paralysing Critical** is a passive feature/reaction granted by the [Surgeon's Subjugation Amulet](https://bg3.wiki/wiki/Surgeon%27s_Subjugation_Amulet) that allows the wearer to paralyse a humanoid after landing a critical hit.

## Description

Once per [Long Rest](https://bg3.wiki/wiki/Long_Rest), when scoring a [Critical Hit](https://bg3.wiki/wiki/Critical_Hit) on a [humanoid](https://bg3.wiki/wiki/List_of_Creature_Types#Humanoid), the wearer can [Paralyse](https://bg3.wiki/wiki/Paralysed) the target for 2 turns.

## Properties

- **Details**

- Recharge: [Long rest](https://bg3.wiki/wiki/Long_rest)

## Technical details

UID

`MAG_TWN_Surgeon_ParalyzingCritical_Passive`

Property flags: OncePerLongRest

Stats functor context: `OnCreate;OnLongRest`

## Reaction: Paralysing Critical

Paralysing Critical

Once per [Long Rest](https://bg3.wiki/wiki/Long_Rest), when scoring a [Critical Hit](https://bg3.wiki/wiki/Critical_Hit) on a humanoid, you can [Paralyse](https://bg3.wiki/wiki/Paralysed) the target for 2 turns.

- Targets: Enemy
- Recharge: [Long rest](https://bg3.wiki/wiki/Long_rest)
- Ask
- UID `Interrupt_MAG_ParalyzingCritical`

## Condition: Paralysed

**[Paralysed](https://bg3.wiki/wiki/Paralysed)**

Duration: 2 turns

- Affected entity can't move or take [Actions](https://bg3.wiki/wiki/Resources#Action), [Bonus Actions](https://bg3.wiki/wiki/Resources#Bonus_Action), or [Reactions](https://bg3.wiki/wiki/Resources#Reaction).
- Attacks against the entity are always [critical hits](https://bg3.wiki/wiki/Critical_hit) if the attacker is within 3 m (10 ft).
- Attack rolls against the entity have [Advantage](https://bg3.wiki/wiki/Advantage).
- Affected entity automatically fails all [Strength](https://bg3.wiki/wiki/Strength) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).

## How to learn

Granted by the equipment:

- [Surgeon's Subjugation Amulet](https://bg3.wiki/wiki/Surgeon%27s_Subjugation_Amulet)
