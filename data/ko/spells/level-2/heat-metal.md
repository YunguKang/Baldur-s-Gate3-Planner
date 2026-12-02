---
id: heat-metal
title_en: Heat Metal
title_ko: 금속 가열
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-2
source_url: https://bg3.wiki/wiki/Heat_Metal
source_revision: 428632
source_lastmod: '2026-11-28T13:23:20Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 2 Spells
- Transmutation spells
- Spells that gain benefits at higher levels
- Constitution saving throws
- Actions
- Sources of Fire damage
- Bugs
- Recastable spells
uids:
- Target_HeatMetal
properties:
  Cost: Action + Level 2 Spell Slot
  'Damage: 2~16': 2d8 Fire
  Details:
  - 'CON Save (On Save: Target takes full damage, but suffers Disadvantage on attack rolls instead of being disarmed)'
  - 'Range: 18 m (60 ft)'
  - Concentration
---

# 금속 가열 (Heat Metal)

**금속 가열**은 [2레벨 변환술 주문](../spells.md)이다. 주문시전자가 대상 크리처의 금속 무기나 갑옷을 가열해, 대상이 그것을 놓거나 피해를 받거나 여러 불이익을 겪게 한다.

## 설명

금속 무기나 갑옷을 시뻘겋게 달궈, 착용자가 그것을 놓거나 [명중 굴림](../../core-rules/attacks.md)과 [능력 판정](../../core-rules/abilities.md)에 [불리점](../../core-rules/advantage.md)을 받게 한다.

크리처가 금속 갑옷만 착용하고 있다면 항상 불리점을 받는다.

크리처가 여전히 금속에 닿아 있다면, 이후 턴에 추가 행동을 사용해 2d8 [화염](../../core-rules/damage-types/fire.md) 피해를 다시 주고 크리처가 금속을 놓거나 불리점을 받게 할 수 있다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [2레벨 주문 슬롯](../spells.md)
- **피해: 2~16**: 2d8 [화염](../../core-rules/damage-types/fire.md)
- **세부 정보**
  - [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) (내성 성공 시: 대상은 피해를 전부 받지만, 무장 해제되는 대신 명중 굴림에 [불리점](../../core-rules/advantage.md)을 받는다)
  - 사거리: 18 m (60 ft)
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

[상위 시전](../../core-rules/upcasting.md): 이 주문을 더 높은 레벨로 시전하면 2레벨을 넘는 주문 슬롯 레벨마다 1d8 [화염](../../core-rules/damage-types/fire.md) 피해를 추가로 준다.

## 기술 정보

UID

`Target_HeatMetal`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 부여:

- [금속 가열: 피해 재적용](heat-metal-reapply-damage.md)

## 상태: 무기 떨어뜨림!

**[무기 떨어뜨림!](https://bg3.wiki/wiki/Weapon_Dropped!)**

[건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md))

- 적이 당신의 무기를 땅에 떨어뜨리게 했다.

## 상태: 금속 가열: 불리점

**[금속 가열: 불리점](https://bg3.wiki/wiki/Heat_Metal:_Disadvantage)**

지속 시간: 1턴

- 시전자의 다음 턴이 시작될 때까지 [명중 굴림](../../core-rules/attacks.md)과 [능력 판정](../../core-rules/abilities.md)에 [불리점](../../core-rules/advantage.md)을 받는다.

## 상태: 금속 가열

**[금속 가열](https://bg3.wiki/wiki/Heat_Metal_(condition))**

지속 시간: 10턴

- 내성 굴림 없이 크리처의 금속 무기나 갑옷을 가열한다 (무기가 자동으로 우선된다).
- 금속 무기를 든 크리처가 첫 [내성 굴림](../../core-rules/saving-throws.md)에 실패하면 그 무기를 떨어뜨린다.
- 크리처가 가열된 금속 아이템에 닿아 있으면 [명중 굴림](../../core-rules/attacks.md)과 [능력 판정](../../core-rules/abilities.md)에 [불리점](../../core-rules/advantage.md)을 받는다.
- 이후 턴마다 크리처가 여전히 금속에 닿아 있다면, 주문시전자는 [금속 가열 재적용](heat-metal-reapply-damage.md)을 사용해 2d8 [화염](../../core-rules/damage-types/fire.md) 피해를 다시 줄 수 있으며, 크리처는 다시 내성 굴림에 성공하지 못하면 아이템을 떨어뜨린다 (금속 무기인 경우).

## 습득 방법

클래스:

- 클래스 레벨 3: [바드](../../classes/bard.md)와 [드루이드](../../classes/druid.md)

사용하는 크리처: [마그마 메핏](../../creatures/magma-mephit.md)

그 밖의 습득 방법:

- [위저드](../../classes/wizard.md)가 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있는 두루마리가 없다. [금속 가열 두루마리](https://bg3.wiki/wiki/Scroll_of_Heat_Metal)는 게임에서 완전히 삭제되었다.

## 비고

- [금속 가열](https://bg3.wiki/wiki/Heat_Metal_(condition)) 상태가 제공하는 추가 행동 시전은 본 시전과 같은 상위 시전 피해 보너스를 받는다.
- 추가 행동 재시전은 시전자의 다음 턴이 되어야 사용할 수 있다.
- 화염에 저항이나 면역이 있어도 무기 무장 해제 효과는 막지 못한다.
- [금속 가열 재적용](heat-metal-reapply-damage.md)은 "부여된" 주문, 즉 재시전할 수 있는 주문이다. *부여된 주문*은 원래 주문을 시전한 뒤 시전자에게 주어지며, [집중](../../core-rules/concentration.md)이 깨지지 않는 한 주문 슬롯을 더 쓰지 않고 다시 시전할 수 있다. 이런 부여된 주문은 시전자가 습득한 주문 목록(즉 게임 내 주문책 아이콘)에 직접 연결되어 있지 않다. 따라서 멀티클래스 상태에서 부여된 주문을 시전하면, 이후의 재시전(여기서는 [금속 가열 재적용](heat-metal-reapply-damage.md))은 처음 금속 가열을 시전할 때 쓴 주문 시전 수정치가 아니라 가장 최근에 얻은 주문 시전 클래스의 주문 시전 수정치를 사용한다. 이 경우 주문 내성 난이도가 예상보다 낮아질 수 있다.

## 버그

- 코딩 오류로 인해, 대상에게 불리점을 주는 상태(내성 굴림에 성공한 뒤 적용됨)는 대상에게서 관련 없는 다른 상태가 제거될 때 함께 제거된다.
  - 이 버그는 이 주문의 2레벨 버전에만 영향을 준다.
- 코딩 오류로 인해, 금속 가열 주문이 일찍 끝나도 대상에게 불리점을 주는 상태가 자동으로 제거되지 *않는다*.
  - 이 버그는 이 주문의 모든 레벨에 영향을 준다.
- 4레벨로 시전한 금속 가열은 2d8 [화염](../../core-rules/damage-types/fire.md) 피해만 주며, 툴팁에 금속 가열 재적용이 주는 피해가 표시되지 않는다.
  - 또한 이 주문의 다른 레벨에 있는 여러 functor가 빠져 있다.
  - 4레벨로 시전한 금속 가열 재적용은 올바르게 4d8 [화염](../../core-rules/damage-types/fire.md) 피해를 준다.
- 5레벨과 6레벨로 시전한 금속 가열 재적용은 툴팁 피해를 3레벨 버전의 값으로 잘못 표시한다.
