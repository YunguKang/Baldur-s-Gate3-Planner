---
id: armour-class
title_en: Armour Class
title_ko: 방어력
translation: {status: draft, translator: fable, glossary: 0.2-draft}
section: core-rules
source_url: https://bg3.wiki/wiki/Armour_Class
source_revision: 439529
source_lastmod: '2026-11-28T23:36:35Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Gameplay mechanics
---

# 방어력 (Armour Class)

|  | 이 주제에는 [커뮤니티 가이드](https://bg3.wiki/wiki/Guide:Armour_Class)가 있다. |
|---|---|

**방어력**(**AC**)은 크리처가 공격에 맞기 얼마나 어려운지를 나타내는 수치다. 크리처를 명중시키려면 [명중 굴림](attacks.md) 결과가 대상의 방어력 이상이어야 한다. AC는 [갑옷](../equipment/armour/armour.md)과 [방패](https://bg3.wiki/wiki/Shields)를 장착하거나, 레벨이 오를 때 특정 [재주](../feats/feats.md)를 선택하거나, 특정 [주문](../spells/spells.md)을 사용해 높일 수 있다.

## 공식

AC를 결정하는 기본 공식은 다음과 같다.

- 10 + [민첩 수정치](abilities/dexterity.md) + 갑옷 보너스 + 방패 보너스 + 기타 보너스와 페널티

[중형](../equipment/armour/armour.md)은 민첩 수정치를 +2로 제한한다.[1][2] [중갑](../equipment/armour/armour.md)은 이 수정치를 완전히 무시한다.

방패는 장착한 캐릭터가 현재 어느 무기 슬롯을 쓰고 있든 표시된 AC 보너스를 준다.

### 다른 공식

갑옷을 입지 않은 크리처는 특정 특성이 있으면 아래의 다른 공식 중 하나를 쓸 수 있다. 크리처는 쓸 수 있는 공식 가운데 AC가 더 높게 나오는 것을 항상 사용한다.[3]

[마법사의 갑옷](https://bg3.wiki/wiki/Mage_Armour) 또는 [용의 탄력](https://bg3.wiki/wiki/Draconic_Resilience):

- 13 + 민첩 수정치 + 방패 보너스 + 기타 보너스와 페널티

[비무장 방어 (바바리안)](../features/passive/unarmoured-defence-barbarian.md):

- 10 + 건강 수정치 + 민첩 수정치 + 방패 보너스 + 기타 보너스와 페널티

[비무장 방어 (몽크)](https://bg3.wiki/wiki/Unarmoured_Defence_(monk)):

- 10 + 지혜 수정치 + 민첩 수정치 + 기타 보너스와 페널티

## 수학

방어력은 높을수록 더 유용해진다. 예를 들어 AC 20과 19의 효과 차이는 16과 15의 효과 차이보다 *크다*.

이를 보여 주는 예로, 방어자가 AC 15에 10 HP이고 공격자가 명중 굴림에 +4(명중 확률 50%)를 받으며 공격마다 2의 피해를 준다면, 방어자는 평균 10턴 동안 살아남는다.

방어자의 AC가 16으로 오르면(맞을 확률 45%) 평균 11.1라운드 동안 살아남는다(효과 11% 증가).

한편 방어자의 AC가 19이면(맞을 확률 30%) 평균 16.66라운드 동안 살아남는다. AC가 20으로 오르면(맞을 확률 25%) 평균 20라운드 동안 살아남을 수 있다(효과 20% 증가).

25와 24의 차이는 더욱 커서, 효과가 *100%* 증가한다(50 대 100라운드).

## 방어력 수정 요소

> 참고: [AC에 영향을 주는 특성과 아이템 목록](https://bg3.wiki/wiki/List_of_features_and_items_that_affect_AC)

### 방어력을 높이는 아이템

| 장비 | 슬롯 | AC 증가 | 효과 | 획득 막 |
|---|---|---|---|---|
| [민첩의 갑옷](https://bg3.wiki/wiki/Armour_of_Agility) | [갑옷](../equipment/armour/armour.md) | 17<br>+ [민첩](abilities/dexterity.md) [수정치](abilities.md) 전체 | [특이한 재질](https://bg3.wiki/wiki/Exotic_Material)민첩 [수정치](abilities.md) 전체를 방어력에 더한다. 또한 이 갑옷은 은신 [능력 판정](abilities.md)에 [불리점](advantage.md)을 주지 않는다. [내성 굴림](https://bg3.wiki/wiki/Saving_throw) +2 | 3 |
| [달맞이 갑옷](https://bg3.wiki/wiki/Armour_of_Moonbasking) | [갑옷](../equipment/armour/armour.md) | 11<br>+ [민첩](abilities/dexterity.md) [수정치](abilities.md)<br>+ 2 (보너스) | [달빛 야수의 활력](https://bg3.wiki/wiki/Lunar_Bestial_Vitality)[야생 변신](../features/actions/wild-shape.md)을 시전한 뒤 [임시 생명력](https://bg3.wiki/wiki/Temporary_Hit_Points) 22를 얻는다. 이 임시 생명력이 남아 있는 동안 받는 모든 피해가 1 감소한다. [달빛 야수의 인내](https://bg3.wiki/wiki/Lunar_Bestial_Fortitude)방어력에 +2 보너스를 받는다. 또한 주문에 대한 [내성 굴림](https://bg3.wiki/wiki/Saving_Throw)에 [이점](advantage.md)을 받는다. 이 효과는 드루이드의 [야생 변신](../features/actions/wild-shape.md) 능력을 사용하는 동안에도 유지된다. | 3 |
| [피의 갈증](https://bg3.wiki/wiki/Bloodthirst) | [보조 손 근접](https://bg3.wiki/wiki/Off-Hand_Melee) | +1 | [정밀 타격](https://bg3.wiki/wiki/True_Strike) (추가 행동) 소마법으로 시전한다 (재충전: [짧은 휴식](https://bg3.wiki/wiki/Short_rest).) [향상된 치명타](https://bg3.wiki/wiki/Improved_Critical)공격할 때 [치명타](critical-hit.md)를 내는 데 필요한 [굴림](attacks.md) 수치가 1 감소한다. 이 효과는 중첩될 수 있다. *주 무기 손 전용* [약점 공략](https://bg3.wiki/wiki/Exploit_Weakness)이 무기에 맞은 크리처는 [관통](https://bg3.wiki/wiki/Piercing) 피해에 [취약](https://bg3.wiki/wiki/Vulnerability)해진다. *보조 손 전용* [정밀 타격 반격](https://bg3.wiki/wiki/True_Strike_Riposte)크리처의 근접 공격이 빗나가면 반격하고 [정밀 타격](https://bg3.wiki/wiki/True_Strike_(condition))을 얻을 수 있다. [결속된 무기](../conditions/bound-weapon.md) 방어력 +1 (보조 손 전용) | 3 |
| [뼈가시 장화](https://bg3.wiki/wiki/Bonespike_Boots) | [신발](../equipment/other/footwear.md) | +1 | [잔혹한 도약](https://bg3.wiki/wiki/Brutal_Leap) [회피 본능](https://bg3.wiki/wiki/Evasive_Instinct)[갑옷](../equipment/armour/armour.md)을 입지 않고 [방패](https://bg3.wiki/wiki/Shields)를 들지 않은 동안 방어력과 [내성 굴림](https://bg3.wiki/wiki/Saving_Throw)에 +1 보너스를 받는다. [세련된 뜀뛰기](https://bg3.wiki/wiki/Refined_Vaulting) [도약](../features/actions/jump.md) 거리가 1.5 m (5 ft) 증가한다. | 3 |
| [방어의 팔보호대](https://bg3.wiki/wiki/Bracers_of_Defence) | [장갑](../equipment/other/handwear.md) | +2 | [방벽이 되어라](https://bg3.wiki/wiki/Become_the_Bulwark)[갑옷](../equipment/armour/armour.md)을 입지 않고 [방패](https://bg3.wiki/wiki/Shields)를 들지 않은 동안 방어력에 +2 보너스를 받는다. | 1 |
| [버팀의 고리](https://bg3.wiki/wiki/Bracing_Band) | [반지](https://bg3.wiki/wiki/Ring) | +1 | [개인 공간](https://bg3.wiki/wiki/Personal_Space)적을 밀친 뒤*[[비고 참고](https://bg3.wiki/wiki/Personal_Space#Notes)]* 착용자는 자신의 다음 턴까지 방어력에 +1을 받는다. | 1 |
| [보호의 망토](https://bg3.wiki/wiki/Cloak_of_Protection) | [망토](https://bg3.wiki/wiki/Cloak) | +1 | 방어력 +1 [내성 굴림](https://bg3.wiki/wiki/Saving_throw) +1 | 2 |
| [한파](https://bg3.wiki/wiki/Cold_Snap) | [보조 손 근접](https://bg3.wiki/wiki/Off-Hand_Melee) | +1 | *보조 손 전용* [오한의 반격](https://bg3.wiki/wiki/Chilling_Counter)크리처의 공격이 빗나가면 그 크리처는 2턴 동안 [오한](../conditions/chilled.md) 상태가 된다.*[[참고: 버그](https://bg3.wiki/wiki/Chilling_Counter#Bugs)]* 방어력 +1 (보조 손 전용) | 3 |
| [수호자 도리깨](https://bg3.wiki/wiki/Defender_Flail) | [주 무기 손 근접](https://bg3.wiki/wiki/Main_Hand_Melee) | +1 | [강철 체질](https://bg3.wiki/wiki/Steel_Physiology)받는 [타격](https://bg3.wiki/wiki/Bludgeoning), [관통](https://bg3.wiki/wiki/Piercing), [참격](https://bg3.wiki/wiki/Slashing) 피해가 1 감소한다. 방어력 +1 | 2 |
| [회피의 신발](https://bg3.wiki/wiki/Evasive_Shoes) | [신발](../equipment/other/footwear.md) | +1 | [곡예](skills/acrobatics.md) +1 방어력 +1 | 2 |
| [빛춤 단검](https://bg3.wiki/wiki/Gleamdance_Dagger) | [보조 손 근접](https://bg3.wiki/wiki/Off-Hand_Melee) | +1 | [빛춤 단검: 빛남](https://bg3.wiki/wiki/Gleamdance_Dagger:_Glowing)이 물체는 반경 6 m (20 ft)에 빛을 낸다. *보조 손 전용* [빛춤꾼](https://bg3.wiki/wiki/Gleamdancer)이 단검을 보조 손에 들면 방어력에 +1 보너스를 받는다. | 3 |
| [발두란의 투구](https://bg3.wiki/wiki/Helm_of_Balduran) | [머리 장비](https://bg3.wiki/wiki/Headgear) | +1 | 공격자는 착용자에게 [치명타](critical-hit.md)를 낼 수 없다. [발두란의 활력](https://bg3.wiki/wiki/Balduran's_Vitality)매 턴 시작 시 투구가 [생명력](hit-points.md) 2를 치유한다. [발두란의 총애](https://bg3.wiki/wiki/Balduran's_Favour)방어력과 [내성 굴림](https://bg3.wiki/wiki/Saving_Throw)에 +1 보너스를 받는다. [기절 면역](https://bg3.wiki/wiki/Stun_Immunity)[기절](https://bg3.wiki/wiki/Stunned_(condition)) 상태가 되지 않는다. | 3 |
| [보호의 반지](https://bg3.wiki/wiki/Ring_of_Protection) | [반지](https://bg3.wiki/wiki/Ring) | +1 | 방어력 +1 [내성 굴림](https://bg3.wiki/wiki/Saving_throw) +1 | 1 |
| [황혼의 반지](https://bg3.wiki/wiki/Ring_of_Twilight) | [반지](https://bg3.wiki/wiki/Ring) | +1, 최소한 [약간 가려짐](https://bg3.wiki/wiki/Lightly_Obscured) 상태일 때만 | [황혼을 걷는 자](https://bg3.wiki/wiki/Treader_by_Twilight)[가려짐](https://bg3.wiki/wiki/Obscured) 상태인 동안 방어력에 +1 보너스를 받는다. | 2 |
| [날 선 올가미 흉갑](https://bg3.wiki/wiki/Sharpened_Snare_Cuirass) | [갑옷](../equipment/armour/armour.md) | 14<br>+ [민첩](abilities/dexterity.md) [수정치](abilities.md) 전체 | [특이한 재질](https://bg3.wiki/wiki/Exotic_Material)민첩 [수정치](abilities.md) 전체를 방어력에 더한다. 또한 이 갑옷은 은신 [능력 판정](abilities.md)에 [불리점](advantage.md)을 주지 않는다. [날 선 올가미](https://bg3.wiki/wiki/Sharpened_Snare)크리처는 [포박](https://bg3.wiki/wiki/Restrained_(condition))을 거는 착용자의 공격과 주문에 저항하는 [내성 굴림](https://bg3.wiki/wiki/Saving_Throw)에 [불리점](advantage.md)을 받는다. | 2 |
| [원치 않는 걸작 미늘 갑옷](https://bg3.wiki/wiki/Unwanted_Masterwork_Scalemail) | [갑옷](../equipment/armour/armour.md) | 16<br>+ [민첩](abilities/dexterity.md) [수정치](abilities.md) 전체 | [화염](../unsorted/fire.md) 피해에 대한 [저항](https://bg3.wiki/wiki/Resistance). [특이한 재질](https://bg3.wiki/wiki/Exotic_Material)민첩 [수정치](abilities.md) 전체를 방어력에 더한다. 또한 이 갑옷은 은신 [능력 판정](abilities.md)에 [불리점](advantage.md)을 주지 않는다. | 3 |
| [비코니아의 여사제 로브](https://bg3.wiki/wiki/Viconia's_Priestess_Robe) | [의복](../equipment/armour/clothing.md) | +1 | 방어력 +1 [샤의 그림자](https://bg3.wiki/wiki/Shar's_Umbrae)[가려짐](https://bg3.wiki/wiki/Obscured) 상태인 동안 착용자는 [은신 판정](skills/stealth.md)에 [이점](advantage.md)을 받는다. [샤의 장막](https://bg3.wiki/wiki/Sharran_Veil) [신앙의 방패](https://bg3.wiki/wiki/Shield_of_Faith)가 모든 [내성 굴림](https://bg3.wiki/wiki/Saving_Throw)에도 +2를 준다. | 3 |
| [경이로운 장갑](https://bg3.wiki/wiki/Wondrous_Gloves) | [장갑](../equipment/other/handwear.md) | +1 | [음유시인의 경이](https://bg3.wiki/wiki/Troubadour's_Wonder)방어력이 **1** 증가한다. 또한 [바드의 고양감](https://bg3.wiki/wiki/Bardic_Inspiration_(class_action))이 있으면 사용 횟수를 1회 더 얻는다. | 1 |
| [유안티 미늘 갑옷](https://bg3.wiki/wiki/Yuan-Ti_Scale_Mail) | [갑옷](../equipment/armour/armour.md) | 15<br>+ [민첩](abilities/dexterity.md) [수정치](abilities.md) 전체 | [특이한 재질](https://bg3.wiki/wiki/Exotic_Material)민첩 [수정치](abilities.md) 전체를 방어력에 더한다. 또한 이 갑옷은 은신 [능력 판정](abilities.md)에 [불리점](advantage.md)을 주지 않는다. [매복자](https://bg3.wiki/wiki/Ambusher_(%2B1))[우선권 굴림](initiative.md)에 +1 보너스를 받는다. | 2 |

## 비고 및 참조

1. ↑ [평갑 숙련자](https://bg3.wiki/wiki/Medium_Armour_Master) 재주는 이 제한을 +2에서 +3으로 올린다.
2. ↑ 희귀 갑옷 네 가지에는 착용자가 민첩 보너스 전체를 AC에 받게 해 주는 "특이한 재질" 특성이 있다. [유안티 미늘 갑옷](https://bg3.wiki/wiki/Yuan-Ti_Scale_Mail), [원치 않는 걸작 미늘 갑옷](https://bg3.wiki/wiki/Unwanted_Masterwork_Scalemail), [날 선 올가미 흉갑](https://bg3.wiki/wiki/Sharpened_Snare_Cuirass), [민첩의 갑옷](https://bg3.wiki/wiki/Armour_of_Agility)이 그것이다.
3. ↑ 대체 공식은 갑옷으로 분류된 아이템을 가슴, 손, 투구, 장화 슬롯에 *하나도* 착용하지 않았을 때만 쓰인다. 몽크 버전은 방패를 들어도 작동하지 않는다.
