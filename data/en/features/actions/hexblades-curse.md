---
id: hexblades-curse
title_en: Hexblade's Curse
section: features/actions
source_url: https://bg3.wiki/wiki/Hexblade's_Curse
source_revision: 429840
source_lastmod: '2026-11-28T13:28:47Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
- Bugs
- Patch 8 content
uids:
- Target_HexbladesCurse
properties:
  Cost: Bonus Action
  Healing: Warlock level + Charisma modifier Healing
  Details:
  - 'Range: 18 m (60 ft)'
  - 'Recharge: Short rest'
---

# Hexblade's Curse

**Hexblade's Curse** is a class action available to [The Hexblade](https://bg3.wiki/wiki/The_Hexblade) warlocks that allows them to curse targets.

## Description

Curse a target. Your damage rolls against the target gain a bonus equal to your [Proficiency bonus](https://bg3.wiki/wiki/Proficiency_bonus). The number you need to roll a [Critical Hit](https://bg3.wiki/wiki/Critical_Hit) while attacking the target is also reduced by 1.

If the target dies, you regain Warlock level + Charisma modifier [hit points](https://bg3.wiki/wiki/Hit_points).

## Properties

- **Cost**: [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action)
- **Healing**: Warlock level + [Charisma modifier](https://bg3.wiki/wiki/Charisma#Charisma_modifier_chart) [Healing](https://bg3.wiki/wiki/Healing)
- **Details**
  - Range: 18 m (60 ft)
  - Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest)

## Technical details

UID

`Target_HexbladesCurse`

Spell flags

[IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag))

## Condition: Hexblade's Curse

**[Hexblade's Curse](https://bg3.wiki/wiki/Hexblade%27s_Curse_(condition))**

Duration: 10 turns

- Cursed by a Hexblade warlock. The warlock who cursed this entity adds their [proficiency bonus](https://bg3.wiki/wiki/Proficiency_bonus) to damage rolls against them. The number they need to [roll](https://bg3.wiki/wiki/Attack_roll) a [Critical Hit](https://bg3.wiki/wiki/Critical_Hit) while attacking this entity is also reduced by 1.

## How to learn

Classes:

- Class level 1: [The Hexblade](https://bg3.wiki/wiki/The_Hexblade)

## Bugs

- A level 1 Warlock with 8 Charisma (-1 Charisma Modifier) will heal for 0 hit points upon target creature death. If the Warlock is [Downed](https://bg3.wiki/wiki/Downed) when the healing occurs they will be "revived" with 0 hit points.
