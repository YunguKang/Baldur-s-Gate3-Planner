---
id: darkvision-mechanics
title_en: Darkvision mechanics
title_ko: 암시야 메커니즘
translation: {status: draft, translator: fable, glossary: 0.2-draft}
section: core-rules
source_url: https://bg3.wiki/wiki/Darkvision_mechanics
source_revision: 403734
source_lastmod: '2026-11-11T18:31:43Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Gameplay mechanics
---

# 암시야 메커니즘 (Darkvision mechanics)

> 같이 보기: [시야 메커니즘](sight-mechanics.md)

[암시야](https://bg3.wiki/wiki/Darkvision)는 자연적인 어둠이 크리처에게 미치는 영향을 바꾸는 지속 효과 특성이다. 관련된 지속 효과 특성인 [상급 암시야](https://bg3.wiki/wiki/Superior_Darkvision)는 유효 사거리가 더 길 뿐 같은 효과다. 비슷하거나 같은 효과를 가진 다른 지속 효과 특성도 몇 가지 있다. 이 문서는 이런 특성과 관련 게임플레이 메커니즘의 세부 사항을 설명한다.

## 겉보기 시야와 전투 메커니즘

게임은 캐릭터가 '보는' 방식을 두 가지 변수로 처리한다.

- `ActiveCharacterLight`: 어두운 구역에서 플레이어 캐릭터를 선택했을 때 그 캐릭터에게서 나오는 원뿔 모양 빛의 범위를 정한다. 캐릭터가 볼 수 있는 것을 나타내고 플레이어의 몰입감을 높이기 위한 것이다. 한 번에 한 출처에서만 얻을 수 있으며, 캐릭터에게 출처가 여럿 있으면 첫 번째 것만 적용된다.
- `DarkvisionRangeMin`: 전투 메커니즘에서 실제로 쓰이는 값이다. 여러 출처에서 얻을 수 있으며, 그 경우 가장 높은 값이 적용된다.

## 사거리

암시야는 크리처마다, 더 정확히는 암시야의 출처마다 사거리가 따로 정해질 수 있다. 그러나 게임 코드가 덮어쓰지 않을 때의 표준 사거리는 [암시야](https://bg3.wiki/wiki/Darkvision)가 12 m (40 ft), [상급 암시야](https://bg3.wiki/wiki/Superior_Darkvision)가 24 m (80 ft)다. 보통 이 값이 `ActiveCharacterLight`와 `DarkvisionRangeMin` 모두에 적용되지만, 일부 비전형적인 암시야 출처는 대상 크리처에게 두 변수 중 하나만 설정하기도 한다.

암시야 출처가 없는 크리처도 2 m (7 ft)의 "최소 탐지 사거리"가 있으며, 이 안에서는 암시야가 있든 없든 전투에 영향이 없다. 이 사거리는 지속 효과 [죽음을 부르는 자의 시야](https://bg3.wiki/wiki/Deathbringer's_Sight)와 [살의의 시선](https://bg3.wiki/wiki/Murderous_Sight)으로 5 m (17 ft)까지 늘릴 수 있으며, 이 경우 공격 사거리가 2 m (7 ft)보다 길면 크리처와의 전투에서 암시야 출처로 작용한다.

## 전투에 미치는 영향

크리처에게 암시야가 있으면, 게임은 다른 크리처가 `DarkvisionRangeMin` 안에 있을 때 그 크리처에 대해 다른 크리처의 [가려짐 단계](obscurity.md)를 사실상 바꾼다. 이는 [은신](skills/stealth.md)에 영향을 주며, 공격에 [이점](advantage.md)이나 [불리점](advantage.md)의 출처를 더할 수도 있다.

- *그림자 속에서 공격:* 공격자에게 암시야가 있고 대상에게는 없으며 공격자가 [심하게 가려짐](https://bg3.wiki/wiki/Heavily_Obscured) 상태이면, 공격자에게 이점의 출처로 계산된다. 공격자의 암시야 사거리가 대상보다 길고, 대상의 암시야 사거리 밖에 있을 만큼 멀지만 대상이 공격자의 암시야 사거리 안에 있을 만큼 가까운 경우에도 적용된다.[*확인 필요*]
- *너무 어두움:* 캐릭터에게 암시야가 없거나 대상이 암시야 사거리 밖에 있고, 대상이 심하게 가려짐 상태이면 불리점의 출처로 계산된다.

## 종족 암시야

다음 표는 크리처의 종족이 주는 암시야 사거리를 보여 준다.

| 종족 | 사거리 | 비고 |
|---|---|---|
| [드래곤본](https://bg3.wiki/wiki/Dragonborn), [기스양키](https://bg3.wiki/wiki/Githyanki), [하플링](https://bg3.wiki/wiki/Halfling), [인간](https://bg3.wiki/wiki/Human) | 사실상 2 m (7 ft) | 이 종족들은 암시야가 없지만 근접 범위는 항상 보이는 것으로 계산된다. |
| [드워프](https://bg3.wiki/wiki/Dwarf), [엘프](https://bg3.wiki/wiki/Elf), [노움](https://bg3.wiki/wiki/Gnome), [하프엘프](https://bg3.wiki/wiki/Half-elf), [하프오크](https://bg3.wiki/wiki/Half-Orc), [티플링](https://bg3.wiki/wiki/Tiefling) | [암시야](https://bg3.wiki/wiki/Darkvision) – 12 m (40 ft) |  |
| [딥 노움](https://bg3.wiki/wiki/Gnome), [드로우](https://bg3.wiki/wiki/Drow) (순혈 엘프만), [두에르가](https://bg3.wiki/wiki/Dwarf) | [상급 암시야](https://bg3.wiki/wiki/Superior_Darkvision) – 24 m (80 ft) |  |

## 그 밖의 암시야 출처

- [암시야](https://bg3.wiki/wiki/Darkvision_(spell)): 다음 긴 휴식까지 12 m (40 ft)의 일반 암시야를 주는 주문.
- [암시야의 영약](https://bg3.wiki/wiki/Elixir_of_Darkvision): 다음 긴 휴식까지 12 m (40 ft)의 일반 암시야를 주는 물약.
- [강철 감시자 투구](https://bg3.wiki/wiki/Steelwatcher_Helmet): 일반 암시야와 같은 효과인 지속 효과 [인공 시야](https://bg3.wiki/wiki/Artificial_Sight)를 준다.
- [태양을 걷는 자의 선물](https://bg3.wiki/wiki/Sunwalker's_Gift): 일반 암시야와 같은 효과인 지속 효과 [태양을 걷는 자의 선물](https://bg3.wiki/wiki/Sunwalker's_Gift_(passive_feature))을 주지만, `ActiveCharacterLight`는 설정하지 않는다 (위 참고).
- [사레복의 뿔 투구](https://bg3.wiki/wiki/Sarevok's_Horned_Helmet): 기능상 5 m (17 ft)까지의 암시야를 제공하는 지속 효과 [죽음을 부르는 자의 시야](https://bg3.wiki/wiki/Deathbringer's_Sight)를 준다.
- [바알의 암살자 두건](https://bg3.wiki/wiki/Assassin_of_Bhaal_Cowl): 기능상 5 m (17 ft)까지의 암시야를 제공하는 지속 효과 [살의의 시선](https://bg3.wiki/wiki/Murderous_Sight)을 준다.
- [악마의 시야](https://bg3.wiki/wiki/Devil's_Sight): 상급 암시야보다 더 나은 버전이다. [워락](../classes/warlock.md)에게 자연적인 어둠과 마법의 어둠 모두에서 24 m (80 ft)까지의 시야를 준다.

## 버그

- [두에르가](https://bg3.wiki/wiki/Dwarf) 하위 종족은 기본 종족인 [드워프](https://bg3.wiki/wiki/Dwarf)에서 [암시야](https://bg3.wiki/wiki/Darkvision)를 얻으면서 하위 종족 보너스로 [상급 암시야](https://bg3.wiki/wiki/Superior_Darkvision)도 가진다. 이 때문에 전투 메커니즘상의 유효 암시야 사거리는 `DarkvisionRangeMin`에 따라 24 m (80 ft)인데도 `ActiveCharacterLight` (위 참고)는 12 m (40 ft)에 그친다.
- [사레복의 뿔 투구](https://bg3.wiki/wiki/Sarevok's_Horned_Helmet)의 게임 내 설명은 기존 암시야 출처의 사거리를 12 m (40 ft)에서 15 m (50 ft)로 늘릴 수 있다고 하지만, 실제로는 작동하지 않는다.
