---
id: reverberation
title_en: Reverberation
section: conditions
source_url: https://bg3.wiki/wiki/Reverberation
source_revision: 445218
source_lastmod: '2026-11-28T13:54:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- Damage Rider As Source
- No status groups
- No tick type
- Has stack type
- No stack priority
- Has status properties
- Bugs
- Conditions
- Constitution saving throws
uids:
- MAG_THUNDER_REVERBERATION
- MAG_THUNDER_REVERBERATION
---

# Reverberation

> This article is about the condition. For items that grant or interact with it, see [Reverberation set](https://bg3.wiki/wiki/Reverberation_set).

|  | This topic has a [community guide](https://bg3.wiki/wiki/Guide:Reverberation). |
|---|---|

**Reverberation**

- Affected entity has a -1 penalty to [Strength](../core-rules/abilities/strength.md), [Dexterity](../core-rules/abilities/dexterity.md), and [Constitution](../core-rules/abilities/constitution.md) [Saving Throws](../core-rules/saving-throws.md) per remaining turn.

- When the entity has 5 or more turns of Reverberation, it takes 1d4 [Thunder](../core-rules/damage-types/thunder.md)[DRS](../core-rules/damage-mechanics.md) damage and must succeed a [DC](../core-rules/dice-rolls.md) 10 [Constitution](../core-rules/abilities/constitution.md) [Saving Throw](../core-rules/saving-throws.md) or fall [Prone](prone.md). The condition is removed afterward.

- Creatures [Immune](../core-rules/damage.md) to [Thunder](../core-rules/damage-types/thunder.md) damage can't receive Reverberation.

## Technical details

UID

`MAG_THUNDER_REVERBERATION`

[Stack ID](../core-rules/conditions.md): `MAG_THUNDER_REVERBERATION`

[Loses duration](../core-rules/conditions.md): start of turn

[If already applied](../core-rules/conditions.md): add to duration

[More properties](../core-rules/conditions.md): [MultiplyEffectsByDuration](technical/status-properties-multiplyeffectsbyduration.md)

## Condition: Prone

**[Prone](prone.md)**

Duration: 2 turns

[CON](../core-rules/abilities/constitution.md) [Save](../core-rules/saving-throws.md) ([DC](../core-rules/dice-rolls.md) 10)

- Can't move or take [Actions](../core-rules/resources.md), [Bonus Actions](../core-rules/resources.md), or [Reactions](../core-rules/resources.md), and has [Disadvantage](../core-rules/advantage.md) on [Strength](../core-rules/abilities/strength.md) and [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md).
- Attacks against a Prone creature have [Advantage](../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../core-rules/resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../core-rules/concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

## Notes

- Since the penalty to Constitution saving throws is also applied to the saving throw against being knocked [Prone](prone.md) after stacking 5 turns of Reverberation, the DC for this saving throw is effectively 15.

## Bugs

- Despite the description, no such mechanics exist to prevent Thunder-immune creatures from receiving Reverberation.
- In real-time mode, none of the effects described for applying 5 or more turns occur but the duration is still capped at 5 turns.
- If the saving throw against [Prone](prone.md) triggers a reaction that requires player confirmation, the Prone condition will not be applied. This occurs regardless of the saving throw's outcome or whether the player chooses to use the reaction, and the roll itself will not appear in the Combat Log. Furthermore, if the saving throw is triggered by multiple sources of Reverberation simultaneously, the game may issue multiple consecutive reaction prompts. When this happens, the text normally identifying the involved entities will be missing from the prompts.

## Sources of Reverberation

- [Rumbling with Kereska's Thunder](https://bg3.wiki/wiki/Rumbling_with_Kereska's_Thunder)
- [Arcane Echomalefaction](../features/passive/arcane-echomalefaction.md)
- [Crackling Resonance](../features/passive/crackling-resonance.md)
- [Thunderous Conversion](https://bg3.wiki/wiki/Thunderous_Conversion)
