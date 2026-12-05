---
id: shadow-possession
title_en: Shadow Possession
section: conditions
source_url: https://bg3.wiki/wiki/Shadow_Possession
source_revision: 445303
source_lastmod: '2026-11-28T13:55:31Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- Has status groups
- Has status properties
- Bugs
- Conditions with shared stack IDs
- Conditions
uids:
- MAG_DEATH_DO_SHADOW_POSSESION
- CROWN_OF_MADNESS
---

# Shadow Possession

**Shadow Possession**

- Affected entity is possessed by frenzied shadows and will attack the nearest creature. Its weapon attacks deal an additional 1d4 [Necrotic](../core-rules/damage-types/necrotic.md) damage.

[Cursed](technical/cursed-status-group.md)

## Technical details

UID

`MAG_DEATH_DO_SHADOW_POSSESION`

[Stack ID](../core-rules/conditions.md): `CROWN_OF_MADNESS`

[Status groups](../core-rules/status-groups.md): [SG_Condition](technical/sg-condition.md), [SG_Mad](technical/sg-mad.md), [SG_Cursed](https://bg3.wiki/wiki/SG_Cursed), [SG_Possessed](https://bg3.wiki/wiki/SG_Possessed)

[More properties](../core-rules/conditions.md): [ApplyToDead](technical/status-properties-applytodead.md), [InitiateCombat](technical/status-properties-initiatecombat.md), [LoseControl](technical/status-properties-losecontrol.md), [OverheadOnTurn](technical/status-properties-overheadonturn.md)

## Notes

- An affected party member is fully controlled by the game's AI, which may behave in unexpected ways.

## Bugs

- When revived, this condition *should* force the affected character to spend each turn attacking the nearest creature (friend or foe). However, it is instantly removed from the wearer upon leaving the [Downed](downed.md) state.

## Sources of Shadow Possession

- [After Death Do Us Part](../features/passive/after-death-do-us-part-passive-feature.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `CROWN_OF_MADNESS`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| [Berserk](berserk-condition.md) | • A frenetic rage racks the affected entity's flesh. Its [Multiattacks](../features/actions/multiattack-flesh.md) each deal an additional 1d8 [Bludgeoning](../core-rules/damage-types/bludgeoning.md) damage and knocks targets [Prone](prone.md)<br>• It also gains [Resistance](../core-rules/resistances.md) to Slashing, Piercing, and Bludgeoning damage, and has [Advantage](../core-rules/advantage.md) on Strength [Checks](../core-rules/abilities.md) and [Saving Throws](../core-rules/saving-throws.md).<br>• This frenzy ends if the affected entity regains all its hit points. |
| [Crown of Madness](crown-of-madness-condition.md) | • Instilled with magical madness. Will attack the nearest creature, other than the spellcaster. |
| Shadow Possession | • Affected entity is possessed by frenzied shadows and will attack the nearest creature. Its weapon attacks deal an additional 1d4 [Necrotic](../core-rules/damage-types/necrotic.md) damage. |
