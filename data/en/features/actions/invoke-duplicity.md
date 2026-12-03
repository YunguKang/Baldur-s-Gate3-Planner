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

**Invoke Duplicity** is a [Channel Divinity](../other/channel-divinity-charge.md) action available to [Trickery Domain](../../classes/subclasses/trickery-domain.md) clerics which allows them to summon illusory duplicates of themselves. These illusions distract adjacent enemies giving allies advantage on attacks against them. Enemies may even target the illusions, wasting their actions.

## Description

Distract your enemies with an illusion. Within 3 m (10 ft), [Attack Rolls](../../core-rules/attacks.md) have [Advantage](../../core-rules/advantage.md) for you and your allies.

Both the attacker and the creature must be within 3 m (10 ft) of the illusion.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Channel Divinity Charge](../other/channel-divinity-charge.md)
- **Details**
  - Range: 9 m (30 ft)
  - AoE: 3 m (10 ft) Radius
  - [Concentration](../../core-rules/concentration.md)

Duration: 10 turns

## Technical details

UID

`Target_InvokeDuplicity`

Spell flags

CannotTargetCharacter, CannotTargetItems, [IsConcentration](../../spells/technical/isconcentration-spell-flag.md)

## How to learn

Classes:

- Class level 2: [Trickery Domain](../../classes/subclasses/trickery-domain.md)

## Bugs

- The illusion is dispelled when it is targeted by *any* effect, even if it is the target of a friendly [Mass Healing Word](../../spells/level-3/mass-healing-word.md).
- The illusion spawns with copies of the caster's equipment either equipped (out of combat) or in its inventory (in combat) and can be exploited to duplicate equipment.
