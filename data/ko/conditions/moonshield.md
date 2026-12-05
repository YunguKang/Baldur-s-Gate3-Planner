---
id: moonshield
title_en: Moonshield
title_ko: 달 방패
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Moonshield
source_revision: 447083
source_lastmod: '2026-11-28T13:54:37Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No tick type (temp)
- Has stack type
- Has stack priority
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- SCL_MOONSHIELD
- SCL_SAFE
---

# 달 방패 (Moonshield)

**달 방패**

- [달 등불](../equipment/weapons/moonlantern.md)이나 [그림자 등불](../equipment/weapons/shadow-lantern.md)의 빛으로 보호받는다. [그림자 저주](shadow-curse-condition.md)가 이 개체에게 영향을 주지 않는다.

## 기술 정보

UID

`SCL_MOONSHIELD`

[중첩 ID](../core-rules/conditions.md): `SCL_SAFE`

[이미 적용된 경우](../core-rules/conditions.md): 적용하지 않음

[중첩 우선순위](../core-rules/conditions.md): 10

[추가 속성](../core-rules/conditions.md): [DisableCombatlog](technical/status-properties-disablecombatlog.md), [DisableOverhead](technical/status-properties-disableoverhead.md)

## 비고

- 효과는 [픽시의 축복](pixie-blessing.md)과 같다.

## 달 방패의 출처

- [달 등불](../equipment/weapons/moonlantern.md)
- [그림자 등불](../equipment/weapons/shadow-lantern.md)

## 중첩 ID가 같은 상태

다음은 [중첩 ID가](../core-rules/conditions.md) `SCL_SAFE`인 상태로, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| 달 방패 | • [달 등불](../equipment/weapons/moonlantern.md)이나 [그림자 등불](../equipment/weapons/shadow-lantern.md)의 빛으로 보호받는다. [그림자 저주](shadow-curse-condition.md)가 이 개체에게 영향을 주지 않는다. |
| [픽시의 축복](pixie-blessing.md) | • 픽시의 보호 마법 덕분에 [그림자 저주](shadow-curse-condition.md)가 이 크리처에게 영향을 줄 수 없다. |
| [그림자 저주](shadow-curse-condition.md) | • 광원이 없으면 턴마다 2d4의 [사령](../core-rules/damage-types/necrotic.md) 피해를 받는다. 이 피해는 파티원이 그림자 저주의 영향을 받는 턴마다 **2배**가 된다. |
