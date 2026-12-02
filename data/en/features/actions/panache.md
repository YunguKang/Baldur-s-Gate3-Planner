---
id: panache
title_en: Panache
section: features/actions
source_url: https://bg3.wiki/wiki/Panache
source_revision: 439051
source_lastmod: '2026-11-28T13:28:46Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Bugs
- Patch 8 content
uids:
- Target_Panache
properties:
  Cost: Action
  Details:
  - 'Range: 18 m (60 ft)'
  - 'Targets: Creature that is not a beast, monstrosity, plant, undead, ooze, construct, or elemental'
  - 'Duration: 10 turns'
---

# Panache

**Panache** is a class action available to [Swashbuckler](../../classes/subclasses/swashbuckler.md) rogues.

## Description

Roll a [Persuasion](../../core-rules/skills/persuasion.md) check to beguile a humanoid, who must contest it with an [Insight](../../core-rules/skills/insight.md) check. Enemies who fail gain [Panache: Disadvantage](https://bg3.wiki/wiki/Panache:_Disadvantage); others who fail become [Charmed](../../conditions/charmed.md).

Doesn't work on beasts, constructs, elementals, monstrosities, plants, or undead.

In higher difficulty modes, the target might accuse the caster of enchanting them.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - Range: 18 m (60 ft)
  - Targets: Creature that is not a [beast](../../creatures/beast.md), [monstrosity](../../creatures/monstrosity.md), [plant](../../races/plant.md), [undead](../../races/undead.md), [ooze](../../creatures/ooze.md), [construct](../../creatures/construct.md), or [elemental](../../races/elemental.md)
  - Duration: 10 turns

## Technical details

UID

`Target_Panache`

Spell flags

[HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag))

## Condition: Panache: Disadvantage

**[Panache: Disadvantage](https://bg3.wiki/wiki/Panache:_Disadvantage)**

Duration: 10 turns

- You have [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md) against all enemies except the caster of Panache. You are also unable to make [Opportunity Attacks](../passive/opportunity-attack.md) against enemies other than the caster.

## Condition: Charmed

**[Charmed](../../conditions/charmed.md)**

Duration: 10 turns

- Cannot attack the spellcaster. The spellcaster has [Advantage](../../core-rules/advantage.md) on [Charisma](../../core-rules/abilities/charisma.md) [Checks](../../core-rules/abilities.md) in dialogue.

## How to learn

Classes:

- Class level 9: [Swashbuckler](../../classes/subclasses/swashbuckler.md)

## Notes

- This action involves a contested skill check similar to [Shove](shove.md). See [Contests](https://bg3.wiki/wiki/Contests) for details. In particular, the character rolls a [Persuasion](../../core-rules/skills/persuasion.md) skill check with a DC equal to the target's *passive* Insight score which is given by 10 + [Wisdom](../../core-rules/abilities/wisdom.md) modifier + [proficiency bonus](../../core-rules/proficiency.md) (if proficient) + other bonuses. [Advantage](../../core-rules/advantage.md) on [Insight](../../core-rules/skills/insight.md) checks (or Wisdom checks in general) gives a +5 flat bonus to this DC, while [Disadvantage](../../core-rules/advantage.md) reduces the DC by 5.

- It is not stated anywhere, but the [Panache: Disadvantage](https://bg3.wiki/wiki/Panache:_Disadvantage) condition is removed when any creature other than the Swashbuckler attacks or targets the affected entity with a [harmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)) ability.
- It is not stated on the action, but in higher difficulty modes, the target might accuse the caster of enchanting them.

## Bugs

- Enemies with the [War Caster](../../feats/feats.md) or [Polearm Master](../../feats/feats.md) feats still take Opportunity Attacks when otherwise affected by this feature.
- Due to to a coding error, an enemy with [Panache: Disadvantage](https://bg3.wiki/wiki/Panache:_Disadvantage) can still take Opportunity Attacks against another Swashbuckler rogue that has an active Panache against another target.
