---
id: primal-stampede
title_en: Primal Stampede
title_ko: 원초의 쇄도
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Primal_Stampede
source_revision: 421986
source_lastmod: '2026-11-28T13:22:03Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Strength saving throws
- Melee unarmed attacks
- Actions
- Movement-expending actions
- Sources of Bludgeoning damage
- Rush actions
uids:
- Rush_Primal_Stampede
properties:
  Cost: Action + Movement Speed
  'Damage: 1~4 + modifiers': 1d4 + Strength modifier Bludgeoning
  Details:
  - Melee Unarmed Attack Roll
  - STR Save (DC 10 + Strength modifier)
  - 'AoE: 9 m (30 ft) Line'
  - 'Targets: All non-allied creatures in the path'
---

# 원초의 쇄도 (Primal Stampede)

**원초의 쇄도**는 [격노: 엘크의 심장](rage-elk-heart.md)을 사용하는 동안에만 쓸 수 있는 [야생의 심장](../../classes/subclasses/wildheart.md) 바바리안의 클래스 행동으로, 직선으로 돌진하며 모든 적에게 피해를 주고 넘어뜨릴 수 있게 해 준다.

## 설명

앞으로 돌진하며 경로상의 모든 적을 공격하고, [넘어짐](../../conditions/prone.md) 상태로 만들 수 있다.

[격노 중](../../conditions/rage-condition.md)일 때만 사용할 수 있다.

기회 공격을 유발하지 않는다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [이동 속도](../../core-rules/resources.md)
- **피해: 1~4 + 수정치**: 1d4 + [근력 수정치](../../core-rules/abilities/strength.md) [타격](../../core-rules/damage-types/bludgeoning.md)
- **세부 정보**
  - 근접 비무장 [명중 굴림](../../core-rules/attacks.md)
  - [근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md) ([난이도](../../core-rules/dice-rolls.md) 10 + 근력 수정치)
  - 효과 범위: 9 m (30 ft) 직선
  - 대상: 경로상의 아군이 아닌 모든 크리처

## 기술 정보

UID

`Rush_Primal_Stampede`

주문 플래그

[AddFallDamageOnLand](../../spells/technical/addfalldamageonland-spell-flag.md), [CanAreaDamageEvade](../../spells/technical/canareadamageevade-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## 상태: 넘어짐

**[넘어짐](../../conditions/prone.md)**

지속 시간: 2턴

[근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md) ([난이도](../../core-rules/dice-rolls.md) 10 + 근력 수정치)

- 이동하거나 [행동](../../core-rules/resources.md), [추가 행동](../../core-rules/resources.md), [반응](../../core-rules/resources.md)을 취할 수 없으며, [근력](../../core-rules/abilities/strength.md) 및 [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md)에 [불리점](../../core-rules/advantage.md)을 받는다.
- 넘어짐 상태의 크리처를 상대로 한 공격은 그 크리처로부터 3 m (10 ft) 이내에서 하면 [이점](../../core-rules/advantage.md)을 얻는다.
- 넘어짐 상태의 크리처는 일어서는 데 [이동 속도](../../core-rules/resources.md)의 절반을 써야 한다.
- 넘어짐 상태가 되면 [집중](../../core-rules/concentration.md)이 즉시 끝난다.
- 크리처가 자기 턴에 넘어짐 상태가 되면 그 턴이 즉시 끝난다.

## 습득 방법

클래스:

- 클래스 레벨 3: [야생의 심장](../../classes/subclasses/wildheart.md)

주문으로 부여:

- [격노: 엘크의 심장](rage-elk-heart.md)

## 비고

- 돌진 경로를 따라 반경 2 m (7 ft) 이내의 모든 적, 우호적 NPC, 물체를 맞힌다.
- 이 행동은 [추가 공격](../passive/extra-attack.md)을 발동시키며, 추가 공격으로도 사용할 수 있다.
- 원초의 쇄도는 근접 비무장 공격으로 코딩되어 있다. 하지만 일반적인 `UnarmedDamage` 변수를 쓰지 않고 1d4 + 근력 수정치의 고정된 타격 피해를 준다. 이 때문에 여러 다른 효과가 예상대로 작동하지 않을 수 있다.
  - 근접 비무장 명중 굴림에 보너스를 더하는 아이템과 특성은 원초의 쇄도에 적용된다. [술집 싸움꾼](../passive/tavern-brawler.md)과 [분쇄의 장갑](../../equipment/handwear/gloves-of-crushing.md)의 명중 굴림 부분이 그 예다. 모든 명중 굴림에 보너스를 더하는 아이템과 특성도 원초의 쇄도에 적용된다. [달인들의 유산](../../equipment/handwear/legacy-of-the-masters.md)과 [훼손된 등딱지](../../equipment/armour/mutilated-carapace.md)의 명중 굴림 부분이 그 예다.
  - 비무장 피해에 보너스를 더하는 아이템과 특성은 원초의 쇄도에 적용되지 않는다. 아이러니하게도 [격노: 엘크의 심장](rage-elk-heart.md)의 피해 보너스가 그 예이며, 술집 싸움꾼과 분쇄의 장갑의 피해 부분도 마찬가지다. 모든 (관련) 피해에 피해 보너스를 더하는 아이템과 특성은 원초의 쇄도에 적용된다. [그림자 망토 반지](../../equipment/rings/shadow-cloaked-ring.md), ([초능력 과부하](../illithid-powers/psionic-overload.md)에서 오는) [시냅스 힘 과부하](../../conditions/overloaded-with-synaptic-power-condition.md), 훼손된 등딱지의 피해 부분이 그 예다.
  - 명중 굴림도 피해 보너스도 아닌 그 밖의 효과가 원초의 쇄도에 적용되는지는 그 효과가 어떻게 코딩되어 있는지에 달려 있다. 원초의 쇄도에 적용되려면 효과가 어떤 유형의 공격이나 피해에도 적용될 만큼 일반적이거나, 비무장 피해 여부를 확인하지 않고 근접 비무장 공격에 적용되어야 한다.
    - 예는 다음과 같다: [지옥황혼 장갑](../../equipment/handwear/helldusk-gloves.md)의 [출혈](../../conditions/bleeding.md) 효과. 이 효과는 피해를 줄 때마다 적용되기 때문이다. [영혼 포획 장갑](../../equipment/handwear/gloves-of-soul-catching.md)의 [영혼 포획](../passive/soul-catching.md) 효과(피해 보너스는 제외). 이 효과는 비무장 공격으로 피해를 줄 때마다 적용되기 때문이다. 그리고 [반짝이는 손](../../equipment/handwear/the-sparkle-hands.md)으로 [번개 충전](../../conditions/lightning-charges.md)을 쌓는 것. 이 효과는 명중한 모든 비무장 공격에 적용되기 때문이다.
