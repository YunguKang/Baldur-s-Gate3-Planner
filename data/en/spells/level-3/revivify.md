---
id: revivify
title_en: Revivify
section: spells/level-3
source_url: https://bg3.wiki/wiki/Revivify
source_revision: 422342
source_lastmod: '2026-11-28T13:23:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Necromancy spells
- Actions
- Bugs
uids:
- Teleportation_Revivify
properties:
  Cost: Action + Level 3 Spell Slot
  Details:
  - 'Range: 9 m (30 ft)'
  - 'AoE: 9 m (30 ft) Radius'
---

# Revivify

> This article is about the spell. For for the scroll, see [Scroll of Revivify](../../items/consumables/scroll-of-revivify.md).

**Revivify** is a [level 3 necromancy spell](../spells.md). It allows the spellcaster to bring a [Companion](../../characters/companions.md) with 0 hit points back to life.

## Description

Revive a companion. They return to life with 1 [hit point](../../core-rules/hit-points.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 3 Spell Slot](../spells.md)
- **Details**
  - Range: 9 m (30 ft)
  - AoE: 9 m (30 ft) Radius

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Teleportation_Revivify`

Spell flags

CannotTargetItems, [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IgnorePreviouslyPickedEntities](https://bg3.wiki/wiki/IgnorePreviouslyPickedEntities_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## How to learn

Classes:

- Class level 5: [Cleric](../../classes/cleric.md) and [Life Domain](../../classes/subclasses/life-domain.md) (Domain Spell)
- Class level 6: [College of Lore](../../classes/subclasses/college-of-lore.md) (via [Magical Secrets](../../features/other/magical-secrets.md))
- Class level 9: [Paladin](../../classes/paladin.md)
- Class level 10: [Bard](../../classes/bard.md) (via [Magical Secrets](../../features/other/magical-secrets.md))

Granted by items:

- [The Reviving Hands](https://bg3.wiki/wiki/The_Reviving_Hands) (Recharge: [Long rest](../../core-rules/resting.md))
- [Scroll of Revivify](../../items/consumables/scroll-of-revivify.md)

Other ways to learn:

- [Wizards](../../classes/wizard.md) *cannot* [transcribe](../../core-rules/transcribing-scrolls.md) a [Scroll of Revivify](../../items/consumables/scroll-of-revivify.md) to their spellbooks.

## Notes

- This spell can only target a [Dead](../../conditions/dead.md) or [Downed](../../conditions/downed.md) companion character who does not have the `BLOCK_RESURRECTION` tag.
- The target of Revivify can be relocated within the spell's area of effect.

## Bugs

- The second selection of this spell can also target a dead character. If this is done, they swap positions and only the originally selected dead or downed character is revived.
