---
id: spindleweb-sanctuary-condition
title_en: Spindleweb Sanctuary (condition)
title_ko: 방추거미줄 성역 (상태)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Spindleweb_Sanctuary_(condition)
source_revision: 447904
source_lastmod: '2026-11-28T13:56:25Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No stack type (temp)
- No stack priority (temp)
- No status properties (temp)
- Has status groups
- Has tick type
- Conditions with shared stack IDs
- Conditions
uids:
- SCL_DRIDER_SANCTUARY_HARDCORE
- SANCTUARY
---

# 방추거미줄 성역 (상태) (Spindleweb Sanctuary (condition))

**방추거미줄 성역**

- 영향받은 개체는 적의 공격이나 주문의 대상이 될 수 없다. 다만 더 넓은 범위에 영향을 주는 주문으로는 여전히 피해를 받을 수 있다. 영향받은 개체가 다른 크리처를 공격하거나 해치면 성역이 부서지며 주변 크리처에게 3d8 [정신](../core-rules/damage-types/psychic.md) 피해를 준다.

## 기술 정보

UID

`SCL_DRIDER_SANCTUARY_HARDCORE`

[중첩 ID](../core-rules/conditions.md): `SANCTUARY`

[상태 그룹](../core-rules/status-groups.md): [SG_RemoveOnRespec](technical/sg-removeonrespec.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 종료 시

## 상태: 성역 차단

**[성역 차단](sanctuary-blocked.md)**

- 영향받은 개체는 [성역](sanctuary-condition.md)을 받을 수 없다

## 방추거미줄 성역의 출처

- [방추거미줄 성역](../spells/level-5/spindleweb-sanctuary.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `SANCTUARY`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [성역](sanctuary-condition.md) | • 영향받은 개체는 적의 공격이나 주문의 대상이 될 수 없다. 다만 더 넓은 범위에 영향을 주는 주문으로는 여전히 피해를 받을 수 있다. 영향받은 개체가 다른 크리처를 공격하거나 해치면 상태가 끝나고, 1턴 동안 [성역 차단](sanctuary-blocked.md) 상태가 된다. |
| [상실의 성역](sanctuary-of-loss-condition.md) | • 밤을 부르는 자의 어둠의 비술이, 이 개체가 해로운 행동을 하기 전까지 주문이나 공격의 직접적인 대상이 되지 않게 막는다.<br>• 범위 효과로는 여전히 이 개체에게 해를 입힐 수 있다.<br>• 비코니아는 [심장 비틀기](../spells/level-4/heartwrench.md)를 사용해도 이 보호를 유지한다. |
| 방추거미줄 성역 | • 영향받은 개체는 적의 공격이나 주문의 대상이 될 수 없다. 다만 더 넓은 범위에 영향을 주는 주문으로는 여전히 피해를 받을 수 있다. 영향받은 개체가 다른 크리처를 공격하거나 해치면 성역이 부서지며 주변 크리처에게 3d8 [정신](../core-rules/damage-types/psychic.md) 피해를 준다. |
