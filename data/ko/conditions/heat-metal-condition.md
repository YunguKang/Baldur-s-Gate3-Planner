---
id: heat-metal-condition
title_en: Heat Metal (condition)
title_ko: 금속 가열 (상태)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Heat_Metal_(condition)
source_revision: 448939
source_lastmod: '2026-11-28T13:54:21Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- No stack ID (temp)
- No status groups (temp)
- No stack type (temp)
- No stack priority (temp)
- Has tick type
- Has status properties
- Conditions
uids:
- HEAT_METAL
- HEAT_METAL_3
- HEAT_METAL_4
- HEAT_METAL_5
- HEAT_METAL_6
---

# 금속 가열 (상태) (Heat Metal (condition))

**금속 가열**

- 크리처의 금속 무기나 갑옷을 내성 굴림 없이 가열한다 (무기가 자동으로 우선된다).
- 금속 무기를 든 크리처가 첫 [내성 굴림](../core-rules/saving-throws.md)에 실패하면 무기를 떨어뜨린다.
- 크리처가 가열된 금속 아이템에 닿아 있으면 [명중 굴림](../core-rules/attacks.md)과 [능력 판정](../core-rules/abilities.md)에 [불리점](../core-rules/advantage.md)을 받는다.
- 이후 매 턴 크리처가 여전히 그 금속에 닿아 있으면, 주문시전자는 [금속 가열: 피해 재적용](../spells/level-2/heat-metal-reapply-damage.md)을 사용해 2d8 [화염](../core-rules/damage-types/fire.md) 피해를 다시 줄 수 있다. 이때 크리처는 내성 굴림에 다시 성공하지 못하면 아이템을 떨어뜨린다 (금속 무기인 경우).

## 기술 정보

UIDs

`HEAT_METAL`

`HEAT_METAL_3`

`HEAT_METAL_4`

`HEAT_METAL_5`

`HEAT_METAL_6`

[지속 시간 감소](../core-rules/conditions.md): 턴 시작 시

[추가 속성](../core-rules/conditions.md): [RemoveOnLongRest](technical/status-properties-removeonlongrest.md), [TickingWithSource](technical/status-properties-tickingwithsource.md)

## 금속 가열의 출처

- [금속 가열](../spells/level-2/heat-metal.md)
- [롤란의 화염구](../spells/level-4/rolans-fireball.md)
