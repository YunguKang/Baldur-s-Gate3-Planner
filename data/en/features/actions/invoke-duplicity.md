---
id: invoke-duplicity
title_en: Invoke Duplicity
section: features/actions
source_url: https://bg3.wiki/wiki/Invoke_Duplicity
source_revision: 401921
source_lastmod: '2026-11-28T13:21:31Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Channel Divinity actions
- Bugs
uids:
- Target_InvokeDuplicity
properties:
  Cost: Action + Channel Divinity Charge
  Details:
  - 'Range: 9 m (30 ft)'
  - 'AoE: 3 m (10 ft) Radius'
  - Concentration
---

# Invoke Duplicity

**Invoke Duplicity** is a [Channel Divinity](https://bg3.wiki/wiki/Channel_Divinity_Charge) action available to [Trickery Domain](https://bg3.wiki/wiki/Trickery_Domain) clerics which allows them to summon illusory duplicates of themselves. These illusions distract adjacent enemies giving allies advantage on attacks against them. Enemies may even target the illusions, wasting their actions.

## Description

Distract your enemies with an illusion. Within 3 m (10 ft), [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll) have [Advantage](https://bg3.wiki/wiki/Advantage) for you and your allies.

Both the attacker and the creature must be within 3 m (10 ft) of the illusion.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Channel Divinity Charge](https://bg3.wiki/wiki/Channel_Divinity_Charge)
- **Details**
  - Range: 9 m (30 ft)
  - AoE: 3 m (10 ft) Radius
  - [Concentration](https://bg3.wiki/wiki/Concentration)

Duration: 10 turns

## Technical details

UID

`Target_InvokeDuplicity`

Spell flags

CannotTargetCharacter, CannotTargetItems, [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag))

## How to learn

Classes:

- Class level 2: [Trickery Domain](https://bg3.wiki/wiki/Trickery_Domain)

## Bugs

- The illusion is dispelled when it is targeted by *any* effect, even if it is the target of a friendly [Mass Healing Word](https://bg3.wiki/wiki/Mass_Healing_Word).
- The illusion spawns with copies of the caster's equipment either equipped (out of combat) or in its inventory (in combat) and can be exploited to duplicate equipment.
