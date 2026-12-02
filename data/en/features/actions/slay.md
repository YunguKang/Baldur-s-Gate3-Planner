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

**Slay** is the basic attack available to the [Slayer](https://bg3.wiki/wiki/Slayer). It is a powerful unarmed slashing attack with special effects against [Bleeding](https://bg3.wiki/wiki/Bleeding) or [Prone](https://bg3.wiki/wiki/Prone) targets. Any [Opportunity Attacks](https://bg3.wiki/wiki/Opportunity_Attack) made by the Slayer are performed with this attack as well.

## Description

Rake your malevolent claws across the body of your target.

If the target is [Bleeding](https://bg3.wiki/wiki/Bleeding), they are afflicted with [Contagion Poisoned: Stage 1](https://bg3.wiki/wiki/Contagion_Poisoned:_Stage_1_(Flesh_Rot)).

If the target is [Prone](https://bg3.wiki/wiki/Prone), the attack will be a [Critical Hit](https://bg3.wiki/wiki/Critical_Hit).

If the target is bleeding and prone, the attack will be a critical hit and the target will possibly become [Stricken With Flesh Rot](https://bg3.wiki/wiki/Stricken_With_Flesh_Rot).

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 4~24 + modifiers**: 4d6 + [Strength modifier](https://bg3.wiki/wiki/Strength#Strength_modifier_chart) [Slashing](https://bg3.wiki/wiki/Slashing)
- **Details**
  - Melee Unarmed [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - Melee: 1.5 m (5 ft)

## At higher levels

At level 10, the damage increases to 6d6 + [Strength modifier](https://bg3.wiki/wiki/Strength#Strength_modifier_chart) [Slashing](https://bg3.wiki/wiki/Slashing).

## Technical details

UID

`Target_Slam_Slayer`

Spell flags

DisableBlood, [IsAttack](https://bg3.wiki/wiki/IsAttack_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Condition: Contagion Poisoned: Stage 1 (Flesh Rot)

**[Contagion Poisoned: Stage 1](https://bg3.wiki/wiki/Contagion_Poisoned:_Stage_1_(Flesh_Rot))**

Duration: 3 turns

- Has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll) and [Checks](https://bg3.wiki/wiki/Ability_Check).
- Each turn, it must succeed on a [Saving Throw](https://bg3.wiki/wiki/Saving_Throw), or the poison will advance in stage. On 3 successes, it recovers. On 3 failures, it contracts the disease corresponding to the variant of the spell [Contagion](https://bg3.wiki/wiki/Contagion) that was cast.

## Condition: Stricken With Flesh Rot

**[Stricken With Flesh Rot](https://bg3.wiki/wiki/Stricken_With_Flesh_Rot)**

Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest)

[STR](https://bg3.wiki/wiki/Strength) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- Rotting in their own vat of stinking Skin, the affected entity has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Charisma](https://bg3.wiki/wiki/Charisma) [Checks](https://bg3.wiki/wiki/Ability_Check) and [Vulnerability](https://bg3.wiki/wiki/Damage_Types#Vulnerability) to all damage.

## How to learn

Used by creatures: [Slayer](https://bg3.wiki/wiki/Slayer)

## Notes

- There is a saving throw against the stronger [Stricken With Flesh Rot](https://bg3.wiki/wiki/Stricken_With_Flesh_Rot) effect, but not against [Contagion Poisoned: Stage 1](https://bg3.wiki/wiki/Contagion_Poisoned:_Stage_1_(Flesh_Rot)).

## Bugs

- The [spell save DC](https://bg3.wiki/wiki/Spell_save_DC) of the Slayer's actions uses the [spellcasting ability](https://bg3.wiki/wiki/Spells#Spellcasting_ability) of the last class you took a *first* level in, but with the Slayer's ability scores. This results in a very low DC due to the Slayer's low mental ability scores. In particular, Fighters, Rogues, Wizards, Clerics, Druids, Monks, and Rangers have a +0 spellcasting modifier from Intelligence or Wisdom in Slayer form, while Barbarians, Bards, Paladins, Sorcerers, and Warlocks have a -1 spellcasting modifier from Charisma while in Slayer form.

- If the target is neither bleeding nor prone, the saving throw against [Stricken With Flesh Rot](https://bg3.wiki/wiki/Stricken_With_Flesh_Rot) still occurs, but without consequence.
  - If the target fails, it wastes a [Legendary Resistance](https://bg3.wiki/wiki/Legendary_Resistance) charge, if available.
  - Due to a bug in reaction processing, Stricken with Flesh Rot is applied even when the target is neither bleeding nor prone, if the target fails this saving throw because of a [Bend Luck](https://bg3.wiki/wiki/Bend_Luck_(passive_feature)), [Cosmic Omen of Woe: Saving Throw](https://bg3.wiki/wiki/Cosmic_Omen_of_Woe:_Saving_Throw), [Cutting Words](https://bg3.wiki/wiki/Cutting_Words), or [Portent](https://bg3.wiki/wiki/Portent) reaction.
