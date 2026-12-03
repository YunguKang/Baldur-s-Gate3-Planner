---
id: slay
title_en: Slay
section: features/actions
source_url: https://bg3.wiki/wiki/Slay
source_revision: 449323
source_lastmod: '2026-11-28T13:27:35Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Melee unarmed attacks
- Actions
- Sources of Slashing damage
- Bugs
- Slayer actions
uids:
- Target_Slam_Slayer
properties:
  Cost: Action
  'Damage: 4~24 + modifiers': 4d6 + Strength modifier Slashing
  Details:
  - Melee Unarmed Attack Roll
  - 'Melee: 1.5 m (5 ft)'
---

# Slay

**Slay** is the basic attack available to the [Slayer](../../creatures/slayer.md). It is a powerful unarmed slashing attack with special effects against [Bleeding](../../conditions/bleeding.md) or [Prone](../../conditions/prone.md) targets. Any [Opportunity Attacks](../passive/opportunity-attack.md) made by the Slayer are performed with this attack as well.

## Description

Rake your malevolent claws across the body of your target.

If the target is [Bleeding](../../conditions/bleeding.md), they are afflicted with [Contagion Poisoned: Stage 1](../../conditions/contagion-poisoned-stage-1-flesh-rot.md).

If the target is [Prone](../../conditions/prone.md), the attack will be a [Critical Hit](../../core-rules/critical-hit.md).

If the target is bleeding and prone, the attack will be a critical hit and the target will possibly become [Stricken With Flesh Rot](../../conditions/stricken-with-flesh-rot.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 4~24 + modifiers**: 4d6 + [Strength modifier](../../core-rules/abilities/strength.md) [Slashing](../../core-rules/damage-types/slashing.md)
- **Details**
  - Melee Unarmed [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)

## At higher levels

At level 10, the damage increases to 6d6 + [Strength modifier](../../core-rules/abilities/strength.md) [Slashing](../../core-rules/damage-types/slashing.md).

## Technical details

UID

`Target_Slam_Slayer`

Spell flags

DisableBlood, [IsAttack](../../spells/technical/isattack-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Contagion Poisoned: Stage 1 (Flesh Rot)

**[Contagion Poisoned: Stage 1](../../conditions/contagion-poisoned-stage-1-flesh-rot.md)**

Duration: 3 turns

- Has [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md) and [Checks](../../core-rules/abilities.md).
- Each turn, it must succeed on a [Saving Throw](../../core-rules/saving-throws.md), or the poison will advance in stage. On 3 successes, it recovers. On 3 failures, it contracts the disease corresponding to the variant of the spell [Contagion](../../spells/level-5/contagion.md) that was cast.

## Condition: Stricken With Flesh Rot

**[Stricken With Flesh Rot](../../conditions/stricken-with-flesh-rot.md)**

Duration: Until [long rest](../../core-rules/resting.md)

[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Rotting in their own vat of stinking Skin, the affected entity has [Disadvantage](../../core-rules/advantage.md) on [Charisma](../../core-rules/abilities/charisma.md) [Checks](../../core-rules/abilities.md) and [Vulnerability](../../core-rules/damage.md) to all damage.

## How to learn

Used by creatures: [Slayer](../../creatures/slayer.md)

## Notes

- There is a saving throw against the stronger [Stricken With Flesh Rot](../../conditions/stricken-with-flesh-rot.md) effect, but not against [Contagion Poisoned: Stage 1](../../conditions/contagion-poisoned-stage-1-flesh-rot.md).

## Bugs

- The [spell save DC](../../core-rules/dice-rolls.md) of the Slayer's actions uses the [spellcasting ability](../../spells/spells.md) of the last class you took a *first* level in, but with the Slayer's ability scores. This results in a very low DC due to the Slayer's low mental ability scores. In particular, Fighters, Rogues, Wizards, Clerics, Druids, Monks, and Rangers have a +0 spellcasting modifier from Intelligence or Wisdom in Slayer form, while Barbarians, Bards, Paladins, Sorcerers, and Warlocks have a -1 spellcasting modifier from Charisma while in Slayer form.

- If the target is neither bleeding nor prone, the saving throw against [Stricken With Flesh Rot](../../conditions/stricken-with-flesh-rot.md) still occurs, but without consequence.
  - If the target fails, it wastes a [Legendary Resistance](../../conditions/legendary-resistance.md) charge, if available.
  - Due to a bug in reaction processing, Stricken with Flesh Rot is applied even when the target is neither bleeding nor prone, if the target fails this saving throw because of a [Bend Luck](../passive/bend-luck-passive-feature.md), [Cosmic Omen of Woe: Saving Throw](cosmic-omen-of-woe-saving-throw.md), [Cutting Words](../passive/cutting-words.md), or [Portent](../passive/portent.md) reaction.
