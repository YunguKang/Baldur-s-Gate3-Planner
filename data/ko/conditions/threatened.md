---
id: threatened
title_en: Threatened
title_ko: '위협받음'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Threatened
source_revision: 445552
source_lastmod: '2026-11-28T13:54:17Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups
- Has tick type
- No stack type
- No stack priority
- Has status properties
- Bugs
- Conditions
uids:
- FLANKED
- FLANKED
---

# 위협받음 (Threatened)

> 이 문서는 상태를 다룬다. 이 상태와 상호작용하는 아이템은 [위협받음 세트](../equipment/sets/threatened-set.md)를 참고.

**위협받음**

- 적이 가까이 있다. 원거리 [명중 굴림](../core-rules/attacks.md)에 [불리점](../core-rules/advantage.md)을 받는다.

## 기술 정보

UID

`FLANKED`

[중첩 ID](../core-rules/conditions.md): `FLANKED`

[지속 시간 감소](../core-rules/conditions.md): N/A

[추가 속성](../core-rules/conditions.md): [DisableCombatlog](technical/status-properties-disablecombatlog.md), [DisableOverhead](technical/status-properties-disableoverhead.md), [IgnoreResting](technical/status-properties-ignoreresting.md)

## 위협받음의 출처

- 전투 중 적대적 크리처의 근접 범위 안에 있을 때.

## 비고

- 크리처의 근접 범위는 근접 무기의 [긴 간격](../equipment/weapon-properties/extra-reach.md)에 영향을 받을 수 있다.
- 이 상태 자체는 위협하는 적에 대한 공격에는 효과가 없다. 불리점은 다른 크리처에 대한 원거리 공격에만 적용된다. 여러 적이 위협 범위 안에 있으면, 위협받음 상태인 크리처는 모든 크리처에 대한 원거리 공격에 불리점을 받는다.
- 다만 대상으로부터 3 m (10 ft) 이내에서 원거리 공격을 할 때는 별도의 불리점 출처("대상이 너무 가까움")도 있으므로, 대부분의 크리처는 위협하는 크리처에 대한 원거리 공격에 불리점을 받는다.
  - 이는 [석궁 전문가: 근거리 사격](../features/passive/crossbow-expert-point-blank.md)로 제거할 수 있어, 근거리의 적에게 불리점 없이 석궁 공격을 할 수 있게 된다. 다만 여러 크리처에게 위협받음 상태이면 효과가 없다.
  - "대상이 너무 가까움" 효과의 구현 방식 때문에, 대상이 범위 3 m (10 ft)의 오라([살인의 오라](aura-of-murder-bhaalist-armour.md) 등) 안에 있으면서도 원거리 공격에 불리점을 줄 만큼 가깝지는 않을 수 있다. 이 효과는 공격자의 *중심*에서 대상까지의 거리를 재는 반면, 오라는 크리처의 히트박스 크기를 고려하기 때문이다.

## 버그

- [지배된 레드 드래곤](../creatures/dominated-red-dragon.md)처럼 매우 큰 대상을 공격할 때, 대상의 여러 부위가 마치 여러 적에게 둘러싸인 것처럼 공격자를 동시에 위협해 모든 원거리 공격이 불리점을 받을 수 있다. 이 때문에 이런 대상에게는 [석궁 전문가: 근거리 사격](../features/passive/crossbow-expert-point-blank.md)가 쓸모없어진다.
