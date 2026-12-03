---
id: wrath-of-the-storm-thunder
title_en: 'Wrath of the Storm: Thunder'
section: features/actions
source_url: https://bg3.wiki/wiki/Wrath_of_the_Storm:_Thunder
source_revision: 449131
source_lastmod: '2026-11-28T13:27:35Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Reactions
- Sources of Thunder damage
- Bugs
uids:
- Target_WrathOfTheStorm_Thunder
properties:
  Cost: Reaction
  'Damage: 2~16': 2d8 Thunder
  Details:
  - 'DEX Save (Spell save DC) (On Save: Damage is halved)'
  - 'Range: 2 m (7 ft)'
---

# Wrath of the Storm: Thunder

> For the passive feature/reaction that triggers this class action, see [Wrath of the Storm](../passive/wrath-of-the-storm.md).

**Wrath of the Storm: Thunder** is a [Tempest Domain](../../classes/subclasses/tempest-domain.md) cleric class action triggered by the reaction of the same name. It allows the Cleric to strike back at an attacking creature using a [Reaction](../../core-rules/resources.md), doing [Thunder](../../core-rules/damage-types/thunder.md) damage.

## Description

Conflagrate a foe with electric bolts.

## Properties

- **Cost**: [Reaction](../../core-rules/resources.md)
- **Damage: 2~16**: 2d8 [Thunder](../../core-rules/damage-types/thunder.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) (On Save: Damage is halved)
  - Range: 2 m (7 ft)

## Technical details

UID

`Target_WrathOfTheStorm_Thunder`

## How to learn

Classes:

- Class level 1: [Tempest Domain](../../classes/subclasses/tempest-domain.md)

## Notes

- The conditions for triggering this reaction are:
  - Attacker is within 2 m (7 ft). This means enemies with longer reach can attack you without triggering the reaction. Also, [Opportunity Attacks](../passive/opportunity-attack.md) will often land *after* you have left the 2 m (7 ft) range, even against enemies with normal melee range. However, opportunity attack can be triggered without leaving this reaction's range by attempting to [Jump](jump.md) or [Fly](../../disambiguation/fly.md).
  - Attack does damage. This means completely negating the attack damage with abilities like [Arcane Ward](../passive/arcane-ward.md) will prevent the reaction from triggering.
  - Attack hits. This means that the reaction cannot trigger on an attack that misses but still does damage such as [Tenacity](../passive/tenacity.md)Unknown action.

## Bugs

- The spell that is cast via this reaction is incorrectly flagged as a [Lightning](../../core-rules/damage-types/lightning.md) `DamageType`, and as such will function with features that benefit Lightning spells, such as [Crackling with Kereska's Lightning](../../conditions/crackling-with-kereskas-lightning.md).
