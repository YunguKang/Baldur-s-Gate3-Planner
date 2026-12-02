---
id: attacks
title_en: Attacks
title_ko: 공격
translation: {status: draft, translator: fable, glossary: 0.2-draft}
section: core-rules
source_url: https://bg3.wiki/wiki/Attacks
source_revision: 416178
source_lastmod: '2026-11-26T20:56:26Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Gameplay mechanics
---

# 공격 (Attacks)

> "공격"은 이 문서로 넘어온다. 근접 공격은 [주 손 공격](https://bg3.wiki/wiki/Main_Hand_Attack)을 참고한다. 원거리 공격은 [원거리 공격](https://bg3.wiki/wiki/Ranged_Attack)을 참고한다. 근접 추가 공격은 [보조 손 공격 (근접)](https://bg3.wiki/wiki/Off-Hand_Attack_(Melee))을 참고한다. 원거리 추가 공격은 [보조 손 공격 (원거리)](https://bg3.wiki/wiki/Off-Hand_Attack_(Ranged))을 참고한다. 다른 뜻은 [공격 (동음이의)](https://bg3.wiki/wiki/Attack_(disambiguation))을 참고한다.

**공격**은 [크리처](creatures.md)가 대상을 맞히려는 시도이며, 보통 [무기](https://bg3.wiki/wiki/Weapons)나 [주문](https://bg3.wiki/wiki/Spells)을 사용한다.

공격 시도의 결과는 공격자가 대상의 [방어도](armour-class.md)를 상대로 **명중 굴림**을 하여 정한다. 시도가 성공하면 공격은 [피해](damage.md)를 주거나 [상태](conditions.md)를 가할 수 있으며, 둘 다 할 수도 있다.

공격은 **공격 행동**을 하여 할 수 있고, 공격자에게 명중 굴림을 요구하는 다른 [행동](actions.md)을 하여 할 수도 있다.

**주문 공격**은 [주문](https://bg3.wiki/wiki/Spells) 시전의 일부로 하는 명중 굴림이다.

**결과 = d20 + 능력치 수정치 + 숙련 보너스**

## 명중 굴림

> 이 문단은 [주사위 굴림 § 명중 굴림](dice-rolls.md)에서 발췌한 것이다.[편집]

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

크리처가 명중 굴림에서 내추럴 1을 굴리면 그 공격은 치명적 실패다.[1][2] 치명적 실패는 대상의 방어력이나 명중 굴림 수정치와 관계없이 자동으로 실패한다.

### 방어력

방어력(AC)은 크리처를 공격으로 맞히기가 얼마나 어려운지를 나타내는 수치다. 크리처를 맞히려면 명중 굴림의 결과가 대상의 방어력 이상이어야 한다. 방어력은 [갑옷](https://bg3.wiki/wiki/Armour)과 [방패](https://bg3.wiki/wiki/Shields_(equipment))를 장착하거나, 레벨 업 때 특정 [재주](https://bg3.wiki/wiki/Feats)를 고르거나, 특정 [주문](https://bg3.wiki/wiki/Spells)을 사용하여 올릴 수 있다.

#### 기본 공식

갑옷을 입지 않았을 때 방어력을 정하는 공식은 다음과 같다:

- 10 + 민첩 수정치 + 방패 보너스 + 기타 보너스와 페널티

갑옷을 장착하면 10 대신 그 갑옷의 방어력 값이 쓰인다. 민첩에서 오는 방어력 보너스는 평갑을 입으면 보통 +2로 제한되고,[3][4] 중갑을 입으면 완전히 사라진다.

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

## 수정치

### 무기

근접 및 원거리 무기 공격은 무기에 따라 근력이나 민첩을 사용한다. 보통 근접 무기는 근력, 원거리 무기는 민첩이다. 이 규칙의 예외는 근력과 민첩 중 수치가 높은 쪽을 자동으로 고르는 [교묘함](https://bg3.wiki/wiki/Finesse) 무기와, 근접 공격과 원거리 공격 모두에 근력을 사용하는 [투척](https://bg3.wiki/wiki/Thrown) 무기다. 무기가 교묘함과 투척 속성을 모두 가지고 있고 원거리 공격에 쓰이면(즉 던지면), 명중 굴림에는 근력을 사용하지만 피해 굴림에는 근력과 민첩 중 높은 쪽을 사용한다. 이는 표준 5e 규칙에서 [벗어나므로](d-and-d-5e-rule-changes.md) 개발자의 실수일 가능성이 높다.

교묘함과 투척의 가능한 조합을 이해하기 쉽도록 몇 가지 예를 든다:

- [대형 망치](https://bg3.wiki/wiki/Maul)로 근접 공격을 하면 항상 근력을 사용한다.
- [레이피어](https://bg3.wiki/wiki/Rapier)(교묘함)로 근접 공격을 하면 근력과 민첩 중 공격하는 크리처의 수치가 높은 쪽을 사용한다.
- [장궁](https://bg3.wiki/wiki/Longbow)을 쏘아 원거리 공격을 하면 항상 민첩을 사용한다.
- [손도끼](https://bg3.wiki/wiki/Handaxe)(투척)를 던져 원거리 공격을 하면 근력을 사용한다.
- [단검](https://bg3.wiki/wiki/Dagger)(교묘함 및 투척)을 던져 원거리 공격을 하면 명중 굴림에는 근력을 사용하지만, 피해 굴림에는 근력과 민첩 중 공격하는 크리처의 수치가 높은 쪽을 사용한다.

### 주문

주문의 경우 수정치에 쓰이는 능력치는 시전자의 클래스에 따라 다르다:

| [지능](abilities/intelligence.md) | [지혜](abilities/wisdom.md) | [매력](abilities/charisma.md) |
|---|---|---|
| [비전 괴도](https://bg3.wiki/wiki/Arcane_Trickster)<br> [비술 기사](https://bg3.wiki/wiki/Eldritch_Knight)<br> [위저드](../classes/wizard.md)<br> | [클레릭](../classes/cleric.md)<br> [드루이드](../classes/druid.md)<br> [몽크](https://bg3.wiki/wiki/Monk)<br> [레인저](https://bg3.wiki/wiki/Ranger)<br> | [바바리안](https://bg3.wiki/wiki/Barbarian)<br> [바드](https://bg3.wiki/wiki/Bard)<br> [팔라딘](https://bg3.wiki/wiki/Paladin)<br> [소서러](../classes/sorcerer.md)<br> [워락](../classes/warlock.md)<br> |

발더스 게이트 3에서는 [두루마리](https://bg3.wiki/wiki/Scrolls)로 주문을 시전할 때에도 같은 능력치 수정치가 적용되며, 시전하는 주문이 원래 자신의 클래스가 쓸 수 없는 주문이어도 마찬가지다. 예를 들어 [소서러](../classes/sorcerer.md)가 두루마리로 [유도 화살](https://bg3.wiki/wiki/Guiding_Bolt)([클레릭](../classes/cleric.md) 전용 주문)을 시전하면 그 주문의 명중 굴림에 자신의 [매력](abilities/charisma.md) 수정치를 더한다.

#### 수정치의 값

어떤 능력치가 쓰이든, 보너스나 페널티의 값은 쓰이는 능력치가 얼마나 높은지에 따라 다음 표를 따른다:

| 능력치 | 수정치 값 |  | 능력치 | 수정치 값 |
|---|---|---|---|---|
| 1 | -5 |  | 16-17 | +3 |
| 2-3 | -4 |  | 18-19 | +4 |
| 4-5 | -3 |  | 20-21 | +5 |
| 6-7 | -2 |  | 22-23 | +6 |
| 8-9 | -1 |  | 24-25 | +7 |
| 10-11 | +0 |  | 26-27 | +8 |
| 12-13 | +1 |  | 28-29 | +9 |
| 14-15 | +2 |  | 30 | +10 |

### 숙련 보너스

공격하는 크리처가 자신이 하는 공격에 맞는 종류의 [숙련](proficiency.md)을 가지고 있으면, 그 크리처의 [숙련 보너스](proficiency.md)가 굴림 결과에 더해진다.

[무기](https://bg3.wiki/wiki/Weapons) 공격의 경우, 크리처는 공격에 사용하는 무기에 숙련되어 있어야 한다. 주문 공격의 경우 모든 크리처가 자동으로 숙련된 것으로 본다.

보너스의 값은 공격하는 크리처의 레벨에 따라 다르다:

| 레벨 | 숙련 보너스 |
|---|---|
| 1~4 | + 2 |
| 5~8 | + 3 |
| 9~12 | + 4 |

## 같이 보기

- [명중 굴림에 영향을 주는 특성 및 아이템 목록](https://bg3.wiki/wiki/List_of_features_and_items_that_affect_attack_rolls)
- [명중 굴림의 이점 및 불리점 출처 목록](https://bg3.wiki/wiki/List_of_sources_of_advantage_and_disadvantage_on_attack_rolls)

## 주석 및 참고

1. ↑ [하플링의 행운](https://bg3.wiki/wiki/Halfling_Luck)은 거의 모든 내추럴 1 굴림을 처음 한 번 다시 굴리게 해 준다. 다시 1이 나올 수도 있지만 이는 드물며, 따라서 이 종족 재주는 대부분의 치명적 실패를 무효로 한다.
2. ↑ [노틸로이드](https://bg3.wiki/wiki/Nautiloid)에 있는 동안에는 파티원과 그 소환수가 치명적 실패를 하지 않는다.
3. ↑ [평갑 숙련자](https://bg3.wiki/wiki/Feats#Medium_Armour_Master) 재주는 이 제한을 +2에서 +3으로 올린다.
4. ↑ 희귀한 평갑 네 가지에는 [특이한 재질](https://bg3.wiki/wiki/Exotic_Material) 지속 효과가 있어, 착용자가 민첩 수정치 전체를 방어력에 더할 수 있다: [민첩의 갑옷](https://bg3.wiki/wiki/Armour_of_Agility), [날 선 올가미 흉갑](https://bg3.wiki/wiki/Sharpened_Snare_Cuirass), [원치 않는 걸작 미늘 갑옷](https://bg3.wiki/wiki/Unwanted_Masterwork_Scalemail), [유안티 미늘 갑옷](https://bg3.wiki/wiki/Yuan-Ti_Scale_Mail).
