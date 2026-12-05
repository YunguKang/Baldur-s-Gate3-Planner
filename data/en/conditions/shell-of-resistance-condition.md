---
id: shell-of-resistance-condition
title_en: Shell of Resistance (condition)
section: conditions
source_url: https://bg3.wiki/wiki/Shell_of_Resistance_(condition)
source_revision: 436908
source_lastmod: '2026-11-28T13:56:25Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups
- No tick type
- Has stack type
- Has stack priority
- No status properties
- Bugs
- Conditions with shared stack IDs
- Conditions
uids:
- WYR_GORTASH_SHIELD_BUFF
- WYR_GORTASH_SHIELD
---

# Shell of Resistance (condition)

**Shell of Resistance**

- Gortash has [Immunity](../core-rules/resistances.md) to [Thunder](../core-rules/damage-types/thunder.md) damage, [Resistance](../core-rules/resistances.md) to physical and elemental damage for one turn,*[See: Bugs]* an extra [Bonus Action](../core-rules/resources.md) and 3 m (10 ft) extra [Movement Speed](../core-rules/resources.md).

## Technical details

UID

`WYR_GORTASH_SHIELD_BUFF`

[Stack ID](../core-rules/conditions.md): `WYR_GORTASH_SHIELD`

[Loses duration](../core-rules/conditions.md): start of turn

[If already applied](../core-rules/conditions.md): replace current

[Stack priority](../core-rules/conditions.md): 2

## Notes

- Gortash receives:
  - Immunity to [Fire](../core-rules/damage-types/fire.md) and [Thunder](../core-rules/damage-types/thunder.md) damage.
  - Resistance to [Bludgeoning](../core-rules/damage-types/bludgeoning.md), [Piercing](../core-rules/damage-types/piercing.md), [Slashing](../core-rules/damage-types/slashing.md), [Cold](../core-rules/damage-types/cold.md), [Lightning](../core-rules/damage-types/lightning.md), [Poison](../core-rules/damage-types/poison.md), [Necrotic](../core-rules/damage-types/necrotic.md), and [Radiant](../core-rules/damage-types/radiant.md) damage.
- Although it's often referred to as "elemental damage," Gortash does not receive resistance to [Acid](../core-rules/damage-types/acid.md) damage.

## Bugs

- Gortash becomes immune to [Fire](../core-rules/damage-types/fire.md) damage as well, despite not being mentioned in the tooltip. This may be related to `WYR_GORTASH_SHIELD_BUFF_TACTICIAN` which is a condition that exists in the game files but is never applied and seems to have an incomplete definition. It was presumably meant to grant Gortash immunity to Thunder and Fire on Tactician and Honour [difficulties](../core-rules/difficulty.md) only; instead, both immunities are granted by the regular version, which is applied across all difficulty modes.

## Sources of Shell of Resistance

- [Shell of Resistance](../features/actions/shell-of-resistance.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `WYR_GORTASH_SHIELD`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| [Malfunctioning Shell of Resistance](malfunctioning-shell-of-resistance-condition.md) | • The [Micromodron Force Curtain](../world/micromodron-force-curtain.md) malfunctioned, making this character [vulnerable](../core-rules/resistances.md) to elemental damage for one turn. |
| Shell of Resistance | • Gortash has [Immunity](../core-rules/resistances.md) to [Thunder](../core-rules/damage-types/thunder.md) damage, [Resistance](../core-rules/resistances.md) to physical and elemental damage for one turn,*[See: Bugs]* an extra [Bonus Action](../core-rules/resources.md) and 3 m (10 ft) extra [Movement Speed](../core-rules/resources.md). |
