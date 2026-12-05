---
id: potion-of-angelic-slumber-condition
title_en: Potion of Angelic Slumber (condition)
title_ko: 천사의 수면 물약 (상태)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Potion_of_Angelic_Slumber_(condition)
source_revision: 447598
source_lastmod: '2026-11-28T13:55:31Z'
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
- ALCH_POTION_REST_SLEEP_GREATER
- SLEEP
---

# 천사의 수면 물약 (상태) (Potion of Angelic Slumber (condition))

**천사의 수면 물약**

- 영향받은 개체는 2라운드 동안 잠든다. 깨어나면 [긴 휴식](../core-rules/resting.md)의 효과를 받는다. 지속 시간이 끝나기 전에 방해받으면 효과가 적용되지 않는다.

[의식 불명](technical/unconscious-status-group.md)

## 기술 정보

UID

`ALCH_POTION_REST_SLEEP_GREATER`

[중첩 ID](../core-rules/conditions.md): `SLEEP`

[상태 그룹](../core-rules/status-groups.md): [SG_Unconscious](technical/unconscious-status-group.md), [SG_Condition](technical/sg-condition.md), [SG_Sleeping](technical/sg-sleeping.md)

[추가 속성](../core-rules/conditions.md): [OverheadOnTurn](technical/status-properties-overheadonturn.md)

## 천사의 수면 물약의 출처

- [천사의 수면 물약](../items/consumables/potion-of-angelic-slumber.md)

## 중첩 ID가 같은 상태

[중첩 ID](../core-rules/conditions.md)가 `SLEEP`인 상태는 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [천사의 안식 물약](potion-of-angelic-relief.md) | • 영향받은 개체는 2라운드 동안 잠든다. 깨어나면 [짧은 휴식](../core-rules/resting.md)의 효과를 받고 1레벨 및 2레벨 주문 슬롯이 모두 회복된다.<br>• 지속 시간이 끝나기 전에 방해받으면 효과가 적용되지 않는다. |
| 천사의 수면 물약 | • 영향받은 개체는 2라운드 동안 잠든다. 깨어나면 [긴 휴식](../core-rules/resting.md)의 효과를 받는다. 지속 시간이 끝나기 전에 방해받으면 효과가 적용되지 않는다. |
