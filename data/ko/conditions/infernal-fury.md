---
id: infernal-fury
title_en: Infernal Fury
title_ko: 지옥의 분노
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Infernal_Fury
source_revision: 446903
source_lastmod: '2026-11-28T13:54:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- No status properties (temp)
- Bugs
- Conditions
uids:
- ORI_KARLACH_INFERNAL_FURY
- ORI_KARLACH_INFERNAL_FURY
---

# 지옥의 분노 (Infernal Fury)

**지옥의 분노**

- 붙잡힌 영혼의 증오와 고통이 [카를라크의](../creatures/karlach.md) 지옥 기관에 동력을 공급한다.

- 그녀가 [격노 중](rage-condition.md)이거나 [생명력](../core-rules/hit-points.md)이 25% 아래로 떨어지면 무기 공격과 비무장 공격이 1d4 [화염](../core-rules/damage-types/fire.md) 피해를 추가로 준다.

## 기술 정보

UID

`ORI_KARLACH_INFERNAL_FURY`

[중첩 ID](../core-rules/conditions.md): `ORI_KARLACH_INFERNAL_FURY`

## 비고

- 야생 변신 형태에서는 작동하지 않는다.

## 버그

- 지옥의 분노 버프가 활성화된 상태에서 [비무장 타격](../features/actions/unarmed-strike.md)을 하면 카를라크는 1d4 [화염](../core-rules/damage-types/fire.md) 추가 피해를 *두 번* 준다(합계 2d4). 이 추가 피해는 클래스, 격노 여부, 현재 생명력과 관계없이 적용된다.
- 카를라크는 격노 중이거나 [생명력](../core-rules/hit-points.md)이 25% 미만일 때 무기 공격을 하면 1d4 [화염](../core-rules/damage-types/fire.md) 추가 피해를 한 번 준다.
  - 이 효과는 자기 자신과 중첩되므로, [격노 중](rage-condition.md)이면서 [생명력](../core-rules/hit-points.md)이 25% 미만일 때 무기 공격을 하면 1d4 [화염](../core-rules/damage-types/fire.md) 추가 피해를 *두 번* 준다(합계 2d4).

## 지옥의 분노의 출처

- [영혼 주화](../items/other/soul-coin.md)

## 지옥의 분노를 가진 크리처

- [카를라크](../creatures/karlach.md)
