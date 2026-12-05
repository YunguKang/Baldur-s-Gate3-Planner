---
id: shocking-brew
title_en: Shocking Brew
title_ko: '전격 양조주'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Shocking_Brew
source_revision: 447830
source_lastmod: '2026-11-28T13:55:55Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No status properties (temp)
- Honour mode
- Has tick type
- Has stack type
- Has stack priority
- Conditions with shared stack IDs
- Conditions
uids:
- MIXCHANGE_LIGHTNING_BUFF_BREWER
- MIXCHANGE_BUFF_BREWER
---

# 전격 양조주 (Shocking Brew)

이 문서는 [명예 모드](../core-rules/difficulty.md) 전용 콘텐츠를 다룬다.

**전격 양조주**

- 영향을 받은 개체는 티소볼드의 현재 양조주가 스며든 동안 2d6 [번개](../core-rules/damage-types/lightning.md) 피해를 추가로 준다.

## 기술 정보

UID

`MIXCHANGE_LIGHTNING_BUFF_BREWER`

[중첩 ID](../core-rules/conditions.md): `MIXCHANGE_BUFF_BREWER`

[지속 시간 감소](../core-rules/conditions.md): 턴 종료 시

[이미 적용된 경우](../core-rules/conditions.md): 현재 효과를 대체

[중첩 우선순위](../core-rules/conditions.md): 2

## 비고

- [패치 #7](../meta/patch-notes.md) 이전에는 피해가 1d6이었다.

## 전격 양조주의 출처

- [전격 범람](../features/actions/shocking-overflow.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `MIXCHANGE_BUFF_BREWER`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [강화 양조주](bolstering-brew.md) | • 영향을 받은 개체는 티소볼드의 현재 양조주가 스며든 동안 [근력](../core-rules/abilities/strength.md) 수치가 6 증가한다. |
| [부식성 양조주](caustic-brew.md) | • 영향을 받은 개체는 티소볼드의 현재 양조주가 스며든 동안 2d6 [산성](../core-rules/damage-types/acid.md) 피해를 추가로 준다. |
| [냉기 양조주](cold-brew.md) | • 영향을 받은 개체는 티소볼드의 현재 양조주가 스며든 동안 2d6 [냉기](../core-rules/damage-types/cold.md) 피해를 추가로 준다. |
| [화염 양조주](fiery-brew.md) | • 영향을 받은 개체는 티소볼드의 현재 양조주가 스며든 동안 2d6 [화염](../core-rules/damage-types/fire.md) 피해를 추가로 준다. |
| 전격 양조주 | • 영향을 받은 개체는 티소볼드의 현재 양조주가 스며든 동안 2d6 [번개](../core-rules/damage-types/lightning.md) 피해를 추가로 준다. |
| [맹독 양조주](venomous-brew.md) | • 영향을 받은 개체는 티소볼드의 현재 양조주가 스며든 동안 2d6 [독](../core-rules/damage-types/poison.md) 피해를 추가로 준다. |
| [쇠약 양조주](wasting-brew.md) | • 영향을 받은 개체는 티소볼드의 현재 양조주가 스며든 동안 2d6 [사령](../core-rules/damage-types/necrotic.md) 피해를 추가로 준다. |
