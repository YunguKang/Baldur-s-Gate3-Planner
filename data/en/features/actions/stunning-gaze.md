---
id: stunning-gaze
title_en: Stunning Gaze
section: features/actions
source_url: https://bg3.wiki/wiki/Stunning_Gaze
source_revision: 423669
source_lastmod: '2026-11-28T13:25:08Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Wisdom saving throws
- Bonus actions
- Bugs
uids:
- Target_StunningGaze_DeathsHead
- Target_StunningGaze_DeathsHead_Hardcore
- Target_END_AllyAbilities_StunningGaze
properties:
  Cost: Bonus Action
  Details:
  - WIS Save (Spell save DC)
  - 'Range: 18 m (60 ft)'
  - 'Targets: 1 creature not recently affected by Stunning Gaze'
  - 'Recharge: Per turn'
  - Concentration
  - 'Duration: 1 turn'
---

# Stunning Gaze

**Stunning Gaze** is a bonus action used by some [Bhaalists](../../creatures/bhaal.md) which stuns a target. It can also be acquired by [The Dark Urge](../../creatures/the-dark-urge-origin.md) from [A Most Bloody Inheritance](../../conditions/a-most-bloody-inheritance.md).

## Description

Targets one creature it can see within 18 m (60 ft). The target must succeed a [Wisdom](../../core-rules/abilities/wisdom.md) [Saving Throw](../../core-rules/saving-throws.md) or be [Stunned](../../conditions/stunned.md) until the end of its next turn.

**Tactician difficulty:** This action does not require [concentration](../../core-rules/concentration.md).

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: 18 m (60 ft)
  - Targets: 1 creature not recently affected by Stunning Gaze
  - Recharge: Per turn
  - [Concentration](../../core-rules/concentration.md)
  - Duration: 1 turn

## Technical details

UIDs

`Target_StunningGaze_DeathsHead`

Normal NPC version

`Target_StunningGaze_DeathsHead_Hardcore`

Tactician version that removes the concentration

`Target_END_AllyAbilities_StunningGaze`

Dark Urge version with once per short rest limit

Spell flags

[IsConcentration](../../spells/technical/isconcentration-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Condition: Stunned

**[Stunned](../../conditions/stunned.md)**

Duration: 1 turn

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Affected creatures cannot move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md).
- Affected creatures automatically fail [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Removed by [Freedom of Movement](../../spells/level-4/freedom-of-movement.md), [Greater Restoration](../../spells/level-5/greater-restoration.md), [Unshackling Strike](unshackling-strike.md).
- Attack Rolls against affected creatures have [Advantage](../../core-rules/advantage.md).
- Breaks [Concentration](../../core-rules/concentration.md) of target when applied

## How to learn

Used by creatures: [Death's Head of Bhaal](../../creatures/deaths-head-of-bhaal.md)

Other ways to learn:<br>Granted by having the [A Most Bloody Inheritance](../../conditions/a-most-bloody-inheritance.md) condition.

## Notes

- The version that can be acquired by [The Dark Urge](../../creatures/the-dark-urge-origin.md) is limited to once per [short rest](../../core-rules/resting.md).
- A creature cannot be affected by Stunning Gaze for multiple turns in a row. When the stun is applied, it is also given a two turn grace period during which it cannot be targeted by Stunning Gaze again.

## Bugs

- The [Stunned](../../conditions/stunned.md) condition applied by this action is technically distinct from the normal version of the condition. As such, [Helm of Balduran](../../equipment/headwear/helm-of-balduran.md) does not grant immunity to Stunning Gaze.
