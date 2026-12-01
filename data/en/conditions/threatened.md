---
id: threatened
title_en: Threatened
section: conditions
source_url: https://bg3.wiki/wiki/Threatened
source_revision: 445552
source_lastmod: '2026-11-28T13:54:17Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups
- Has tick type
- No stack type
- No stack priority
- Has status properties
- Bugs
- Conditions
uids:
- FLANKED
- FLANKED
---

# Threatened

> This article is about the condition. For items that interact with it, see [Threatened set](https://bg3.wiki/wiki/Threatened_set).

**Threatened**

- An enemy is close. Has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on ranged [Attack Rolls](../core-rules/attacks.md).

## Technical details

UID

`FLANKED`

[Stack ID](https://bg3.wiki/wiki/Stack_ID): `FLANKED`

[Loses duration](../core-rules/conditions.md): N/A

[More properties](https://bg3.wiki/wiki/Status_properties): [DisableCombatlog](https://bg3.wiki/wiki/Status_properties/DisableCombatlog), [DisableOverhead](https://bg3.wiki/wiki/Status_properties/DisableOverhead), [IgnoreResting](https://bg3.wiki/wiki/Status_properties/IgnoreResting)

## Sources of Threatened

- Being within the melee range of a hostile creature in combat.

## Notes

- A creature's melee range can be affected by the [reach](https://bg3.wiki/wiki/Extra_reach) of its melee weapon.
- The condition itself has no effect on attacks against the threatening enemy; the disadvantage only applies to ranged attacks against other creatures. If multiple enemies are in threatening range, then the Threatened creature will have disadvantage on ranged attacks against all creatures.
- However, there is also a separate source of disadvantage ("Target is too close") when making a ranged attack from within 3 m (10 ft) of a target, meaning most creatures will have disadvantage on ranged attacks against a threatening creature.
  - This can be removed by [Crossbow Expert: Point-Blank](https://bg3.wiki/wiki/Crossbow_Expert:_Point-Blank), making it possible to make crossbow attacks without disadvantage against an enemy at close range. This does not work, however, if one is Threatened by multiple creatures.
  - Because of how the "Target is too close" effect is implemented, it is possible for a target to be within an aura with a range of 3 m (10 ft) (such as [Aura of Murder](https://bg3.wiki/wiki/Aura_of_Murder_(Bhaalist_Armour))), while not being close enough to grant disadvantage on ranged attacks. This is because the effect measures the distance from the *centre* of the attacker to the target, while an aura accounts for the size of a creature's hitbox.

## Bugs

- When attacking a very large target, like the [Dominated Red Dragon](https://bg3.wiki/wiki/Dominated_Red_Dragon), multiple parts of it may threaten the attacker at once, as if surrounded by multiple enemies, causing all ranged attacks to have disadvantage. This makes [Crossbow Expert: Point-Blank](https://bg3.wiki/wiki/Crossbow_Expert:_Point-Blank) useless against such targets.
