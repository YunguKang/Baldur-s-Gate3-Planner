---
id: bhaals-boon
title_en: Bhaal's Boon
section: conditions
source_url: https://bg3.wiki/wiki/Bhaal's_Boon
source_revision: 448652
source_lastmod: '2026-11-28T13:57:03Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No tick type (temp)
- No stack priority (temp)
- Has stack type
- Has status properties
- Bugs
- Conditions
uids:
- BHAALS_BOON_SLAYER
- BHAALS_BOON_SLAYER
---

# Bhaal's Boon

**Bhaal's Boon**

- Bhaal revels in the affected entity's gift for murder, granting it a +1 bonus to [Armour Class](https://bg3.wiki/wiki/Armour_Class) per marked kill.
- 1 point of this bonus Armour Class is lost each time the Slayer avoids an attack.*[See: Bugs]*

## Technical details

UID

`BHAALS_BOON_SLAYER`

[Stack ID](https://bg3.wiki/wiki/Stack_ID): `BHAALS_BOON_SLAYER`

[If already applied](https://bg3.wiki/wiki/Conditions#Stack_type): add to duration

[More properties](https://bg3.wiki/wiki/Status_properties): [FreezeDuration](https://bg3.wiki/wiki/Status_properties/FreezeDuration), [MultiplyEffectsByDuration](https://bg3.wiki/wiki/Status_properties/MultiplyEffectsByDuration)

## Bugs

- Stacks of this condition are removed in far more circumstances than they should be which makes it nearly impossible to accumulate stacks.
  - Whenever a condition of any type is removed from the Slayer, the number of stacks will decrement. Many features involve hidden technical conditions that are applied and removed frequently. In particular, every attack made with [Extra Attack](https://bg3.wiki/wiki/Extra_Attack) involves applying and removing hidden technical conditions which track the extra attacks. As a result, simply attacking causes the stacks to decrement, often immediately after acquiring the first stack.

## Sources of Bhaal's Boon

- [Let the Slaughter Begin](https://bg3.wiki/wiki/Let_the_Slaughter_Begin)
