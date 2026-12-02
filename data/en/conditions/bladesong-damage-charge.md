---
id: bladesong-damage-charge
title_en: Bladesong Damage Charge
section: conditions
source_url: https://bg3.wiki/wiki/Bladesong_Damage_Charge
source_revision: 442216
source_lastmod: '2026-11-28T13:57:05Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No tick type (temp)
- No stack priority (temp)
- Has stack type
- Has status properties
- Conditions
- Patch 8 content
uids:
- BLADESONG_DAMAGE_CHARGE
- BLADESONG_DAMAGE_CHARGE
---

# Bladesong Damage Charge

**Bladesong Damage Charge**

- A charge that will increase how much damage you deal to enemies by 1d6 [Force](https://bg3.wiki/wiki/Force) when using [Bladesong Climax](https://bg3.wiki/wiki/Bladesong_Climax).
- You can accumulate these charges by casting Level 1 spells or above that are not weapon attacks.

## Technical details

UID

`BLADESONG_DAMAGE_CHARGE`

[Stack ID](https://bg3.wiki/wiki/Stack_ID): `BLADESONG_DAMAGE_CHARGE`

[If already applied](https://bg3.wiki/wiki/Conditions#Stack_type): add to duration

[More properties](https://bg3.wiki/wiki/Status_properties): [FreezeDuration](https://bg3.wiki/wiki/Status_properties/FreezeDuration)

## Notes

- Some recastable spells like [Move Moonbeam](https://bg3.wiki/wiki/Move_Moonbeam) or [Activate Witch Bolt](https://bg3.wiki/wiki/Activate_Witch_Bolt) do not count towards generating charges. However, the list of exclusions is not comprehensive and other free recasts *do* generate charges such as [Activate Call Lightning](https://bg3.wiki/wiki/Activate_Call_Lightning).[1]

## Sources of Bladesong Damage Charge

- [Bladesong](https://bg3.wiki/wiki/Bladesong)

## References

1. ↑ From the definition of `IsRecastSpell()` in `Mods/Shared/Scripts/thoth/helpers/CommonConditions.khn`.
