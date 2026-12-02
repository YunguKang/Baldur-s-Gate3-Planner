---
id: create-undead
title_en: Create Undead
section: spells/level-6
source_url: https://bg3.wiki/wiki/Create_Undead
source_revision: 414571
source_lastmod: '2026-11-28T13:24:18Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells that last until long rest
- Spells
- Level 6 Spells
- Necromancy spells
- Actions
- Summoning actions
- Sources of Slashing damage
- Sources of Bludgeoning damage
- Sources of Necrotic damage
uids:
- Target_CreateUndead
properties:
  Cost: Action + Level 6 Spell Slot
  Details:
  - 'Range: 3 m (10 ft)'
  - 'Targets: Small or Medium corpse'
---

# Create Undead

**Create Undead** is a [level 6 necromancy spell](../spells.md). It allows spellcasters to animate a corpse, creating an undead servant.

## Description

Create a corpse as a heinous mummy that fights by your side.

The target must be a Medium or Small corpse.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 6 Spell Slot](../spells.md)
- **Details**
  - Range: 3 m (10 ft)
  - Targets: Small or Medium corpse

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_CreateUndead`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Creature: Mummy (Create Undead)

| [STR](../../core-rules/abilities/strength.md) **16** (+3) | [DEX](../../core-rules/abilities/dexterity.md) **14** (+2) | [CON](../../core-rules/abilities/constitution.md) **15** (+2) | [INT](../../core-rules/abilities/intelligence.md) **6** (-2) | [WIS](../../core-rules/abilities/wisdom.md) **10** | [CHA](../../core-rules/abilities/charisma.md) **12** (+1) |
|---|---|---|---|---|---|
| Duration | Duration | Duration | Until [long rest](../../core-rules/resting.md) | Until [long rest](../../core-rules/resting.md) | Until [long rest](../../core-rules/resting.md) |
| Hit Points | Hit Points | Hit Points | 93 | 93 | 93 |
| Armour Class | Armour Class | Armour Class | 18 | 18 | 18 |

- **[Dreadful Glare](https://bg3.wiki/wiki/Dreadful_Glare) (Action)**: Affix a target with your baleful gaze to [Frighten](../../conditions/frightened.md) it. (Recharge: Per turn.)

- **[Multiattack](https://bg3.wiki/wiki/Multiattack_(Mummy)) (Action)**: Aim multiple attacks at a target that is [Frightened](../../conditions/frightened.md). Each one deals 2d6 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) and 3d6 [Necrotic](../../core-rules/damage-types/necrotic.md) damage. (Recharge: Per turn.)

- **[Rotting Fist](https://bg3.wiki/wiki/Rotting_Fist) (Action)**: Drive your fist into a foe and possibly afflict them with [Mummy Rot](https://bg3.wiki/wiki/Mummy_Rot_(Condition)).

## How to learn

Classes:

- Class level 11: [Cleric](../../classes/cleric.md), [Warlock](../../classes/warlock.md), and [Wizard](../../classes/wizard.md)

Granted by items:

- [Crypt Lord Ring](../../equipment/rings/crypt-lord-ring.md) (Recharge: [Long rest](../../core-rules/resting.md))

Other ways to learn:

- There are no scrolls available for [wizards](../../classes/wizard.md) to [transcribe](../../core-rules/transcribing-scrolls.md) to their spellbooks.

## Notes

- If the caster unprepares this spell, the summoned undead remains.
