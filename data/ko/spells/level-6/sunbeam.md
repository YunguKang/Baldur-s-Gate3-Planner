---
id: sunbeam
title_en: Sunbeam
title_ko: 태양 광선
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-6
source_url: https://bg3.wiki/wiki/Sunbeam
source_revision: 446297
source_lastmod: '2026-11-28T13:24:19Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 6 Spells
- Evocation spells
- Spells that can be transcribed
- Constitution saving throws
- Actions
- Sources of Radiant damage
- Recastable spells
uids:
- Zone_Sunbeam
properties:
  Cost: Action + Level 6 Spell Slot
  'Damage: 6~48': 6d8 Radiant
  Details:
  - 'CON Save (On Save: Targets still take half damage.)'
  - 'AoE: 18 m (60 ft) Line'
  - Concentration
---

# 태양 광선 (Sunbeam)

**태양 광선**은 [6레벨 방출술 주문](../spells.md)이다. 주문시전자는 빛줄기를 쏘아 그 경로에 있는 모든 것을 실명시키고 광휘 피해를 줄 수 있다. 이후 턴에는 주문 슬롯을 소모하지 않고 [태양 광선 재시전](recast-sunbeam.md)을 사용할 수 있다.

## 설명

찬란한 빛줄기가 경로에 있는 모든 크리처를 태우고 [실명](../../conditions/blinded.md)시킨다.

주문이 끝날 때까지 [주문 슬롯](../spells.md)을 소모하지 않고 태양 광선을 재시전할 수 있다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [6레벨 주문 슬롯](../spells.md)
- **피해: 6~48**: 6d8 [광휘](../../core-rules/damage-types/radiant.md)
- **세부 정보**
  - [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) (내성 성공 시: 대상은 여전히 절반의 피해를 받는다.)
  - 효과 범위: 18 m (60 ft) 직선
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이점은 없다.

## 기술 정보

UID

`Zone_Sunbeam`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 부여:

- [태양 광선 재시전](recast-sunbeam.md)

## 상태: 실명 (태양 광선)

**[실명](https://bg3.wiki/wiki/Blinded_(Sunbeam))**

지속 시간: 10턴

[건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md))

- [명중 굴림](../../core-rules/attacks.md)에 [불리점](../../core-rules/advantage.md)을 받는다. 공격과 주문의 사거리가 3 m (10 ft)로 줄어든다.
- 실명 상태인 크리처를 대상으로 하는 명중 굴림은 [이점](../../core-rules/advantage.md)을 받는다.

## 상태: 태양 광선

**[태양 광선](https://bg3.wiki/wiki/Sunbeam_(condition))**

지속 시간: 10턴

- [태양 광선 재시전](recast-sunbeam.md)을 사용할 수 있다

## 습득 방법

클래스:

- 클래스 레벨 11: [드루이드](../../classes/druid.md), [소서러](../../classes/sorcerer.md), [위저드](../../classes/wizard.md)

아이템으로 부여:

- [라센더의 피](../../equipment/weapons/the-blood-of-lathander.md) (재충전: [긴 휴식](../../core-rules/resting.md))

그 밖의 습득 방법:

- [6레벨 주문 슬롯](../spells.md)이 있는 [위저드](../../classes/wizard.md)는 [태양 광선 두루마리](https://bg3.wiki/wiki/Scroll_of_Sunbeam)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있다.

## 비고

- 이 주문은 시전자로부터 18 m (60 ft) 거리까지 뻗는 빛줄기를 만든다. 빛줄기의 폭은 2.5 m (8 ft)이다.
- 태양 광선에 집중하고 있는 캐릭터는 9 m (30 ft)의 햇빛 오라를 내며, 이 오라는 [햇빛 과민증](https://bg3.wiki/wiki/Sunlight_Hypersensitivity)을 발동시킨다. 태양 광선으로 크리처를 맞히는 것은 햇빛 과민증을 발동시키지 않으며, 이를 발동시키는 것은 (집중으로 유지되는) 오라다.
- [태양 광선 재시전](recast-sunbeam.md)은 "부여된" 주문이다. *부여된* 주문은 원래 주문을 시전한 뒤 시전자에게 주어지며, [집중](../../core-rules/concentration.md)이 깨지지 않는 한 주문 슬롯을 더 소모하지 않고 재시전할 수 있다. 이런 부여된 주문은 시전자가 습득한 주문 목록(즉, 게임 내 주문책 아이콘)과 직접 연결되어 있지 않다. 따라서 멀티클래스 상태에서 부여된 주문을 시전하면, 이후의 재시전(여기서는 [태양 광선 재시전](recast-sunbeam.md))은 태양 광선을 처음 시전할 때 쓴 주문 시전 수정치가 아니라 가장 최근에 얻은 주문 시전 클래스의 주문 시전 수정치를 사용한다. 이 경우 주문 내성 난이도가 예상보다 낮아질 수 있다.
- 태양 광선의 주문 영창은 *Incendē*로, "불을 붙여라/타오르게 하라!"라는 뜻의 라틴어 명령형이다.
