---
id: protection-from-poison
title_en: Protection from Poison
section: spells/level-2
source_url: https://bg3.wiki/wiki/Protection_from_Poison
source_revision: 444820
source_lastmod: '2026-11-28T13:23:20Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells that last until long rest
- Spells
- Level 2 Spells
- Abjuration spells
- Actions
- Bugs
uids:
- Target_ProtectionFromPoison
properties:
  Cost: Action + Level 2 Spell Slot
  Details: 'Melee: 1.5 m (5 ft)'
---

# Protection from Poison

**Protection from Poison** is a [level 2 abjuration spell](https://bg3.wiki/wiki/Spells). It allows spellcasters to grant the creature they touch protection from Poison and poisonous effects.

## Description

Touch a creature to neutralise all poisons affecting it, and grant it protection against poisonous influences.

Grants [Advantage](https://bg3.wiki/wiki/Advantage) on [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) against being [Poisoned](https://bg3.wiki/wiki/Poisoned), and [Resistance](https://bg3.wiki/wiki/Resistance) to [Poison](https://bg3.wiki/wiki/Poison) damage.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Level 2 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Details**: Melee: 1.5 m (5 ft)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_ProtectionFromPoison`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Protection from Poison

**[Protection from Poison](https://bg3.wiki/wiki/Protection_from_Poison_(condition))**

Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest)

- All previous Poisonous effects afflicting the target are neutralized
- Target gains [Advantage](https://bg3.wiki/wiki/Advantage) on [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) against being Poisoned
- Target gains [Resistance](https://bg3.wiki/wiki/Damage_Types#Resistance) to [Poison](https://bg3.wiki/wiki/Poison) damage

## How to learn

Classes:

- Class level 3: [Cleric](https://bg3.wiki/wiki/Cleric) and [Druid](https://bg3.wiki/wiki/Druid)
- Class level 5: [Paladin](https://bg3.wiki/wiki/Paladin) and [Ranger](https://bg3.wiki/wiki/Ranger)

Other ways to learn:

- There are no scrolls available for [wizards](https://bg3.wiki/wiki/Wizard) to [transcribe](https://bg3.wiki/wiki/Transcribing_scrolls) to their spellbooks. [Scroll of Protection from Poison](https://bg3.wiki/wiki/Scroll_of_Protection_from_Poison) has been entirely removed from the game.

## Notes

- If cast by a [Cleric](https://bg3.wiki/wiki/Cleric), [Druid](https://bg3.wiki/wiki/Druid), or [Paladin](https://bg3.wiki/wiki/Paladin), this spell must remain [Prepared](https://bg3.wiki/wiki/Spells#Prepared_Spells); removing Protection from Poison from the caster's Prepared Spells list removes the buff from all party members whom the caster applied it to.
- In addition to [Poisoned](https://bg3.wiki/wiki/Poisoned), this spell also grants [Advantage](https://bg3.wiki/wiki/Advantage) on [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) against [Cloudkill](https://bg3.wiki/wiki/Cloudkill), [Nauseous](https://bg3.wiki/wiki/Nauseous), [Poisonous Slime Bomb](https://bg3.wiki/wiki/Poisonous_Slime_Bomb), and poison coatings.

## Bugs

- Due to an incorrect line of code, this passive does not grant [Advantage](https://bg3.wiki/wiki/Advantage) on [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) against [Simple](https://bg3.wiki/wiki/Simple_Toxin), [Serpent Fang](https://bg3.wiki/wiki/Serpent_Fang_Toxin), [Wyvern](https://bg3.wiki/wiki/Wyvern_Toxin), and [Purple Worm](https://bg3.wiki/wiki/Purple_Worm_Toxin) toxins.
