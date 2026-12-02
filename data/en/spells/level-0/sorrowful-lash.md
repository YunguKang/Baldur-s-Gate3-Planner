---
id: sorrowful-lash
title_en: Sorrowful Lash
section: spells/level-0
source_url: https://bg3.wiki/wiki/Sorrowful_Lash
source_revision: 428926
source_lastmod: '2026-11-28T13:24:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Cantrips
- Transmutation spells
- Melee spell attacks
- Bonus actions
- Sources of Piercing damage
- Actions that push or pull
uids:
- Target_MAG_ThornWhip_Sorrow
properties:
  Cost: Bonus Action
  'Damage: 1~4 + modifiers': 1d4 + Spellcasting modifier Piercing
  Details:
  - Melee Spell Attack Roll
  - 'Range: 9 m (30 ft)'
  - 'Pulls: 3 m (10 ft)'
  - 'Recharge: Per turn'
---

# Sorrowful Lash

**Sorrowful Lash** is a [cantrip (Transmutation)](../spells.md). It deals damage to a target and pulls it closer to the caster. It is essentially equivalent to the [Thorn Whip](thorn-whip.md) cantrip, except it uses a [Bonus Action](../../core-rules/resources.md), and base damage does not scale with level.

## Description

Pulls the creature 3 m (10 ft) closer to you.

The target cannot be pulled if it is Huge in size.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Damage: 1~4 + modifiers**: 1d4 + [Spellcasting modifier](../spells.md) [Piercing](../../core-rules/damage-types/piercing.md)
- **Details**
  - Melee Spell [Attack Roll](../../core-rules/attacks.md)
  - Range: 9 m (30 ft)
  - Pulls: 3 m (10 ft)
  - Recharge: Per turn

## Technical details

UID

`Target_MAG_ThornWhip_Sorrow`

Spell flags

[AddFallDamageOnLand](https://bg3.wiki/wiki/AddFallDamageOnLand_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [Temporary](https://bg3.wiki/wiki/Temporary_(spell_flag))

## How to learn

Granted by items:

- [Sorrow](../../equipment/weapons/sorrow.md)

## Notes

- Sorrowful Lash is a [cantrip](../lists/list-of-cantrips.md), rather than a [weapon action](https://bg3.wiki/wiki/Weapon_action), so its attack roll and damage rely on a character's [item spellcasting ability](https://bg3.wiki/wiki/Item_spellcasting_ability), rather than Strength. This also means that it is usable by a character without [proficiency](../../core-rules/proficiency.md) with [glaives](../../equipment/other/glaives.md).
- This is the only cantrip in the game whose damage includes the caster's *spellcasting ability modifier*. Usually, this is only possible through additional passives such as [Agonising Blast](../../features/passive/agonising-blast.md) or [Gregarious Caster](../../features/passive/gregarious-caster.md).
- Despite having a range of 9 m (30 ft), this cantrip actually uses a melee spell attack roll. This means the caster does not suffer [Disadvantage](../../core-rules/advantage.md) when [attacking at close range](https://bg3.wiki/wiki/Target_is_too_close) or [Threatened](../../conditions/threatened.md). It can also trigger features that activate on melee attacks, both from the caster (e.g., [Touch of Death](https://bg3.wiki/wiki/Touch_of_Death)) and the enemy (e.g., [Shield Blow](https://bg3.wiki/wiki/Shield_Blow)).
- The incantation for Sorrowful Lash is the same as for [Thorn Whip](thorn-whip.md): *Fragilo*, Latin for "brittle" or "frail".
