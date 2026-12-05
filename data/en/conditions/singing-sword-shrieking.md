---
id: singing-sword-shrieking
title_en: 'Singing Sword: Shrieking'
section: conditions
source_url: https://bg3.wiki/wiki/Singing_Sword:_Shrieking
source_revision: 447846
source_lastmod: '2026-11-28T13:55:31Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No tick type (temp)
- Has stack type
- Has stack priority
- Has status properties
- Bugs
- Conditions with shared stack IDs
- Conditions
uids:
- MAG_HARPERS_SINGING_SWORD_SHRIEKING_AURA
- MAG_HARPERS_SINGING_SWORD_SINGING_AURA
---

# Singing Sword: Shrieking

**Singing Sword: Shrieking**

- Enemies within 6 m (20 ft) of range have **1d4** penalty to all*[See: Bugs]* [Saving Throws](../core-rules/saving-throws.md) and [Attack Rolls](../core-rules/attacks.md) and take an additional 1d4 [Thunder](../core-rules/damage-types/thunder.md) damage.

## Technical details

UID

`MAG_HARPERS_SINGING_SWORD_SHRIEKING_AURA`

[Stack ID](../core-rules/conditions.md): `MAG_HARPERS_SINGING_SWORD_SINGING_AURA`

[If already applied](../core-rules/conditions.md): replace current

[Stack priority](../core-rules/conditions.md): 1

[More properties](../core-rules/conditions.md): [BringIntoCombat](technical/status-properties-bringintocombat.md), [InitiateCombat](technical/status-properties-initiatecombat.md)

## Condition: Singing Sword: Shriek

**[Singing Sword: Shriek](singing-sword-shriek.md)**

Radius: 6 m (20 ft)

- Affected entity has **1d4** penalty to all*[[See: Bugs](singing-sword-shriek.md)]* [Saving Throws](../core-rules/saving-throws.md) and [Attack Rolls](../core-rules/attacks.md). When it is damaged, it takes an additional 1d4 [Thunder](../core-rules/damage-types/thunder.md) damage.

## Bugs

- The in-game tooltip specifies that Shriek applies the penalty to mental [Saving Throws](../core-rules/saving-throws.md) but it actually applies to all saving throws *and* attack rolls.
- The 1d4 [Thunder](../core-rules/damage-types/thunder.md) damage does not trigger items or effects which require thunder damage, such as [Hat of Storm Scion's Power](../equipment/headwear/hat-of-storm-scions-power.md), [Gloves of Belligerent Skies](../equipment/handwear/gloves-of-belligerent-skies.md), or [Prophecy: Thunderous Applause](prophecy-thunderous-applause.md) regardless of whether the character triggering the damage has the item/effect or is the character activating [Phalar Aluve: Shriek](../features/actions/phalar-aluve-shriek.md). This is because the thunder damage dealt to the enemy is from a passive effect placed *on* the enemy, rather than originating from the attacker which is necessary to trigger any such items or effect.
  - This effect is changed in *Honour* difficulty, and functions as expected.

## Sources of Singing Sword: Shrieking

- [Phalar Aluve: Shriek](../features/actions/phalar-aluve-shriek.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `MAG_HARPERS_SINGING_SWORD_SINGING_AURA`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| Singing Sword: Shrieking | • Enemies within 6 m (20 ft) of range have **1d4** penalty to all*[See: Bugs]* [Saving Throws](../core-rules/saving-throws.md) and [Attack Rolls](../core-rules/attacks.md) and take an additional 1d4 [Thunder](../core-rules/damage-types/thunder.md) damage. |
| [Singing Sword: Singing](singing-sword-singing.md) | • All allies within 6 m (20 ft) of range have 1d4 bonus to [Attack Rolls](../core-rules/attacks.md) and [Saving Throws](../core-rules/saving-throws.md). |
