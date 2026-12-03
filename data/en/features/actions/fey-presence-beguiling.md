---
id: fey-presence-beguiling
title_en: 'Fey Presence: Beguiling'
section: features/actions
source_url: https://bg3.wiki/wiki/Fey_Presence:_Beguiling
source_revision: 418438
source_lastmod: '2026-11-28T13:27:58Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Wisdom saving throws
- Actions
- Bugs
uids:
- Shout_FeyPresence
properties:
  Cost: Action
  Details:
  - WIS Save (Spell save DC)
  - 'Range: Self'
  - 'AoE: 3 m (10 ft) Radius'
  - 'Targets: All enemies in range'
  - 'Recharge: Short rest'
---

# Fey Presence: Beguiling

**Fey Presence: Beguiling** is an [Archfey](../../classes/subclasses/the-archfey.md) Warlock class action. This ability allows the Warlock to charm enemies at short range.

## Description

[Charm](../../conditions/charmed.md) nearby foes with the feywild's beguiling, seductive magics.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: Self
  - AoE: 3 m (10 ft) Radius
  - Targets: All enemies in range
  - Recharge: [Short rest](../../core-rules/resting.md)

## Technical details

UID

`Shout_FeyPresence`

Spell flags

[IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Condition: Charmed

**[Charmed](../../conditions/charmed.md)**

Duration: 2 turns

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Cannot attack the spellcaster. The spellcaster has [Advantage](../../core-rules/advantage.md) on [Charisma](../../core-rules/abilities/charisma.md) [Checks](../../core-rules/abilities.md) in dialogue.

## How to learn

Classes:

- Class level 1: [The Archfey](../../classes/subclasses/the-archfey.md)

This spell is a variation of:<br>[Fey Presence](fey-presence.md)

## Bugs

- This spell is *not* affected by effects which provide [advantage](../../core-rules/advantage.md) or [disadvantage](../../core-rules/advantage.md) on saving throws against being [Charmed](../../conditions/charmed.md). Instead it is affected by those which provide advantage or disadvantage on saving throws against being [Frightened](../../conditions/frightened.md) (e.g., [Shield of the Undevout](../../equipment/shields/shield-of-the-undevout.md)).
