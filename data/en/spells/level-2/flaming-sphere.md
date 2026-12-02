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

**Flaming Sphere** is a [level 2 conjuration spell](../spells.md). It allows spellcasters to conjure a Flaming Sphere which can attack and burn enemies.

## Description

Summon a [Flaming Sphere](../../creatures/flaming-sphere-creature.md) that deals 2d6 [Fire](../../core-rules/damage-types/fire.md) damage to nearby enemies and objects. It also sheds bright light in a 6 m (20 ft) radius, and dim light for an additional 6 m (20 ft). You can move the sphere.

You can remain hidden while casting this spell.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 2 Spell Slot](../spells.md)
- **Damage: 2~12**: 2d6 [Fire](../../core-rules/damage-types/fire.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) (On Save: Targets still take half damage.)
  - Range: 18 m (60 ft)
  - AoE: 2 m (7 ft) Radius
  - [Concentration](../../core-rules/concentration.md)
  - Duration: 10 turns

## At higher levels

[Upcasting](../../core-rules/upcasting.md): Casting this spell at a higher level deals an extra 1d6 [Fire](../../core-rules/damage-types/fire.md) damage for each spell slot level above 2nd.

## Technical details

UID

`Target_FlamingSphere`

Spell flags

CannotTargetCharacter, CannotTargetItems, [HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Creature: Flaming Sphere (creature)

| [STR](../../core-rules/abilities/strength.md) **10** | [DEX](../../core-rules/abilities/dexterity.md) **10** | [CON](../../core-rules/abilities/constitution.md) **10** | [INT](../../core-rules/abilities/intelligence.md) **10** | [WIS](../../core-rules/abilities/wisdom.md) **10** | [CHA](../../core-rules/abilities/charisma.md) **10** |
|---|---|---|---|---|---|
| Duration | Duration | Duration | 10 turns | 10 turns | 10 turns |
| Hit Points | Hit Points | Hit Points | 20 | 20 | 20 |
| Armour Class | Armour Class | Armour Class | 16 | 16 | 16 |

- **[Ablaze](https://bg3.wiki/wiki/Ablaze)**: When the sphere is ablaze, it leaves behind a [Fire](../../core-rules/surfaces/fire-surface.md) surface and deals 2d6 [Fire](../../core-rules/damage-types/fire.md) to nearby creatures and objects.

- **[Ram](https://bg3.wiki/wiki/Ram) (Bonus Action)**: Slam into an enemy creature or object. On a successful save, the target still takes half damage.

## How to learn

Classes:

- Class level 3: [Druid](../../classes/druid.md), [Wizard](../../classes/wizard.md), and [Light Domain](../../classes/subclasses/light-domain.md) (Domain Spell)
- Class level 8: [Arcane Trickster](../../classes/subclasses/arcane-trickster.md) and [Eldritch Knight](../../classes/subclasses/eldritch-knight.md)

Other ways to learn:

- [Wizards](../../classes/wizard.md) with a [Level 2 Spell Slot](../spells.md) can [transcribe](../../core-rules/transcribing-scrolls.md) a [Scroll of Flaming Sphere](https://bg3.wiki/wiki/Scroll_of_Flaming_Sphere) to their spellbooks.

## Notes

- Flaming Sphere might look fragile at first sight, but:
  - It is resistant to [Slashing](../../core-rules/damage-types/slashing.md), [Bludgeoning](../../core-rules/damage-types/bludgeoning.md), [Piercing](../../core-rules/damage-types/piercing.md), [Acid](../../core-rules/damage-types/acid.md), and [Lightning](../../core-rules/damage-types/lightning.md) damage.
  - It is also immune to [Necrotic](../../core-rules/damage-types/necrotic.md), [Psychic](../../core-rules/damage-types/psychic.md), [Poison](../../core-rules/damage-types/poison.md), and [Fire](../../core-rules/damage-types/fire.md).
- The Sphere can jump without using a bonus action, only the regular movement cost.

## Bugs

- The DC for both **Ram** attack and **Ablaze** is always calculated using the caster's Wisdom modifier, even for [wizards](../../classes/wizard.md).
