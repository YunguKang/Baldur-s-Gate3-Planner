---
id: within-the-mind-sanctuary
title_en: Within the Mind Sanctuary
section: conditions
source_url: https://bg3.wiki/wiki/Within_the_Mind_Sanctuary
source_revision: 445703
source_lastmod: '2026-11-28T13:55:06Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- Condition pages with honour properties
- No status groups
- Has tick type
- No stack type
- Has stack priority
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- TAD_MIND_SANCTUARY
- TAD_MIND_SANCTUARY
---

# Within the Mind Sanctuary

**Within the Mind Sanctuary**

- Affected entity can take actions and bonus actions interchangeably, as long as it stays within the mind sanctuary.
- After using both action and bonus action, this condition ends and the affected entity gains the [Mind Sanctuary: Depleted](mind-sanctuary-depleted.md) condition.

### Honour mode

- Within the Mind Sanctuary instead grants [Mind Sanctuary: Haste](mind-sanctuary-haste.md) and prevents other sources of [Hastened](hastened-condition.md) or [Slowed](slowed.md) from affecting creatures within it.

## Technical details

UID

`TAD_MIND_SANCTUARY`

[Stack ID](../core-rules/conditions.md): `TAD_MIND_SANCTUARY`

[Loses duration](../core-rules/conditions.md): N/A

[Stack priority](../core-rules/conditions.md): 1

[More properties](../core-rules/conditions.md): [DisableCombatlog](technical/status-properties-disablecombatlog.md)

### Honour mode

[Stack priority](../core-rules/conditions.md): 15

## Condition: Mind Sanctuary: Depleted

**[Mind Sanctuary: Depleted](mind-sanctuary-depleted.md)**

Duration: 1 turn

- You cannot benefit more from Mind Sanctuary this turn.

## Condition: Mind Sanctuary: Haste

**[Mind Sanctuary: Haste](mind-sanctuary-haste.md)**

Duration: 1 turn

- Affected entity has a +2 bonus to [Armour Class](../core-rules/armour-class.md), [Advantage](../core-rules/advantage.md) on [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md), its [Movement Speed](../core-rules/resources.md) increases by 9 m (30 ft),*[[See: Bugs](mind-sanctuary-haste.md)]* and it can take one additional [Action](../core-rules/resources.md) per turn.
- When the condition ends, the creature becomes [Lethargic](lethargic.md).*[[See: Bugs](mind-sanctuary-haste.md)]*
- A Hastened creature can not use [Extra Attack](../features/passive/extra-attack.md) with its additional action.

## Sources of Within the Mind Sanctuary

- [Mind Sanctuary](../spells/areas/mind-sanctuary-area.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `TAD_MIND_SANCTUARY`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| [Mind Sanctuary: Depleted](mind-sanctuary-depleted.md) | • You cannot benefit more from Mind Sanctuary this turn. |
| Within the Mind Sanctuary | • Affected entity can take actions and bonus actions interchangeably, as long as it stays within the mind sanctuary.<br>• After using both action and bonus action, this condition ends and the affected entity gains the [Mind Sanctuary: Depleted](mind-sanctuary-depleted.md) condition. |
