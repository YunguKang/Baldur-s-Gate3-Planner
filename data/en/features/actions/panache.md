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

**Panache** is a class action available to [Swashbuckler](https://bg3.wiki/wiki/Swashbuckler) rogues.

## Description

Roll a [Persuasion](https://bg3.wiki/wiki/Persuasion) check to beguile a humanoid, who must contest it with an [Insight](https://bg3.wiki/wiki/Insight) check. Enemies who fail gain [Panache: Disadvantage](https://bg3.wiki/wiki/Panache:_Disadvantage); others who fail become [Charmed](https://bg3.wiki/wiki/Charmed).

Doesn't work on beasts, constructs, elementals, monstrosities, plants, or undead.

In higher difficulty modes, the target might accuse the caster of enchanting them.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Details**
  - Range: 18 m (60 ft)
  - Targets: Creature that is not a [beast](https://bg3.wiki/wiki/Beast), [monstrosity](https://bg3.wiki/wiki/Monstrosity), [plant](https://bg3.wiki/wiki/Plant), [undead](https://bg3.wiki/wiki/Undead), [ooze](https://bg3.wiki/wiki/Ooze), [construct](https://bg3.wiki/wiki/Construct), or [elemental](https://bg3.wiki/wiki/Elemental)
  - Duration: 10 turns

## Technical details

UID

`Target_Panache`

Spell flags

[HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag))

## Condition: Panache: Disadvantage

**[Panache: Disadvantage](https://bg3.wiki/wiki/Panache:_Disadvantage)**

Duration: 10 turns

- You have [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll) against all enemies except the caster of Panache. You are also unable to make [Opportunity Attacks](https://bg3.wiki/wiki/Opportunity_Attacks) against enemies other than the caster.

## Condition: Charmed

**[Charmed](https://bg3.wiki/wiki/Charmed)**

Duration: 10 turns

- Cannot attack the spellcaster. The spellcaster has [Advantage](https://bg3.wiki/wiki/Advantage) on [Charisma](https://bg3.wiki/wiki/Charisma) [Checks](https://bg3.wiki/wiki/Ability_Check) in dialogue.

## How to learn

Classes:

- Class level 9: [Swashbuckler](https://bg3.wiki/wiki/Swashbuckler)

## Notes

- This action involves a contested skill check similar to [Shove](https://bg3.wiki/wiki/Shove). See [Contests](https://bg3.wiki/wiki/Contests) for details. In particular, the character rolls a [Persuasion](https://bg3.wiki/wiki/Persuasion) skill check with a DC equal to the target's *passive* Insight score which is given by 10 + [Wisdom](https://bg3.wiki/wiki/Wisdom) modifier + [proficiency bonus](https://bg3.wiki/wiki/Proficiency_bonus) (if proficient) + other bonuses. [Advantage](https://bg3.wiki/wiki/Advantage) on [Insight](https://bg3.wiki/wiki/Insight) checks (or Wisdom checks in general) gives a +5 flat bonus to this DC, while [Disadvantage](https://bg3.wiki/wiki/Disadvantage) reduces the DC by 5.

- It is not stated anywhere, but the [Panache: Disadvantage](https://bg3.wiki/wiki/Panache:_Disadvantage) condition is removed when any creature other than the Swashbuckler attacks or targets the affected entity with a [harmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)) ability.
- It is not stated on the action, but in higher difficulty modes, the target might accuse the caster of enchanting them.

## Bugs

- Enemies with the [War Caster](https://bg3.wiki/wiki/War_Caster) or [Polearm Master](https://bg3.wiki/wiki/Polearm_Master) feats still take Opportunity Attacks when otherwise affected by this feature.
- Due to to a coding error, an enemy with [Panache: Disadvantage](https://bg3.wiki/wiki/Panache:_Disadvantage) can still take Opportunity Attacks against another Swashbuckler rogue that has an active Panache against another target.
