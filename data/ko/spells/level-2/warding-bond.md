---
id: warding-bond
title_en: Warding Bond
title_ko: 수호의 유대
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-2
source_url: https://bg3.wiki/wiki/Warding_Bond
source_revision: 445665
source_lastmod: '2026-11-29T20:01:12Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells that last until long rest
- Spells
- Level 2 Spells
- Abjuration spells
- Actions
- Bugs
uids:
- Target_WardingBond
properties:
  Cost: Action + Level 2 Spell Slot
  Details: 'Melee: 1.5 m (5 ft)'
---

# 수호의 유대 (Warding Bond)

**수호의 유대**는 [2레벨 방호술 주문](../spells.md)이다. 주문시전자가 아군의 방어를 강화하는 동시에 그 아군이 받는 피해를 함께 나눠 받는다.

## 설명

아군을 수호한다. 대상은 모든 피해에 [저항](../../core-rules/resistances.md)을 얻고, [방어력](../../core-rules/armour-class.md)과 [내성 굴림](../../core-rules/saving-throws.md)에 +1 보너스를 받는다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [2레벨 주문 슬롯](../spells.md)
- **세부 정보**: 근접: 1.5 m (5 ft)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이점은 없다.

## 기술 정보

UID

`Target_WardingBond`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 수호의 유대 (상태, 대상)

**[수호의 유대](https://bg3.wiki/wiki/Warding_Bond_(condition,_target))**

지속 시간: [긴 휴식](../../core-rules/resting.md) 전까지

- 영향을 받는 개체는 [방어력](../../core-rules/armour-class.md)과 [내성 굴림](../../core-rules/saving-throws.md)에 +1 보너스를 받고, 모든 피해에 [저항](../../core-rules/resistances.md)을 얻는다.
- 이 개체가 피해를 받을 때마다 주문시전자도 같은 양의 피해를 받는다.

## 상태: 수호의 유대 (상태, 원천)

**[수호의 유대](https://bg3.wiki/wiki/Warding_Bond_(condition,_source))**

지속 시간: [긴 휴식](../../core-rules/resting.md) 전까지

- 크리처가 아군과 결속되어 있다. 아군이 피해를 받을 때마다 이 크리처도 같은 양의 피해를 받는다.

## 습득 방법

클래스:

- 클래스 레벨 3: [클레릭](../../classes/cleric.md)
- 클래스 레벨 5: [왕관의 맹세](../../classes/subclasses/oath-of-the-crown.md) (맹세 주문)

아이템으로 부여:

- [비코니아의 걸어다니는 요새](https://bg3.wiki/wiki/Viconia's_Walking_Fortress) (재충전: [긴 휴식](../../core-rules/resting.md))

그 밖의 습득 방법:

- 반지 [진정한 사랑의 포옹](../../equipment/rings/true-loves-embrace.md)으로도 부여된다. 이 주문은 [긴 휴식](../../core-rules/resting.md)마다 한 번만 시전할 수 있으며, 대상은 짝이 되는 반지 [진정한 사랑의 손길](../../equipment/rings/true-loves-caress.md)을 착용하고 있어야 한다.

## 비고

- 이 주문은 여러 아군에게 동시에 활성화될 수 있다. 그런 경우 시전자는 자신에게서 수호의 유대를 받은 *모든* 아군의 피해를 넘겨받는다.
- 시전자가 다른 주문에 집중하고 있으면, 수호의 유대로 넘겨받은 피해는 [집중](../../core-rules/concentration.md) [내성 굴림](../../core-rules/saving-throws.md)을 유발한다.
- 수호의 유대로 넘겨받은 피해는 시전자의 [저항](../../core-rules/resistances.md)(있는 경우)으로 줄일 수 있다.
- 시전자가 [쓰러짐](../../conditions/downed.md) 상태가 되어도 수호의 유대는 대상 파티원에게 활성 상태로 남지만, 시전자가 [사망](../../conditions/dead.md)하면 제거된다.
- 수호의 유대는 이미 수호의 유대를 시전한 파티원에게는 효과가 없다.
  - 여러 파티원이 서로에게 수호의 유대를 시전하면, 어느 파티원에게도 수호의 유대가 발동하지 않는다(저항과 방어력 및 내성 굴림 보너스가 제거되고, 피해도 넘겨받지 않는다).
  - 한 파티원이 다른 파티원에게 수호의 유대를 시전하고, 그 파티원이 다시 세 번째 파티원에게 수호의 유대를 시전하면, 수호의 유대는 (수호의 유대를 시전하지 않은) 세 번째 파티원에게만 활성 상태로 남는다.
- 시전자를 파티에서 내보내 야영지로 돌려보내도 수호의 유대는 유지된다. 그런 경우 시전자는 유대로 묶인 대상에게서 넘어오는 피해를 계속 받으며, 야영지에 있는 동안 피해를 입는다(죽을 수도 있다).
- 시전자는 이 주문을 계속 [준비](../spells.md)해 두어야 한다. 시전자의 준비된 주문에서 빼면 시전자와 대상에게서 상태가 제거된다. 이를 이용하면, 주문을 부여하는 아이템에서 비롯된 경우에도 긴 휴식 없이 수호의 유대 하나를 제거할 수 있다.
- [저항](../../core-rules/resistances.md)을 무시하는 피해 원천([지옥불](../../core-rules/surfaces/hellfire.md) 및 관련 공격 등)이 수호의 유대로 보호받는 크리처에게 피해를 주면, 그 크리처는 피해를 전부 받고 수호의 유대의 시전자도 같은 양의 피해를 받는다. 즉 총 피해가 사실상 두 배가 되므로, 이런 경우에는 수호의 유대가 오히려 불리하다.

## 버그

- 대상 파티원이 [야생 변신](../../features/actions/wild-shape.md) 중이고 [술집 싸움꾼](../../features/passive/tavern-brawler.md) 재주를 가지고 있으면, 시전자에게 넘어가는 피해가 술집 싸움꾼 보너스만큼 늘어나 시전자가 큰 추가 피해를 받는다.
- 수호의 유대는 시전자에게 지속 효과를 하나 부여한다. "주요 특성"에 표시되는 문구에는 다른 내용과 함께 *"...당신과 대상이 ... 이상 떨어지면"* 주문이 끝난다고 적혀 있다. 여기에 거리가 명시되어 있지 않지만, 게임에 그런 메커니즘은 존재하지 않는다.
- 파티원이 NPC에게 수호의 유대를 시전하면 NPC는 보호 효과를 영구적으로 얻는 반면, 시전한 파티원은 긴 휴식 후 피해 공유 효과를 잃고 아무런 불이익도 받지 않는다.[*검증 필요*]
