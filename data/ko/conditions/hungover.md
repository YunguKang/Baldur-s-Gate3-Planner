---
id: hungover
title_en: Hungover
title_ko: 숙취
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Hungover
source_revision: 446874
source_lastmod: '2026-11-28T13:56:25Z'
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
- HUNGOVER
- DRUNK
---

# 숙취 (Hungover)

**숙취**

- [민첩](../core-rules/abilities/dexterity.md) 및 [매력](../core-rules/abilities/charisma.md) [판정](../core-rules/abilities.md)에 [불리점](../core-rules/advantage.md)을 받는다.
- '다시는 술을 안 마신다'고 스스로 다짐한다. 거짓말이다.

## 기술 정보

UID

`HUNGOVER`

[중첩 ID](../core-rules/conditions.md): `DRUNK`

[상태 그룹](../core-rules/status-groups.md): [SG_Drunk](technical/sg-drunk.md)

[추가 속성](../core-rules/conditions.md): [DisableCombatlog](technical/status-properties-disablecombatlog.md)

## 숙취의 출처

- 야영 물자로 알코올만 사용해 [긴 휴식](../core-rules/resting.md)을 하면 파티에 10턴 동안 이 상태가 적용된다.

## 비고

- 패치 #6에서 도입됨

## 중첩 ID가 같은 상태

[중첩 ID](../core-rules/conditions.md)가 `DRUNK`인 상태는 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [취함](drunk.md) | • [민첩](../core-rules/abilities/dexterity.md) 및 [매력](../core-rules/abilities/charisma.md) [판정](../core-rules/abilities.md)에 [불리점](../core-rules/advantage.md)을 받는다. |
| [화염주 뱃속](firewine-belly.md) | • 화염주에 취했다. [매력](../core-rules/abilities/charisma.md) 및 [민첩](../core-rules/abilities/dexterity.md) [판정](../core-rules/abilities.md)에 [불리점](../core-rules/advantage.md)을 받는다<br>• 취한 개체가 [화염](../core-rules/damage-types/fire.md) 피해로 죽으면 [화염주 폭발](../features/actions/firewine-explosion.md)이 일어난다. |
| 숙취 | • [민첩](../core-rules/abilities/dexterity.md) 및 [매력](../core-rules/abilities/charisma.md) [판정](../core-rules/abilities.md)에 [불리점](../core-rules/advantage.md)을 받는다.<br>• '다시는 술을 안 마신다'고 스스로 다짐한다. 거짓말이다. |
| [카라바산의 선물 섭취](ingested-karabasans-gift.md) | • 1턴 후 영향받은 개체는 [마비](paralysed.md) 상태가 된다 |

## 도전 과제

- **원샷**: 알코올만 사용해 긴 휴식을 한다 - 유서 깊은 드워프의 전통이다.
