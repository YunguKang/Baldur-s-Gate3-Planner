---
id: areas
title_en: Areas
title_ko: 지역
translation: {status: draft, translator: fable, glossary: 0.2-draft}
section: core-rules
source_url: https://bg3.wiki/wiki/Areas
source_revision: 267997
source_lastmod: '2026-11-11T19:25:22Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Gameplay mechanics
---

# 지역 (Areas)

**지역**은 그 안에 들어오는 크리처에게 특수한 효과를 주는 공간을 가리킨다. 지역은 [아이템](../items/items.md), [주문](../spells/spells.md), 또는 크리처 행동으로 생성될 수 있다. 지역에는 그 지역을 설명하는 속성이 있다.

## 지역 유형

지역에는 여러 유형이 있으며, 유형마다 속성과 상호작용이 다르다.

### 지면 효과

> 주요 문서: [지면 효과](surfaces/surfaces.md)

바닥에 평평한 층으로 존재하는 지역이다. 지면 효과의 효과는 [비행](https://bg3.wiki/wiki/Fly_(class_action))이나 [폭풍 마법: 비행](https://bg3.wiki/wiki/Tempestuous_Magic:_Flight) 같은 것으로 그 위를 날아가면 피할 수 있다. 지면 효과에는 [산성](https://bg3.wiki/wiki/Acid_(surface)) 지면 효과나 [얼음](https://bg3.wiki/wiki/Ice) 지면 효과가 있으며, [거미줄](https://bg3.wiki/wiki/Web) 같은 주문도 포함될 수 있다. 이 지역은 게임 내에서 살펴볼 수 있으며 지면 효과로 표시된다.

지면 효과의 예는 다음과 같다.

- [산성](https://bg3.wiki/wiki/Acid_(surface))
- [화염](https://bg3.wiki/wiki/Fire_(surface))
- [기름칠](https://bg3.wiki/wiki/Grease_(surface))

### 구름

> 주요 문서: [구름](surfaces/clouds.md)

바닥 위에 구름으로 존재하는 지역이다. [돌풍](https://bg3.wiki/wiki/Gust_of_Wind)으로 날려 보낼 수 있다. 이 지역은 게임 내에서 살펴볼 수 있으며 구름으로 표시된다.

구름의 예는 다음과 같다.

- [죽음의 구름](https://bg3.wiki/wiki/Cloudkill_(cloud))
- [안개](https://bg3.wiki/wiki/Fog)

### 소환됨

전투 기록에 소환된 것으로 나타나는 지역이다. 소환된 지역은 일반적으로 그 안에 들어오는 크리처에게 상태를 적용하는 방식으로 작동한다. 소환된 지역은 서로 겹쳐 놓을 수 있지만, 크리처는 적용되는 상태를 한 번에 하나만 가질 수 있으므로 동일한 지역끼리는 중첩되지 않는다. 이 지역은 게임 내에서 살펴볼 수 없지만, 원천 주문에는 들어갈 때 적용되는 상태와는 다른, 지역을 나타내는 상태가 있을 수 있다.

소환된 지역의 예는 다음과 같다.

- [하다르의 굶주림](https://bg3.wiki/wiki/Hunger_of_Hadar_(area)).

## 지역 상호작용

게임에는 지역을 바꿀 수 있는 여러 유형의 상호작용이 있다. 이는 `SurfaceChange()` 함수로 구현되어 있다. 모든 상호작용이 모든 지면 효과에 작동하는 것은 아니므로, 무엇과 어떻게 상호작용하는지는 해당 지역 문서의 "상호작용"을 참고한다.

다음 값은 `ValueLists.txt`에서 가져온 것이다.

| 값 | 설명 | 예시 | 유래 |
|---|---|---|---|
| None |  |  |  |
| Clear |  |  |  |
| Condense |  |  |  |
| CreateWater | 불을 끈다 | 화염을 제거할 수 있다 | [물 생성](https://bg3.wiki/wiki/Create_Water) |
| Daylight |  |  | [태양광](https://bg3.wiki/wiki/Daylight) |
| Deelectrify |  |  |  |
| DestroyWater | 물을 없앤다 | 물을 제거한다 | [물 제거](https://bg3.wiki/wiki/Destroy_Water) |
| Douse | 불을 끈다 | 화염을 제거할 수 있다 | [서리 광선](https://bg3.wiki/wiki/Ray_of_Frost) |
| Electrify | 지면 효과에 전기가 흐르게 한다 | 물을 감전된 물로 바꿀 수 있다 | [전격의 손아귀](https://bg3.wiki/wiki/Shocking_Grasp) |
| Freeze | 지역을 얼린다 | 물을 얼음으로 바꿀 수 있다 | [서리 광선](https://bg3.wiki/wiki/Ray_of_Frost) |
| Ignite | 지역을 폭발시키거나 불을 붙인다 | 연기화약을 폭발시키고 여러 지면 효과를 화염으로 바꿀 수 있다 | [화염구](../spells/level-3/fireball.md), [화염살](https://bg3.wiki/wiki/Fire_Bolt) |
| Melt | 지면 효과를 녹인다 | 얼음을 물로 바꿀 수 있다 | [화염구](../spells/level-3/fireball.md), [화염살](https://bg3.wiki/wiki/Fire_Bolt) |
| TurnHellfire |  |  | [지옥불 배기](https://bg3.wiki/wiki/Hellfire_Exhaust), [지옥불 미사일](https://bg3.wiki/wiki/Hellfire_Missiles), [점화 불꽃](https://bg3.wiki/wiki/Igniting_Spark), [악마의 사슬](https://bg3.wiki/wiki/Diabolic_Chains), [맹렬한 지옥불](https://bg3.wiki/wiki/Ravaging_Inferno) |
| UnturnHellfire |  |  |  |
| Vaporize | 지면 효과를 증발시킨다 |  |  |
