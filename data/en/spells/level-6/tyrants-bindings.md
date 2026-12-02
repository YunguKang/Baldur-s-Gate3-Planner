---
id: tyrants-bindings
title_en: Tyrant's Bindings
section: spells/level-6
source_url: https://bg3.wiki/wiki/Tyrant's_Bindings
source_revision: 433515
source_lastmod: '2026-11-28T13:25:29Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 6 Spells
- Conjuration spells
- Wisdom saving throws
- Bonus actions
- Sources of Force damage
uids:
- Shout_WYR_ChainsOfTyranny_Gortash
properties:
  Cost: Bonus Action
  'Damage: 8~64': 8d8 Force
  Details:
  - 'WIS Save (DC 18) (On Save: Targets still take half damage but are able to use Reactions.)'
  - 'Range: 12 m (40 ft)'
  - Concentration
---

# Tyrant's Bindings

**Tyrant's Bindings** is a [level 6 conjuration spell](../spells.md). It allows [Gortash](../../creatures/enver-gortash.md) to restrict the party's movement and deal significant damage to it. It cannot be learned by party members.

## Description

Create heavy magical chains that bind to your targets, halving their [Movement](../../core-rules/resources.md) speed.

If the chains are still present at the beginning of your next turn, they break, dealing 8d8 [Force](../../core-rules/damage-types/force.md) damage to all targets.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Damage: 8~64**: 8d8 [Force](../../core-rules/damage-types/force.md)
- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 18) (On Save: Targets still take half damage but are able to use [Reactions](../../core-rules/resources.md).)
  - Range: 12 m (40 ft)
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Shout_WYR_ChainsOfTyranny_Gortash`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Chain of Tyranny

**[Chain of Tyranny](https://bg3.wiki/wiki/Chain_of_Tyranny)**

Duration: 1 turn

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 18)

- Affected entity has only half its movement speed. When the chain breaks, it takes 8d8 [Force](../../core-rules/damage-types/force.md) damage.

## How to learn

Used by creatures: [Enver Gortash](../../creatures/enver-gortash.md)

## Notes

- The damage is dealt at the start of Gortash's next turn. Prematurely breaking the chains by breaking Gortash's [concentration](../../core-rules/concentration.md) does not apply the damage despite the vague wording of [Chain of Tyranny](https://bg3.wiki/wiki/Chain_of_Tyranny).
