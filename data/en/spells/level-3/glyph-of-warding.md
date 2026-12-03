---
id: glyph-of-warding
title_en: Glyph of Warding
section: spells/level-3
source_url: https://bg3.wiki/wiki/Glyph_of_Warding
source_revision: 433238
source_lastmod: '2026-11-28T13:23:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Abjuration spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Dexterity saving throws
- Actions
- Sources of Acid damage
- Sources of Lightning damage
- Sources of Cold damage
- Sources of Fire damage
- Sources of Thunder damage
uids:
- Target_GlyphOfWarding
properties:
  Cost: Action + Level 3 Spell Slot
  Details:
  - 'DEX Save (On Save: Targets still take half damage; for sleep and detonation variants, nothing happens)'
  - 'Range: 9 m (30 ft)'
  - 'AoE: 4 m (13 ft) Radius'
---

# Glyph of Warding

**Glyph of Warding** is a [level 3 abjuration spell](../spells.md). It allows spellcasters to inscribe a ward that can trigger various magical effects when stepped on by an enemy.

## Description

Inscribe a circle of arcane glyphs on the ground. When stepped on by an enemy the selected magical effect will trigger.

Only one glyph can be active at a time.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 3 Spell Slot](../spells.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) (On Save: Targets still take half damage; for sleep and detonation variants, nothing happens)
  - Range: 9 m (30 ft)
  - AoE: 4 m (13 ft) Radius

## At higher levels

See each individual variant's page.

## Technical details

UID

`Target_GlyphOfWarding`

Spell flags

CannotTargetItems, [HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsLinkedSpellContainer](../technical/islinkedspellcontainer-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## Variants

- [Glyph of Warding: Acid](glyph-of-warding-acid.md)
- [Glyph of Warding: Cold](glyph-of-warding-cold.md)
- [Glyph of Warding: Detonation](glyph-of-warding-detonation.md)
- [Glyph of Warding: Fire](glyph-of-warding-fire.md)
- [Glyph of Warding: Lightning](glyph-of-warding-lightning.md)
- [Glyph of Warding: Sleep](glyph-of-warding-sleep.md)
- [Glyph of Warding: Thunder](glyph-of-warding-thunder.md)

## How to learn

Classes:

- Class level 5: [Bard](../../classes/bard.md), [Cleric](../../classes/cleric.md), and [Wizard](../../classes/wizard.md)

Other ways to learn:

- [Wizards](../../classes/wizard.md) with a [Level 3 Spell Slot](../spells.md) can [transcribe](../../core-rules/transcribing-scrolls.md) a [Scroll of Glyph of Warding](../../items/consumables/scroll-of-glyph-of-warding.md) to their spellbooks.

## Notes

- The glyph lasts until it is triggered, the spell is cast again, the caster is dismissed from the party, or a [long rest](../../core-rules/resting.md) is taken.
- Only those considered an enemy can trigger the glyph. When the glyph is triggered, everyone within the area is affected, regardless of faction.
  - Enemies are indicated via a red circle beneath the creature, red outlines when highlighted, and a red dot on the minimap. Neutral, friendly, and allied creatures (highlighted yellow, green, and blue, respectively) can safely traverse the glyph.
  - If the glyph is cast in an area where hostile creatures are already present, it triggers immediately.
- The incantation for Glyph of Warding is *Ira Et Dolor*, Latin for "Anger and pain".
