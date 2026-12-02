---
id: telekinesis
title_en: Telekinesis
title_ko: 염동력
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-5
source_url: https://bg3.wiki/wiki/Telekinesis
source_revision: 429183
source_lastmod: '2026-11-28T13:23:53Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 5 Spells
- Transmutation spells
- Spells that can be transcribed
- Strength saving throws
- Actions
- Bugs
- Recastable spells
uids:
- Throw_Telekinesis
- Throw_Telekinesis_Recast
properties:
  Cost: Action + Level 5 Spell Slot
  Details:
  - STR Save
  - 'Range: 18 m (60 ft)'
  - Concentration
---

# 염동력 (Telekinesis)

**염동력**은 [5레벨 변환술 주문](../spells.md)이다. 주문시전자가 정신만으로 크리처와 물체를 던질 수 있다.

## 설명

생각만으로 크리처나 물체를 최대 18 m (60 ft)까지 던진다. 턴마다 한 번, [주문 슬롯](../spells.md)을 소모하지 않고 염동력을 다시 사용할 수 있다.

무거운 아이템일수록 더 큰 피해를 준다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [5레벨 주문 슬롯](../spells.md)
- **세부 정보**
  - [근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md)
  - 사거리: 18 m (60 ft)
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이점은 없다.

## 기술 정보

UID

`Throw_Telekinesis`

`Throw_Telekinesis_Recast`

주문 플래그

AbortOnSecondarySpellRollFail, AbortOnSpellRollFail, [AddFallDamageOnLand](https://bg3.wiki/wiki/AddFallDamageOnLand_(spell_flag)), CombatLogSetSingleLineRoll, [HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IgnoreVisionBlock](https://bg3.wiki/wiki/IgnoreVisionBlock_(spell_flag)), InventorySelection, [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## 상태: 염동력

**[염동력](https://bg3.wiki/wiki/Telekinesis_(condition))**

지속 시간: 10턴

[근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md))

- 턴마다 한 번, 영향을 받은 개체는 [주문 슬롯](../spells.md)을 소모하지 않고 크리처나 물체를 염동력으로 다시 던질 수 있다

## 습득 방법

클래스:

- 클래스 레벨 9: [소서러](../../classes/sorcerer.md), [위저드](../../classes/wizard.md), [지식 권역](../../classes/subclasses/knowledge-domain.md), [위대한 옛것](../../classes/subclasses/the-great-old-one.md)

아이템으로 부여:

- [흐라크니르 팔보호대](https://bg3.wiki/wiki/Hr'a'cknir_Bracers) (재충전: [짧은 휴식](../../core-rules/resting.md))
- [트레심 목걸이](../../equipment/amulets/tressym-collar.md) (재충전: [긴 휴식](../../core-rules/resting.md))

그 밖의 습득 방법:

- [5레벨 주문 슬롯](../spells.md)이 있는 [위저드](../../classes/wizard.md)는 [염동력 두루마리](https://bg3.wiki/wiki/Scroll_of_Telekinesis)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있다.

## 비고

- 협곡에 떨어져 뒤지거나 주울 수 없게 된 시체나 물체를 염동력으로 회수할 수 있는 경우가 있다.
- 대상이 크리처이고 첫 내성 굴림에 성공하면, 시전자는 [염동력](https://bg3.wiki/wiki/Telekinesis_(condition)) 상태를 얻지 못하므로 이 주문을 재시전할 수 없다. 첫 시전 때 아이템을 대상으로 삼으면 염동력 상태와 재시전 주문이 보장되므로 이를 피할 수 있고, 이후 시전에서 재시전 주문으로 크리처를 대상으로 삼으면 된다.
  - 크리처가 재시전 주문에 대한 내성 굴림에 성공해도 염동력 상태가 일찍 끝나지는 않는다.
- [염동력](https://bg3.wiki/wiki/Telekinesis_(condition))은 "부여된" 주문과 비슷한 "부여된" 상태로 취급된다. *부여된* 주문은 원래 주문을 사용한 뒤 시전자에게 주어지며, [집중](../../core-rules/concentration.md)이 깨지지 않는 한 주문 슬롯을 더 쓰지 않고 재시전할 수 있다. 이 상태는 시전자의 습득한 주문 목록(즉 게임 내 주문책 아이콘)과 직접 연결되어 있지 않다. 따라서 멀티클래스에서 부여된 주문(여기서는 부여된 상태)을 사용하면, 이후의 재사용(여기서는 [염동력](https://bg3.wiki/wiki/Telekinesis_(condition)))에는 염동력을 처음 시전할 때 쓴 주문 시전 수정치가 아니라 가장 최근에 얻은 주문 시전 클래스의 주문 시전 수정치가 쓰인다. 이 상태의 경우 주문 내성 난이도가 예상보다 낮아질 수 있다.

## 버그

- 염동력으로 [연소](../../conditions/burning.md) 상태인 물체를 대상에게 던지면 시전자에게 불이 붙는다. 던진 물체가 땅에만 부딪히면 이런 일은 일어나지 않는다.
- 턴마다 한 번이라는 제한이 적용되지 않는다.
