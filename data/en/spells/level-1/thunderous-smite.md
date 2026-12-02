---
id: thunderous-smite
title_en: Thunderous Smite
section: spells/level-1
source_url: https://bg3.wiki/wiki/Thunderous_Smite
source_revision: 405897
source_lastmod: '2026-11-28T13:23:26Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Evocation spells
- Strength saving throws
- Melee weapon attacks
- Actions
- Bonus actions
- Sources of Thunder damage
- Bugs
uids:
- Target_Smite_Thunderous
properties:
  Cost: Action
  Cost on hit: Bonus Action + Level 1 Spell Slot
  'Damage: 2~12': Normal weapon damage + 2d6 Thunder
  Details:
  - Melee Weapon Attack Roll
  - 'STR Save (Spell save DC) (On Save: Target takes full damage but isn''t knocked Prone)'
  - 'Range: Normal weapon range'
---

# Thunderous Smite

**Thunderous Smite** is a [level 1 evocation spell](../spells.md). It allows spellcasters to cause their melee weapon to ring with [Thunder](../../core-rules/damage-types/thunder.md) as they strike, pushing targets away and potentially knocking them [Prone](../../conditions/prone.md).

## Description

Your melee weapon rings with thunder as you strike, pushing your target 3 m (10 ft) away and possibly knocking them [Prone](../../conditions/prone.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Cost on hit**: [Bonus Action](../../core-rules/resources.md) + [Level 1 Spell Slot](../spells.md)
- **Damage: 2~12**: Normal weapon damage+ 2d6 [Thunder](../../core-rules/damage-types/thunder.md)
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md)
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) (On Save: Target takes full damage but isn't knocked [Prone](../../conditions/prone.md))
  - Range: Normal weapon range

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_Smite_Thunderous`

Spell flags

[AddFallDamageOnLand](https://bg3.wiki/wiki/AddFallDamageOnLand_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Prone

**[Prone](../../conditions/prone.md)**

Duration: 1 turn

[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Classes:

- Class level 2: [Paladin](../../classes/paladin.md)
- Class level 6: [College of Lore](../../classes/subclasses/college-of-lore.md) (via [Magical Secrets](../../features/other/magical-secrets.md))
- Class level 10: [Bard](../../classes/bard.md) (via [Magical Secrets](../../features/other/magical-secrets.md))

Granted by items:

- [Cacophony](../../equipment/weapons/cacophony.md) (Recharge: [Short rest](../../core-rules/resting.md))

## Notes

- See [Smite](../other/smite.md) for additional functionality information.
- Targets are only pushed away if they fail the saving throw against Prone.
- Unlike most attacks that move a target by force, this spell does not display a trajectory line showing where the target will be moved.

## Bugs

- The [Level 1 Spell Slot](../spells.md) version of this action changes attack animations in Honour mode due to an override in the code.
- Due to a coding error, characters receive two [Level 2 Spell Slot](../spells.md) versions of this action in Honour mode, one of which has the DRS changes while the other does not.
- Thunderous Smite upcast to either [Level 3 Spell Slot](../spells.md) or [Level 4 Spell Slot](../spells.md) does not add fall damage to the knockback effect.
