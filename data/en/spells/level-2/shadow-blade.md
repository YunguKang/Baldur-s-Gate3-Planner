---
id: shadow-blade
title_en: Shadow Blade
section: spells/level-2
source_url: https://bg3.wiki/wiki/Shadow_Blade
source_revision: 446661
source_lastmod: '2026-11-28T13:24:19Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 2 Spells
- Illusion spells
- Spells that gain benefits at higher levels
- Bonus actions
- Sources of Psychic damage
- Bugs
- Item summoning actions
uids:
- Shout_ShadowBlade_Class
properties:
  Cost: Bonus Action + Level 2 Spell Slot
  'Damage: 2~16 + modifiers': 2d8 + Strength or Dexterity modifier Psychic
  Details: 'Range: Self'
---

# Shadow Blade

> For the weapon created by this spell, see [Shadow Blade (weapon)](../../equipment/weapons/shadow-blade-weapon.md). For the passive feature, see [Shadow Blade (passive feature)](../../features/passive/shadow-blade-passive-feature.md).

**Shadow Blade** is a [level 2 illusion spell](../spells.md). It creates a [Shadow Blade](../../equipment/weapons/shadow-blade-weapon.md) in the caster's main hand which deals [Psychic](../../core-rules/damage-types/psychic.md) damage.

## Description

Weave a shadowy shortsword in your hand that deals 2d8 [Psychic](../../core-rules/damage-types/psychic.md) damage.

When you use the sword to attack a target that is in [dim light](../../conditions/lightly-obscured.md) or [darkness](../../conditions/heavily-obscured.md), you make the [Attack Roll](../../core-rules/attacks.md) with [Advantage](../../core-rules/advantage.md).

The shadow blade can be unequipped and equipped again, but must remain on the spellcaster's person.*[See: Bugs]*

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md) + [Level 2 Spell Slot](../spells.md)
- **Damage: 2~16 + modifiers**: 2d8 + [Strength or Dexterity modifier](../../equipment/weapon-properties/finesse.md) [Psychic](../../core-rules/damage-types/psychic.md)
- **Details**: Range: Self

## At higher levels

- [Upcasting](../../core-rules/upcasting.md): When you cast this spell using a 3rd or 4th-level spell slot, the damage increases to 3d8 [Psychic](../../core-rules/damage-types/psychic.md).
- [Upcasting](../../core-rules/upcasting.md): When you cast this spell using a 5th or 6th-level spell slot, the damage increases to 4d8 [Psychic](../../core-rules/damage-types/psychic.md).

## Technical details

UID

`Shout_ShadowBlade_Class`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Item: Shadow Blade (weapon)

**[Shadow Blade](../../equipment/weapons/shadow-blade-weapon.md)** – Duration: Until [long rest](../../core-rules/resting.md)

Damage: 2~162d8 [Psychic](../../core-rules/damage-types/psychic.md)

**Properties**

- [Shortswords](../../equipment/other/shortswords.md)
- [Melee](../../lists/list-of-melee-weapons.md)
- [Simple](../../equipment/weapons/weapons.md)
- [One-handed](../../equipment/weapons/weapons.md)

- Price: 65 gp
- Weight: 0.9 kg (1.8 lb)

**Special properties**

-
  - **[Shadow Blade](../../features/passive/shadow-blade-passive-feature.md)**: You have [Advantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md) against Lightly or Heavily Obscured targets when using this blade.

## How to learn

Classes:

- Class level 3: [Sorcerer](../../classes/sorcerer.md), [Warlock](../../classes/warlock.md), and [Wizard](../../classes/wizard.md)
- Class level 7: [Arcane Trickster](../../classes/subclasses/arcane-trickster.md) (via spell replacement)
- Class level 8: [Eldritch Knight](../../classes/subclasses/eldritch-knight.md)

Granted by items:

- [Shadow Blade Ring](../../equipment/rings/shadow-blade-ring.md) (Recharge: [Short rest](../../core-rules/resting.md))

Other ways to learn:

- There are no scrolls available for [wizards](../../classes/wizard.md) to [transcribe](../../core-rules/transcribing-scrolls.md) to their spellbooks.

## Notes

- The caster has innate proficiency with the summoned weapon, so wizards and sorcerers who lack [shortsword](../../equipment/other/shortswords.md) proficiency can still wield it properly.
- A Shadow Blade item produced by this spell remains in the caster's inventory until long rest or until the caster is knocked unconscious, even if unprepared. As such, it can be cast at the beginning of the day and then swapped for a more useful spell later. However, the Shadow Blade's damage reduces to 2d8 [Psychic](../../core-rules/damage-types/psychic.md) upon doing so, treating any upcast version as if cast at 2nd level.

## Bugs

- The spell is not properly included in Arcane Trickster's [illusion and enchantment spell list](../lists/list-of-arcane-trickster-spells.md), but can still be learned at level 7 via spell replacement.
- Having any [hireling](../../core-rules/hirelings.md) cast the spell, then adding any item to their inventory, immediately recalling their soul, and then hiring them again, creates a permanent [Shadow Blade](../../equipment/weapons/shadow-blade-weapon.md) in their inventory, which anyone can use. It is then possible to do this again to have two permanent Shadow Blades and dual wield them. If obtained in this manner, the permanent Shadow Blade only uses the spell's base damage, even if it was originally created via upcasting, and requires [proficiency](../../core-rules/proficiency.md) to wield properly. These permanent Shadow Blades do not properly function with various effects, such as [Battlemage's Power](https://bg3.wiki/wiki/Battlemage's_Power).
