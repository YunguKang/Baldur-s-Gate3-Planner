---
id: potion-of-angelic-relief
title_en: Potion of Angelic Relief
title_ko: '천사의 안식 물약'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Potion_of_Angelic_Relief
source_revision: 447597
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
- ALCH_POTION_REST_SLEEP_LESSER
- SLEEP
---

# 천사의 안식 물약 (Potion of Angelic Relief)

**천사의 안식 물약**

- 영향을 받은 개체는 2라운드 동안 잠든다. 깨어나면 [짧은 휴식](../core-rules/resting.md)의 효과를 받고 1레벨 및 2레벨 주문 슬롯이 모두 회복된다.
- 지속 시간이 끝나기 전에 방해받으면 효과가 적용되지 않는다.

[의식 불명](technical/unconscious-status-group.md)

## 기술 정보

UID

`ALCH_POTION_REST_SLEEP_LESSER`

[중첩 ID](../core-rules/conditions.md): `SLEEP`

[상태 그룹](../core-rules/status-groups.md): [SG_Unconscious](technical/unconscious-status-group.md), [SG_Condition](technical/sg-condition.md), [SG_Sleeping](technical/sg-sleeping.md)

[추가 속성](../core-rules/conditions.md): [OverheadOnTurn](technical/status-properties-overheadonturn.md)

## 비고

- 아이템 이름은 "천사의 유예 물약"이지만, 이 상태의 게임 내 이름은 "천사의 안식 물약"이다.

## 천사의 안식 물약의 출처

- [천사의 유예 물약](../items/consumables/potion-of-angelic-reprieve.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `SLEEP`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| 천사의 안식 물약 | • 영향을 받은 개체는 2라운드 동안 잠든다. 깨어나면 [짧은 휴식](../core-rules/resting.md)의 효과를 받고 1레벨 및 2레벨 주문 슬롯이 모두 회복된다.<br>• 지속 시간이 끝나기 전에 방해받으면 효과가 적용되지 않는다. |
| [천사의 수면 물약](potion-of-angelic-slumber-condition.md) | • 영향을 받은 개체는 2라운드 동안 잠든다. 깨어나면 [긴 휴식](../core-rules/resting.md)의 효과를 받는다. 지속 시간이 끝나기 전에 방해받으면 효과가 적용되지 않는다. |
