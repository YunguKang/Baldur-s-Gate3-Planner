---
id: compelled-to-duel
title_en: Compelled to Duel
section: conditions
source_url: https://bg3.wiki/wiki/Compelled_to_Duel
source_revision: 446396
source_lastmod: '2026-11-28T13:55:06Z'
retrieved: '2026-12-02'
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
- MAG_LEGENDARY_COMPELLED_DUEL
- COMPELLED_DUEL
---

# Compelled to Duel

**Compelled to Duel**

- Has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Attack Rolls](https://bg3.wiki/wiki/Attack_Rolls) against anyone but the caster. Might start [Bleeding](https://bg3.wiki/wiki/Bleeding) if struck by the Dueller.

## Technical details

UID

`MAG_LEGENDARY_COMPELLED_DUEL`

[Stack ID](https://bg3.wiki/wiki/Stack_ID): `COMPELLED_DUEL`

[Status groups](https://bg3.wiki/wiki/Status_groups): [SG_Taunted](https://bg3.wiki/wiki/SG_Taunted)

[More properties](https://bg3.wiki/wiki/Status_properties): [LoseControl](https://bg3.wiki/wiki/Status_properties/LoseControl), [LoseControlFriendly](https://bg3.wiki/wiki/Status_properties/LoseControlFriendly), [OverheadOnTurn](https://bg3.wiki/wiki/Status_properties/OverheadOnTurn)

## Notes

- An affected party member is fully controlled by the game's AI, which may behave in unexpected ways.
- "The Dueller" was the original name for [Duellist's Prerogative](https://bg3.wiki/wiki/Duellist%27s_Prerogative). As such, this condition requires attacks from the Duellist's Prerogative in order to apply Bleeding.

## Bugs

- This condition uses [Compelled Duel](https://bg3.wiki/wiki/Compelled_Duel_(condition)) as a parent but does not change the check which imposes Disadvantage on the attacker against anyone but the caster. As a result, the attacker will have Disadvantage against *every* target, even the caster of this effect.

## Sources of Compelled to Duel

- [Challenge to Duel](https://bg3.wiki/wiki/Challenge_to_Duel)

## Conditions with the same stack ID

Conditions with the

stack ID

COMPELLED_DUEL

, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| [Compelled Duel](https://bg3.wiki/wiki/Compelled_Duel_(condition)) | • Has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Attack Rolls](https://bg3.wiki/wiki/Attack_Rolls) against anyone but the caster. |
| Compelled to Duel | • Has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Attack Rolls](https://bg3.wiki/wiki/Attack_Rolls) against anyone but the caster. Might start [Bleeding](https://bg3.wiki/wiki/Bleeding) if struck by the Dueller. |
