---
id: abilities
title_en: Abilities
title_ko: 능력치
translation: {status: draft, translator: fable, glossary: 0.2-draft}
section: core-rules
source_url: https://bg3.wiki/wiki/Abilities
source_revision: 439175
source_lastmod: '2026-11-29T23:33:50Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Statistics
- Gameplay mechanics
---

# 능력치 (Abilities)

> 이 문서는 게임 내 능력치를 다룬다. [행동](actions.md)을 찾고 있을 수도 있다.

**능력치**는 *발더스 게이트 3*에서 크리처의 신체적·정신적 특질을 나타낸다. *발더스 게이트 3*에는 여섯 가지 능력치가 있으며, 모든 크리처는 여섯 개의 **능력치 수치**를 가진다. 이는 각 능력치를 얼마나 잘 발휘하는지 나타내는 숫자 값이다.

각 능력치 수치는 그대로 **능력치 수정치**로 환산된다. 능력치 수정치는 게임 내 대부분의 [주사위 굴림](dice-rolls.md)에 더해지는 보너스 또는 페널티로 작용한다.

## 개요

능력치는 여섯 가지이며, 각각 크리처가 지닌 능력의 한 측면을 나타낸다.

능력치는 [캐릭터 생성](https://bg3.wiki/wiki/Character_creation) 때 포인트로 구매한다. 캐릭터 생성 때 능력치의 최솟값은 8, 최댓값은 15이며, 이는 능력치 증가를 적용하기 전의 값이다.

### 능력치 수정치

각 능력치에는 해당 능력치 수치에서 산출되는 능력치 수정치가 있다. 능력치 수정치는 크리처가 그 능력치와 관련해 하는 거의 모든 능력 판정, [내성 굴림](saving-throws.md), [공격](attacks.md)에 더해지며, 크리처가 시전하는 주문의 [난이도](dice-rolls.md) (DC)에도 더해진다.

크리처는 일부 [피해 굴림](damage.md)에도 능력치 수정치를 더한다. 일부 [특성](features.md)은 특정 굴림에 추가 또는 대체 능력치 수정치를 더할 수 있게 해 준다. 크리처는 [우선권 굴림](initiative.md)에 민첩 수정치를 더한다

능력치의 수정치는 10 미만의 홀수 수치마다 *1*씩 감소하고, 10을 넘는 짝수 수치마다 *1*씩 증가한다. 또는 능력치 수치에서 10을 뺀 뒤 2로 나누고 내림해 계산할 수도 있다.[1]

| 능력치 수치 | 수정치 값 |  | 능력치 수치 | 수정치 값 |
|---|---|---|---|---|
| 1 | -5 |  | 16-17 | +3 |
| 2-3 | -4 |  | 18-19 | +4 |
| 4-5 | -3 |  | 20-21 | +5 |
| 6-7 | -2 |  | 22-23 | +6 |
| 8-9 | -1 |  | 24-25 | +7 |
| 10-11 | +0 |  | 26-27 | +8 |
| 12-13 | +1 |  | 28-29 | +9 |
| 14-15 | +2 |  | 30 | +10 |

## 능력 판정

> 이 문단은 [주사위 굴림 § 능력 판정](dice-rolls.md)에서 발췌한 것이다.[편집]

능력 판정은 크리처가 어떤 일에 성공하는지 실패하는지 결정하기 위한 주사위 굴림이다. 해당 일의 난이도를 상대로 굴린다. 이러한 판정의 난이도는 대체로 게임이 미리 정해 둔다. 각 능력 판정은 게임의 여섯 능력치 중 하나를 사용하며, 크리처는 자신이 하는 능력 판정의 결과에 해당 능력치의 능력치 수정치를 더한다.

### 기술

능력 판정은 보통 지정된 기술을 사용해 이루어진다. 기술은 특정한 전문 분야로, 각각 하나의 능력치와 연관되며 캐릭터가 숙련을 가질 수 있다.

캐릭터는 숙련된 기술을 사용하는 모든 능력 판정에 숙련 보너스를 더한다.[2]

| [근력](abilities/strength.md) [운동](skills/athletics.md) | [민첩](abilities/dexterity.md) [곡예](skills/acrobatics.md) <br>[손재주](skills/sleight-of-hand.md) <br>[은신](skills/stealth.md) | [건강](abilities/constitution.md) 없음 | [지능](abilities/intelligence.md) [비전](skills/arcana.md) <br>[역사](skills/history.md) <br>[조사](skills/investigation.md) <br>[자연](skills/nature.md) <br>[종교](skills/religion.md) | [지혜](abilities/wisdom.md) [동물 조련](skills/animal-handling.md) <br>[통찰](skills/insight.md) <br>[의학](skills/medicine.md) <br>[포착](skills/perception.md) <br>[생존](skills/survival.md) | [매력](abilities/charisma.md) [기만](skills/deception.md) <br>[협박](skills/intimidation.md) <br>[공연](skills/performance.md) <br>[설득](skills/persuasion.md) |
|---|---|---|---|---|---|

| 능력치 | 기술 |
|---|---|
| **[매력](abilities/charisma.md)** | • [기만](skills/deception.md)<br>• [협박](skills/intimidation.md)<br>• [공연](skills/performance.md)<br>• [설득](skills/persuasion.md) |
| **[건강](abilities/constitution.md)** | • 없음 |
| **[민첩](abilities/dexterity.md)** | • [곡예](skills/acrobatics.md)<br>• [손재주](skills/sleight-of-hand.md)<br>• [은신](skills/stealth.md) |
| **[지능](abilities/intelligence.md)** | • [비전](skills/arcana.md)<br>• [역사](skills/history.md)<br>• [조사](skills/investigation.md)<br>• [자연](skills/nature.md)<br>• [종교](skills/religion.md) |
| **[근력](abilities/strength.md)** | • [운동](skills/athletics.md) |
| **[지혜](abilities/wisdom.md)** | • [동물 조련](skills/animal-handling.md)<br>• [통찰](skills/insight.md)<br>• [의학](skills/medicine.md)<br>• [포착](skills/perception.md)<br>• [생존](skills/survival.md) |

사용자 지정 캐릭터는 캐릭터 생성 때 고른 [출신](https://bg3.wiki/wiki/Backgrounds)에 따라 기술 두 개에 숙련을 얻으며, [오리진](https://bg3.wiki/wiki/Origins) 캐릭터는 출신이 미리 정해져 있다. 모든 캐릭터는 [클래스](https://bg3.wiki/wiki/Classes)에 따라 정해진 기술 목록에서 숙련을 가질 기술을 2개 더 고를 수 있다([바드](https://bg3.wiki/wiki/Bard)와 [레인저](https://bg3.wiki/wiki/Ranger)는 3개, [로그](https://bg3.wiki/wiki/Rogue)는 4개를 고른다).

또한 일부 [종족](https://bg3.wiki/wiki/Races), 하위 클래스, [재주](https://bg3.wiki/wiki/Feats)도 특정 기술에 숙련을 부여한다. [바드](https://bg3.wiki/wiki/Bard)는 레벨 2에 클래스 특성 [다재다능](https://bg3.wiki/wiki/Jack_of_All_Trades)을 얻어, 숙련되지 *않은* 기술을 사용하는 능력 판정에 숙련 보너스의 절반(내림)을 더할 수 있다.

숙련은 중첩되지 않는다. 한 기술에 숙련 출처가 여럿 있어도 이득이 없다.

#### 전문화

캐릭터는 기술에 전문화를 가질 수도 있으며, 이 경우 해당 능력 판정에 숙련 보너스의 *두 배*를 더한다. 한 기술에 숙련과 전문화를 모두 가질 수는 있지만 둘은 중첩되지 않는다. 다만 일부 전문화 출처는 캐릭터가 이미 그 기술에 숙련되어 있어야 한다.

해당 기술에 먼저 숙련되어 있어야 하는 전문화 출처는 다음과 같다.

- [바드](https://bg3.wiki/wiki/Bard)는 레벨 3과 10에 각각 숙련된 기술 중 두 개에 전문화를 얻는다.
- [로그](https://bg3.wiki/wiki/Rogue)는 레벨 1과 6에 각각 숙련된 기술 중 두 개에 전문화를 얻는다.

해당 기술에 먼저 숙련되어 있지 않아도 되는 전문화 출처는 다음과 같다.

- [바위 노움](https://bg3.wiki/wiki/Gnome)의 [역사](skills/history.md) 전문화
- [지식 권역](https://bg3.wiki/wiki/Knowledge_Domain) [클레릭](../classes/cleric.md)이 레벨 1에 [비전](skills/arcana.md), [역사](skills/history.md), [자연](skills/nature.md), [종교](skills/religion.md) 중 두 기술을 골라 얻는 전문화
- [배우](https://bg3.wiki/wiki/Feats) 재주로 얻는 [기만](skills/deception.md)과 [공연](skills/performance.md) 전문화
- [일리시드 전문화](https://bg3.wiki/wiki/Illithid_Expertise) 특성으로 얻는 [기만](skills/deception.md), [협박](skills/intimidation.md), [설득](skills/persuasion.md) 전문화

### 능력 판정의 종류

- **자동 굴림**: 일부 능력 판정은 자동으로 이루어진다. 예를 들어 크리처가 함정에 접근하면 이를 알아차리는지 결정하기 위해 [포착](skills/perception.md) 판정을 굴린다. 포착은 지혜 기술이므로, 크리처는 능력 판정에 지혜 수정치를 더하고 포착에 숙련되어 있으면 숙련 보너스도 더한다.
- **대화 중**: 능력 판정은 대화 중에도 흔하며, 일부 응답은 결과를 정하기 위해 능력 판정을 요구한다. 예로는 [설득](skills/persuasion.md), [기만](skills/deception.md), [협박](skills/intimidation.md) 같은 매력 기술로 상대에게 영향을 주거나, [비전](skills/arcana.md), [역사](skills/history.md), [종교](skills/religion.md) 같은 지능 기술로 사실을 판단하거나 기억해 내는 경우가 있다. 이러한 판정 전에는 화면 아래쪽에 "보너스 추가"라는 버튼이 나타나,[3] 플레이어 캐릭터와 다른 파티원이 특정 주문이나 아이템을 사용해 판정에 보너스를 줄 수 있다. 함정을 해제하거나 자물쇠를 딸 때처럼 물체와 상호작용하며 능력 판정을 할 때도 가능하다.
- **대결 판정**
  - 대결 판정은 두 크리처가 모두 굴림을 해서 더 나은 결과를 낸 쪽이 이기는 상황이다. 한 크리처가 굴림을 해서 다른 크리처의 굴림에 대한 [난이도](dice-rolls.md)를 정한다고 말할 수도 있다. 한 예는 [숨음](https://bg3.wiki/wiki/Hide) 상태에서 공격하는 경우로, 이때 대상은 포착을 굴리고 공격자는 은신을 굴려 대결한다.
  - 능동적인 굴림 대신 [수동 판정](passive-checks.md)이 쓰일 수도 있다. 예를 들어 아군이 아닌 크리처의 시야 안에서 숨기 중인 플레이어 캐릭터는 그 크리처의 수동 포착 수치와 대결하는 은신 판정을 해야 한다. 다른 예는 크리처를 [밀치기](https://bg3.wiki/wiki/Shove)하거나 [던지기](https://bg3.wiki/wiki/Throw)하려는 경우로, 이때 시도하는 크리처는 [운동](skills/athletics.md) 판정을 굴리고, 이는 상대 크리처의 수동 운동 또는 [곡예](skills/acrobatics.md) 수치(더 높은 쪽)와 대결한다.

#### 판정 빈도

포착은 게임에서 가장 자주 굴리는 기술 중 하나로, 함정, 숨겨진 물체, 매복 주변에서 자동으로 발동한다.

대화에서만 나오는 3가지 기술인 설득, 기만, 협박 중에서는 설득이 가장 흔하고(대화 293개에 등장), 그다음이 협박(대화 209개에 등장), 기만(대화 147개)이다.[*확인 필요*]

근접 전투에 쓰이는 두 기술인 운동과 곡예 중에서는 대체로 운동이 더 유용하다. 운동은 밀칠 때와 밀쳐질 때 모두 판정하지만, 곡예는 밀쳐질 때만 판정하기 때문이다. 운동은 전투 밖에서도 곡예보다 판정이 많다(곡예는 게임 전체에서 비전투 판정이 2개뿐이다).[*확인 필요*]

비전은 가장 흔한 지식 판정 중 하나이며, 마법 장치를 사용하는 선택지를 열어 주는 경우가 많다. 동물 조련, 의학, 공연 굴림은 덜 흔하며, 동물 조련은 [동물과 대화](https://bg3.wiki/wiki/Speak_with_Animals)를 쓸 수 있으면 선택지로 나오지 않는다.

## 내성 굴림

> 이 문단은 [주사위 굴림 § 내성 굴림](dice-rolls.md)에서 발췌한 것이다.[편집]

내성 굴림은 크리처가 위해로부터 자신을 "지키려는" 시도를 나타낸다. 다른 크리처가 사용하는 주문과 행동은 흔히 대상에게 내성 굴림을 시도할 기회를 주며, [함정](trap.md)이나 [지면 효과](surfaces/surfaces.md) 같은 위험 요소도 마찬가지다. 각 내성 굴림에는 연관된 능력치와 내성 난이도가 있으며, 내성 굴림을 시도하는 크리처는 이 난이도를 상대로 굴린다. 내성 굴림을 시도할 때 크리처는 그 내성 굴림과 연관된 능력치의 능력치 수정치를 더하고, 그 능력치를 사용하는 내성 굴림에 숙련되어 있으면 숙련 보너스도 더한다.

내성 굴림 시도의 결과는 항상 성공 아니면 실패 둘 중 하나이지만, 성공했을 때의 정확한 결과는 해당 효과에 따라 다르다. 보통은 그 효과가 가하는 피해나 상태의 정도가 줄어들고, 때로는 완전히 무효가 된다.

위에서 말했듯 내성 굴림은 [집중](concentration.md)을 유지하기 위한 경우나 대화 중인 경우를 제외하면 자연 1과 자연 20에서 자동으로 실패하거나 성공하지 않는다.

[여러 특성](https://bg3.wiki/wiki/List_of_features_and_items_that_affect_saving_throws)이 내성 굴림에 영향을 주며, 일부 [종족](https://bg3.wiki/wiki/Races)은 특정 종류의 내성 굴림에 이점을 가진다.

### 내성 굴림 숙련

각 클래스는 두 능력치의 내성 굴림에 숙련을 부여한다. 다만 멀티클래스에서는 처음 고른 클래스만 내성 굴림 숙련을 부여한다([강철 정신](https://bg3.wiki/wiki/Iron_Mind)처럼 별도의 특성에서 오는 경우는 제외). [회복력](https://bg3.wiki/wiki/Feats#Resilient) 재주를 고르면 내성 굴림 숙련을 하나 더 얻을 수 있다.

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

내성 굴림을 시도할 때 상대로 굴리는 난이도를 내성 난이도라고 한다. 내성 굴림에 성공하면 부정적 효과를 완전히 피하거나, 받는 피해가 줄거나(보통 절반), 둘 다일 수 있다. 예를 들어 가시 함정에 대한 내성 굴림에 성공하면 크리처가 가시를 피해 피해를 전혀 받지 않을 수 있다. 반면 [화염구](https://bg3.wiki/wiki/Fireball) 주문의 효과 범위에 들어간 경우에는 내성 굴림에 성공해도 피해가 절반이 될 뿐이다. [천둥파](https://bg3.wiki/wiki/Thunderwave) 주문에 대한 내성 굴림에 성공하면 받는 피해가 절반이 되고 주문에 밀려나지도 않는다.

내성 난이도는 메커니즘에 따라 다르게 계산된다.*[참고: 버그]*

- **주문 내성 난이도**: 내성 굴림이 가능한 주문의 난이도는 다음 공식으로 정해진다. 8 + 숙련 보너스 + 주문 시전 능력치 수정치

- 파이터와 로그를 제외한 각 클래스에는 주문 시전 능력치가 있으며, 이는 클래스 특성(주문서에서 해당 클래스 탭 아래에 나오는 특성)과 주문 시전 능력치 수정치를 요구하는 주문에 쓰인다. 일부 비클래스 특성도 이 주문 시전 능력치를 사용하는데, 아이템([두루마리](https://bg3.wiki/wiki/Scrolls) 포함)으로 시전하는 주문, 재시전 가능한 주문의 무료 재시전(출처와 무관), [일리시드 능력](https://bg3.wiki/wiki/Illithid_powers) 등이 그렇다. 멀티클래스 캐릭터는 비클래스 특성에 가장 새로운 클래스(가장 최근에 레벨 1에 도달한 클래스)의 주문 시전 능력치를 사용한다. 일부 클래스 특성은 버그로 인해 가장 새로운 클래스의 주문 시전 능력치를 잘못 사용하며, 이는 해당 특성의 문서에 적혀 있다.

- 파이터와 로그는 주문 시전 능력치가 제대로 정의되어 있지 않아 시전자의 기본 주문 시전 능력치를 사용한다. 기본 주문 시전 능력치는 사용자 지정 캐릭터와 오리진 캐릭터 [아스타리온](https://bg3.wiki/wiki/Astarion), [어둠의 충동](https://bg3.wiki/wiki/The_Dark_Urge_(Origin)), [게일](https://bg3.wiki/wiki/Gale), [카를라크](https://bg3.wiki/wiki/Karlach), [레이젤](https://bg3.wiki/wiki/Lae'zel)의 경우 지능이고, [할신](https://bg3.wiki/wiki/Halsin), [자헤이라](https://bg3.wiki/wiki/Jaheira), [민스크](https://bg3.wiki/wiki/Minsc), [민타라](https://bg3.wiki/wiki/Minthara), [섀도하트](https://bg3.wiki/wiki/Shadowheart)는 지혜를 사용하며, 마지막으로 [윌](https://bg3.wiki/wiki/Wyll)은 매력을 사용한다. 단일 클래스 캐릭터라면 예상대로 작동하지만, 멀티클래스이고 가장 최근에 고른 클래스가 파이터나 로그라면 그다음으로 최근인 클래스의 주문 시전 능력치가 대신 쓰인다.

- 다만 비전 괴도와 비술 기사 하위 클래스는 지능을 주문 시전 능력치로 제대로 정의*하고 있으므로*, 두 하위 클래스 모두 멀티클래스 캐릭터에서 예상대로 작동한다. 이 하위 클래스들의 주문 시전 능력치는 레벨 3 이후에야 정의되지만, 가장 새로운 클래스는 여전히 가장 최근에 레벨 1에 도달한 클래스다.

- 주문 시전 능력치 [지능](abilities/intelligence.md) [지혜](abilities/wisdom.md) [매력](abilities/charisma.md) [비전 괴도](https://bg3.wiki/wiki/Arcane_Trickster)<br> [비술 기사](https://bg3.wiki/wiki/Eldritch_Knight)<br> [위저드](../classes/wizard.md) [클레릭](../classes/cleric.md)<br> [드루이드](../classes/druid.md)<br> [몽크](https://bg3.wiki/wiki/Monk)<br> [레인저](https://bg3.wiki/wiki/Ranger) [바바리안](https://bg3.wiki/wiki/Barbarian)<br> [바드](https://bg3.wiki/wiki/Bard)<br> [팔라딘](https://bg3.wiki/wiki/Paladin)<br> [소서러](../classes/sorcerer.md)<br> [워락](../classes/warlock.md)

- 시전자가 가진 특정 [상태와 장비](https://bg3.wiki/wiki/List_of_sources_that_affect_Spell_Save_DC)도 주문 내성 난이도에 영향을 줄 수 있다.
- 주문 시전 클래스는 주문서(단축키 "K")에서 자신의 주문 내성 난이도를 확인할 수 있다. 대상의 내성 굴림은 대상을 살펴보면(단축키 "T") 확인할 수 있다.

- **무기 행동 난이도**
  - 대부분의 무기는 숙련된 사용자가 특수한 "[무기 행동](https://bg3.wiki/wiki/Weapon_actions)"을 할 수 있게 해 주며, 보통 짧은 휴식당 한 번으로 제한된다(예: [척추 꺾기](https://bg3.wiki/wiki/Backbreaker)). 이런 행동에는 대상에게 상태를 걸 기회가 포함된 경우가 많고, 대상은 그 상태를 피하려면 내성 굴림을 시도해야 한다. 각 무기 행동은 어디에도 표시되지 않는 고유한 난이도 보너스를 줄 수 있으며, 흔히 +2이다. 무기 행동에 대한 내성 굴림의 난이도는 다음과 같이 계산된다. 무기 행동 난이도 = 8 + 숙련 보너스 + [근력](abilities/strength.md) 또는 [민첩](abilities/dexterity.md) 수정치(더 높은 쪽) + 무기 행동 고유 난이도 보너스
  - 무기가 아닌 장비에도 무기 행동 난이도를 사용하는 특성이 있을 수 있다. 일부 클래스 특성도 무기 행동 난이도를 사용하는데, 대표적으로 [전투의 대가](https://bg3.wiki/wiki/Battle_Master)의 전투 기법 대부분과 [기절 타격](https://bg3.wiki/wiki/Stunning_Strike_(Unarmed)) 같은 여러 [몽크](https://bg3.wiki/wiki/Monk) 능력이 그렇다.
  - 일부 [고유 무기 행동](https://bg3.wiki/wiki/Weapon_actions)은 대신 주문 내성 난이도를 사용한다.

- **혼합 내성 난이도**: 특정 무기 행동, 대표적으로 [뇌진탕 내려치기](https://bg3.wiki/wiki/Concussive_Smash)는 행동하는 크리처가 주문 내성 난이도와 +2 보너스를 받은 무기 행동 난이도 중 더 높은 쪽을 사용하게 한다.

- **고정 내성 난이도**: 함정이나 독사과처럼 주문 시전자에게서 비롯되지 않은 위협의 경우, 게임은 그 위협이 얼마나 심각하게 의도되었는지에 따라 난이도를 정한다. 예를 들어 살짝 상한 타르트는 먹었을 때 난이도 5 건강 내성 굴림을 요구할 수 있고, 강력한 뱀독은 피해자에게 난이도 15 건강 내성 굴림을 요구할 수 있다. 속성 [화살](https://bg3.wiki/wiki/Arrows), [투척물](https://bg3.wiki/wiki/Grenades), [도포제](https://bg3.wiki/wiki/Coatings) 같은 여러 소모품이 고정 내성 난이도를 사용한다.

### 죽음 내성 굴림

죽음 내성 굴림은 플레이 가능 캐릭터가 [쓰러짐](https://bg3.wiki/wiki/Downed) 상태가 된 뒤에 하는 특수한 내성 굴림이다. 캐릭터가 쓰러짐 상태인 동안 턴마다 한 번씩 굴린다. 죽음 내성 굴림의 난이도는 항상 10이다. 쓰러짐 상태인 캐릭터가 치명타가 아닌 피해를 어떤 출처에서든 받으면 죽음 내성 굴림 한 번이 자동으로 실패한다. 쓰러짐 상태인 캐릭터에 대한 치명타는 실패 2번이 된다. 쓰러짐 상태인 대상에 대한 근접 공격은 항상 치명타로 분류된다.

플레이 가능 캐릭터는 실패가 세 번 쌓이면 [사망](https://bg3.wiki/wiki/Dead)하고 성공이 세 번 쌓이면 안정화되며, 둘 중 먼저 일어나는 쪽이 적용된다.

죽음 내성 굴림은 능력치와 연관되지 않으므로 능력치 수정치를 받지 않고, 숙련 보너스의 혜택도 받지 않는다. 모든 내성 굴림에 적용되는 보너스([축복](https://bg3.wiki/wiki/Bless) 등)나 죽음 내성 굴림에만 적용되는 보너스([가문의 반지](https://bg3.wiki/wiki/Family_Ring) 등)의 혜택만 받는다.

## 주문 시전 능력치

> 자세한 내용은 [주문 시전 능력치](https://bg3.wiki/wiki/Spells#Spellcasting_ability) 문서를 참고.

모든 클래스에는 주문 시전 능력치가 있으며, 그 수정치는 알고 있는 주문의 [명중 굴림](attacks.md)과 [주문 내성 난이도](dice-rolls.md)에 더해진다.[4][5]

- **지능**: [파이터](https://bg3.wiki/wiki/Fighter), [로그](https://bg3.wiki/wiki/Rogue), [위저드](../classes/wizard.md).
- **지혜**: [클레릭](../classes/cleric.md), [드루이드](../classes/druid.md), [몽크](https://bg3.wiki/wiki/Monk), [레인저](https://bg3.wiki/wiki/Ranger).
- **매력**: [바바리안](https://bg3.wiki/wiki/Barbarian), [바드](https://bg3.wiki/wiki/Bard), [팔라딘](https://bg3.wiki/wiki/Paladin), [소서러](../classes/sorcerer.md), [워락](../classes/warlock.md).

클래스가 아닌 출처의 주문은 시전자가 가장 최근에 *첫* 레벨을 올린 클래스의 주문 시전 능력치를 대신 사용한다.

## 클래스와의 상호작용

각 [클래스](https://bg3.wiki/wiki/Classes)에는 주 능력치와 보조 능력치가 지정되어 있다. 이 지정에 특별한 메커니즘상의 의미는 없지만, 캐릭터 생성에서 언급되며 게임 규칙에 익숙하지 않은 플레이어를 위한 추천 역할을 한다. 다만 클래스에는 이 능력치에 의존하는 특성이 흔히 있다.

## 능력치와 기술 개요

### 근력

> 주 문서: [근력](abilities/strength.md)

> “ 근육과 신체적인 힘. 근접 무기를 다루는 효율에 영향을 준다. 도약할 수 있는 거리와 운반할 수 있는 무게도 결정한다. „

— 게임 내 능력치 설명

근력은 크리처가 물리적인 힘을 쓰는 능력을 나타내며, [바바리안](https://bg3.wiki/wiki/Barbarian)과 [파이터](https://bg3.wiki/wiki/Fighter)에게 게임이 추천하는 주 능력치다.

- **명중 및 피해 굴림**: 크리처는 대부분의 근접 무기의 [명중](attacks.md) 및 [피해](damage.md) 굴림 결과에 근력 수정치를 더한다.
- **도약 거리**: 크리처가 [도약](https://bg3.wiki/wiki/Jump)할 수 있는 거리는 근력 수치로 결정된다.
- **운반 한도**: [운반 한도](carrying-capacity.md)는 크리처의 근력 수치를 사용해 [과적](https://bg3.wiki/wiki/Encumbered) 상태가 되기 전까지 운반할 수 있는 무게를 정한다.
- **던지기**: 크리처가 [던지기](https://bg3.wiki/wiki/Throw)할 수 있는 최대 [무게](https://bg3.wiki/wiki/Weight)는 근력 수치로 결정된다.

- **근력 판정**: 근력 판정은 무거운 물체를 밀어 넘어뜨리려 할 때나 대화 중 잠긴 문이나 보관함을 억지로 열려 할 때처럼 물리적인 힘이 필요할 때 이루어진다.
- **운동**: [운동](skills/athletics.md)은 다른 크리처를 [밀치기](https://bg3.wiki/wiki/Shove)하려 할 때와 밀쳐짐에 저항하려 할 때 쓰인다.

#### 근력 내성 굴림

근력 내성 굴림은 드물며, 주로 [넘어짐](https://bg3.wiki/wiki/Prone)에 저항하려 할 때 요구된다.

### 민첩

> 주 문서: [민첩](abilities/dexterity.md)

> “ 날렵함, 반사 신경, 균형. 원거리 무기와 교묘함 무기를 다루는 효율에 영향을 준다. 우선권과 방어력에도 영향을 준다. „

— 게임 내 능력치 설명

민첩은 크리처의 날렵함과 반사 신경을 나타내며, [몽크](https://bg3.wiki/wiki/Monk), [레인저](https://bg3.wiki/wiki/Ranger), [로그](https://bg3.wiki/wiki/Rogue)에게 게임이 추천하는 주 능력치다.

- **명중 및 피해 굴림**: 크리처는 원거리 무기의 명중 및 피해 굴림 결과에 민첩 수정치를 더하며, 민첩 수치가 근력 수치보다 높으면 [교묘함](https://bg3.wiki/wiki/Finesse) 속성이 있는 근접 무기에도 더한다.
- **방어력**: 크리처는 [방어력](armour-class.md) (AC)에도 민첩 수정치를 더해 공격에 맞기 더 어려워진다. 이 보너스는 평갑 [갑옷](https://bg3.wiki/wiki/Armour)을 입으면 최대 *+2*까지만 적용되고([특이한 재질](https://bg3.wiki/wiki/Exotic_Material) 특성이 있는 방어구는 제외), 중갑을 입으면 무시된다.
- **우선권**: 크리처는 전투 중 [턴 순서](turn-based-mode.md)를 정하는 [우선권](initiative.md)을 굴릴 때 민첩 수정치를 더한다.

- **민첩 판정**: 민첩 판정은 날렵하게 움직이려 할 때 이루어진다.
- **곡예**: [곡예](skills/acrobatics.md)는 밀쳐짐 시도에 저항하는 데 쓰인다.
- **손재주**: [손재주](skills/sleight-of-hand.md)는 자물쇠를 따거나, [함정](trap.md)을 해제하거나, 비플레이어 캐릭터를 소매치기하거나, 들키지 않고 아이템을 절도하려 할 때 쓰인다.
- **은신**: [은신](skills/stealth.md)은 다른 캐릭터로부터 [숨기](https://bg3.wiki/wiki/Hide)를 할 때와 [상급 투명](https://bg3.wiki/wiki/Greater_Invisibility_(condition)) 상태에서 들키지 않으려 할 때 쓰인다.

#### 민첩 내성 굴림

민첩 내성 굴림은 범위 피해를 주는 주문과 함정이 흔히 요구하며, 보통 이런 효과의 피해를 절반으로 줄인다.

### 건강

> 주 문서: [건강](abilities/constitution.md)

> “ 체력과 신체적 지구력. 최대 생명력에 영향을 준다. „

— 게임 내 능력치 설명

건강은 크리처의 건강함과 지구력을 나타낸다.

- **생명력**: 크리처는 레벨 업 때 얻는 [생명력](hit-points.md)에 건강 수정치를 더한다. 이 증가는 소급 적용된다.

- **건강 판정**: 건강 판정은 크리처의 회복력을 시험할 때 이루어지지만, 그보다는 건강 내성 굴림을 시도하는 경우가 더 흔하다. 건강 판정은 드물고 연관된 기술이 없다.

#### 건강 내성 굴림

건강 내성 굴림은 특정 주문의 [집중](concentration.md)을 유지하기 위해 굴리며, [독](https://bg3.wiki/wiki/Coatings)이나 대상의 지구력 또는 회복력을 시험하는 주문에 대한 내성 굴림에 쓰인다.

### 지능

> 주 문서: [지능](abilities/intelligence.md)

> “ 기억력과 정신력. 위저드의 주문 시전을 향상시킨다. „

— 게임 내 능력치 설명

지능은 크리처의 기억력과 추론하고 빠르게 생각하는 능력을 나타낸다. [위저드](../classes/wizard.md)에게 게임이 추천하는 주 능력치이며, 위저드, [비술 기사](https://bg3.wiki/wiki/Eldritch_Knight), [비전 괴도](https://bg3.wiki/wiki/Arcane_Trickster)의 주문 시전 능력치다.

- **지능 판정**: 지능 판정은 크리처가 논리나 추론을 적용하려 할 때 또는 특정한 무언가를 기억해 내려 할 때 쓰인다.
- **비전**: [비전](skills/arcana.md)은 마법과 주문의 근원인 위브에 관한 사실을 기억해 내려 할 때 쓰인다.
- **역사**: [역사](skills/history.md)는 특정한 역사적 날짜나 사건을 기억해 내려 할 때 쓰인다.
- **조사**: [조사](skills/investigation.md)는 크리처가 주변의 특이한 것을 발견하는 데 쓰이며, 대화 중 추리를 시도할 때도 쓰인다.
- **자연**: [자연](skills/nature.md)은 자연에 관한 사실을 기억해 내려 할 때 쓰인다.
- **종교**: [종교](skills/religion.md)는 신과 존재의 차원에 관한 사실을 기억해 내려 할 때 쓰인다.

#### 지능 내성 굴림

지능 내성 굴림은 [일리시드](https://bg3.wiki/wiki/Mind_flayer)가 쓰는 것과 같은 사이오닉 주문과 특성에 대해 쓰인다.

### 지혜

> 주 문서: [지혜](abilities/wisdom.md)

> “ 감각과 직관. 클레릭, 드루이드, 레인저의 주문 시전을 향상시킨다. „

— 게임 내 능력치 설명

지혜는 크리처의 직관과 주변에 대한 인식을 나타낸다. [클레릭](../classes/cleric.md)과 [드루이드](../classes/druid.md)에게 게임이 추천하는 주 능력치이며, 클레릭, 드루이드, 몽크, 레인저의 주문 시전 능력치다. 몽크의 클래스 특성 중 여럿이 지혜의 혜택을 받는다.

- **지혜 판정**: 지혜 판정은 상황을 분별하고 행간을 읽으려는 시도다.
- **동물 조련**: [동물 조련](skills/animal-handling.md)은 동물과 상호작용할 때 쓰인다.
- **통찰**: [통찰](skills/insight.md)은 상황을 읽거나 누군가의 의도를 더 잘 이해하려 할 때 쓰인다.
- **의학**: [의학](skills/medicine.md)은 대화 중 다른 이를 치유하고 원조하는 데 쓰이며, [변환술 학파](https://bg3.wiki/wiki/Transmutation_School) 위저드가 [실험적 연금술](https://bg3.wiki/wiki/Experimental_Alchemy) 클래스 특성으로 추가 재료를 [제작](alchemy.md)할 때도 쓰인다.
- **포착**: [포착](skills/perception.md)은 크리처가 숨겨진 보관함, 장치, 함정처럼 주변에 숨겨져 있거나 찾기 어려운 것을 발견하려 할 때와 숨은 크리처를 찾아내려 할 때 쓰인다. 대화 중에는 알아차리기 어려운 세부 사항을 알아차리는 데 쓰인다.
- **생존**: [생존](skills/survival.md)은 숨겨진 보물을 찾아내려 할 때와, 대화 중 동물이나 야생에 대한 경험과 관련된 것을 다룰 때 쓰인다.

#### 지혜 내성 굴림

지혜 내성 굴림은 게임에서 가장 흔한 내성 굴림 중 하나로, 크리처의 의지력, 침착함, 자제력을 시험하는 주문에 저항하기 위해 자주 굴린다.

### 매력

> 주 문서: [매력](abilities/charisma.md)

> “ 개성의 힘. 바드, 팔라딘, 소서러, 워락의 주문 시전을 향상시킨다. 상인의 가격에 영향을 준다. „

— 게임 내 능력치 설명

매력은 크리처가 다른 이와 상호작용할 때 자신의 의지를 관철하는 능력을 나타내며, [바드](https://bg3.wiki/wiki/Bard), [소서러](../classes/sorcerer.md), [워락](../classes/warlock.md), [팔라딘](https://bg3.wiki/wiki/Paladin)에게 게임이 추천하는 주 능력치다. 바바리안, 바드, 팔라딘, 소서러, 워락의 주문 시전 능력치다.

- **매력 판정**: 매력 판정은 대화 중 다른 이에게 영향을 주려는 시도다.
- **기만**: [기만](skills/deception.md)은 다른 이를 속이려 할 때 쓰인다.
- **협박**: [협박](skills/intimidation.md)은 다른 이를 겁주거나 강요하려 할 때 쓰인다.
- **공연**: [공연](skills/performance.md)에 숙련되면 캐릭터가 [악기](https://bg3.wiki/wiki/Musical_Instruments)를 연주할 수 있으며, 이 기술은 다른 이를 즐겁게 하려 할 때 쓰인다.
- **설득**: [설득](skills/persuasion.md)은 다른 이와 협상하거나 다른 이를 납득시키려 할 때 쓰인다. 아이템을 사고팔 때 [상인](traders.md)이 캐릭터에게 제시하는 가격에 영향을 준다.

#### 매력 내성 굴림

매력 내성 굴림은 드물며, 대체로 [추방됨](https://bg3.wiki/wiki/Banished) 상태를 거는 효과에서만 나오거나, [세이의 사령술](https://bg3.wiki/wiki/Necromancy_of_Thay)을 읽을 때처럼 대화에 나오는 지혜 또는 지능 내성 굴림에서 소서러, 워락, 바드에게 클래스에 따른 대안으로 주어진다.

## 능력치 수치의 증가와 감소

능력치 수치를 영구적으로 또는 일시적으로 올리거나 내리는 방법은 여러 가지가 있다.

### 영구적

능력치 수치는 [능력치 향상](https://bg3.wiki/wiki/Feats) 재주 같은 재주로 영구적으로 올릴 수 있다. 재주로는 어떤 수치도 20을 넘길 수 없다.

[퀘스트](https://bg3.wiki/wiki/Quests)와 상호작용을 통해 능력치 수치를 [영구적으로 올리는](permanent-bonuses.md) 방법도 여럿 있으며, 이 방법으로는 능력치 수치를 20 넘게 올릴 수 있다.[6]

드물게 초자연적 또는 마법적 효과([몽크의 광기](https://bg3.wiki/wiki/Monk's_Madness_(-1)) 등)가 하나 이상의 능력치 수치를 영구적으로 낮출 수 있다.

### 일시적

능력치 수치는 마법 [주문](https://bg3.wiki/wiki/Spells), [영약](https://bg3.wiki/wiki/Elixirs), 특수 [장비](https://bg3.wiki/wiki/Equipment) 같은 여러 강화 수단으로 일시적으로 20 넘게 올릴 수 있다.[6]

일부 초자연적 또는 마법적 효과([지능 포식](https://bg3.wiki/wiki/Devour_Intellect) 등)는 대상의 능력치 수치를 하나 이상 일시적으로 낮출 수 있으며, 0까지 낮출 수도 있다. 이런 효과 중 일부는 대상의 능력치 수치를 하나라도 0으로 만들면 대상을 [즉사](https://bg3.wiki/wiki/Atrophied)시키기도 한다.

### 우선순위

능력치 수치를 바꾸는 증가, 감소, 그 밖의 효과는 정해진 순서로 능력치 수치에 적용된다. 이 때문에 경합하는 효과 사이에 가끔 예상 밖의 상호작용이 생길 수 있다.

플레이어 캐릭터의 능력치 수치는 모든 효과를 다음 순서로 적용해 계산한다.

1. 기본 수치는 다른 모든 효과가 수정하는 시작 수치다.
  - 이는 캐릭터 생성기에서 또는 [능력치 재분배](https://bg3.wiki/wiki/Withers#Services) 때 배분한 능력치 포인트로 정해진다. 파티에 영입되는 캐릭터는 기본 수치가 미리 정해진 채로 시작한다.[7]
  - 기본 수치는 15를 넘을 수 없다.
2. 캐릭터 생성기에서 또는 [능력치 재분배](https://bg3.wiki/wiki/Withers#Services) 때 배정하는 +2와 +1 보너스. 파티에 영입되는 캐릭터는 이 보너스가 미리 정해진 채로 시작한다.[7][8]
3. 대부분의 재주(아래 목록)[8]
  - 지금까지 계산한 능력치 수치에 *모든**[참고: 버그]* 재주의 증가를 더한 값이 20 이상이면, 이 재주들 중 하나를 고를 때 그 능력치 수치를 올릴 수 없다.[9]
  - 이 단계에서 증가가 적용되는 재주는 다음과 같다.
    - [능력치 향상](https://bg3.wiki/wiki/Feats)
    - [운동선수](https://bg3.wiki/wiki/Feats)
    - [경갑 숙련](https://bg3.wiki/wiki/Feats#Lightly_Armoured)
    - [평갑 숙련](https://bg3.wiki/wiki/Feats#Moderately_Armoured)
    - [공연가](https://bg3.wiki/wiki/Feats#Performer)
    - [술집 싸움꾼](https://bg3.wiki/wiki/Feats#Tavern_Brawler)
    - [무기의 달인](https://bg3.wiki/wiki/Feats#Weapon_Master)
4. 캐릭터가 변신해서 능력치 수치가 영향을 받는 경우, 지금까지 계산한 캐릭터의 능력치 수치는 변신한 형태의 능력치 수치로 대체된다. *변신 중에는 이후의 증가, 감소, 최솟값이 모두 적용되지는 않는다. [야생 변신 중 작동하는 특성 목록](https://bg3.wiki/wiki/List_of_features_that_work_in_Wild_Shape) 참고.*
5. 다음 효과는 특정한 순서 없이 적용된다.
  - [최댓값이 없는 증가](https://bg3.wiki/wiki/List_of_features_and_items_that_affect_ability_scores#Increases_with_no_maximum)
    - [배우](https://bg3.wiki/wiki/Feats) 재주가 여기에 포함된다.*[참고: 버그]*
  - [최솟값이 없는 감소](https://bg3.wiki/wiki/List_of_features_and_items_that_affect_ability_scores#Decreases_with_no_minimum)
  - [최솟값까지의 감소](https://bg3.wiki/wiki/List_of_features_and_items_that_affect_ability_scores#Decreases_down_to_a_minimum)[10]
6. [최댓값까지의 증가](https://bg3.wiki/wiki/List_of_features_and_items_that_affect_ability_scores#Increases_up_to_a_maximum). 위에서 언급한 재주는 제외한다.
  - 이 증가는 최댓값이 낮은 것부터 차례로 적용된다.
  - 지금까지 계산한 능력치 수치가 증가의 최댓값 이상이면 그 증가는 적용되지 않는다.
  - 지금까지 계산한 능력치 수치가 증가의 최댓값보다 낮지만 증가를 전부 적용하면 그 최댓값을 넘게 되는 경우, 능력치 수치가 그 최댓값이 되는 만큼만 올려 증가를 부분적으로 적용한다.
  - 이 단계에서 증가가 적용되는 재주는 다음과 같다.[11]*[참고: 버그]*
    - [튼튼함](https://bg3.wiki/wiki/Feats)
    - [중갑 숙련](https://bg3.wiki/wiki/Feats#Heavily_Armoured)
    - [중갑의 달인](https://bg3.wiki/wiki/Feats#Heavy_Armour_Master)
    - [회복력](https://bg3.wiki/wiki/Feats#Resilient)
7. [능력치 수치 최솟값](https://bg3.wiki/wiki/List_of_features_and_items_that_affect_ability_scores#Ability_Score_Minimums)
  - 지금까지 계산한 능력치 수치가 이 효과들이 정한 최솟값보다 낮으면 그 최솟값으로 설정된다.
8. 지금까지 계산한 능력치 수치가 0보다 낮으면 0으로 설정된다.[12]
9. 지금까지 계산한 능력치 수치가 30보다 높으면 30으로 설정된다.

이 시점에 계산된 수치가 캐릭터의 최종 능력치 수치다. 이 최종 수치는 무엇보다 캐릭터의 능력치 수정치를 정하는 데 쓰인다.

#### 계산 예시

가상의 캐릭터의 근력 수치는 다음과 같이 계산할 수 있다.

1. 캐릭터 생성기에서 배분한 능력치 포인트로 기본 수치는 15다.
2. 캐릭터 생성기에서 배정한 +2 보너스로 근력 수치가 지금까지 17이 된다.
3. [능력치 향상](https://bg3.wiki/wiki/Feats) 재주가 근력 수치를 2 올려 지금까지 19가 된다.
4. 변신하지 않았으므로 근력 수치는 지금까지 19로 유지된다.
5. [영원한 활력의 물약](https://bg3.wiki/wiki/Potion_of_Everlasting_Vigour)을 마셨고, 이는 근력 수치를 2 올려 지금까지 21이 된다.
6. [중갑의 달인](https://bg3.wiki/wiki/Feats#Heavy_Armour_Master) 재주가 있지만, 지금까지의 근력 수치가 이미 최댓값 20보다 높으므로 중갑의 달인의 근력 증가는 적용되지 않는다. 근력 수치는 지금까지 21로 유지된다.
7. 근력 수치에 최솟값을 부여하는 효과가 없으므로 지금까지의 근력 수치는 21로 유지된다.
8. 지금까지의 근력 수치가 0보다 낮지 않으므로 21로 유지된다.
9. 지금까지의 근력 수치가 30보다 높지 않으므로 21로 유지된다.

캐릭터의 합산된 최종 근력 수치는 21이다.

## 같이 보기

- [능력치 수치에 영향을 주는 장비 목록](https://bg3.wiki/wiki/List_of_equipment_sets/Ability_scores)
- [능력치 수치에 영향을 주는 특성과 아이템 목록](https://bg3.wiki/wiki/List_of_features_and_items_that_affect_ability_scores)

## 버그

- [배우](https://bg3.wiki/wiki/Feats) 재주의 설명에는 매력을 최대 20까지만 올릴 수 있다고 적혀 있지만 실제로는 최댓값이 없다.
- [튼튼함](https://bg3.wiki/wiki/Feats), [중갑 숙련](https://bg3.wiki/wiki/Feats#Heavily_Armoured), [중갑의 달인](https://bg3.wiki/wiki/Feats#Heavy_Armour_Master), [회복력](https://bg3.wiki/wiki/Feats#Resilient) 재주의 능력치 수치 증가는 재주가 부여하는 대부분의 증가와 다르게 작동한다.[13]
  - 변신 중에도, 그 변신이 해당 능력치 수치를 바꾸는 경우에도 적용될 수 있다. 이는 변신하지 않았을 때 그 증가가 적용되는 경우에만, 그리고 그런 경우에는 반드시 일어난다. 그 시점에 계산된 실제 능력치 수치가 이미 20을 넘는지와도 무관하게 일어난다.
  - 수치를 계산할 때 늦은 단계에서 적용되기 때문에:
    - 최댓값이 없는 능력치 수치 증가와 항상 합산되는 대신, 그 증가에 대체될 수 있다.
    - 평소에는 적용되지 않더라도, 감소가 생기면 적용되기 시작해 그 감소를 (적어도 부분적으로) 상쇄할 수 있다.
  - 모든 재주에 적용되는 최댓값 20에는 여전히 포함된다. 즉 이 재주들 중 하나가 능력치 수치를 19에서 20으로 올리면, 최댓값이 없는 증가와 올바르게 합산되는 재주를 포함해 어떤 재주로도 그 수치를 올릴 수 없다. 그런 재주와 능력치 수치 증가 선택의 조합은 레벨 업 때 재주를 반대 순서로 골라야만 가능하다.

## 비고 및 참고 자료

1. ↑ 능력치 수정치는 해당 능력치 수치가 더 올라가더라도 *+10*을 넘을 수 없다.
2. ↑ 커뮤니티에서는 이 굴림을 흔히 "기술 판정"이라고 부르지만, 게임 내에서는 그렇게 부르지 않는다.
3. ↑ [어둠의 충동](https://bg3.wiki/wiki/The_Dark_Urge_(Origin))에 저항하는 일부 판정처럼, 특정 스토리 이벤트에서는 이런 방식으로 보너스를 추가할 수 없다.
4. ↑ 시전 클래스의 주 능력치는 항상 주문 시전 능력치와 일치한다. 단, 레인저와 하위 클래스의 클래스 특성으로 주문 시전을 얻는 클래스는 예외다.
5. ↑ 종족 주문은 따로 지정된 능력치를 사용할 수 있다. 예를 들어 [엘프](https://bg3.wiki/wiki/Elf)와 [하프엘프](https://bg3.wiki/wiki/Half-elf) 종족이 캐릭터 생성 때 부여하는 [소마법](https://bg3.wiki/wiki/List_of_cantrips)은 캐릭터의 클래스와 관계없이 항상 지능을 사용한다.
6. ↑ 6.0 6.1 [상실의 거울](https://bg3.wiki/wiki/Mirror_of_Loss)은 능력치 수치를 영구적으로 올릴 수도, 일시적으로 낮출 수도 있다.
7. ↑ 7.0 7.1 캐릭터가 파티에 영입되면 능력치 수치가 플레이어가 조작하지 않던 때와 다른 값으로 바뀔 수 있다.
8. ↑ 8.0 8.1 툴팁은 이 능력치 수치 증가를 "클래스에서"라는 한 줄에 합쳐서 표시한다.
9. ↑ 이 재주들은 능력치 수치 증가 선택지 중 어느 것도 고를 수 없으면 재주를 고를 수 없다. 모드 없이 이런 상황은 [공연가](https://bg3.wiki/wiki/Feats#Performer) 재주에서만 생길 수 있는데, 이런 재주 중 능력치 수치 선택지가 하나(매력)뿐인 유일한 재주이기 때문이다.
10. ↑ 감소의 최솟값은 다른 감소 및 최댓값이 없는 증가와의 순서가 영향을 주지 않는 방식으로 적용된다. 최솟값까지의 감소는 어느 출처든, 추가 감소로 인해 (모든 단계를 거쳐 계산된) 총 능력치 수치가 지정된 최솟값보다 낮아지게 된다면 그 추가 감소를 부여하지 않는다.
11. ↑ 이 재주들은 능력치 수치 증가가 적용되지 않는 경우에도 재주를 고를 수 있다.
12. ↑ 크리처의 능력치 수치가 0으로 줄어들면 그 크리처는 죽을 수도 있고 죽지 않을 수도 있다. [위축](https://bg3.wiki/wiki/Atrophied) 참고.
13. ↑ 재주들의 작동 방식에서 보이는 이 불일치는 게임 UI의 불일치와 연관된다. 이 재주들과 [배우](https://bg3.wiki/wiki/Feats)는 설명에서만 능력치 수치 증가를 언급하며, 부여되는 지속 효과의 설명에도 언급된다. 다른 모든 재주는 능력치 수치 증가를 고르기 위한 +와 - 조작 버튼을 UI에 제공하고(선택지가 매력 하나뿐인 [공연가](https://bg3.wiki/wiki/Feats#Performer)도 마찬가지다), 부여되는 지속 효과의 설명에는 능력치 수치 증가가 언급되지 않는다.
