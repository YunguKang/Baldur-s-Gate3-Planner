---
id: ingested-karabasans-gift
title_en: Ingested Karabasan's Gift
title_ko: '카라바산의 선물 섭취'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Ingested_Karabasan's_Gift
source_revision: 443814
source_lastmod: '2026-11-28T13:57:12Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- LOW_SERIALKILLER_POISONEDWINE
- DRUNK
---

# 카라바산의 선물 섭취 (Ingested Karabasan's Gift)

**카라바산의 선물 섭취**

- 1턴 후 영향을 받은 개체는 [마비](paralysed.md) 상태가 된다

## 기술 정보

UID

`LOW_SERIALKILLER_POISONEDWINE`

[중첩 ID](../core-rules/conditions.md): `DRUNK`

[추가 속성](../core-rules/conditions.md): [DisableCombatlog](technical/status-properties-disablecombatlog.md)

## 상태: 마비

**[마비](paralysed.md)**

지속 시간: 2턴

- 영향을 받은 개체는 이동할 수 없고 [행동](../core-rules/resources.md), [추가 행동](../core-rules/resources.md), [반응](../core-rules/resources.md)을 할 수 없다.
- 공격자가 3 m (10 ft) 이내에 있으면 이 개체에 대한 공격은 항상 [치명타](../core-rules/critical-hit.md)가 된다.
- 이 개체에 대한 명중 굴림은 [이점](../core-rules/advantage.md)을 얻는다.
- 영향을 받은 개체는 모든 [근력](../core-rules/abilities/strength.md) 및 [민첩](../core-rules/abilities/dexterity.md) [내성 굴림](../core-rules/saving-throws.md)에 자동으로 실패한다.

## 비고

- 직관과 달리 이 상태는 [마비 (카라바산의 선물)](paralysed-karabasans-gift.md)을 걸지 않는다. 대신 `LOW_SERIALKILLER_PARALYZED`를 거는데, 이는 기능상 [마비](paralysed.md)와 동일하다

## 카라바산의 선물 섭취의 출처

- [카라바산의 선물](../items/consumables/karabasans-gift.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `DRUNK`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [취함](drunk.md) | • [민첩](../core-rules/abilities/dexterity.md) 및 [매력](../core-rules/abilities/charisma.md) [판정](../core-rules/abilities.md)에 [불리점](../core-rules/advantage.md)을 받는다. |
| [화염주 뱃속](firewine-belly.md) | • 화염주에 취했다. [매력](../core-rules/abilities/charisma.md) 및 [민첩](../core-rules/abilities/dexterity.md) [판정](../core-rules/abilities.md)에 [불리점](../core-rules/advantage.md)을 받는다<br>• 취한 개체가 [화염](../core-rules/damage-types/fire.md)으로 죽으면 [화염주 폭발](../features/actions/firewine-explosion.md)이 일어난다. |
| [숙취](hungover.md) | • [민첩](../core-rules/abilities/dexterity.md) 및 [매력](../core-rules/abilities/charisma.md) [판정](../core-rules/abilities.md)에 [불리점](../core-rules/advantage.md)을 받는다.<br>• '다시는 술 안 마셔'라고 다짐한다. 거짓말이다. |
| 카라바산의 선물 섭취 | • 1턴 후 영향을 받은 개체는 [마비](paralysed.md) 상태가 된다 |
