---
id: dice-rolls
title_en: Dice rolls
title_ko: 주사위 굴림
translation: {status: draft, translator: fable, glossary: 0.2-draft}
section: core-rules
source_url: https://bg3.wiki/wiki/Dice_rolls
source_revision: 441478
source_lastmod: '2026-11-29T23:33:50Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Gameplay mechanics
---

# 주사위 굴림 (Dice rolls)

**주사위 굴림**은 *발더스 게이트 3*의 핵심 게임 메커니즘이다. 플레이어 캐릭터가 대부분의 행동을 시도할 때, 해당하는 난이도나 방어력, 그리고 행동하는 캐릭터의 수정치를 바탕으로 굴림이 결과를 정한다. 접근 방식은 플레이어의 선택이 정하고, 능력 판정의 성공 여부, 공격의 명중 여부, 피해량 같은 최종 결과는 굴림이 정한다.

## 주사위 표기

주사위는

d

뒤에 해당 주사위의 면 수를 붙여 표기한다:

- d4
- d6
- d8
- d10
- d12
- d20

굴리는 주사위의 개수는 *d* 바로 앞에 표기한다. 굴림에 적용되는 수정치는 주사위 표기 뒤에 덧셈(보너스)이나 뺄셈(페널티)으로 적는다. 예를 들어 이십면체 주사위 하나를 수정치 없이 굴리면 1d20으로 표기한다. 육면체 주사위 두 개를 +3 수정치와 함께 굴리면 2d6+3으로 표기한다.

나올 수 있는 결과의 범위는 흔히 괄호 안에 적으며, 피해 굴림에서 특히 그렇다. 예를 들어 [마법 화살](https://bg3.wiki/wiki/Magic_Missile) 주문의 화살 하나는 1d4+1 (2-5) 역장 피해를 준다. 이는 1d4를 굴리고 결과에 1을 더한다는 뜻이며, 가능한 합계는 2에서 5의 피해다. 주사위를 여러 개 굴릴 때는 범위 안의 모든 숫자가 같은 확률로 나오지 않는다는 점에 유의한다. 이는 피해 굴림의 수학에서 설명한다.

일부 경우(명중 굴림 등)에는 게임이 성공 확률을 퍼센트로 표시하며, 이 값은 이 문서에서 설명하는 수정치와 기타 요소로 계산된다. 난이도 15인 판정에 1d20+4(범위 5~24)를 굴리면 성공 확률이 50%로 표시된다(11에서 20까지의 굴림이 최소 15가 된다).

## 수정치

주사위 굴림에는 여러 수정치가 더해질 수 있다. 수정치는 결과에 더하는 보너스이거나 결과에서 빼는 페널티다. 한 굴림에 여러 출처의 보너스와 페널티가 있을 수 있으며, 이 경우 모두 합산하여 하나의 수정치로 나타낸다. 예를 들어 +5 보너스와 -2 페널티가 있는 d20 굴림은 1d20+3으로 나타낸다.

- ***능력치 수정치***: 대부분의 굴림에는 연관된 [능력치](abilities.md)가 있으며, 크리처는 해당하는 능력치 수정치를 굴림 결과에 더한다. 일부 특성은 특정 유형의 굴림에 쓰이는 수정치를 바꾼다. 예를 들어 주문 [실레일리](https://bg3.wiki/wiki/Shillelagh)는 시전자가 주문을 건 무기의 명중 굴림과 피해 굴림에 근력이나 민첩 대신 주문 시전 능력치 수정치를 더하게 한다.
- ***숙련 보너스***: 크리처는 자신이 숙련된 무기, 기술, 내성 굴림을 사용하는 명중 굴림, 능력 판정, 내성 굴림에 숙련 보너스를 더한다. 숙련 보너스는 모든 주문 명중 굴림에도 더해진다.
- ***추가 수정치***: 일부 특성과 [상태](conditions.md)는 굴림 결과에 추가 수정치를 더한다. 예를 들어 [인도](https://bg3.wiki/wiki/Guidance)는 받는 이의 능력 판정 결과에 1d4를 더한다.

## d20 굴림

크리처가 실패할 가능성이 있는 행동을 시도할 때마다, 시도의 성공 여부를 정하기 위해 목표값을 상대로 d20을 굴리고 적용되는 수정치를 더한다. 결과가 목표값 이상이면 시도는 성공한다. 결과가 목표값보다 낮으면(일부 굴림에서는 수정치를 적용하지 않은 주사위 값이 1이면) 시도는 실패한다.

이러한 시도는 대상의 [방어력](armour-class.md)(AC)을 상대로 굴리는 명중 굴림, 판정의 난이도(DC)를 상대로 굴리는 능력 판정, 내성 난이도를 상대로 굴리는 내성 굴림으로 분류된다. 일반적으로 대부분의 d20 굴림은 비슷한 공식을 따른다:

d20 + 능력치 수정치 + 숙련 보너스(숙련된 경우) + 기타 수정치

- ***명중 굴림***: 크리처가 대상을 공격할 때, 공격의 명중 여부를 정하기 위해 대상의 방어력을 상대로 명중 굴림을 한다. 사용하는 무기(또는 무기가 없다는 점)가 적용할 능력치 수정치를 정하며, 보통 근력이나 민첩이다.[1] 공격이 명중하면 공격자는 피해를 굴린다. 크리처는 보통 장착한 [무기](https://bg3.wiki/wiki/Weapons)로 공격하지만, [섬뜩한 파동](https://bg3.wiki/wiki/Eldritch_Blast) 같은 일부 [주문](https://bg3.wiki/wiki/Spells)은 시전자가 주문 명중 굴림을 해야 한다. 주문 공격은 무기 공격과 비슷하게 작동하지만, 능력치 수정치를 정할 때 시전자의 주문 시전 능력치를 사용한다.
- ***내성 굴림***: 함정, 주문, 상태 및 기타 위해의 원인은 크리처에게 그 효과를 피하거나 줄일 기회를 줄 수 있으며, 이를 내성 굴림 또는 내성이라 한다. 내성 굴림을 시도하려면 크리처는 목표 내성 난이도를 상대로 d20을 굴린다. 내성 굴림에 연관된 능력치는 원인이 일으키는 위해의 유형에 따라 정해진다. 피해야 하는 물리적 위협에는 민첩 내성 굴림을 한다. 독성 효과에는 건강 내성 굴림을 한다. 마법적이거나 비물질적인 효과에는 지능, 지혜, 매력 내성 굴림을 할 수 있으며, 지혜가 가장 흔하다.
- ***능력 판정***: 능력 판정은 특정 과제를 수행하려는 시도이며, 연관된 능력치와 난이도는 게임이 그 과제에 맞게 정한다. 굴림의 최종 결과가 난이도 이상이면 시도는 성공한다.

난이도(DC)는 능력 판정과 내성 굴림을 할 때 상대로 굴리는 숫자다. 과제를 달성하기가 얼마나 어려운지를 나타낸다.

이 숫자는 시도하는 과제에 따라, 내성 굴림의 경우에는 극복해야 하는 주문, 상태, 행동에 따라 정해진다.

### 내추럴 1과 20

d20 굴림에서 수정치를 적용하지 않은 1이나 20이 나오는 것을 "내추럴 1" 또는 "내추럴 20"이라 한다. 명중 굴림이나 능력 판정에서 내추럴 1은 항상 자동 실패이고,[2] 내추럴 20은 수정치를 적용한 최종 결과와 관계없이 항상 자동 성공이다.

명중 굴림이나 능력 판정과 달리, 대부분의 내성 굴림은 d20 결과가 내추럴 1이나 내추럴 20이어도 실패나 성공이 보장되지 않는다. 단, [집중](concentration.md)을 유지하기 위한 내성 굴림이나 대화 중에 일어나는 내성 굴림은 예외다.

### 이점과 불리점

많은 상황과 상태가 크리처의 d20 굴림에 [이점](advantage.md)이나 [불리점](advantage.md)을 준다. 이점을 받고 굴리는 크리처는 d20 두 개를 따로 굴려 둘 중 높은 결과를 사용한다. 불리점이 있으면 둘 중 낮은 결과를 사용한다.

한 주사위 굴림에 이점이나 불리점의 출처가 여럿 있어도 크리처는 추가 혜택이나 페널티를 받지 않으며, 여전히 두 번만 굴린다. 또한 한 굴림에 이점과 불리점이 모두 있으면 서로 상쇄되어, 어느 한쪽의 출처가 여럿이더라도 d20 하나만 굴린다.

이점과 불리점의 출처 전체 목록은 다음 문서를 참고한다:

- 명중 굴림: [이점](https://bg3.wiki/wiki/List_of_sources_of_advantage_and_disadvantage_on_attack_rolls)과 [불리점](https://bg3.wiki/wiki/List_of_sources_of_advantage_and_disadvantage_on_attack_rolls)
- 내성 굴림: [이점](https://bg3.wiki/wiki/List_of_features_and_items_that_affect_saving_throws)과 [불리점](https://bg3.wiki/wiki/List_of_features_and_items_that_affect_saving_throws)

[수동 기술 수치](passive-checks.md)를 정할 때는 이점이나 불리점이 있으면 결과에 단순히 고정값 5를 더하거나 뺀다.

## 능력 판정

능력 판정은 크리처가 과제에 성공하는지 실패하는지 정하기 위한 주사위 굴림이다. 과제의 난이도를 상대로 굴린다. 이 판정의 난이도는 대체로 게임이 미리 정해 둔다. 각 능력 판정은 게임의 여섯 가지 [능력치](abilities.md) 중 하나를 사용하며, 크리처는 자신이 하는 능력 판정의 결과에 해당 능력치의 능력치 수정치를 더한다.

### 기술

능력 판정은 보통 지정된 기술을 사용한다. 기술은 특정 전문 분야이며, 각각 하나의 능력치와 연관되고 캐릭터가 숙련될 수 있다.

캐릭터는 자신이 숙련된 기술을 사용하는 능력 판정에 숙련 보너스를 더한다.[3]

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

사용자 지정 캐릭터는 캐릭터 생성 때 고른 [출신](https://bg3.wiki/wiki/Backgrounds)에 따라 기술 두 가지에 숙련을 얻으며, [오리진](https://bg3.wiki/wiki/Origins) 캐릭터는 출신이 미리 정해져 있다. 모든 캐릭터는 [클래스](https://bg3.wiki/wiki/Classes)가 정하는 기술 목록에서 숙련될 기술을 2개 더 고를 수 있다([바드](https://bg3.wiki/wiki/Bard)와 [레인저](https://bg3.wiki/wiki/Ranger)는 3개, [로그](https://bg3.wiki/wiki/Rogue)는 4개를 고른다).

또한 일부 [종족](https://bg3.wiki/wiki/Races), 하위 클래스, [재주](https://bg3.wiki/wiki/Feats)도 특정 기술에 숙련을 부여하며, [바드](https://bg3.wiki/wiki/Bard)는 레벨 2에 클래스 특성 [다재다능](https://bg3.wiki/wiki/Jack_of_All_Trades)을 얻어, 숙련되지 *않은* 기술을 사용하는 능력 판정에 숙련 보너스의 절반(내림)을 더할 수 있다.

숙련은 중첩되지 않는다. 한 기술에 숙련의 출처가 여럿 있어도 이득이 없다.

#### 전문화

캐릭터는 기술에 전문화를 가질 수도 있으며, 이 경우 해당 능력 판정을 할 때 숙련 보너스의 *두 배*를 더한다. 한 기술에 숙련과 전문화를 모두 가질 수는 있지만, 둘은 중첩되지 않는다. 다만 전문화의 일부 출처는 캐릭터가 이미 그 기술에 숙련되어 있어야 한다.

해당 기술에 미리 숙련되어 있어야 하는 전문화의 출처는 다음과 같다:

- [바드](https://bg3.wiki/wiki/Bard)는 레벨 3과 10에 각각 자신이 숙련된 기술 두 가지에 전문화를 얻는다.
- [로그](https://bg3.wiki/wiki/Rogue)는 레벨 1과 6에 각각 자신이 숙련된 기술 두 가지에 전문화를 얻는다.

해당 기술에 미리 숙련되어 있지 않아도 되는 전문화의 출처는 다음과 같다:

- [바위 노움의](https://bg3.wiki/wiki/Gnome) [역사](skills/history.md) 전문화
- [지식 권역](https://bg3.wiki/wiki/Knowledge_Domain) [클레릭이](../classes/cleric.md) 레벨 1에 다음 기술 중 두 가지를 골라 얻는 전문화: [비전](skills/arcana.md), [역사](skills/history.md), [자연](skills/nature.md), [종교](skills/religion.md)
- [배우](https://bg3.wiki/wiki/Feats) 재주로 얻는 [기만](skills/deception.md)과 [공연](skills/performance.md) 전문화
- [일리시드 전문화](https://bg3.wiki/wiki/Illithid_Expertise) 특성으로 얻는 [기만](skills/deception.md), [협박](skills/intimidation.md), [설득](skills/persuasion.md) 전문화

### 능력 판정의 유형

- **자동 굴림**: 일부 능력 판정은 자동으로 이루어진다. 예를 들어 크리처가 함정에 다가가면, 함정을 알아차리는지 정하기 위해 [포착](skills/perception.md) 판정을 굴린다. 포착은 지혜 기술이므로, 크리처는 능력 판정에 지혜 수정치를 더하고, 포착에 숙련되어 있으면 숙련 보너스도 더한다.
- **대화 중**: 능력 판정은 대화 중에도 흔하며, 일부 대답은 결과를 정하기 위해 능력 판정이 필요하다. 예로는 [설득](skills/persuasion.md), [기만](skills/deception.md), [협박](skills/intimidation.md) 같은 매력 기술로 다른 이에게 영향을 주는 경우나, [비전](skills/arcana.md), [역사](skills/history.md), [종교](skills/religion.md) 같은 지능 기술로 사실을 알아내거나 기억해 내는 경우가 있다. 이러한 판정 전에는 화면 아래쪽에 "보너스 추가"라는 버튼이 나타나,[4] 플레이어 캐릭터와 다른 파티원이 특정 주문이나 아이템을 사용해 판정에 보너스를 줄 수 있다. 함정을 해제하거나 자물쇠를 딸 때처럼 물체와 상호작용하며 능력 판정을 할 때도 가능하다.
- **대결 판정**
  - 대결 판정은 두 크리처가 모두 굴림을 하여 더 좋은 굴림을 한 쪽이 이기는 상황이다. 한 크리처가 굴림을 하여 상대 크리처의 굴림에 대한 [난이도](dice-rolls.md)를 정한다고 볼 수도 있다. 한 가지 예는 [숨음](https://bg3.wiki/wiki/Hide) 상태에서 공격하는 경우로, 이때 대상은 포착을 굴리고 공격자는 은신을 굴려 맞선다.
  - 능동적인 굴림 대신 [수동 판정](passive-checks.md)이 쓰일 수도 있다. 예를 들어 아군이 아닌 크리처의 시야 안에서 숨는 플레이어 캐릭터는 상대 크리처의 수동 포착 수치에 맞서는 은신 판정을 해야 한다. 다른 예는 크리처를 [밀치기](https://bg3.wiki/wiki/Shove)하거나 [던지기](https://bg3.wiki/wiki/Throw)하려는 경우로, 이때 시도하는 크리처는 [운동](skills/athletics.md) 판정을 굴리고, 이는 상대 크리처의 수동 운동 수치나 수동 [곡예](skills/acrobatics.md) 수치(둘 중 높은 쪽)에 맞선다.

#### 판정의 빈도

포착은 함정, 숨겨진 물체, 매복 주변에서 자동으로 발동하므로 게임에서 가장 자주 굴리는 기술에 속한다.

대화에서만 나타나는 기술 3가지인 설득, 기만, 협박 중에서는 설득이 가장 흔하고(대화 293개에 등장), 협박(대화 209개에 등장), 기만(대화 147개) 순이다.[*확인 필요*]

근접 전투에서 쓰이는 두 기술인 운동과 곡예 중에서는 대체로 운동이 더 유용하다. 운동은 밀칠 때와 밀쳐질 때 모두 판정하지만, 곡예는 밀쳐질 때만 판정하기 때문이다. 운동은 전투 밖에서도 곡예보다 판정이 많다(곡예는 게임 전체에서 비전투 판정이 2개뿐이다).[*확인 필요*]

비전은 가장 흔한 지식 판정에 속하며, 마법 장치를 사용하는 선택지를 열어 주는 경우가 많다. 동물 조련, 의학, 공연 굴림은 덜 흔하며, 동물 조련은 [동물과 대화](https://bg3.wiki/wiki/Speak_with_Animals)를 쓸 수 있으면 선택지로 나타나지 않는다.

## 내성 굴림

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

## 명중 굴림

크리처는 대상을 공격할 때 명중 굴림을 하며, 보통 [무기](https://bg3.wiki/wiki/Weapons)나 [주문](https://bg3.wiki/wiki/Spells)을 사용한다.

명중 굴림의 결과가 대상의 방어력 이상이면 공격이 명중하고, [면역](resistances.md)이나 다른 특성이 막지 않는 한 공격자는 피해를 굴린다. 결과가 대상의 방어력보다 낮으면 [치명타](critical-hit.md)가 아닌 한 공격은 빗나간다.

### 명중 굴림 수정치

명중 굴림은 항상 연관된 능력치를 사용한다:

- 비무장 공격, 근접 무기 공격, 투척 무기 공격은 대체로 공격하는 크리처의 [근력](abilities/strength.md) 수정치를 더한다.
- 원거리 무기로 하는 공격은 크리처의 [민첩](abilities/dexterity.md) 수정치를 더한다.
- [교묘함](https://bg3.wiki/wiki/Finesse) 속성이 있는 무기의 공격, 또는 [무술: 날렵한 공격](https://bg3.wiki/wiki/Martial_Arts:_Dextrous_Attacks)을 가진 크리처의 [몽크](https://bg3.wiki/wiki/Monk) 무기 공격과 비무장 공격은 공격자의 근력 수정치와 민첩 수정치 중 높은 쪽을 더한다.
- 주문 공격은 시전자의 [주문 시전 능력치 수정치](https://bg3.wiki/wiki/Spells)를 더하며, 이는 대체로 [클래스](https://bg3.wiki/wiki/Classes)에 따라 정해진다.

주문 공격, 비무장 공격, 공격자가 숙련된 무기로 하는 공격은 [숙련](proficiency.md) 보너스도 더한다. 특정 공격은 추가 수정치도 더한다:

- 공격자가 [마법 부여](enchantment.md) 무기를 사용하면 +1에서 +3까지의 마법 부여 수치가 더해진다.
- [고지대 규칙](high-ground-rules.md)에 따라, 최소 2.5 m (8 ft) 위에서 공격하면 명중 굴림에 +2 보너스가 적용되고, 최소 2.5 m (8 ft) 아래에서 공격하면 -2 페널티가 적용된다.

명중 굴림은 다음으로도 수정된다:

- [클래스](https://bg3.wiki/wiki/Classes) [특성](features.md) - 예: [궁술](https://bg3.wiki/wiki/Archery)
- [도포제](https://bg3.wiki/wiki/Coatings) - 예: [희석된 예리함의 기름](https://bg3.wiki/wiki/Diluted_Oil_of_Sharpness)
- [상태](conditions.md) - 예: [번개 충전](https://bg3.wiki/wiki/Lightning_Charges)
- [재주](https://bg3.wiki/wiki/Feats) - 예: [명사수](https://bg3.wiki/wiki/Feats#Sharpshooter)
- [아이템](https://bg3.wiki/wiki/Items) - 예: [민첩의 장갑](https://bg3.wiki/wiki/Gloves_of_Dexterity)
- [주문](https://bg3.wiki/wiki/Spells) - 예: [축복](https://bg3.wiki/wiki/Bless)

전체 목록은 [명중 굴림에 영향을 주는 특성 및 아이템 목록](https://bg3.wiki/wiki/List_of_features_and_items_that_affect_attack_rolls)을 참고한다.

### 치명타

> 주 문서: [치명타](critical-hit.md)

크리처가 명중 굴림에서 내추럴 20을 굴리면 그 공격은 치명타다. 치명타는 대상의 방어력과 관계없이 자동으로 명중하며, 공격자는 피해를 정할 때 평소의 두 배만큼 주사위를 굴린다. 여기에는 [강타](https://bg3.wiki/wiki/Smite)나 [전투 기법](https://bg3.wiki/wiki/Manoeuvres)에서 오는 추가 주사위도 포함된다. 다만 일부 아이템(예: [아다만틴 방패](https://bg3.wiki/wiki/Adamantine_Shield))은 치명타에 면역을 부여하여 치명타를 일반 명중 굴림으로 취급한다.

수정치와 고정 보너스(즉 주사위가 관여하지 않는 모든 보너스)는 두 배가 되지 않으며, 크리처의 해당 능력치 수정치도 마찬가지다.

일부 재주, 클래스 특성, 아이템은 [치명타 기준값을 1 낮춰](critical-hit.md), 명중 굴림에서 19나 20을 굴리면 치명타가 나게 한다. 이 효과는 출처가 여럿이면 중첩되어 치명타 기준값이 19 아래로 내려갈 수 있다.

[아다만틴](https://bg3.wiki/wiki/Adamantine) 무기가 물체를 타격하면 그 명중은 항상 치명타다.

### 치명적 실패

크리처가 명중 굴림에서 내추럴 1을 굴리면 그 공격은 치명적 실패다.[2][5] 치명적 실패는 대상의 방어력이나 명중 굴림 수정치와 관계없이 자동으로 실패한다.

### 방어력

방어력(AC)은 크리처를 공격으로 맞히기가 얼마나 어려운지를 나타내는 수치다. 크리처를 맞히려면 명중 굴림의 결과가 대상의 방어력 이상이어야 한다. 방어력은 [갑옷](https://bg3.wiki/wiki/Armour)과 [방패](https://bg3.wiki/wiki/Shields_(equipment))를 장착하거나, 레벨 업 때 특정 [재주](https://bg3.wiki/wiki/Feats)를 고르거나, 특정 [주문](https://bg3.wiki/wiki/Spells)을 사용하여 올릴 수 있다.

#### 기본 공식

갑옷을 입지 않았을 때 방어력을 정하는 공식은 다음과 같다:

- 10 + 민첩 수정치 + 방패 보너스 + 기타 보너스와 페널티

갑옷을 장착하면 10 대신 그 갑옷의 방어력 값이 쓰인다. 민첩에서 오는 방어력 보너스는 평갑을 입으면 보통 +2로 제한되고,[6][7] 중갑을 입으면 완전히 사라진다.

대부분의 [방패](https://bg3.wiki/wiki/Shields_(equipment))는 방어력 +2를 부여하지만, 일부 희귀한 방패는 방어력 +3을 부여한다.

기타 보너스에는 갑옷을 입은 동안 방어력 +1을 부여하는 [방어술](https://bg3.wiki/wiki/Defence) 전투 방식이나, 항상 방어력 +1을 부여하는 [보호의 망토](https://bg3.wiki/wiki/Cloak_of_Protection) 같은 것이 있다. 방어력 보너스는 서로 중첩된다.

#### 기타 공식

모두 서로 중첩되는 방어력 보너스와 달리, 일부 주문과 특성은 갑옷을 입지 않았을 때 방어력을 정하는 새로운 기본 공식을 크리처에게 부여한다. 이 공식들은 한 번에 하나만 적용될 수 있으며, 크리처가 여러 공식을 쓸 수 있으면 그 시점에 가장 높은 방어력이 나오는 공식을 사용한다. 경갑, 평갑, 중갑 태그가 붙은 장비는 그 자체가 방어력 값을 주지 않더라도 장착하면 이 공식들을 쓸 수 없게 한다.

[마법사의 갑옷](https://bg3.wiki/wiki/Mage_Armour)과 [용의 탄력](https://bg3.wiki/wiki/Draconic_Resilience):

- 13 + 민첩 수정치 + 방패 보너스 + 기타 보너스와 페널티

[비무장 방어 (바바리안)](https://bg3.wiki/wiki/Unarmoured_Defence_(barbarian)):

- 10 + 건강 수정치 + 민첩 수정치 + 방패 보너스 + 기타 보너스와 페널티

[비무장 방어 (몽크)](https://bg3.wiki/wiki/Unarmoured_Defence_(monk)):

- 10 + 지혜 수정치 + 민첩 수정치 + 기타 보너스와 페널티

주문 [나무껍질 피부](https://bg3.wiki/wiki/Barkskin)는 영향을 받는 크리처의 방어력이 16보다 낮을 경우 16으로 설정한다. 갑옷을 입어도 방해받지 않는다.

## 피해 굴림

[무기](https://bg3.wiki/wiki/Weapons), [주문](https://bg3.wiki/wiki/Spells), 클래스 [행동](resources.md), [상태](conditions.md)가 주는 기본 피해는 보통 피해 굴림으로 정해진다. 피해 굴림에는 항상 연관된 [피해 유형](damage.md)이 있으며 주사위 표기로 나타낸다(예: 1d4 [관통](damage-types/piercing.md) 또는 2d6 [화염](damage-types/fire.md)).

### 피해 수정치

피해 굴림에 더하는 수정치는 주사위를 여러 개 굴리더라도 출처당 *한 번*만 더한다.

능력치 수정치가 피해 굴림에 더해지는지는 공격에 따라 다르다:

- 무기 공격을 할 때 공격하는 크리처는 보통 명중 굴림과 피해 굴림 모두에 같은 능력치 수정치를 더한다.
- 주문과 주문 공격의 피해 굴림에는 보통 능력치 수정치가 더해지지 않으며, [고통의 파동](https://bg3.wiki/wiki/Agonising_Blast) 같은 특성이 따로 허용하는 경우만 예외다. 주문 설명에는 나와 있지 않지만, [그림자 검](https://bg3.wiki/wiki/Shadow_Blade)은 [화염 검](https://bg3.wiki/wiki/Flame_Blade)과 달리 무기 공격을 할 때 시전자의 근력 수정치와 민첩 수정치 중 높은 쪽을 피해에 더한다.

숙련 보너스는 피해 굴림에 더해지지 않는다. 단, [그림자에 젖은 일격](https://bg3.wiki/wiki/Shadowsoaked_Blow)처럼 사용하는 공격에 그렇게 명시되어 있거나, [헥스블레이드의 저주](https://bg3.wiki/wiki/Hexblade's_Curse) 같은 특성이 허용하는 경우는 예외다.

## 기타 굴림

- **치유**: [치유](healing.md)는 피해 굴림과 비슷한 방식으로 대상의 [생명력](hit-points.md)을 회복시킨다. 치유 굴림에도 수정치가 더해질 수 있지만 이에 대한 일반 규칙은 없으며, 보너스는 치유의 출처에 따라 정해진다. 예를 들어 [치유 물약](https://bg3.wiki/wiki/Potion_of_Healing)은 2d4+2 [생명력](hit-points.md)을 회복시킨다. 치유에 보너스를 주는 마법 아이템, 클래스 특성, 기타 효과도 있으며, [생명 권역](https://bg3.wiki/wiki/Life_Domain) 클레릭의 [생명의 사도](https://bg3.wiki/wiki/Disciple_of_Life) 특성이 그 예다.
- **야생 마법**: [야생 마법](https://bg3.wiki/wiki/Wild_Magic_(sorcerer_subclass)) 소서러가 레벨이 있는 주문을 시전하면, [야생 마법](https://bg3.wiki/wiki/Wild_Magic_(passive_feature)) 격동을 일으키는지 정하기 위해 d20을 굴린다. 격동은 결과가 20일 때만 일어난다. 그 결과로 생기는 효과도 주사위 굴림으로 정해지며, [격노: 야생 마법](https://bg3.wiki/wiki/Rage:_Wild_Magic)에 따른 [야생 마법](https://bg3.wiki/wiki/Wild_Magic_(barbarian_subclass)) 바바리안의 비슷한 격동 효과도 마찬가지다.

## 업보 주사위

업보 주사위 옵션[8]이 켜져 있으면(기본값은 켜짐), 게임은 피해 굴림의 확률 분포를 바꾸고, 굴림에 실패할 때마다 확률이 높아지는 자동 성공을 이따금 강제한다. 행운의 연속에 직접 불이익을 주지는 않지만,[9][10] 업보 주사위의 혜택은 적을 포함한 비플레이어 캐릭터에게도 적용된다. 라리안은 업보 주사위를 쓰는 것이 "친절한 DM"이 있는 것과 비슷하다고 설명했다.[url 3]

자동 성공 메커니즘은 명중 굴림, 대상의 내성 굴림, 대화 중에 하는 능력 판정에 적용된다. 자물쇠 따기나 숨겨진 물체를 찾는 포착 판정처럼 대화 밖에서 하는 능력 판정에는 적용되지 않는다. 내성 굴림의 경우, 업보 주사위는 대상이 내성 굴림에 실패하게 만들어 내성 굴림을 유발한 크리처만 돕는다. 내성 굴림을 성공시키는 일은 없다. 이 때문에 업보 주사위를 켜면 내성 굴림이 실패할 확률이 높아진다.[11]

### 업보 부채

게임은 내부적으로 각 굴림이 성공할 확률 p를 추적한다. 굴림에 실패하면 이 값이 "부채"에 더해진다. 이 부채는 각 플레이어(싱글플레이 게임에서는 파티 전체가 포함된다), 아군 비플레이어 캐릭터, 적에 대해 따로 추적된다. 소환수와 [동행 중인 추종자](https://bg3.wiki/wiki/Companions)는 이들을 조종하는 플레이어의 부채에 포함된다. 대화 판정은 따로 추적되며, 각 플레이어는 자신만의 대화 부채를 가진다. 부채가 양수인 크리처가 굴림을 하면, 게임은 자동으로 통과하는지 보기 위해 숨겨진 굴림을 한다. 자동 성공의 확률은 p1−Debt이다. 자동 성공이 되면 게임은 성공했을 d20 값 중에서 하나를 무작위로 고른다. 그 결과, 성공 가능성이 낮은 공격에서의 자동 성공은 치명타가 될 가능성이 더 높고, 20으로만 성공할 수 있는 공격에서는 항상 치명타가 된다. 그런 다음 게임은 해당 진영의 업보 부채에서 2(1−p)를 뺀다. 자동 성공이 일어나지 않으면 굴림은 평소대로 처리된다.

이 목적상 적의 주문에 대한 내성 굴림 성공은 적의 굴림 실패로 계산되므로(반대의 경우도 같다), 여기서 p는 해당 내성 굴림에 실패할 확률이고 부채는 성공할 때마다 더해진다는 점에 유의한다.

#### 업보 주사위 관련 버그

- 말하는 캐릭터를 판정이나 내성 굴림의 출처이자 대상으로 취급하는 버그 있는 대화가 일부[*확인 필요*] 있다. 이는 사실상 캐릭터 자신의 업보 부채를 그 캐릭터에게 불리하게 쓰는 것으로, 게임이 캐릭터의 목표가 판정 실패라고 여기게 만들어 성공할 때 부채가 쌓이고, 자동 성공이 발동하면 실제로는 판정이 강제로 실패한다. 한 가지 예는 [상실의 거울](https://bg3.wiki/wiki/Mirror_of_Loss)과의 대화다.
  - 판정의 성공 확률 p를 계산할 때 게임은 [믿음직한 재능](https://bg3.wiki/wiki/Reliable_Talent)의 효과를 반영하지 않아, 굴림의 성공이 보장되어 있어도 상당한 부채가 쌓인다.
  - 강제 실패는 믿음직한 재능처럼 원래라면 판정 성공을 보장했을 효과보다 우선한다.

### 피해 분포

업보 주사위를 켰을 때의 부수 효과는 피해 굴림이 [이산 균등 분포](https://en.wikipedia.org/wiki/discrete_uniform_distribution)가 아니라 [정규 분포](https://en.wikipedia.org/wiki/normal_distribution)를 따른다는 것이며, D면체 피해 주사위의 경우 평균은 D+12, 표준 편차는 (D−1)(13−D120)이다. 이로 인해 굴림의 분산이 줄고 결과가 평균 쪽으로 쏠린다. 따라서 [대형 무기 전투](https://bg3.wiki/wiki/Great_Weapon_Fighting)와 [맹렬한 공격자](https://bg3.wiki/wiki/Savage_Attacker)처럼 피해 분산을 줄이는 특성은 업보 주사위가 켜져 있으면 효과가 떨어진다.

## 수학

주사위 굴림 메커니즘을 더 깊이 이해하는 데 다양한 수학을 적용할 수 있다.

### 방어력의 수학

방어력은 높을수록 점점 더 (점점 더 비선형적으로) 유용해진다. 예를 들어 방어력 19에서 20으로 오를 때의 효율 증가는 16에서 17로 오를 때의 효율 증가보다 *크다*. 이를 예로 보면:

- 방어자의 방어력이 16이고 생명력이 10이며, 공격자가 명중 굴림에 +5를 받고 공격당 2의 피해를 준다면, 공격의 명중 확률이 50%이므로 방어자는 평균 10턴 동안 생존한다. 방어자의 방어력이 17로 오르면(명중 확률이 45%로 떨어짐) 평균 ~11.11라운드 동안 생존하며, 이는 ~11.1%의 향상이다.
- 방어자가 방어력 19(맞을 확률 35%)로 시작하면 평균 ~14.29라운드 동안 생존한다. 하지만 방어력이 20(맞을 확률 30%)으로 오르면 평균 ~16.67라운드 동안 생존할 수 있다(효율 ~16.67% 증가).
- 24에서 25로의 차이는 더욱 커서, 효율이 *100%* 증가한다(50 대 100라운드).

### 피해 굴림의 수학

주사위 굴림의 수학 때문에, 예컨대 1d8과 2d4의 차이는 2d4 굴림의 최솟값이 2로 더 높다는 것만이 아니다. d8에서는 각 결과가 같은 확률로 나온다. 5가 나올 확률과 8이 나올 확률이 같다. 반면 2d4 굴림은 통계적으로 합계 8보다 합계 5가 나올 가능성이 더 높다. 이는 가능한 모든 결과를 나타낸 표로 보면 더 잘 설명된다:

| + | + | **1** | **2** | **3** | **4** |
|---|---|---|---|---|---|
| **1번째 굴림** | **1** | 2 | 3 | 4 | **5** |
| **1번째 굴림** | **2** | 3 | 4 | **5** | 6 |
| **1번째 굴림** | **3** | 4 | **5** | 6 | 7 |
| **1번째 굴림** | **4** | **5** | 6 | 7 | 8 |

합계의 가능한 경우 중 5가 얼마나 자주 나타나는지(16가지 중 4가지)와 8이 얼마나 자주 나타나는지(16가지 중 1가지)를 비교해 보자. 이는 2d4 굴림이 5의 피해가 될 확률은 25%이지만 8의 피해가 될 확률은 6.25%뿐이라는 뜻이다. 한편 1d8 굴림은 8가지 경우 중 1가지(12.5%)가 8이므로 최대 피해값인 8이 나올 확률이 실제로 더 높다. 그러나 2d4의 평균 굴림은 5 피해이고 1d8의 평균 굴림은 4.5에 그친다. 따라서 2d4는 대체로 피해량이 더 일정하고 장기적으로 더 높은 굴림 결과를 낸다.

### 이점의 수학

#### 이점이 성공에 미치는 영향

이점을 받고 굴릴 때의 이득(또는 불리점을 받고 굴릴 때의 손해)은 성공하기 위해 1d20 굴림에서 필요한 목표값에 따라 달라진다. 이점의 보너스는 1d20 굴림에서 9, 10, 11, 12, 13이 필요할 때 24-25%까지 커지고, 19를 굴려야 할 때는 9%까지 작아진다.

| 1d20 목표값 | 일반 굴림 | 이점 굴림 | 불리점 굴림 |
|---|---|---|---|
| 1 | 100% | 100% | 100% |
| 2 | 95% | 99.75% | 90.25% |
| 3 | 90% | 99% | 81% |
| 4 | 85% | 97.75% | 72.25% |
| 5 | 80% | 96% | 64% |
| 6 | 75% | 93.75% | 56.25% |
| 7 | 70% | 91% | 49% |
| 8 | 65% | 87.75% | 42.25% |
| 9 | 60% | 84% | 36% |
| 10 | 55% | 79.75% | 30.25% |
| 11 | 50% | 75% | 25% |
| 12 | 45% | 69.75% | 20.25% |
| 13 | 40% | 64% | 16% |
| 14 | 35% | 57.75% | 12.25% |
| 15 | 30% | 51% | 9% |
| 16 | 25% | 43.75% | 6.25% |
| 17 | 20% | 36% | 4% |
| 18 | 15% | 27.75% | 2.25% |
| 19 | 10% | 19% | 1% |
| 20 | 5% | 9.75% | 0.25% |

#### 이점이 주사위 굴림의 평균에 미치는 영향

이점/불리점을 보는 더 일반적인 방법은 주사위 굴림의 평균에 미치는 영향을 계산하는 것이다. 이렇게 하면 특정 굴림을 보는 것보다 더 폭넓게 적용할 수 있고, 굴림에 적용될 수 있는 다른 보너스나 페널티와 비교하기도 쉽다.

이를 위해 먼저 아래에서 쓰는 표기를 분명히 해야 한다. Dn은 n면체 주사위를 나타내고, P(i)는 변수가 값 a를 가질 확률이며, 𝔼는 굴림의 평균 또는 기댓값을 뜻하고, ∑i=abxi는 지표 i가 a에서 b까지 변할 때 수열 x의 합을 뜻한다.

변수 x의 기댓값 𝔼[x]를 계산하는 공식은 x의 가능한 모든 값에 x가 그 값을 가질 확률을 곱한 것의 합과 같다.

n면체 주사위 Dn의 경우 이는 다음과 같다:

𝔼[Dn]=∑i=1n(i⋅P(i))

일반 주사위 굴림의 확률 분포는 균등하며, 이는 모든 i에 대해 P(i)=1/n이라는 뜻이다. ∑i=1ni=12n(n+1)을 사용하면 다음을 얻는다

𝔼[Dn]=∑i=1n(i⋅P(i))=1n(n(n+1)2)=n+12

이점이 있는 주사위 굴림에서 숫자 i가 나올 확률은, 첫째 주사위가 i가 나올 확률에 둘째 주사위가 i 이하가 나올 확률을 곱하고, 여기에 2를 곱한 뒤(주사위 2개는 서로 바꿀 수 있으므로), 두 주사위 모두 i가 나올 확률을 뺀 것과 같다(2를 곱하면서 그 경우를 두 번 셌으므로). 이로부터 다음을 얻는다

Padv(i)=2P(i)∑j=1iP(j)−P(i)2=21n⋅in−1n2=2i−1n2

이를 주사위 Dn의 평균 공식에 적용하면 다음을 얻는다

𝔼[이점이 있는 Dn]=∑i=1ni⋅2i−1n2=2n2⋅∑i=1ni2−1n2⋅∑i=1ni

여기서 제곱의 합이 ∑i=1ni2=16n(n+1)(2n+1)이라는 점을 사용하면 다음을 얻는다

𝔼[이점이 있는 Dn]=2n2(n(n+1)(2n+1)6)−1n2(n(n+1)2)=2n3+1+13n−12−12n=2n3+12−16n

이점이 굴림에 어떤 보너스를 주는지 알기 위해 다음을 계산한다

𝔼[이점이 있는 Dn]−𝔼[Dn]=2n3+12−16n−n+12=16(n−1n)

이 식을 d20에 적용하면, 이점이 있는 것은 평균 +3.325의 보너스와 같다는 결과가 나온다.

대칭성 때문에, 이점 대신 불리점이 있는 경우는 주사위 굴림의 값에 {1,…,n}→{n,…,1}의 치환을 하기만 하면 되고 모든 계산은 그대로 유지된다. 따라서 *이점의 보너스 크기*는 *불리점의 페널티 크기*와 같다.

#### 이점이 치명적 굴림에 미치는 영향

능력 판정, 명중 굴림, 내성 굴림을 할 때 1과 20은 수정치를 더한 뒤의 결과와 관계없이 (거의) 항상 각각 치명적 실패[2]와 치명적 성공으로 취급된다. 이점이나 불리점이 없는 주사위 굴림에서 이는 사실상 치명적 성공이나 치명적 실패가 각각 1/20(즉 5%) 확률로 나온다는 뜻이다.

이점이나 불리점이 있으면 치명적 성공과 치명적 실패의 확률이 크게 늘거나 준다. 예를 들어 이점을 받고 굴릴 때 치명적 실패가 나오는 유일한 경우는 1이 동시에 *두 개* 나오는 것이다. 이 결과의 확률은 1/20⋅1/20=1/400(즉 0.25%)이다. 반대로 치명적 성공은 훨씬 나오기 쉽다. 400가지 가능한 주사위 굴림 결과 중 39가지에서 20이 나온다(첫째 주사위가 20이고 둘째 주사위가 1, 2, 3,... 20인 경우에, 둘째 주사위가 20이고 첫째 주사위가 1, 2, 3,... 20인 경우를 더하고, 20이 두 개 나오는 결과를 중복으로 세지 않도록 하나를 뺀다). 이 결과의 확률은 39/400(즉 9.75%)이다. 불리점을 받고 굴릴 때는 그 반대다. 치명적 성공은 0.25%, 치명적 실패는 9.75%의 확률이다.

사실상 이점을 받고 굴리면 치명적 실패가 나올 가능성은 *20배 *낮아지고**, 치명적 성공이 나올 가능성은 거의 *두 배*가 되며, 불리점은 그 반대다.

| 결과 | 일반 굴림 | 이점 굴림 | 불리점 굴림 |
|---|---|---|---|
| 치명적 실패 (1) | 5% | 0.25% | 9.75% |
| 치명적 성공 (20) | 5% | 9.75% | 0.25% |

## 외부 자료

- [The unexpected logic behind rolling multiple dice and picking the highest](https://www.youtube.com/watch?v=X_DdGRjtwAo) – Matt Parker
- [Advantage and Disadvantage in D&D Next: The Math](http://onlinedungeonmaster.com/2012/05/24/advantage-and-disadvantage-in-dd-next-the-math/) (글과 표가 있는 블로그) 작성자 The Online Dungeon Master (Michael Iachini)
- [D&D 5e: Probabilities for Advantage and Disadvantage](https://statmodeling.stat.columbia.edu/2014/07/12/dnd-5e-advantage-disadvantage-probability/) (그래프와 표가 있는 블로그) 작성자 Bob Carpenter
- [How good is Advantage in D&D?](https://www.youtube.com/watch?v=R0gewfLILw0) – Joseph Newton
- [Everything you ever wanted to know about Karmic Dice](https://redd.it/1ovj329) [Jukervic](https://www.reddit.com/user/Jukervic/)의 reddit 게시물

## 버그

- 특정 주문이나 다른 유형의 능력에 표시되는 내성 굴림 툴팁은, 내성 굴림이 겨냥하는 능력치에 대한 시전자의 능력치 수정치를 사용해 난이도를 잘못 계산한다.
  - 예를 들어 [클레릭](../classes/cleric.md)이 소마법 [신성한 불길](https://bg3.wiki/wiki/Sacred_Flame)을 가지고 있으면, 신성한 불길의 민첩 내성 굴림 툴팁은 주문 내성 난이도를 8 + 클레릭의 *민첩* 수정치 + 숙련 보너스로 잘못 계산한다. 신성한 불길의 실제 주문 내성 난이도는 8 + 클레릭의 *지혜* 수정치 + 숙련 보너스다.

## 비고

1. ↑ 일부 무기에는 [근접 시전자](https://bg3.wiki/wiki/Melee_Caster) 지속 효과가 있어, 대신 주문 시전 능력치 수정치를 사용할 수 있다. 주문 [실레일리](https://bg3.wiki/wiki/Shillelagh)도 비슷한 효과가 있다. [워락](../classes/warlock.md)의 [칼날의 계약](https://bg3.wiki/wiki/Pact_of_the_Blade_(passive_feature)) 특성은 무기 공격에 매력을 사용할 수 있게 한다.
2. ↑ 2.0 2.1 2.2 [하플링의 행운](https://bg3.wiki/wiki/Halfling_Luck)은 거의 모든 내추럴 1 굴림을 처음 한 번 다시 굴리게 해 준다. 다시 1이 나올 수도 있지만 이는 드물며, 따라서 이 종족 재주는 대부분의 치명적 실패를 무효로 한다.
3. ↑ 커뮤니티에서는 이 굴림을 흔히 "기술 판정"이라 부르지만, 게임 안에서는 그렇게 부르지 않는다.
4. ↑ [어둠의 충동](https://bg3.wiki/wiki/The_Dark_Urge_(Origin))에 저항하는 일부 판정처럼, 특정 스토리 이벤트에서는 이런 식으로 보너스를 추가할 수 없다.
5. ↑ [노틸로이드](https://bg3.wiki/wiki/Nautiloid)에 있는 동안에는 파티원과 그 소환수가 치명적 실패를 하지 않는다.
6. ↑ [평갑 숙련자](https://bg3.wiki/wiki/Feats#Medium_Armour_Master) 재주는 이 제한을 +2에서 +3으로 올린다.
7. ↑ 희귀한 평갑 네 가지에는 [특이한 재질](https://bg3.wiki/wiki/Exotic_Material) 지속 효과가 있어, 착용자가 민첩 수정치 전체를 방어력에 더할 수 있다: [민첩의 갑옷](https://bg3.wiki/wiki/Armour_of_Agility), [날 선 올가미 흉갑](https://bg3.wiki/wiki/Sharpened_Snare_Cuirass), [원치 않는 걸작 미늘 갑옷](https://bg3.wiki/wiki/Unwanted_Masterwork_Scalemail), [유안티 미늘 갑옷](https://bg3.wiki/wiki/Yuan-Ti_Scale_Mail).
8. ↑ 이전에는 "조작된 주사위"라고 불렸다
9. ↑ 얼리 액세스 핫픽스 10에서[url 1] 라리안은 이렇게 썼다: "우리는 주사위 굴림 종형 곡선의 극단을 완화하고자 패치 4에서 조작된 주사위를 도입했습니다... 이제부터 조작된 주사위는 굴리는 캐릭터에게 유리한 쪽으로만 RNG를 조정합니다. 즉, 명중이 운 좋게 이어졌다고 해서 그것을 메우려고 빗나가게 만드는 일은 없습니다. 이 변경 사항은 비플레이어 캐릭터와 적에게도 적용됩니다."
10. ↑ 적이 훨씬 더 자주 명중시킨다고 많이 논의된 사례는 버그와 관련이 있었으며, 라리안은 이 버그가 정식 출시 전에 수정되었다고 한다.[url 2]
11. ↑ 업보 주사위의 부정적 영향, 악용될 수 있는 경우, 장기적인 확률에 미치는 영향은 [이](https://redd.it/1ovj329) Reddit 스레드에서 더 살펴볼 수 있다.

1. ↑ 라리안 스튜디오 포럼: Jess (2021-04-15). [Hotfix #10 Now Live! PC/Mac v4.1.104.3536 Stadia v4.1.103.0641](https://forums.larian.com/ubbthreads.php?Number=769744&ubb=showflat). 2025-11-26에 확인함. 2025-09-14에 원본에서 [보존됨](https://web.archive.org/web/20250914070510/https://forums.larian.com/ubbthreads.php?ubb=showflat&Number=769744).
2. ↑ PCGamesN: Will Nelson (2023-07-29). [Baldur's Gate 3's rigged dice rolls won't give 비플레이어 캐릭터s 400% extra damage](https://www.pcgamesn.com/baldurs-gate-3/karmic-dice-fix). 2025-11-26에 확인함. 2025-09-13에 원본에서 [보존됨](https://web.archive.org/web/20250913022015/https://www.pcgamesn.com/baldurs-gate-3/karmic-dice-fix).
3. ↑ PC Gamer: Mollie Taylor (2023-08-11). [If you're stuck in the middle of Baldur's Gate 3's karmic dice debate, Larian says you should think of it like 'a friendly DM'](https://www.pcgamer.com/if-youre-stuck-in-the-middle-of-baldurs-gate-3s-karmic-dice-debate-larian-says-you-should-think-of-it-like-a-friendly-dm/). 2025-11-26에 확인함. 2025-04-06에 원본에서 [보존됨](https://web.archive.org/web/20250406095938/https://www.pcgamer.com/if-youre-stuck-in-the-middle-of-baldurs-gate-3s-karmic-dice-debate-larian-says-you-should-think-of-it-like-a-friendly-dm/).
