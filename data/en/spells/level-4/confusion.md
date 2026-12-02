---
id: confusion
title_en: Confusion
section: spells/level-4
source_url: https://bg3.wiki/wiki/Confusion
source_revision: 431662
source_lastmod: '2026-11-28T13:23:49Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 4 Spells
- Enchantment spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Wisdom saving throws
- Actions
uids:
- Target_Confusion
properties:
  Cost: Action + Level 4 Spell Slot
  Details:
  - WIS Save
  - 'Range: 18 m (60 ft)'
  - 'AoE: 6 m (20 ft) Radius'
  - 'Targets: All non-allied creatures in the radius'
  - Concentration
---

# Confusion

**Confusion** is a [level 4 enchantment spell](../spells.md). It allows the caster to confuse a group of creatures, drastically reducing their effectiveness in combat.

## Description

[Confuse](https://bg3.wiki/wiki/Confused) a group of creatures, causing them to attack at random, wander around aimlessly, and occasionally skip turns in the stupor.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 4 Spell Slot](../spells.md)
- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md)
  - Range: 18 m (60 ft)
  - AoE: 6 m (20 ft) Radius
  - Targets: All non-allied creatures in the radius
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

[Upcasting](../../core-rules/upcasting.md): Increases the radius of the affected area by 2 m (7 ft) per additional spell slot level.

## Technical details

UID

`Target_Confusion`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Confused

**[Confused](https://bg3.wiki/wiki/Confused)**

Duration: 3 turns

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Affected entity is [hostile](https://bg3.wiki/wiki/Hostile) to everyone, wanders around aimlessly, and occasionally skips turns in its stupor

## How to learn

Classes:

- Class level 7: [Bard](../../classes/bard.md), [Druid](../../classes/druid.md), [Sorcerer](../../classes/sorcerer.md), [Wizard](../../classes/wizard.md), [Knowledge Domain](../../classes/subclasses/knowledge-domain.md) (Domain Spell), [Circle of the Spores](../../classes/subclasses/circle-of-the-spores.md) (Circle Spell), and [Circle of the Land](../../classes/subclasses/circle-of-the-land.md) (Coast)

Granted by items:

- [Orphic Ring](../../equipment/rings/orphic-ring.md) (Recharge: [Long rest](../../core-rules/resting.md))

Other ways to learn:

- Granted to [Warlocks](../../classes/warlock.md) who choose the [Eldritch Invocation](../../features/other/eldritch-invocation.md) [Dreadful Word](../../features/passive/dreadful-word.md) at level 7+.
- [Wizards](../../classes/wizard.md) with a [Level 4 Spell Slot](../spells.md) can [transcribe](../../core-rules/transcribing-scrolls.md) a [Scroll of Confusion](https://bg3.wiki/wiki/Scroll_of_Confusion) to their spellbooks.

## Notes

- At the start of each turn, affected creatures make a saving throw to remove [Confused](https://bg3.wiki/wiki/Confused). If the target fails, it makes another hidden, unmodifiable d20 roll to determine the effect of Confused for that turn.
  - On a 10 or lower, the target is inflicted with [Confused Stupor](https://bg3.wiki/wiki/Confused_Stupor) which stuns it for the duration of its turn.
  - On an 11 or higher, the target takes its turn, but with its decision making driven by the madness AI archetype. This AI essentially chooses a random target (friend or foe) to attack, ignoring all factors that smarter NPCs consider like the target's AC, whether it is [concentrating](https://bg3.wiki/wiki/Concentrating), etc. It also heavily deprioritises using control abilities like [Hold Person](../level-2/hold-person.md) in favour of simple attacks or damaging spells.[*verify*]
  - There is no distinct "wander around aimlessly" outcome that the spell description alludes to.
- The incantation for Confusion is **Demento Te**, Latin for *"I madden you"*.
