---
id: chalice-healing
title_en: Chalice Healing
section: features/actions
source_url: https://bg3.wiki/wiki/Chalice_Healing
source_revision: 448340
source_lastmod: '2026-11-28T13:28:47Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Patch 8 content
uids:
- Target_StarryForm_Chalice_Heal
properties:
  Details:
  - 'Range: 9 m (30 ft)'
  - 'Recharge: Per turn'
---

# Chalice Healing

**Chalice Healing** is a class action available to [Circle of the Stars](../../classes/subclasses/circle-of-the-stars.md) druids using [Starry Form: Chalice](starry-form-chalice.md) which lets them heal themselves or other creatures. This ability can only be used once per turn after casting a healing spell, but is otherwise a completely free action.

## Description

Heal yourself or another creature within reach.

Must cast a healing spell in order to use this spell.

## Properties

Healing: 1~8 + modifiers1d8 + [Spellcasting modifier](../../spells/spells.md) [Healing](../../core-rules/healing.md)

- **Details**
  - Range: 9 m (30 ft)
  - Recharge: Per turn

## At higher levels

At Level 10, [Twinkling Constellations](../passive/twinkling-constellations.md) increases the base healing to 2d8 [Hit Points](../../core-rules/hit-points.md).

## Technical details

UID

`Target_StarryForm_Chalice_Heal`

Spell flags

[HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [Temporary](../../spells/technical/temporary-spell-flag.md), Wildshape

## How to learn

Classes:

- Class level 2: [Circle of the Stars](../../classes/subclasses/circle-of-the-stars.md)

## Notes

- The criteria for refreshing this action are somewhat restrictive. The following spells work:
  - [Healing Word](../../spells/level-1/healing-word.md)
  - [Mass Healing Word](../../spells/level-3/mass-healing-word.md)
  - [Cure Wounds](../../spells/level-1/cure-wounds.md)
  - [Mass Cure Wounds](../../spells/level-5/mass-cure-wounds.md)
  - [Vampiric Touch](../../spells/level-3/vampiric-touch.md) (including its free recasts)
  - [Prayer of Healing](../../spells/level-2/prayer-of-healing.md)
  - [Heal](../../spells/level-6/heal.md)
- It will not work with:
  - [Goodberry](../../spells/level-1/goodberry.md)
  - [Warden of Vitality](../../spells/level-3/warden-of-vitality.md) or [Restore Vitality](../../spells/level-3/restore-vitality.md)
  - [Aid](../../spells/level-2/aid.md)
  - The versions of [Healing Word](../../spells/level-1/healing-word.md) and [Mass Healing Word](../../spells/level-3/mass-healing-word.md) granted by [Amulet of Restoration](../../equipment/amulets/amulet-of-restoration.md)
  - [Selûne's Dream](../../spells/level-0/selunes-dream.md) from [Amulet of Selûne's Chosen](../../equipment/amulets/amulet-of-selunes-chosen.md)
  - Any spell that grants [temporary hit points](../../core-rules/hit-points.md) instead of healing
  - Any non-spell actions which heal such as [Lay on Hands](lay-on-hands.md) or [Transfuse Health](../illithid-powers/transfuse-health.md)
  - Healing with a non-healing spell through an effect like [Perilous Stakes](../illithid-powers/perilous-stakes.md) or [Circlet of Mental Anguish](../../equipment/headwear/circlet-of-mental-anguish.md)
- When receiving this ability via Starry Form, this spell is not granted with [Wisdom](../../core-rules/abilities/wisdom.md) as its [spellcasting modifier](../../spells/spells.md), and instead uses the spellcasting modifier of the most recently acquired spellcasting class.
