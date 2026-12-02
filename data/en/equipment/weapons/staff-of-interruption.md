---
id: staff-of-interruption
title_en: Staff of Interruption
section: equipment/weapons
source_url: https://bg3.wiki/wiki/Staff_of_Interruption
source_revision: 423536
source_lastmod: '2026-11-23T11:29:25Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Equipment
- Weapons
- Melee weapons
- Simple weapons
- Quarterstaves
- Rare items
- Sources of Bludgeoning damage
uids:
- MAG_LC_Counterspell_Quarterstaff
- fcbb2c63-ac59-42e0-ad0b-d91cf9a47b60
- MAG_LC_Counterspell_Quarterstaff
properties:
  One-handed damage: 1d6 + 2 (3~8) + Strength modifier Bludgeoning
  Two-handed damage: 1d8 + 2 (3~10) + Strength modifier Bludgeoning
  Details:
  - Quarterstaves
  - 'Rarity: Rare'
  - 'Enchantment: + 2'
  - Versatile
  - Dippable
  - 'Melee: 1.5 m (5 ft)'
  - 'Weight: 1.8 kg (3.6 lb)'
  - 'Price: 190 gp'
  - UID MAG_LC_Counterspell_Quarterstaff UUID fcbb2c63-ac59-42e0-ad0b-d91cf9a47b60 Stats MAG_LC_Counterspell_Quarterstaff
---

# Staff of Interruption

Staff of Interruption is a rare +2 [Quarterstaff](../other/quarterstaves.md) that allows the wielder to cast [Counterspell](../../spells/level-3/counterspell.md) at Level 5.

This staff hums with a disruptive arcane energy that drives nearby spellcasters to distraction

## Properties

- **One-handed damage**: 1d6 + 2 (3~8) + [Strength modifier](../../core-rules/damage.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Two-handed damage**: 1d8 + 2 (3~10) + [Strength modifier](../../core-rules/damage.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**
  - [Quarterstaves](../other/quarterstaves.md)
  - Rarity: Rare
  - Enchantment: **+ 2**
  - [Versatile](../weapon-properties/versatile.md)
  - [Dippable](../../features/actions/dip.md)
  - Melee: 1.5 m (5 ft)
  - Weight: 1.8 kg (3.6 lb)
  - Price: 190 gp
  - UID `MAG_LC_Counterspell_Quarterstaff` UUID `fcbb2c63-ac59-42e0-ad0b-d91cf9a47b60` Stats `MAG_LC_Counterspell_Quarterstaff`

### Special

**The holder of this item gains:**

- **[Counterspell](../../spells/level-3/counterspell.md) (Action)**: Cast as a level 5 spell (Recharge: [Long rest](../../core-rules/resting.md).)

### Weapon actions

*If you have [proficiency](../../core-rules/proficiency.md), equip in **main hand** to gain:*

- **[Topple](../../features/actions/topple.md) (Action)**: Swipe at a creature to knock it [Prone](../../conditions/prone.md). (Recharge: [Short rest](../../core-rules/resting.md).)

## Where to find

- [Old Garlow's Place](https://bg3.wiki/wiki/Old_Garlow's_Place) at X: -55 Y: -1470: Rewarded by [Mayrina](https://bg3.wiki/wiki/Mayrina) after finishing the quest [Help the Hag Survivors](https://bg3.wiki/wiki/Help_the_Hag_Survivors)
- [Old Garlow's Place](https://bg3.wiki/wiki/Old_Garlow's_Place) at X: -55 Y: -1470: Given by [Adrielle](../../creatures/adrielle.md), if [Mayrina](https://bg3.wiki/wiki/Mayrina) is a captive of the Hag after accepting the quest to kill the Hag

## Bugs

- The tooltip states that Counterspell is cast at level 5, but the code uses `TryCounterspellHigherLevel(3)` which causes the roll to only function as if it was cast at level 3.
