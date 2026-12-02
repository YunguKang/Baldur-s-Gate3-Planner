---
id: saving-throws
title_en: Saving throws
title_ko: 내성 굴림
translation: {status: draft, translator: fable, glossary: 0.2-draft}
section: core-rules
source_url: https://bg3.wiki/wiki/Saving_throws
source_revision: 441477
source_lastmod: '2026-11-29T23:33:50Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Gameplay mechanics
- Saving throws
---

# 내성 굴림 (Saving throws)

**내성 굴림**은 크리처가 위해로부터 자신을 “**구하려는**” 시도를 나타내는 자동 주사위 굴림이다. [주문](https://bg3.wiki/wiki/Spells), 다른 크리처의 적대적 행동([공격](attacks.md) 제외), 또는 [함정](trap.md)이나 [지면 효과](surfaces/surfaces.md) 같은 위험 요소가 내성 굴림을 유발한다. 내성 굴림은 항상 특정 [능력치](abilities.md)와 연관되며(죽음 내성 굴림 제외), 항상 목표 [난이도](dice-rolls.md)(DC)를 상대로 굴린다. 둘 다 내성 굴림을 유발한 효과가 정한다. 성공하면 해로운 효과를 줄이거나 막는다.

## 개요

내성 굴림을 유발하는 모든 해로운 효과에는 연관된 목표 수치인 난이도(DC)와, 허용되는 내성 굴림에 연관된 능력치가 있다. 후자는 *근력 내성 굴림*이나 *민첩 내성 굴림* 같은 용어로 가리킨다.

내성 굴림을 시도할 때 크리처는 d20을 굴리고 그 내성 굴림에 연관된 능력치 수정치를 결과에 더한다. 그 능력치를 사용하는 내성 굴림에 [숙련](proficiency.md)되어 있으면 숙련 보너스도 더한다. 크리처가 강화 효과나 약화 효과의 영향을 받고 있으면,[1] 그 효과의 수정치가 공식에 더해진다.

공식 = d20 + [능력치 수정치](abilities.md) + [숙련 보너스](proficiency.md)(숙련된 경우) + [기타 수정치](https://bg3.wiki/wiki/List_of_features_and_items_that_affect_saving_throws)(있는 경우)

그런 다음 결과를 효과의 난이도와 비교하며, 그 수치 이상이면 성공으로 본다.

## 게임 메커니즘

> 이 문단은 [주사위 굴림 § 내성 굴림](dice-rolls.md)에서 발췌한 것이다.[편집]

내성 굴림은 크리처가 위해로부터 자신을 "구하려는" 시도를 나타낸다. 다른 크리처가 사용하는 주문과 행동은 대상에게 내성 굴림을 시도하게 하는 경우가 많으며, [함정](trap.md)이나 [지면 효과](surfaces/surfaces.md) 같은 위험 요소도 마찬가지다. 각 내성 굴림에는 연관된 능력치와 내성 난이도가 있으며, 내성 굴림을 시도하는 크리처는 이 내성 난이도를 상대로 굴린다. 내성 굴림을 시도할 때 크리처는 그 내성 굴림에 연관된 능력치의 능력치 수정치를 더하고, 그 능력치를 사용하는 내성 굴림에 숙련되어 있으면 숙련 보너스도 더한다.

내성 굴림 시도의 결과는 항상 성공 아니면 실패 둘 중 하나이지만, 성공한 내성 굴림의 정확한 결과는 해당 효과에 따라 다르다. 보통은 그 효과가 주는 피해나 상태의 정도가 줄어들고, 때로는 완전히 무효가 된다.

위에서 말했듯이, 내성 굴림은 내추럴 1과 내추럴 20에서 자동으로 실패하거나 성공하지 않는다. 단, [집중](concentration.md)을 유지하기 위한 경우나 대화 중인 경우는 예외다.

[여러 특성](https://bg3.wiki/wiki/List_of_features_and_items_that_affect_saving_throws)이 내성 굴림에 영향을 주며, 일부 [종족](https://bg3.wiki/wiki/Races)은 특정 유형의 내성 굴림에 이점을 받는다.

### 내성 굴림 숙련

각 클래스는 두 가지 능력치의 내성 굴림에 숙련을 부여한다. 다만 멀티클래스를 할 때는 처음 선택한 클래스만 내성 굴림 숙련을 부여한다([강철 정신](https://bg3.wiki/wiki/Iron_Mind)처럼 별도의 특성에서 오는 경우는 제외). [회복력](https://bg3.wiki/wiki/Feats#Resilient) 재주를 선택하면 내성 굴림 숙련을 하나 더 얻을 수 있다.

| 클래스 | [근력](abilities/strength.md) | [민첩](abilities/dexterity.md) | [건강](abilities/constitution.md) | [지능](abilities/intelligence.md) | [지혜](abilities/wisdom.md) | [매력](abilities/charisma.md) |
|---|---|---|---|---|---|---|
| [바바리안](https://bg3.wiki/wiki/Barbarian) | ✓ |  | ✓ |  |  |  |
| [바드](https://bg3.wiki/wiki/Bard) |  | ✓ |  |  |  | ✓ |
| [클레릭](../classes/cleric.md) |  |  |  |  | ✓ | ✓ |
| [드루이드](../classes/druid.md) |  |  |  | ✓ | ✓ |  |
| [파이터](https://bg3.wiki/wiki/Fighter) | ✓ |  | ✓ |  |  |  |
| [몽크](https://bg3.wiki/wiki/Monk) | ✓ | ✓ |  |  |  |  |
| [팔라딘](https://bg3.wiki/wiki/Paladin) |  |  |  |  | ✓ | ✓ |
| [레인저](https://bg3.wiki/wiki/Ranger) | ✓ | ✓ |  |  |  |  |
| [로그](https://bg3.wiki/wiki/Rogue) |  | ✓ |  | ✓ |  |  |
| [소서러](../classes/sorcerer.md) |  |  | ✓ |  |  | ✓ |
| [워락](../classes/warlock.md) |  |  |  |  | ✓ | ✓ |
| [위저드](../classes/wizard.md) |  |  |  | ✓ | ✓ |  |

### 내성 난이도

내성 굴림을 시도할 때 상대로 굴리는 난이도를 내성 난이도라 한다. 내성 굴림 성공은 부정적인 효과를 완전히 피하는 것, 받는 피해를 줄이는 것(보통 절반), 또는 둘 다를 뜻할 수 있다. 예를 들어 가시 함정에 대한 내성 굴림에 성공하면 크리처가 가시를 피해 피해를 전혀 받지 않을 수 있다. 반면 [화염구](https://bg3.wiki/wiki/Fireball) 주문의 효과 범위에 들어간 경우, 내성 굴림에 성공해도 피해가 절반이 될 뿐이다. [천둥파](https://bg3.wiki/wiki/Thunderwave) 주문에 대한 내성 굴림에 성공하면 받는 피해가 절반이 되고 주문에 밀려나지도 않는다.

메커니즘에 따라 내성 난이도를 계산하는 방식이 다르다:*[참고: 버그]*

- **주문 내성 난이도**: 내성 굴림을 할 수 있는 주문의 난이도는 다음 공식으로 정해진다: 8 + 숙련 보너스 + 주문 시전 능력치 수정치

- 파이터와 로그를 제외한 각 클래스에는 주문 시전 능력치가 있으며, 이는 클래스 특성(주문책에서 해당 클래스 탭 아래에 나타나는 특성)과 주문 시전 능력치 수정치를 요구하는 주문에 쓰인다. 클래스 특성이 아닌 일부 특성도 이 주문 시전 능력치를 사용하는데, 아이템([두루마리](https://bg3.wiki/wiki/Scrolls) 포함)을 통해 시전하는 주문, 재시전 가능한 주문의 무료 재시전(출처와 무관), [일리시드 능력](https://bg3.wiki/wiki/Illithid_powers) 등이 그렇다. 멀티클래스 캐릭터는 클래스 특성이 아닌 특성에 가장 새로운 클래스(가장 최근에 레벨 1에 도달한 클래스)의 주문 시전 능력치를 사용한다. 일부 클래스 특성은 버그가 있어 가장 새로운 클래스의 주문 시전 능력치를 잘못 사용하며, 이는 해당 특성의 문서에 적혀 있다.

- 파이터와 로그는 주문 시전 능력치가 제대로 정의되어 있지 않아 시전자의 기본 주문 시전 능력치를 사용한다. 기본 주문 시전 능력치는 사용자 지정 캐릭터와 오리진 캐릭터 [아스타리온](https://bg3.wiki/wiki/Astarion), [어둠의 충동](https://bg3.wiki/wiki/The_Dark_Urge_(Origin)), [게일](https://bg3.wiki/wiki/Gale), [카를라크](https://bg3.wiki/wiki/Karlach), [레이젤](https://bg3.wiki/wiki/Lae'zel)의 경우 지능이다. [할신](https://bg3.wiki/wiki/Halsin), [자헤이라](https://bg3.wiki/wiki/Jaheira), [민스크](https://bg3.wiki/wiki/Minsc), [민타라](https://bg3.wiki/wiki/Minthara), [섀도하트](https://bg3.wiki/wiki/Shadowheart)는 지혜를 사용하고, 마지막으로 [윌](https://bg3.wiki/wiki/Wyll)은 매력을 사용한다. 단일 클래스 캐릭터라면 이는 예상대로 작동하지만, 멀티클래스이고 가장 최근에 선택한 클래스가 파이터나 로그라면 그다음으로 최근인 클래스의 주문 시전 능력치가 대신 쓰인다.

- 그러나 비전 괴도와 비술 기사 하위 클래스는 지능을 주문 시전 능력치로 제대로 *정의하고 있으므로*, 두 하위 클래스 모두 멀티클래스 캐릭터에서 예상대로 작동한다. 이 하위 클래스들의 주문 시전 능력치는 레벨 3 이후에야 정의되지만, 가장 새로운 클래스는 여전히 가장 최근에 레벨 1에 도달한 클래스다.

- 주문 시전 능력치 [지능](abilities/intelligence.md) [지혜](abilities/wisdom.md) [매력](abilities/charisma.md) [비전 괴도](https://bg3.wiki/wiki/Arcane_Trickster)<br> [비술 기사](https://bg3.wiki/wiki/Eldritch_Knight)<br> [위저드](../classes/wizard.md) [클레릭](../classes/cleric.md)<br> [드루이드](../classes/druid.md)<br> [몽크](https://bg3.wiki/wiki/Monk)<br> [레인저](https://bg3.wiki/wiki/Ranger) [바바리안](https://bg3.wiki/wiki/Barbarian)<br> [바드](https://bg3.wiki/wiki/Bard)<br> [팔라딘](https://bg3.wiki/wiki/Paladin)<br> [소서러](../classes/sorcerer.md)<br> [워락](../classes/warlock.md)

- 시전자가 가진 특정 [상태와 장비](https://bg3.wiki/wiki/List_of_sources_that_affect_Spell_Save_DC)도 주문 내성 난이도에 영향을 줄 수 있다.
- 주문 시전 클래스는 주문책(단축키 "K")에서 자신의 주문 내성 난이도를 확인할 수 있다. 대상의 내성 굴림은 대상을 조사하여(단축키 "T") 확인할 수 있다.

- **무기 행동 난이도**
  - 대부분의 무기는 숙련된 사용자가 특수한 "[무기 행동](https://bg3.wiki/wiki/Weapon_actions)"을 할 수 있게 하며, 이는 보통 짧은 휴식당 한 번으로 제한된다(예: [척추 꺾기](https://bg3.wiki/wiki/Backbreaker)). 이러한 행동에는 대상에게 상태를 가할 기회가 포함되는 경우가 많고, 대상은 이 상태를 피하려면 내성 굴림을 시도해야 한다. 각 무기 행동은 어디에도 표시되지 않는 고유의 난이도 보너스를 줄 수 있으며, 이는 +2인 경우가 많다. 무기 행동에 대한 내성 굴림의 난이도는 다음과 같이 계산한다: 무기 행동 난이도 = 8 + 숙련 보너스 + [근력](abilities/strength.md) 또는 [민첩](abilities/dexterity.md) 수정치(둘 중 높은 쪽) + 무기 행동 고유의 난이도 보너스
  - 무기가 아닌 장비에도 무기 행동 난이도를 사용하는 특성이 있을 수 있다. 일부 클래스 특성도 무기 행동 난이도를 사용하는데, 대표적으로 [전투의 대가](https://bg3.wiki/wiki/Battle_Master)의 전투 기법 대부분과 [기절 타격](https://bg3.wiki/wiki/Stunning_Strike_(Unarmed)) 같은 여러 [몽크](https://bg3.wiki/wiki/Monk) 능력이 그렇다.
  - 일부 [고유 무기 행동](https://bg3.wiki/wiki/Weapon_actions)은 대신 주문 내성 난이도를 사용한다.

- **혼합 내성 난이도**: 특정 무기 행동, 대표적으로 [뇌진탕 내려치기](https://bg3.wiki/wiki/Concussive_Smash)는 행동하는 크리처가 자신의 주문 내성 난이도와 +2 보너스를 받은 무기 행동 난이도 중 높은 쪽을 사용하게 한다.

- **고정 내성 난이도**: 함정이나 독 사과처럼 주문 시전자에게서 비롯되지 않은 위협의 경우, 게임은 의도한 위협의 심각성에 따라 난이도를 정한다. 예를 들어 살짝 상한 타르트는 먹었을 때 난이도 5 건강 내성 굴림을 요구할 수 있고, 강력한 뱀독은 피해자에게 난이도 15 건강 내성 굴림을 요구할 수 있다. 원소 [화살](https://bg3.wiki/wiki/Arrows), [투척물](https://bg3.wiki/wiki/Grenades), [도포제](https://bg3.wiki/wiki/Coatings) 같은 많은 소모품이 고정 내성 난이도를 사용한다.

### 죽음 내성 굴림

죽음 내성 굴림은 플레이 가능한 캐릭터가 [쓰러짐](https://bg3.wiki/wiki/Downed) 상태가 된 뒤에 하는 특수한 유형의 내성 굴림이다. 죽음 내성 굴림은 캐릭터가 쓰러짐 상태인 동안 턴마다 한 번 한다. 죽음 내성 굴림은 항상 난이도 10이다. 쓰러짐 상태의 캐릭터가 치명타가 아닌 피해를 어떤 출처로부터든 받으면 죽음 내성 굴림 하나를 자동으로 실패한다. 쓰러짐 상태의 캐릭터에 대한 치명타는 내성 굴림 실패 2회가 된다. 쓰러짐 상태의 대상에 대한 근접 공격은 항상 치명타로 분류된다.

플레이 가능한 캐릭터는 실패가 세 번 쌓이면 [죽고](https://bg3.wiki/wiki/Dead), 성공이 세 번 쌓이면 안정되며, 둘 중 먼저 일어나는 쪽이 적용된다.

죽음 내성 굴림은 능력치와 연관되어 있지 않으므로 능력치 수정치를 받지 않으며, 숙련 보너스의 혜택도 받지 않는다. 모든 내성 굴림에 적용되는 보너스([축복](https://bg3.wiki/wiki/Bless) 등)나 죽음 내성 굴림에만 적용되는 보너스([가문의 반지](https://bg3.wiki/wiki/Family_Ring)의 보너스 등)의 혜택만 받는다.

## 유형별 내성 굴림

- 매력 내성 굴림
- [집중 내성 굴림](concentration.md)
- 건강 내성 굴림
- [죽음 내성 굴림](death-saving-throw.md)
- 민첩 내성 굴림
- 지능 내성 굴림
- 근력 내성 굴림
- 지혜 내성 굴림

## 같이 보기

- [내성 굴림에 영향을 주는 특성 및 아이템 목록](https://bg3.wiki/wiki/List_of_features_and_items_that_affect_saving_throws)
- [주문 내성 난이도에 영향을 주는 출처 목록](https://bg3.wiki/wiki/List_of_sources_that_affect_Spell_Save_DC)

## 버그

- 특정 주문이나 다른 유형의 능력에 표시되는 내성 굴림 툴팁은, 그 내성 굴림이 겨냥하는 능력치에 대한 시전자의 능력치 수정치를 사용하여 난이도를 잘못 계산한다.
  - 예를 들어 [클레릭](../classes/cleric.md)이 소마법 [신성한 불길](https://bg3.wiki/wiki/Sacred_Flame)을 가지고 있으면, 신성한 불길의 민첩 내성 굴림 툴팁은 주문 내성 난이도를 8 + 클레릭의 *민첩* 수정치 + 숙련 보너스로 잘못 계산한다. 신성한 불길의 실제 주문 내성 난이도는 8 + 클레릭의 *지혜* 수정치 + 숙련 보너스다.

## 주석 및 참고

1. ↑ [내성 굴림에 영향을 주는 특성 및 아이템 목록](https://bg3.wiki/wiki/List_of_features_and_items_that_affect_saving_throws)
