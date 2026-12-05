---
id: legendary-actions-available
title_en: Legendary Actions Available
title_ko: 사용 가능한 전설적 행동
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Legendary_Actions_Available
source_revision: 446992
source_lastmod: '2026-11-28T13:55:59Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No tick type (temp)
- No stack type (temp)
- No status properties (temp)
- Conditions without sources
- Honour mode
- Has stack priority
- Conditions
uids:
- LOW_RAPHAEL_LA_REMAINING_1
- LOW_RAPHAEL_LA_REMAINING_2
- LOW_RAPHAEL_LA_REMAINING_3
- LOW_RAPHAEL_LA_REMAINING_4
- LOW_RAPHAEL_LA_REMAINING_4
- Interrupt_LOW_Raphael_BeguilingRebuke
- Interrupt_LOW_Raphael_CascadeOfSouls
---

# 사용 가능한 전설적 행동 (Legendary Actions Available)

이 문서는 [명예 모드](../core-rules/difficulty.md) 전용 콘텐츠를 다룬다.

**사용 가능한 전설적 행동**

- [라파엘](../creatures/raphael.md)은 이번 라운드에 [전설적 행동](../features/honour-mode/legendary-actions.md)을 1-4회 더 사용할 수 있다.

## 기술 정보

UIDs

`LOW_RAPHAEL_LA_REMAINING_1`

`LOW_RAPHAEL_LA_REMAINING_2`

`LOW_RAPHAEL_LA_REMAINING_3`

`LOW_RAPHAEL_LA_REMAINING_4`

[중첩 ID](../core-rules/conditions.md): `LOW_RAPHAEL_LA_REMAINING_4`

[중첩 우선순위](../core-rules/conditions.md): 1

## 반응: 현혹의 질책 (반응)

[현혹의 질책](../features/actions/beguiling-rebuke-reaction.md)

공격자와 그 주변 아군을 [현혹](beguiled.md)해, 다시 자신을 공격하지 못하게 할 수 있다.

이 연쇄로 승천한 캠비온은 지옥불 피해를 주며, 이 피해는 화염 피해에 대한 [저항](../core-rules/resistances.md)과 [면역](../core-rules/resistances.md)을 무시한다.

- UID `Interrupt_LOW_Raphael_BeguilingRebuke`

## 반응: 영혼 승천 (반응)

[영혼 승천](../features/actions/soul-ascension-reaction.md)

몸부림치는 영혼의 기둥으로 아군 캠비온을 [승천](hellfire-cambion.md)시키고, 그 안에 든 악마가 아닌 모든 크리처에게 6d10 [사령](../core-rules/damage-types/necrotic.md) 피해를 준다.

- UID `Interrupt_LOW_Raphael_CascadeOfSouls`

## 비고

- 라파엘은 한 번에 최대 4회까지 사용 횟수를 가질 수 있다.
