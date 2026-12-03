---
id: mapped-terror-darkness
title_en: 'Mapped Terror: Darkness'
section: spells/level-4
source_url: https://bg3.wiki/wiki/Mapped_Terror:_Darkness
source_revision: 445733
source_lastmod: '2026-11-28T13:27:45Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 4 Spells
- Illusion spells
- Wisdom saving throws
- Actions
uids:
- Target_LOW_HouseOfGrief_ExploitFear_Darkness
properties:
  Cost: Action + Level 4 Spell Slot
  Details:
  - WIS Save
  - 'Range: 18 m (60 ft)'
  - 'Recharge: Per turn'
---

# Mapped Terror: Darkness

> For other versions of Mapped Terror, see [Mapped Terror (disambiguation)](https://bg3.wiki/wiki/Mapped_Terror_(disambiguation)).

**Mapped Terror: Darkness** is a [level 4 illusion spell](../spells.md). This spell [frightens](../../conditions/frightened.md) a target with the inexorable terror of darkness, inflicting a vicious blinding disease upon them. It cannot be learned by party members.

## Description

Exploit the target's mapped fear to [Frighten](../../conditions/frightened.md) it and inflict [Blinding Sickness](../../conditions/stricken-with-blinding-sickness.md) upon it.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 4 Spell Slot](../spells.md)
- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md)
  - Range: 18 m (60 ft)
  - Recharge: Per turn

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_LOW_HouseOfGrief_ExploitFear_Darkness`

Spell flags

[HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsEnemySpell](../technical/isenemyspell-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md)

## Condition: Contagion Poisoned: Stage 3 (Blinding Sickness)

**[Contagion Poisoned: Stage 3](../../conditions/contagion-poisoned-stage-3-blinding-sickness.md)**

Duration: 3 turns

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 16)

- Has [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md) and [Checks](../../core-rules/abilities.md).
- Each turn, it must succeed on a [Saving Throw](../../core-rules/saving-throws.md), or the poison will advance in stage. On 3 successes, it recovers. On 3 failures, it contracts the disease corresponding to the variant of the spell [Contagion](../level-5/contagion.md) that was cast.

## Condition: Frightened

**[Frightened](../../conditions/frightened.md)**

Duration: 2 turns

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 16)

- Cannot move. Frightened entities also have [Disadvantage](../../core-rules/advantage.md) on [Ability Checks](../../core-rules/abilities.md) and [Attack Rolls](../../core-rules/attacks.md).

## How to learn

Used by creatures: [Viconia DeVir](../../creatures/viconia-devir.md)

## Notes

- Cast by [Viconia DeVir](../../creatures/viconia-devir.md) after using [Castigate Heartform](castigate-heartform.md) on a character who professed to fearing "Darkness" during the [Mapping of the Heart](../../locations/mapping-of-the-heart.md)
- Contagion Poisoned is inflicted at stage 3, and after failing a single [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md), the target will be [Stricken With Blinding Sickness](../../conditions/stricken-with-blinding-sickness.md). The target must succeed on 3 consecutive saving throws to remove the condition (or defeat Viconia).
