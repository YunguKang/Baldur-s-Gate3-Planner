---
id: armour-of-agathys
title_en: Armour of Agathys
section: spells/level-1
source_url: https://bg3.wiki/wiki/Armour_of_Agathys
source_revision: 446559
source_lastmod: '2026-11-28T13:21:52Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells that last until long rest
- Spells
- Level 1 Spells
- Abjuration spells
- Spells that gain benefits at higher levels
- Actions
- Sources of Cold damage
- Bugs
- Sources of Temporary HP
uids:
- Shout_ArmorOfAgathys
properties:
  Cost: Action + Level 1 Spell Slot
  'Damage: 5': 5 Cold (When hit by a melee attack)
  Details: 'Range: Self'
---

# Armour of Agathys

**Armour of Agathys** is a [level 1 abjuration spell](../spells.md). It allows spellcasters to create a spectral armour of frost that covers the caster and their equipment. This armour provides additional [Hit Points](../../core-rules/hit-points.md) to the caster and damages hostile targets while the added hit points are present.

## Description

Gain 5 [temporary hit points](../../core-rules/hit-points.md) and deal 5 [Cold](../../core-rules/damage-types/cold.md) damage to any creature that hits you with a melee attack.

Can only have [Temporary Hit Points](../../core-rules/hit-points.md) from one source.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 1 Spell Slot](../spells.md)
- **Damage: 5**: 5 [Cold](../../core-rules/damage-types/cold.md) (When hit by a melee attack)
- **Details**: Range: Self

## At higher levels

[Upcasting](../../core-rules/upcasting.md): Gain an additional 5 [temporary hit points](../../core-rules/hit-points.md) and deal an additional 5 [Cold](../../core-rules/damage-types/cold.md) damage per level.

## Technical details

UID

`Shout_ArmorOfAgathys`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Armour of Agathys

**[Armour of Agathys](https://bg3.wiki/wiki/Armour_of_Agathys_(condition))**

Duration: Until [long rest](../../core-rules/resting.md)

- Gained 5 × spell level [temporary hit points](../../core-rules/hit-points.md). If hit with a melee attack, the attacker takes 5 × spell level [Cold](../../core-rules/damage-types/cold.md) damage. This effect ends when the temporary hit points are lost.

## How to learn

Classes:

- Class level 1: [Warlock](../../classes/warlock.md) and [Draconic Bloodline](../../classes/subclasses/draconic-bloodline.md) (White/Cold Ancestry)
- Class level 6: [College of Lore](../../classes/subclasses/college-of-lore.md) (via [Magical Secrets](../../features/other/magical-secrets.md))
- Class level 10: [Bard](../../classes/bard.md) (via [Magical Secrets](../../features/other/magical-secrets.md))

Granted by feats: [Magic Initiate: Warlock](../../features/passive/magic-initiate-warlock.md)

Granted by items:

- [Icebite Robe](../../equipment/armour/icebite-robe.md) (Recharge: [Long rest](../../core-rules/resting.md))

Other ways to learn:

- There are no scrolls available for [wizards](../../classes/wizard.md) to [transcribe](../../core-rules/transcribing-scrolls.md) to their spellbooks. [Scroll of Armour of Agathys](https://bg3.wiki/wiki/Scroll_of_Armour_of_Agathys) has been entirely removed from the game.

## Notes

- The [temporary hit points](../../core-rules/hit-points.md) from [Symbiotic Entity](../../features/actions/symbiotic-entity.md) can be used to increase the temporary hit points from Armour of Agathys if the former are greater than the latter. Otherwise, most sources of temporary hit points treat this spell like any other source of temporary hit points:
  - If they are lower than the *maximum* hit points granted by Armor of Agathys, they do nothing.
  - If they are higher than the *maximum* hit points granted by Armor of Agathys, they replace the temporary hit points and end Armor of Agathys.
- The incantation for Armour of Agathys is *Mactē Virtutē*, the Latin command "honour with virtue!"
- If cast via the [Icebite Robe](../../equipment/armour/icebite-robe.md), the spell ends if the Icebite Robe is unequipped.

## Bugs

- When upcast to either spell slot level 3 or 4, the tooltip description incorrectly references the condition applied by the spell slot level 1 version.
