---
id: rage
title_en: Rage
title_ko: 격노
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Rage
source_revision: 422103
source_lastmod: '2026-11-28T13:22:03Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
- Rage actions
- Bugs
uids:
- Shout_Rage
properties:
  Cost: Bonus Action + Rage Charge
  Details:
  - 'Range: Self'
  - 'Duration: 10 turns'
---

# 격노 (Rage)

> 이 문서는 바바리안의 기본 행동을 다룬다. 야수 조련사의 멧돼지가 쓰는 같은 이름의 버전은 [격노 (멧돼지)](rage-boar.md) 문서를 참고. 다른 뜻은 [격노 (동음이의)](../../disambiguation/rage-disambiguation.md) 문서를 참고.

**격노**는 [바바리안](../../classes/barbarian.md)의 추가 행동이자 클래스 특성이다. 격노에 들어가면 물리 피해에 대한 [저항](../../core-rules/resistances.md)을 얻고, 근접 및 투척 피해를 추가로 주며, 근력 [판정](../../core-rules/abilities.md)과 [내성 굴림](../../core-rules/saving-throws.md)에 [이점](../../core-rules/advantage.md)을 얻는다. [중갑](../../equipment/armour/armour.md)을 입으면 [격노 방해됨](../../conditions/rage-impeded.md) 상태가 부과되어 격노의 이점 대부분이 사라진다.

## 설명

근접 무기와 즉석 무기, 던지기로 **2**의 추가 피해를 준다.

물리 피해에 대한 [저항](../../core-rules/resistances.md)을 얻고, 근력 [판정](../../core-rules/abilities.md)과 [내성 굴림](../../core-rules/saving-throws.md)에 [이점](../../core-rules/advantage.md)을 얻는다.

전투 중에만 사용할 수 있다.<br>매 턴 적을 공격하거나 피해를 받지 않으면 격노가 일찍 끝난다.*[참고: 버그]*<br>격노 중에는 주문을 시전하거나 주문에 집중할 수 없다.

## 속성

- **비용**: [추가 행동](../../core-rules/resources.md) + [격노 충전](../other/rage-charge.md)
- **세부 정보**
  - 사거리: 자신
  - 지속 시간: 10턴

## 상위 레벨에서

9레벨에 격노가 공격에 부여하는 추가 피해가 **+3**으로 증가한다.

## 기술 정보

UID

`Shout_Rage`

## 부여:

- [격노 종료](end-rage.md)

## 상태: 격노

**[격노](../../conditions/rage-condition.md)**

지속 시간: 10턴

- 근접 무기와 즉석 무기, 비무장 타격, 물체 던지기로 2(9레벨에 3으로 증가)의 추가 피해를 준다.
- [물리](../../core-rules/damage.md) 피해에 [저항](../../core-rules/resistances.md)을 가지며, 근력 [판정](../../core-rules/abilities.md)과 [내성 굴림](../../core-rules/saving-throws.md)에 [이점](../../core-rules/advantage.md)을 얻는다.
- [주문](../../spells/spells.md)을 시전하거나 주문에 집중할 수 없다.

## 상태: 격노 방해됨

**[격노 방해됨](../../conditions/rage-impeded.md)**

지속 시간: 영구

- [중갑](../../equipment/armour/armour.md)에 짓눌려 있다. 갑옷을 벗을 때까지 격노 중이어도 추가 피해, 물리 피해 [저항](../../core-rules/damage.md), [근력](../../core-rules/abilities/strength.md) [판정](../../core-rules/abilities.md)과 [내성 굴림](../../core-rules/saving-throws.md)의 [이점](../../core-rules/advantage.md)을 얻지 못한다.

## 습득 방법

클래스:

- 클래스 레벨 1: [바바리안](../../classes/barbarian.md)

## 비고

- 격노를 유지하기 위한 "공격"은 아군이 아닌 크리처를 대상으로 하는 능력이면 무엇이든 되며, 일반적인 무기 공격에 한정되지 않는다. [밀치기](shove.md) 같은 능력이나 [블랙홀](../illithid-powers/black-hole.md) 같은 [일리시드 능력](../illithid-powers/illithid-powers.md)도 격노 유지에 포함된다.
- [진정됨](../../conditions/calmed.md) 상태에서는 격노를 사용할 수 없다.
- D&D 5e 규칙과 달리, 격노의 추가 피해는 [근력](../../core-rules/abilities/strength.md)을 쓰지 않는 근접 무기(예: [민첩](../../core-rules/abilities/dexterity.md)을 쓰는 [교묘함](../../equipment/weapon-properties/finesse.md) 무기)에도 적용될 수 있다.
- 게임 내 툴팁에는 나와 있지 않지만, 격노의 추가 피해는 [비무장 타격](unarmed-strike.md)에도 적용된다.
- 격노에 들어가면 모든 출처의 [집중](../../core-rules/concentration.md)이 자동으로 끝나지만, 주문이 아닌 출처의 집중은 격노 중에도 시작할 수 있다. 예: [기만자의 축복](blessing-of-the-trickster.md), [위엄의 망토: 명령](mantle-of-majesty-command.md).

## 버그

- 바바리안에게 피해를 받을 때 발동하는 다른 지속 효과 특성(정확히는 `OnDamaged` `StatsFunctorContext`를 가진 지속 효과)이 있으면, 피해를 받아도 격노가 유지되지 않는다. 예는 다음과 같다:
  - [기이한 회피](../passive/uncanny-dodge.md)
  - [피 탐식자의 의복](../../equipment/armour/bloodguzzler-garb.md)과 [천 갑옷](../../equipment/armour/cloth-armour.md)의 [가혹한 응징](../passive/grievous-retribution.md)
  - [살점 용해 망토](../../equipment/cloaks/fleshmelter-cloak.md)의 [부식성 보복](../passive/caustic-reprisal.md)
  - [찌릿찌릿 조끼](../../equipment/armour/the-jolty-vest.md)의 [반격 전격](../passive/countershock.md)
  - [역장 전도체](../../conditions/force-conduit.md) (충전이 부족해 폭발이 발동하지 않는 경우에도)
- 턴제 모드에서 플레이어에게 조작권이 없는 동안 격노 애니메이션이 재생되면(예를 들어 [활성 턴 순서](../../core-rules/turn-based-mode.md)에 다른 캐릭터가 없는 상태에서 턴을 종료한 경우) 격노 충전이 소모되지 않는다. 이는 격노의 다른 모든 변형에도 해당한다.
- 격노에는 낙하 피해를 절반으로 줄이는 숨겨진 기능이 들어 있다. 이 때문에 [도약](jump.md) 툴팁에는 낙하 피해가 절반으로 올바르게 표시되지만, 격노가 함께 부여하는 타격 저항과 중첩되어 낙하 피해가 사실상 4분의 1이 된다.
- 바바리안이 9레벨에 도달하면, 이미 격노의 영향을 받고 있을 때에도 이 버전의 격노를 사용할 수 있다.
