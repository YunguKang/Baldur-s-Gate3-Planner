---
id: endless-rage-condition
title_en: Endless Rage (condition)
title_ko: '끝없는 격노 (상태)'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Endless_Rage_(condition)
source_revision: 435290
source_lastmod: '2026-11-28T13:55:43Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Conditions without UIDs
- Has stack ID
- No stack type (temp)
- No stack priority (temp)
- No status properties (temp)
- Unobtainable
- Has status groups
- Has tick type
- Conditions with shared stack IDs
- Conditions
uids:
- ENDLESS_RAGE
---

# 끝없는 격노 (상태) (Endless Rage (condition))

|  | 이 문서는 패치 8 기준으로 **일반 게임플레이에는 등장하지 않지만** 서드파티 도구로는 여전히 접근할 수 있는 콘텐츠(캐릭터, 퀘스트, 아이템, 메커니즘 등)를 다룬다. |
|---|---|

**끝없는 격노**

- [바바리안](../classes/barbarian.md)이 선택한 하위 클래스의 [격노](../features/actions/rage.md) 변형이 주는 일반적인 보너스와 저항을 모두 부여하며, 추가로:
  - 무기 공격으로 1d4 [물리](../core-rules/damage.md) 피해를 추가로 준다 (피해 유형은 장착한 무기를 따른다)
  - 턴마다 1d4 [정신](../core-rules/damage-types/psychic.md) 피해를 받는다
- 격노는 바바리안이 **격노 종료** 추가 행동을 사용하거나 행동 불능이 될 때까지 끝나지 않는다.

## 기술 정보

[중첩 ID](../core-rules/conditions.md): `ENDLESS_RAGE`

[상태 그룹](../core-rules/status-groups.md): [SG_RemoveOnRespec](technical/sg-removeonrespec.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 종료 시

## 끝없는 격노의 출처

- [끝없는 격노](../features/actions/endless-rage.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `ENDLESS_RAGE`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| 끝없는 격노 | • [바바리안](../classes/barbarian.md)이 선택한 하위 클래스의 [격노](../features/actions/rage.md) 변형이 주는 일반적인 보너스와 저항을 모두 부여하며, 추가로: • 무기 공격으로 1d4 [물리](../core-rules/damage.md) 피해를 추가로 준다 (피해 유형은 장착한 무기를 따른다)<br>• 턴마다 1d4 [정신](../core-rules/damage-types/psychic.md) 피해를 받는다<br>• 격노는 바바리안이 **격노 종료** 추가 행동을 사용하거나 행동 불능이 될 때까지 끝나지 않는다. |
| [시냅스 힘 과부하](overloaded-with-synaptic-power-condition.md) | • 영향을 받은 개체는 공격으로 1d4 [정신](../core-rules/damage-types/psychic.md) 피해를 추가로 주지만, 턴마다 1d4 [정신](../core-rules/damage-types/psychic.md) 피해도 받는다. |
