---
id: tadpole-charm
title_en: Tadpole Charm
section: features/illithid-powers
source_url: https://bg3.wiki/wiki/Tadpole_Charm
source_revision: 449355
source_lastmod: '2026-11-28T13:25:08Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Wisdom saving throws
- Reactions
- Illithid Powers
uids:
- Target_TAD_Charm
properties:
  Cost: Reaction
  Details:
  - WIS Save (Spell save DC)
  - 'Range: 9 m (30 ft)'
---

# Tadpole Charm

> See also: [Instinctive Charm](../passive/instinctive-charm.md)

**Tadpole Charm** is an [Illithid Power](https://bg3.wiki/wiki/Illithid_Power) class action triggered as a reaction. This feature allows a character to [Charm](../../conditions/charmed.md) an attacker.

## Description

Channel the dark allure of the tadpole to [Charm](../../conditions/charmed.md) an enemy that attacks you, preventing them from attacking you until their next turn.

## Properties

- **Cost**: [Reaction](../../core-rules/resources.md)
- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: 9 m (30 ft)

## Technical details

UID

`Target_TAD_Charm`

Spell flags

DisableBlood, [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Condition: Charmed

**[Charmed](../../conditions/charmed.md)**

Duration: 1 turn

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Cannot attack the spellcaster. The spellcaster has [Advantage](../../core-rules/advantage.md) on [Charisma](../../core-rules/abilities/charisma.md) [Checks](../../core-rules/abilities.md) in dialogue.

## How to learn

Used by creatures: [Illithid](../../races/mind-flayer.md), [Full-Illithid](https://bg3.wiki/wiki/Full-Illithid), and [Minthara](../../creatures/minthara.md)

Other ways to learn:

- Unlock with a [Mind Flayer Parasite Specimen](../../items/consumables/mind-flayer-parasite-specimen.md) after obtaining the following [illithid power](illithid-powers.md):
  - [Favourable Beginnings](favourable-beginnings.md)
- Obtained automatically after becoming a Full-Illithid

## Notes

- As a general rule, creatures have [Advantage](../../core-rules/advantage.md) on saving throws versus charm effects from enemies they are in active combat with. As a result, the saving throw for this action will always be rolled at advantage.
- The saving throw does not always appear in the combat log.
- The charm is applied *after* the triggering attack completes. This is also true of [multiattacks](https://bg3.wiki/wiki/Multiattack_(disambiguation)) and other attacks that involve multiple hits so the charm will not interrupt the sequence of attacks. As a result, this reaction is mainly useful against creatures who make multiple separate attacks with [Extra Attack](../passive/extra-attack.md).
