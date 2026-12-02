---
id: flaming-sphere
title_en: Flaming Sphere
section: spells/level-2
source_url: https://bg3.wiki/wiki/Flaming_Sphere
source_revision: 374774
source_lastmod: '2026-11-28T13:23:20Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 2 Spells
- Conjuration spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Dexterity saving throws
- Actions
- Sources of Fire damage
- Bugs
- Summoning actions
- Light Emitting
uids:
- Target_FlamingSphere
properties:
  Cost: Action + Level 2 Spell Slot
  'Damage: 2~12': 2d6 Fire
  Details:
  - 'DEX Save (On Save: Targets still take half damage.)'
  - 'Range: 18 m (60 ft)'
  - 'AoE: 2 m (7 ft) Radius'
  - Concentration
  - 'Duration: 10 turns'
---

# Flaming Sphere

**Flaming Sphere** is a [level 2 conjuration spell](https://bg3.wiki/wiki/Spells). It allows spellcasters to conjure a Flaming Sphere which can attack and burn enemies.

## Description

Summon a [Flaming Sphere](https://bg3.wiki/wiki/Flaming_Sphere_(creature)) that deals 2d6 [Fire](https://bg3.wiki/wiki/Fire) damage to nearby enemies and objects. It also sheds bright light in a 6 m (20 ft) radius, and dim light for an additional 6 m (20 ft). You can move the sphere.

You can remain hidden while casting this spell.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Level 2 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Damage: 2~12**: 2d6 [Fire](https://bg3.wiki/wiki/Fire)
- **Details**
  - [DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) (On Save: Targets still take half damage.)
  - Range: 18 m (60 ft)
  - AoE: 2 m (7 ft) Radius
  - [Concentration](https://bg3.wiki/wiki/Concentration)
  - Duration: 10 turns

## At higher levels

[Upcasting](https://bg3.wiki/wiki/Upcasting): Casting this spell at a higher level deals an extra 1d6 [Fire](https://bg3.wiki/wiki/Fire) damage for each spell slot level above 2nd.

## Technical details

UID

`Target_FlamingSphere`

Spell flags

CannotTargetCharacter, CannotTargetItems, [HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Creature: Flaming Sphere (creature)

| [STR](https://bg3.wiki/wiki/Strength) **10** | [DEX](https://bg3.wiki/wiki/Dexterity) **10** | [CON](https://bg3.wiki/wiki/Constitution) **10** | [INT](https://bg3.wiki/wiki/Intelligence) **10** | [WIS](https://bg3.wiki/wiki/Wisdom) **10** | [CHA](https://bg3.wiki/wiki/Charisma) **10** |
|---|---|---|---|---|---|
| Duration | Duration | Duration | 10 turns | 10 turns | 10 turns |
| Hit Points | Hit Points | Hit Points | 20 | 20 | 20 |
| Armour Class | Armour Class | Armour Class | 16 | 16 | 16 |

- **[Ablaze](https://bg3.wiki/wiki/Ablaze)**: When the sphere is ablaze, it leaves behind a [Fire](https://bg3.wiki/wiki/Fire_(surface)) surface and deals 2d6 [Fire](https://bg3.wiki/wiki/Fire) to nearby creatures and objects.

- **[Ram](https://bg3.wiki/wiki/Ram) (Bonus Action)**: Slam into an enemy creature or object. On a successful save, the target still takes half damage.

## How to learn

Classes:

- Class level 3: [Druid](https://bg3.wiki/wiki/Druid), [Wizard](https://bg3.wiki/wiki/Wizard), and [Light Domain](https://bg3.wiki/wiki/Light_Domain) (Domain Spell)
- Class level 8: [Arcane Trickster](https://bg3.wiki/wiki/Arcane_Trickster) and [Eldritch Knight](https://bg3.wiki/wiki/Eldritch_Knight)

Other ways to learn:

- [Wizards](https://bg3.wiki/wiki/Wizard) with a [Level 2 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots) can [transcribe](https://bg3.wiki/wiki/Transcribing_scrolls) a [Scroll of Flaming Sphere](https://bg3.wiki/wiki/Scroll_of_Flaming_Sphere) to their spellbooks.

## Notes

- Flaming Sphere might look fragile at first sight, but:
  - It is resistant to [Slashing](https://bg3.wiki/wiki/Slashing), [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning), [Piercing](https://bg3.wiki/wiki/Piercing), [Acid](https://bg3.wiki/wiki/Acid), and [Lightning](https://bg3.wiki/wiki/Lightning) damage.
  - It is also immune to [Necrotic](https://bg3.wiki/wiki/Necrotic), [Psychic](https://bg3.wiki/wiki/Psychic), [Poison](https://bg3.wiki/wiki/Poison), and [Fire](https://bg3.wiki/wiki/Fire).
- The Sphere can jump without using a bonus action, only the regular movement cost.

## Bugs

- The DC for both **Ram** attack and **Ablaze** is always calculated using the caster's Wisdom modifier, even for [wizards](https://bg3.wiki/wiki/Wizard).
