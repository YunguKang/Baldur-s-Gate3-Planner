---
id: form-of-dread
title_en: Form of Dread
section: features/actions
source_url: https://bg3.wiki/wiki/Form_of_Dread
source_revision: 410688
source_lastmod: '2026-11-28T13:27:58Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
- Bugs
uids:
- Shout_TWN_GithyankiWarlock_FormOfDread
properties:
  Cost: Bonus Action
  Details:
  - 'Range: Self'
  - 'Recharge: Per combat'
---

# Form of Dread

**Form of Dread** is an [Undead warlock](https://dnd5e.wikidot.com/warlock:undead) class action which grants [temporary hit points](../../core-rules/hit-points.md) and causes attacks to terrify opponents. The Undead warlock subclass is not available to player characters and is only used by [Ch'r'ai Tska'an](../../creatures/tskaan.md).

## Description

Manifest some of Vlaakith's power and appearance.

You gain 15 [Temporary Hit Points](../../core-rules/hit-points.md) and can't be [Frightened](../../conditions/technical/frightened-status-group.md). Each time you attack a foe, that foe can become [Frightened](../../conditions/frightened.md) for 1 turn.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Details**
  - Range: Self
  - Recharge: Per combat

## Technical details

UID

`Shout_TWN_GithyankiWarlock_FormOfDread`

Spell flags

[IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md)

## Condition: Form of Dread

**[Form of Dread](../../conditions/form-of-dread-condition.md)**

Duration: 10 turns

- The Ch'r'ai has 15 [Temporary Hit Points](../../core-rules/hit-points.md) and can't be [Frightened](../../conditions/technical/frightened-status-group.md). Each time she attacks a foe, that foe can become [Frightened](../../conditions/frightened.md) for 1 turn.

## Condition: Frightened

**[Frightened](../../conditions/frightened.md)**

Duration: 2 turns

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Cannot move. Frightened entities also have [Disadvantage](../../core-rules/advantage.md) on [Ability Checks](../../core-rules/abilities.md) and [Attack Rolls](../../core-rules/attacks.md).

## How to learn

Used by creatures: [Ch'r'ai Tska'an](https://bg3.wiki/wiki/Ch'r'ai_Tska'an)

## Bugs

- This passive can cause Ch'r'ai Tska'an to become Frightened when she uses an action that targets herself, such as [Dash](dash.md).
