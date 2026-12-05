---
id: pact-weapon
title_en: Pact Weapon
section: conditions
source_url: https://bg3.wiki/wiki/Pact_Weapon
source_revision: 444919
source_lastmod: '2026-11-28T13:54:32Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- Has status groups
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- PACT_BLADE
- PACT_BLADE
---

# Pact Weapon

**Pact Weapon**

- The warlock bound to this weapon is always [Proficient](../core-rules/proficiency.md) with it. The weapon's damage is magical.
- The weapon uses the caster's [Charisma modifier](../core-rules/abilities.md) for [Attack Rolls](../core-rules/attacks.md) and damage rolls.
- Prevents the weapon from being dropped or otherwise disarmed.

## Technical details

UID

`PACT_BLADE`

[Stack ID](../core-rules/conditions.md): `PACT_BLADE`

[Status groups](../core-rules/status-groups.md): [SG_RemoveOnRespec](technical/sg-removeonrespec.md)

[More properties](../core-rules/conditions.md): [IgnoreResting](technical/status-properties-ignoreresting.md)

## Sources of Pact Weapon

- [Pactbound Battleaxe](../equipment/weapons/pactbound-battleaxe.md)
- [Pactbound Glaive](../equipment/weapons/pactbound-glaive.md)
- [Pactbound Greatsword](../equipment/weapons/pactbound-greatsword.md)
- [Pactbound Rapier](../equipment/weapons/pactbound-rapier.md)
- [Pactbound Trident](../equipment/weapons/pactbound-trident.md)
- [Pactbound Warhammer](../equipment/weapons/pactbound-warhammer.md)
- [Bind Pact Weapon](../features/actions/bind-pact-weapon.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `PACT_BLADE`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| [Hexed Weapon](hexed-weapon.md) | • The warlock bound to this weapon is always [Proficient](../core-rules/proficiency.md) with it.<br>• The weapon's damage is magical and uses the warlock's [Charisma](../core-rules/abilities/charisma.md) modifier.<br>• When the warlock attacks with this weapon, there is a chance that [Hexblade's Curse](hexblades-curse-condition.md) will be applied to the target. |
| Pact Weapon | • The warlock bound to this weapon is always [Proficient](../core-rules/proficiency.md) with it. The weapon's damage is magical.<br>• The weapon uses the caster's [Charisma modifier](../core-rules/abilities.md) for [Attack Rolls](../core-rules/attacks.md) and damage rolls.<br>• Prevents the weapon from being dropped or otherwise disarmed. |
