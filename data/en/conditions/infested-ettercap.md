---
id: infested-ettercap
title_en: Infested (Ettercap)
section: conditions
source_url: https://bg3.wiki/wiki/Infested_(Ettercap)
source_revision: 446906
source_lastmod: '2026-11-28T13:54:33Z'
retrieved: '2026-12-02'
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
- SPIDER_INFESTATION
- SPIDER_INFESTATION
---

# Infested (Ettercap)

**Infested**

- Crawling with tiny spiders that deal 1d4 Piercing damage and 1d4 Poison damage each turn.
- When hit with a melee attack, the infestation spreads to the attacker. Upon death, the infestation spreads to all nearby creatures.
- Removed by [Fire](../core-rules/damage-types/fire.md) or [Acid](../core-rules/damage-types/acid.md) damage.
- Doesn't harm [ettercaps](../creatures/ettercap-creature.md) or spiders.

[Diseased](technical/diseased-status-group.md)

## Technical details

UID

`SPIDER_INFESTATION`

[Stack ID](../core-rules/conditions.md): `SPIDER_INFESTATION`

[Status groups](../core-rules/status-groups.md): [SG_Disease](https://bg3.wiki/wiki/SG_Disease)

[More properties](../core-rules/conditions.md): [ApplyToDead](technical/status-properties-applytodead.md)

## Passive: Infested

[Infested](../features/passive/infested.md)

Crawling with tiny spiders that deal 1~4 [Piercing](../core-rules/damage-types/piercing.md) and 1~4 [Poison](../core-rules/damage-types/poison.md) each turn.

When hit with a melee attack, the infestation spreads to the attacker. Upon death, the infestation spreads to all nearby creatures.

Removed by fire or acid.

Doesn't harm [ettercaps](../races/ettercap.md) or spiders.

## Sources of Infested

- [Infested](../features/passive/infested.md)
- [Gossamer Tomb](../features/actions/gossamer-tomb.md)

## Creatures with Infested

- [Ettercap (creature)](../creatures/ettercap-creature.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `SPIDER_INFESTATION`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| [Infested](infested-bursting-brood.md) | • Crawling with tiny spiders that deal 1d4 Piercing damage and 1d4 Necrotic damage each turn.<br>• At the start of your turn you can make a [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throw](../core-rules/saving-throws.md) to try and remove the infestation. |
| Infested | • Crawling with tiny spiders that deal 1d4 Piercing damage and 1d4 Poison damage each turn.<br>• When hit with a melee attack, the infestation spreads to the attacker. Upon death, the infestation spreads to all nearby creatures.<br>• Removed by [Fire](../core-rules/damage-types/fire.md) or [Acid](../core-rules/damage-types/acid.md) damage.<br>• Doesn't harm [ettercaps](../creatures/ettercap-creature.md) or spiders. |
