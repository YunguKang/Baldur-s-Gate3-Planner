---
id: dirty-trick-sand-toss
title_en: 'Dirty Trick: Sand Toss'
title_ko: '더러운 속임수: 모래 뿌리기'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Dirty_Trick:_Sand_Toss
source_revision: 447191
source_lastmod: '2026-11-28T13:28:46Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Constitution saving throws
- Melee weapon attacks
- Bonus actions
- Sources of Bludgeoning damage
- Bugs
- Patch 8 content
uids:
- Target_DirtyTrick_Blind
properties:
  Cost: Bonus Action
  'Damage: 1~6': 1d6 Bludgeoning
  Details:
  - Melee Weapon Attack Roll
  - CON Save (Spell save DC)
  - 'Melee: 1.5 m (5 ft)'
---

# 더러운 속임수: 모래 뿌리기 (Dirty Trick: Sand Toss)

**더러운 속임수: 모래 뿌리기**는 [칼잡이](../../classes/subclasses/swashbuckler.md) 로그가 쓸 수 있는 클래스 행동이다.

## 설명

적에게 모래 한 줌을 뿌려 [실명](../../conditions/blinded.md)시킬 수 있습니다.

다음 공격에 [이점](../../core-rules/advantage.md)을 얻습니다.

## 속성

- **비용**: [추가 행동](../../core-rules/resources.md)
- **피해: 1~6**: 1d6 [타격](../../core-rules/damage-types/bludgeoning.md)
- **세부 정보**
  - 근접 무기 [명중 굴림](../../core-rules/attacks.md)
  - [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md))
  - 근접: 1.5 m (5 ft)

## 기술 정보

UID

`Target_DirtyTrick_Blind`

주문 플래그

DisableBlood, [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## 상태: 실명

**[실명](../../conditions/blinded.md)**

지속 시간: 2턴

[건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md))

- [명중 굴림](../../core-rules/attacks.md)에 [불리점](../../core-rules/advantage.md)을 받는다. 공격과 주문의 사거리가 3 m (10 ft)로 줄어든다.
- 실명 상태인 크리처에 대한 명중 굴림은 [이점](../../core-rules/advantage.md)을 얻는다.

## 상태: 더러운 이점

**[더러운 이점](../../conditions/dirty-advantage.md)**

지속 시간: 2턴

- 다음 공격에 [이점](../../core-rules/advantage.md)을 얻는다.

## 습득 방법

클래스:

- 클래스 레벨 4: [칼잡이](../../classes/subclasses/swashbuckler.md)

## 비고

- 이 행동의 [주문 내성 난이도](../../core-rules/dice-rolls.md)는 [민첩](../../core-rules/abilities/dexterity.md)으로 계산한다. 물리 능력치를 쓰지만 [무기 행동 난이도](https://bg3.wiki/wiki/Weapon_action_DC)를 쓰지 않으므로, [주문 내성 난이도를 높이는 모든 효과](../../lists/list-of-sources-that-affect-spell-save-dc.md)의 혜택을 그대로 받는다.
- [더러운 속임수: 손목 튕기기](dirty-trick-flick-o-the-wrist.md)와 달리 모래 뿌리기는 [교묘함](../../equipment/weapon-properties/finesse.md) 무기가 필요하지 않다.
  - 이 행동의 명중 굴림은 주 무기 손의 무기와 같은 능력치 수정치를 쓴다. 예를 들어 교묘함 무기는 민첩, 비무장이나 일반 무기는 근력, 워락의 계약 무기는 매력을 쓴다.
- 무기 피해를 주지 않는데도 이 행동은 근접 명중 시 지속 효과를 발동시킨다. 다만 [무기 펑터](../../lists/list-of-weapons-with-weapon-functors.md)는 발동시키지 않는다.

## 버그

- 원거리 무기가 활성화된 상태에서 쓰면 [명중 굴림](../../core-rules/attacks.md)에 [근력](../../core-rules/abilities/strength.md) 수정치를 쓴다.
- 이 행동은 근접 무기 명중 굴림을 하므로 [대형 무기의 달인: 전력](../passive/great-weapon-master-all-in.md)의 -5 페널티를 받지만, [양손](../../equipment/weapon-properties/two-handed.md) 무기나 [다용도](../../equipment/weapon-properties/versatile.md) 무기(방패 없음)를 들고 있어도 피해가 10 늘지는 않는다.
