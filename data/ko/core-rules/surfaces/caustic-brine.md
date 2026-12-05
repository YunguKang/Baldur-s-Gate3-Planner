---
id: caustic-brine
title_en: Caustic Brine
title_ko: 부식성 소금물
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: core-rules/surfaces
source_url: https://bg3.wiki/wiki/Caustic_Brine
source_revision: 438131
source_lastmod: '2026-11-22T06:48:02Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Surfaces
- Areas
---

# 부식성 소금물 (Caustic Brine)

**부식성 소금물**은 [부식성 구근](../../items/consumables/caustic-bulb.md)을 던지거나 깨뜨리면 생기는 [지면 효과](surfaces.md)의 한 종류다. [노틸로이드](../../locations/nautiloid.md)에 있는 [소금물 구근](../../world/brine-bulb.md)이나 [뇌 항아리](../../world/brain-jar.md) 같은 일부 주변 잡동사니를 파괴해도 나타난다.

## 설명

이 기묘한 액체에서 코를 찌르는 냄새와 산성 열기가 피어오른다. 턴마다 1d4의 [산성](../damage-types/acid.md) 피해를 준다.

## 속성

- 유형: [지면 효과](../areas.md)

## 상태: 부식성 소금물

**[부식성 소금물](../../conditions/caustic-brine-condition.md)**

지속 시간: 지면 효과 위에 있는 동안

- 턴마다 1d4의 [산성](../damage-types/acid.md) 피해를 받는다.

## 생성

이 범위는 다음으로 생성할 수 있다.

### 아이템

- [소금물 통](../../items/consumables/brine-barrel.md)
- [부식성 구근](../../items/consumables/caustic-bulb.md)

### 주문과 행동

- [변형 염수 폭발](../../features/actions/morphic-brine-explosion.md)

## 상호작용

이 지면 효과를 밟은 크리처는 다음을 받는다:

- 1d4의 [산성](../damage-types/acid.md) 피해 ([내성 굴림](../saving-throws.md) 없음)

[화염](fire-surface.md) 지면 효과로 바뀔 수 있으며, 화염에 맞거나 [연소](../../conditions/burning.md) 상태인 물체 및/또는 캐릭터에 노출되면 피해 없는 폭발을 일으킨다.

부식성 소금물 위에 (던지지 않고) 떨어뜨린 물약은 즉시 깨지지만, 그 효과는 바닥에 그대로 남는다.
