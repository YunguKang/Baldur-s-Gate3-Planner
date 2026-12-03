---
id: spirit-guardians
title_en: Spirit Guardians
section: spells/level-3
source_url: https://bg3.wiki/wiki/Spirit_Guardians
source_revision: 423468
source_lastmod: '2026-11-28T13:23:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Conjuration spells
- Spells that gain benefits at higher levels
- Wisdom saving throws
- Actions
- Bugs
- Sources of Radiant damage
- Sources of Necrotic damage
uids:
- Shout_SpiritGuardians
properties:
  Cost: Action + Level 3 Spell Slot
  Details:
  - 'WIS Save (On Save: Targets still take half damage.)'
  - 'Range: Self'
  - 'AoE: 3 m (10 ft) Radius'
  - Concentration
---

# Spirit Guardians

> This article is about the spell. For other uses, see [Spirit Guardians (disambiguation)](../../disambiguation/spirit-guardians-disambiguation.md).

**Spirit Guardians** is a [level 3 conjuration spell](../spells.md). It allows spellcasters to call forth spirits to damage nearby targets and slow their [Movement](../../core-rules/resources.md).

## Description

Call forth spirits to protect you.

Nearby enemies take 3d8 [Radiant](../../core-rules/damage-types/radiant.md) or 3d8 [Necrotic](../../core-rules/damage-types/necrotic.md) damage per turn, and their [Movement Speed](../../core-rules/resources.md) is halved.

Caster can't become [Invisible](../../conditions/invisible.md) while [Concentrating](../../core-rules/concentration.md) on this spell.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 3 Spell Slot](../spells.md)
- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) (On Save: Targets still take half damage.)
  - Range: Self
  - AoE: 3 m (10 ft) Radius
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

When the spell is cast using a 4th Level spell slot or higher, damage increases by 1d8 [Radiant](../../core-rules/damage-types/radiant.md) or 1d8 [Necrotic](../../core-rules/damage-types/necrotic.md) damage for each spell slot level above 3rd.

## Technical details

UID

`Shout_SpiritGuardians`

Spell flags

[HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsConcentration](../technical/isconcentration-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md), [IsLinkedSpellContainer](../technical/islinkedspellcontainer-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## Variants

- [Spirit Guardians (Radiant)](spirit-guardians-radiant.md)
- [Spirit Guardians (Necrotic)](spirit-guardians-necrotic.md)

## How to learn

Classes:

- Class level 5: [Cleric](../../classes/cleric.md) and [War Domain](../../classes/subclasses/war-domain.md) (Domain Spell)
- Class level 6: [College of Lore](../../classes/subclasses/college-of-lore.md) (via [Magical Secrets](../../features/other/magical-secrets.md))
- Class level 9: [Oath of the Crown](../../classes/subclasses/oath-of-the-crown.md) (Oath Spell)
- Class level 10: [Bard](../../classes/bard.md) (via [Magical Secrets](../../features/other/magical-secrets.md))

## Notes

- Spirit Guardians ends immediately if [Sanctuary](../level-1/sanctuary.md) is applied to a caster concentrating on this spell.
- Unlike most spells, Spirit Guardians will not damage (and thus kill) knocked-out enemies.
- The incantation for Spirit Guardians is **Ira Et Dolor**, Latin for *"Anger and pain"*.

## Bugs

- When upcast to spell slot level 4, the description status tooltip for the Necrotic damage variant incorrectly links to the Radiant damage variant, and vice versa.
- When upcast to spell slot level 5 or 6, the description status tooltips for both the Necrotic and Radiant damage variants incorrectly link to the spell slot level 3 variants.
