---
id: venomous-brew
title_en: Venomous Brew
title_ko: 맹독 양조주
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Venomous_Brew
source_revision: 445629
source_lastmod: '2026-11-28T13:55:55Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Conditions without UIDs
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
- MIXCHANGE_BUFF_BREWER
---

# 맹독 양조주 (Venomous Brew)

이 문서는 [명예 모드](../core-rules/difficulty.md) 전용 콘텐츠를 다룬다.

**맹독 양조주**

- 영향받은 개체는 티소볼드의 현재 양조주가 주입된 동안 2d6의 [독](../core-rules/damage-types/poison.md) 피해를 추가로 준다.

## 기술 정보

[중첩 ID](../core-rules/conditions.md): `MIXCHANGE_BUFF_BREWER`

[지속 시간 감소](../core-rules/conditions.md): 턴 종료 시

[이미 적용된 경우](../core-rules/conditions.md): 현재 효과를 대체

[중첩 우선순위](../core-rules/conditions.md): 2

## 비고

- [패치 #7](../meta/patch-notes.md) 이전에는 피해가 1d6이었다.

## 맹독 양조주의 출처

- [맹독의 범람](../features/honour-mode/venomous-overflow.md)

## 중첩 ID가 같은 상태

다음은 [중첩 ID](../core-rules/conditions.md) `MIXCHANGE_BUFF_BREWER`를 공유하는 상태로, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [강화 양조주](bolstering-brew.md) | • 영향받은 개체는 티소볼드의 현재 양조주가 주입된 동안 [근력](../core-rules/abilities/strength.md) 수치가 6 증가한다. |
| [부식성 양조주](caustic-brew.md) | • 영향받은 개체는 티소볼드의 현재 양조주가 주입된 동안 2d6의 [산성](../core-rules/damage-types/acid.md) 피해를 추가로 준다. |
| [냉기 양조주](cold-brew.md) | • 영향받은 개체는 티소볼드의 현재 양조주가 주입된 동안 2d6의 [냉기](../core-rules/damage-types/cold.md) 피해를 추가로 준다. |
| [화염 양조주](fiery-brew.md) | • 영향받은 개체는 티소볼드의 현재 양조주가 주입된 동안 2d6의 [화염](../core-rules/damage-types/fire.md) 피해를 추가로 준다. |
| [전격 양조주](shocking-brew.md) | • 영향받은 개체는 티소볼드의 현재 양조주가 주입된 동안 2d6의 [번개](../core-rules/damage-types/lightning.md) 피해를 추가로 준다. |
| 맹독 양조주 | • 영향받은 개체는 티소볼드의 현재 양조주가 주입된 동안 2d6의 [독](../core-rules/damage-types/poison.md) 피해를 추가로 준다. |
| [쇠약 양조주](wasting-brew.md) | • 영향받은 개체는 티소볼드의 현재 양조주가 주입된 동안 2d6의 [사령](../core-rules/damage-types/necrotic.md) 피해를 추가로 준다. |
