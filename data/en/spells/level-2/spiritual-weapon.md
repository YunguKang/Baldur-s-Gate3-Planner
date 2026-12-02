---
id: spiritual-weapon
title_en: Spiritual Weapon
section: spells/level-2
source_url: https://bg3.wiki/wiki/Spiritual_Weapon
source_revision: 434194
source_lastmod: '2026-11-28T13:23:58Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 2 Spells
- Evocation spells
- Spells that gain benefits at higher levels
- Bonus actions
- Sources of Force damage
uids:
- Target_SpiritualWeapon
properties:
  Cost: Bonus Action + Level 2 Spell Slot
  'Damage: 2~9 + modifiers': 1d8 + 1 + Spellcasting modifier Force
  Details:
  - 'Range: 18 m (60 ft)'
  - 'Duration: 10 turns'
---

# Spiritual Weapon

> This article is about the base spell. For other uses, see [Spiritual Weapon (disambiguation)](https://bg3.wiki/wiki/Spiritual_Weapon_(disambiguation)).

**Spiritual Weapon** is a [level 2 evocation spell](../spells.md). It summons a floating weapon that can attack enemies. The caster can choose between several different weapons, and each has a different [weapon action](https://bg3.wiki/wiki/Weapon_action).

## Description

Summon a floating, spectral weapon that attacks your enemies alongside you.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md) + [Level 2 Spell Slot](../spells.md)
- **Damage: 2~9 + modifiers**: 1d8 + 1 + [Spellcasting modifier](../spells.md) [Force](../../core-rules/damage-types/force.md)
- **Details**
  - Range: 18 m (60 ft)
  - Duration: 10 turns

## At higher levels

[Upcasting](../../core-rules/upcasting.md): For every 2 spell slot levels higher than 2nd, the weapon gains 8 [hit points](../../core-rules/hit-points.md) and deals an additional 1d8 [Force](../../core-rules/damage-types/force.md) damage.

## Technical details

UID

`Target_SpiritualWeapon`

Spell flags

CannotTargetCharacter, CannotTargetItems, [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsLinkedSpellContainer](https://bg3.wiki/wiki/IsLinkedSpellContainer_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Variants

- [Spiritual Weapon: Greataxe](https://bg3.wiki/wiki/Spiritual_Weapon:_Greataxe)
- [Spiritual Weapon: Greatsword](https://bg3.wiki/wiki/Spiritual_Weapon:_Greatsword)
- [Spiritual Weapon: Halberd](https://bg3.wiki/wiki/Spiritual_Weapon:_Halberd)
- [Spiritual Weapon: Maul](https://bg3.wiki/wiki/Spiritual_Weapon:_Maul)
- [Spiritual Weapon: Spear](https://bg3.wiki/wiki/Spiritual_Weapon:_Spear)
- [Spiritual Weapon: Trident](https://bg3.wiki/wiki/Spiritual_Weapon:_Trident)

## How to learn

Classes:

- Class level 3: [Cleric](../../classes/cleric.md) and [War Domain](../../classes/subclasses/war-domain.md) (Domain Spell)
- Class level 5: [Oath of the Crown](../../classes/subclasses/oath-of-the-crown.md) (Oath Spell)
- Class level 6: [College of Lore](../../classes/subclasses/college-of-lore.md) (via [Magical Secrets](../../features/other/magical-secrets.md))
- Class level 10: [Bard](../../classes/bard.md) (via [Magical Secrets](../../features/other/magical-secrets.md))

Granted by items:

- [Sethan](../../equipment/weapons/sethan.md)
- [Harper Sacredstriker](../../equipment/weapons/harper-sacredstriker.md)

## Notes

- The summoned weapon rolls its own initiative (with a +0 bonus) and acts on its own turn rather than the summoner's turn.
- The weapon is [Ethereal](https://bg3.wiki/wiki/Ethereal), [Immune](../../core-rules/damage.md) to [Psychic](../../core-rules/damage-types/psychic.md) and [Poison](../../core-rules/damage-types/poison.md) damage, and [Resistant](../../core-rules/damage.md) to all other Damage Types.
- Each spiritual weapon lasts for 10 turns, and only one Spiritual Weapon may be summoned at any time.
- The caster's [spellcasting modifier](../spells.md) is added to both the damage and attack rolls of the summoned Spiritual Weapon.
  - If the caster has [multiclassed](../../classes/classes.md), the spellcasting modifier of the newest caster class is used.
- The caster's [proficiency bonus](../../core-rules/proficiency.md) is also added to the summoned weapon's [Attack Rolls](../../core-rules/attacks.md).
- On the other hand, the [weapon action DC](../../core-rules/dice-rolls.md) of the summoned weapon (used for example by [Spiritual Weapon: Spear](https://bg3.wiki/wiki/Spiritual_Weapon:_Spear) to inflict [Gaping Wounds](../../conditions/gaping-wounds.md) with [Piercing Strike](../../features/actions/piercing-strike.md)) is fixed at 12 and does not benefit from the caster's spellcasting modifier.
- The greataxe, greatsword, and halberd variants of **Spiritual Weapon** are functionally identical and all have [Lacerate](../../features/actions/lacerate.md). The spear and trident variants are functionally identical and both have [Piercing Strike](../../features/actions/piercing-strike.md). The maul variant has [Concussive Smash](../../features/actions/concussive-smash.md).
- Spiritual Weapons cannot make opportunity attacks.
- Spiritual Weapons are capable of opening and closing doors.
- The incantation for Spiritual Weapon is **Ex Textura**, Latin for *"From the weave"*.

- Condition desired:
  - [Gaping Wounds](../../conditions/gaping-wounds.md) → Trident, Spear
  - [Bleeding](../../conditions/bleeding.md) → Greataxe, Greatsword, Halberd
  - [Dazed](../../conditions/dazed.md) → Maul
