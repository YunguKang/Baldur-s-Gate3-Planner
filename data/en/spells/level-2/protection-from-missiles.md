---
id: protection-from-missiles
title_en: Protection from Missiles
section: spells/level-2
source_url: https://bg3.wiki/wiki/Protection_from_Missiles
source_revision: 349056
source_lastmod: '2026-11-28T13:27:42Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 2 Spells
- Abjuration spells
- Actions
- Bugs
uids:
- Shout_MAG_FlamingFist_BattleWizardGauntlet_ProtectionFromMissiles
properties:
  Cost: Action
  Details:
  - 'Range: Self'
  - 'Recharge: Short rest'
  - Concentration
---

# Protection from Missiles

**Protection from Missiles** is a [level 2 abjuration spell](../spells.md). It protects the caster against ranged weapon attacks for up to 10 turns.

## Description

Amplify your reflexes to better contend with incoming missiles. [Ranged weapon attacks](../../features/actions/ranged-attack.md) against you have [Disadvantage](../../core-rules/advantage.md), and their damage is halved.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - Range: Self
  - Recharge: [Short rest](../../core-rules/resting.md)
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Shout_MAG_FlamingFist_BattleWizardGauntlet_ProtectionFromMissiles`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Cindersnap Reflexes

**[Cindersnap Reflexes](https://bg3.wiki/wiki/Cindersnap_Reflexes)**

Duration: 10 turns

- [Ranged weapon attacks](../../features/actions/ranged-attack.md) targeting this entity have [Disadvantage](../../core-rules/advantage.md) and their damage is halved.

## How to learn

Granted by items:

- [Abdel's Trusted Shield](https://bg3.wiki/wiki/Abdel's_Trusted_Shield) (Recharge: [Short rest](../../core-rules/resting.md))
- [Cindersnap Gloves](https://bg3.wiki/wiki/Cindersnap_Gloves) (Recharge: [Short rest](../../core-rules/resting.md))

## Notes

- The damage reduction is distinct from [Resistance](../../core-rules/resistances.md) and stacks in a manner where multiple instances are applied sequentially (multiplicatively); each effect modifies the result of the previous one with it. For example, with Protection from Missiles and [Piercing](../../core-rules/damage-types/piercing.md) resistance, arrows will deal one quarter damage. Usually such damage reduction is impossible since resistances cannot stack with each other.

## Bugs

- The in-game tooltip on [Cindersnap Reflexes](https://bg3.wiki/wiki/Cindersnap_Reflexes) incorrectly says the target is only protected against the next ranged attack. They will be protected by all ranged attacks while the spell is active.
  - Attacks from off-hand [Hand Crossbows](../../equipment/other/hand-crossbows.md) are *not* affected by Protection from Missiles.
