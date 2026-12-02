---
id: staff-of-the-ram
title_en: Staff of the Ram
section: equipment/weapons
source_url: https://bg3.wiki/wiki/Staff_of_the_Ram
source_revision: 438354
source_lastmod: '2026-11-23T11:29:25Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Item multi-id listings
- Bugs
- Equipment
- Weapons
- Melee weapons
- Simple weapons
- Quarterstaves
- Very rare items
- Sources of Bludgeoning damage
uids:
- S_LOW_JaheirasHouse_StaffOfTheRam
- f6b9701c-66ca-43d1-adea-2e5b443fa35d
- MAG_LC_OfTheRam_Quarterstaff
- MAG_LC_OfTheRam_Quarterstaff
- be48362b-f8f7-499d-ae64-156374852387
- MAG_LC_OfTheRam_Quarterstaff
properties:
  One-handed damage: 1d6 + 2 (3~8) + Strength modifier Bludgeoning
  Two-handed damage: 1d8 + 2 (3~10) + Strength modifier Bludgeoning
  Details:
  - Quarterstaves
  - 'Rarity: Very rare'
  - 'Enchantment: + 2'
  - Versatile
  - 'Melee: 1.5 m (5 ft)'
  - 'Weight: 1.8 kg (3.6 lb)'
  - 'Price: 480 gp'
  - UID S_LOW_JaheirasHouse_StaffOfTheRam UUID f6b9701c-66ca-43d1-adea-2e5b443fa35d Stats MAG_LC_OfTheRam_Quarterstaff
  - UID MAG_LC_OfTheRam_Quarterstaff UUID be48362b-f8f7-499d-ae64-156374852387 Stats MAG_LC_OfTheRam_Quarterstaff
---

# Staff of the Ram

> For the passive feature, see [Staff of the Ram (passive feature)](../../features/passive/staff-of-the-ram-passive-feature.md).

The Staff of the Ram is a +2 [Quarterstaff](../other/quarterstaves.md) that can [Stun](../../conditions/stunned.md) and push back a target on a hit.

Fashioned by some unknown archmage - no identifying insignia is forthcoming. The staff thrums with a slow, ferocious pulse that draws its concussive power from the spiral-horned creatures that gave the weapon its name

## Properties

- **One-handed damage**: 1d6 + 2 (3~8) + [Strength modifier](../../core-rules/damage.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Two-handed damage**: 1d8 + 2 (3~10) + [Strength modifier](../../core-rules/damage.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**
  - [Quarterstaves](../other/quarterstaves.md)
  - Rarity: Very rare
  - Enchantment: **+ 2**
  - [Versatile](../weapon-properties/versatile.md)
  - Melee: 1.5 m (5 ft)
  - Weight: 1.8 kg (3.6 lb)
  - Price: 480 gp
  - UID `S_LOW_JaheirasHouse_StaffOfTheRam` UUID `f6b9701c-66ca-43d1-adea-2e5b443fa35d` Stats `MAG_LC_OfTheRam_Quarterstaff`
  - UID `MAG_LC_OfTheRam_Quarterstaff` UUID `be48362b-f8f7-499d-ae64-156374852387` Stats `MAG_LC_OfTheRam_Quarterstaff`

### Special

**The holder of this item gains:**

- **[Staff of the Ram](../../features/passive/staff-of-the-ram-passive-feature.md)**: Once per turn, the blow possibly knocks a foe back 2 m (7 ft) and [Stuns](../../conditions/stunned.md) them. This has no effect on dragons or Huge creatures.

### Weapon actions

*If you have [proficiency](../../core-rules/proficiency.md), equip in **main hand** to gain:*

- **[Topple](../../features/actions/topple.md) (Action)**: Swipe at a creature to knock it [Prone](../../conditions/prone.md). (Recharge: [Short rest](../../core-rules/resting.md).)

## Where to find

- [Elerrathin's Home](https://bg3.wiki/wiki/Elerrathin's_Home) X: -1572 Y: 976: in an opulent chest in the basement

## Notes

- The chest containing this weapon is in a room behind a locked (DC 18 [Sleight of Hand](../../core-rules/skills/sleight-of-hand.md) [Check](../../core-rules/abilities.md)) bookcase.

*Notes included from [Staff of the Ram (passive feature)](../../features/passive/staff-of-the-ram-passive-feature.md):*

- Staff of the Ram does not actually require a hit to trigger, and displays a saving throw roll in the combat log after every attack (and many actions) made by the wielder of this weapon. Casting [Shillelagh](../../spells/level-0/shillelagh.md) while wielding it causes the effect to target the wielder, but it does nothing on a failed save.

## Bugs

- From examining this weapon's game code it appears it should deal an additional 1d6 [Force](../../core-rules/damage-types/force.md), but is not present on the item when acquired through normal in-game means. This can be fixed by recruiting a [hireling](../../core-rules/hirelings.md), having them equip the staff, dismissing them to the Fugue Plane, then recruiting them again. The version of the staff the hireling spawns back in with does have the additional 1d6 [Force](../../core-rules/damage-types/force.md) damage.
- Another method to force the game to spawn the staff with the additional 1d6 [Force](../../core-rules/damage-types/force.md) damage is to duplicate it using the [Invoke Duplicity](../../features/actions/invoke-duplicity.md) exploit.
