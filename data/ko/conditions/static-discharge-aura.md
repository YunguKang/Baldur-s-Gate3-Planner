---
id: static-discharge-aura
title_en: Static Discharge Aura
title_ko: 정전기 방출 오라
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Static_Discharge_Aura
source_revision: 447920
source_lastmod: '2026-11-28T13:55:43Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- Has status properties
- Conditions
uids:
- STATIC_DISCHARGE_AURA
- STATIC_DISCHARGE_AURA
---

# 정전기 방출 오라 (Static Discharge Aura)

**정전기 방출 오라**

- 버나드 근처의 모든 구조물은 무기 공격에 추가로 2d4의 [번개](../core-rules/damage-types/lightning.md) 피해를 준다. 그 외의 모두는 턴마다 2d8의 [번개](../core-rules/damage-types/lightning.md) 피해를 받는다.

- 상태가 끝나면 버나드는 2턴 동안 [기절](stunned.md)한다.

## 기술 정보

UID

`STATIC_DISCHARGE_AURA`

[중첩 ID](../core-rules/conditions.md): `STATIC_DISCHARGE_AURA`

[추가 속성](../core-rules/conditions.md): [BringIntoCombat](technical/status-properties-bringintocombat.md), [InitiateCombat](technical/status-properties-initiatecombat.md)

## 지속 효과: 정전기 방출

[정전기 방출](../features/passive/static-discharge.md)

공격자가 정전기 방출 오라 안에 있으면 2d8의 [번개](../core-rules/damage-types/lightning.md) 피해를 준다.

## 상태: 정전기 방출: 전기 충격

**[정전기 방출: 전기 충격](static-discharge-electroshock.md)**

반경: 6 m (20 ft)

- 정전기로 충전된 버나드 근처에 서 있다. 턴마다 2d8의 [번개](../core-rules/damage-types/lightning.md) 피해를 받고, [반응](../core-rules/resources.md)을 할 수 없으며, 버나드를 공격하면 추가로 2d8의 [번개](../core-rules/damage-types/lightning.md) 피해를 받는다.

## 상태: 정전기 방출: 과충전

**[정전기 방출: 과충전](static-discharge-supercharge.md)**

반경: 6 m (20 ft)

- 정전기로 충전된 버나드 근처에 서 있다. 추가로 2d4의 [번개](../core-rules/damage-types/lightning.md) 피해를 준다.

## 정전기 방출 오라의 출처

- [정전기 과부하](../features/actions/static-overdrive.md)
