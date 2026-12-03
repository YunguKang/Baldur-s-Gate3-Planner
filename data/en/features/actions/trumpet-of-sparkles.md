---
id: trumpet-of-sparkles
title_en: Trumpet of Sparkles
section: features/actions
source_url: https://bg3.wiki/wiki/Trumpet_of_Sparkles
source_revision: 377334
source_lastmod: '2026-11-28T13:28:23Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Constitution saving throws
- Actions
- Sources of Radiant damage
uids:
- Zone_TrumpetOfSparkles_Hollyphant
properties:
  Cost: Action
  'Damage: 4~32': 4d8 Radiant
  Details:
  - 'CON Save (DC 14) (On Save: Targets still take half damage.)'
  - 'AoE: 6 m (20 ft) Cone'
  - 'Targets: All non-allied creatures in the cone'
---

# Trumpet of Sparkles

**Trumpet of Sparkles** is a class action unique to [Valeria](../../creatures/valeria.md) that allows her to deal Radiant damage to bad creatures.

## Description

Blast forth a cone of celestial sparkles. Evil creatures have [Disadvantage](../../core-rules/advantage.md) on the [Saving Throw](../../core-rules/saving-throws.md), and Good creatures take no damage.*[See Notes]*

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 4~32**: 4d8 [Radiant](../../core-rules/damage-types/radiant.md)
- **Details**
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 14) (On Save: Targets still take half damage.)
  - AoE: 6 m (20 ft) Cone
  - Targets: All non-allied creatures in the cone

## Technical details

UID

`Zone_TrumpetOfSparkles_Hollyphant`

Spell flags

[HasVerbalComponent](../../spells/technical/hasverbalcomponent-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## How to learn

Used by creatures: [Valeria](../../creatures/valeria.md)

## Notes

- Baldur's Gate 3 has an extremely limited implementation of D&D alignments. For the purposes of this ability, a "good" creature is anything with the `ALIGN_GOOD` [tag](https://bg3.wiki/wiki/Tag) and an "evil" creature is anything with the `ALIGN_EVIL` tag. These tags are *only* set for clerics depending on their deities. Any other creature has no alignment.
- Evil creatures do not technically roll at disadvantage. Instead, they must make two separate saving throws: one at DC 14 and another at DC 19. If either saving throw fails, they suffer the full effects of the ability.
