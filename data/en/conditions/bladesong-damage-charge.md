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

- A charge that will increase how much damage you deal to enemies by 1d6 [Force](../core-rules/damage-types/force.md) when using [Bladesong Climax](../features/actions/bladesong-climax.md).
- You can accumulate these charges by casting Level 1 spells or above that are not weapon attacks.

## Technical details

UID

`BLADESONG_DAMAGE_CHARGE`

[Stack ID](../core-rules/conditions.md): `BLADESONG_DAMAGE_CHARGE`

[If already applied](../core-rules/conditions.md): add to duration

[More properties](../core-rules/conditions.md): [FreezeDuration](technical/status-properties-freezeduration.md)

## Notes

- Some recastable spells like [Move Moonbeam](../spells/level-2/move-moonbeam.md) or [Activate Witch Bolt](../spells/level-0/activate-witch-bolt.md) do not count towards generating charges. However, the list of exclusions is not comprehensive and other free recasts *do* generate charges such as [Activate Call Lightning](../spells/level-3/activate-call-lightning.md).[1]

## Sources of Bladesong Damage Charge

- [Bladesong](../features/actions/bladesong.md)

## References

1. ↑ From the definition of `IsRecastSpell()` in `Mods/Shared/Scripts/thoth/helpers/CommonConditions.khn`.
