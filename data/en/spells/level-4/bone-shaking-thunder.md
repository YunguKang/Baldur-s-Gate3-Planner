---
id: bone-shaking-thunder
title_en: Bone-shaking Thunder
section: spells/level-4
source_url: https://bg3.wiki/wiki/Bone-shaking_Thunder
source_revision: 386079
source_lastmod: '2026-11-28T13:23:58Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells that last until long rest
- Spells
- Level 4 Spells
- Evocation spells
- Actions
- Bugs
- Unique Spells
uids:
- Shout_MAG_TheChromatic_ThunderAttunement
properties:
  Cost: Action
  Details:
  - 'Range: Self'
  - 'Recharge: Short rest'
---

# Bone-shaking Thunder

**Bone-shaking Thunder** is a [level 4 evocation spell](https://bg3.wiki/wiki/Spells). It is a variant of [Kereska's Favour](https://bg3.wiki/wiki/Kereska%27s_Favour) that allows its caster to imbue themselves with the power of thunder and unlock resistances and spells associated with it. It is granted by [Markoheshkir](https://bg3.wiki/wiki/Markoheshkir).

## Description

Embrace Kereska's thunder to gain [resistance](https://bg3.wiki/wiki/Resistance) to [Thunder](https://bg3.wiki/wiki/Thunder) damage. Your thunder spells deal additional [Thunder](https://bg3.wiki/wiki/Thunder) damage equal to your [proficiency bonus](https://bg3.wiki/wiki/Proficiency_bonus).

When you deal spell damage, inflict 2 turns*[See Notes]* of [Reverberation](https://bg3.wiki/wiki/Reverberation) upon the target. While attuned to Kereska's thunder you can cast [Shatter](https://bg3.wiki/wiki/Shatter) and [Destructive Wave](https://bg3.wiki/wiki/Destructive_Wave) once each per [short rest](https://bg3.wiki/wiki/Short_rest).

- **[Shatter](https://bg3.wiki/wiki/Shatter) (Action)**: Cast as a level 5 spell (Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest).)

- **[Destructive Wave](https://bg3.wiki/wiki/Destructive_Wave) (Action)**: Cast as a level 5 spell (Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest).)

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Details**
  - Range: Self
  - Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Shout_MAG_TheChromatic_ThunderAttunement`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Rumbling with Kereska's Thunder

**[Rumbling with Kereska's Thunder](https://bg3.wiki/wiki/Rumbling_with_Kereska%27s_Thunder)**

Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest)

- Affected entity has [resistance](https://bg3.wiki/wiki/Resistance) to [Thunder](https://bg3.wiki/wiki/Thunder) damage.
- Its thunder spells deal additional damage equal to its [proficiency bonus](https://bg3.wiki/wiki/Proficiency_bonus).
- When it deals spell damage, it inflicts 2 turns of [Reverberation](https://bg3.wiki/wiki/Reverberation) upon the target.
- While attuned to Kereska's thunder, it can cast [Shatter](https://bg3.wiki/wiki/Shatter) and [Destructive Wave](https://bg3.wiki/wiki/Destructive_Wave) at 5th level once per short rest.

## How to learn

Granted by items:

- [Markoheshkir](https://bg3.wiki/wiki/Markoheshkir)

This spell is a variation of:<br>[Kereska's Favour](https://bg3.wiki/wiki/Kereska%27s_Favour)

## Notes

- The in-game tooltip says this effect inflicts 1 turn of Reverberation, but it actually inflicts 2 turns.
- Applying Reverberation can only occur once per attack. A spell hitting multiple targets like [Shatter](https://bg3.wiki/wiki/Shatter) will only apply the condition to a single target.

## Bugs

- The version of Destructive Wave granted by this condition still displays the individual variant spells ([Destructive Wave: Necrotic](https://bg3.wiki/wiki/Destructive_Wave:_Necrotic)/ [Destructive Wave: Radiant](https://bg3.wiki/wiki/Destructive_Wave:_Radiant)) as costing a [Level 5 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots). Though no actual spell slot cost is incurred by the caster, these variants will still activate effects which trigger when spending spell slots.
