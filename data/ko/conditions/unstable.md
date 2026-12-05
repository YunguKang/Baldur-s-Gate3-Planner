---
id: unstable
title_en: Unstable
title_ko: 불안정
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Unstable
source_revision: 445615
source_lastmod: '2026-11-28T13:55:31Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No tick type (temp)
- No stack priority (temp)
- No status properties (temp)
- Has stack type
- Conditions
uids:
- GREMISHKA_UNSTABLE
- GREMISHKA_UNSTABLE
---

# 불안정 (Unstable)

**불안정**

- 이 그레미쉬카는 주변의 마법에 반응해 불안정해졌다. 다음 턴 시작 시 무작위 효과를 일으킨다.

## 기술 정보

UID

`GREMISHKA_UNSTABLE`

[중첩 ID](../core-rules/conditions.md): `GREMISHKA_UNSTABLE`

[이미 적용된 경우](../core-rules/conditions.md): 적용하지 않음

## 비고

- 그레미쉬카의 다음 턴 시작 시, 부여된 *마법 알레르기* 행동 중 하나가 무작위로 발동한다:

| 효과 | 가중치 | 지속 시간 | 설명 |
|---|---|---|---|
| [혼돈의 공세](../features/actions/magic-allergy-chaotic-offence.md) | 3/20 | 3 | [거울 분신](mirror-image-condition.md) 3개를 얻고, [확대](enlarged.md) 및 [신속](hastened-condition.md) 상태가 한꺼번에 된다. |
| [역장 폭발](../features/actions/magic-allergy-force-explosion.md) | 8/20 | 2 | 폭발을 일으켜 3d6의 [역장](../core-rules/damage-types/force.md) 피해를 주고 주변 크리처를 [멍함](dazed.md) 상태로 만든다. |
| [그레미쉬카 스폰](../features/actions/magic-allergy-gremishka-spawn.md) | 3/20 | 영구 | 산산조각으로 터진다. 당신의 잔해에서 새로운 그레미쉬카 둘이 태어난다. |
| [얼음 개화](../features/actions/magic-allergy-ice-bloom.md) | 3/20 | 3 | 반경 3 m (10 ft)의 얼음 지면 효과를 만들고 [아가시스의 갑옷](armour-of-agathys-condition.md)을 얻는다. |
| [표범 변이](../features/actions/magic-allergy-panther-polymorph.md) | 3/20 | 영구 | [표범](../creatures/panther.md)으로 변한다. |

## 불안정의 출처

- [마법 알레르기](magic-allergy-condition.md)
