---
id: one-with-the-shadows
title_en: One with the Shadows
title_ko: 그림자와 하나됨
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/One_with_the_Shadows
source_revision: 447539
source_lastmod: '2026-11-28T13:54:54Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- Has status groups
- Has stack priority
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- ONE_WITH_SHADOWS
- INVISIBILITY
---

# 그림자와 하나됨 (One with the Shadows)

> [그림자와 하나](../features/passive/one-with-shadows.md)와 혼동하지 말 것

**그림자와 하나됨**

- 영향을 받은 개체는 투명하다. [명중 굴림](../core-rules/attacks.md)에 [이점](../core-rules/advantage.md)을 받고, 적의 명중 굴림에 [불리점](../core-rules/advantage.md)을 준다.

투명 상태인 개체가 이동하거나, 공격하거나, 다른 주문을 시전하거나, 행동을 하거나, 피해를 받으면 투명이 일찍 끝난다.

## 기술 정보

UID

`ONE_WITH_SHADOWS`

[중첩 ID](../core-rules/conditions.md): `INVISIBILITY`

[상태 그룹](../core-rules/status-groups.md): [SG_Invisible](technical/invisible-status-group.md), [SG_RemoveOnRespec](technical/sg-removeonrespec.md)

[중첩 우선순위](../core-rules/conditions.md): 2

[추가 속성](../core-rules/conditions.md): [ExcludeFromPortraitRendering](technical/status-properties-excludefromportraitrendering.md), [UnavailableInActiveRoll](technical/status-properties-unavailableinactiveroll.md)

## 비고

- (반 일리시드로서) 비행해도 투명이 사라지지 않는다.

## 그림자와 하나됨의 출처

- [그림자와 하나 (클래스 행동)](../features/actions/one-with-shadows-class-action.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `INVISIBILITY`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [신성 변환: 그림자 망토](channel-divinity-cloak-of-shadows-condition.md) | • [명중 굴림](../core-rules/attacks.md)에 [이점](../core-rules/advantage.md)을 받고, 적의 명중 굴림에 [불리점](../core-rules/advantage.md)을 준다. 투명 상태인 개체가 공격하거나, 다른 주문을 시전하거나, 행동을 하거나, 피해를 받으면 투명이 일찍 끝난다. |
| [그림자 망토](cloak-of-shadows-condition.md) | • [명중 굴림](../core-rules/attacks.md)에 [이점](../core-rules/advantage.md)을 받고, 적의 명중 굴림에 [불리점](../core-rules/advantage.md)을 준다.<br>• 공격하거나, 주문을 시전하거나, 밝게 빛나는 구역에 들어가면 이 상태가 끝난다. |
| [요정불](faerie-fire-condition.md) | • 희미한 빛을 낸다. 이 개체를 향한 공격은 [이점](../core-rules/advantage.md)을 받는다. [투명](../core-rules/conditions.md) 상태가 될 수 없다. |
| [어둠 엮기](gloomweave.md) | • [명중 굴림](../core-rules/attacks.md)에 [이점](../core-rules/advantage.md)을 받고, 적의 명중 굴림에 [불리점](../core-rules/advantage.md)을 준다. 공격하거나 [그림자 미끄러짐](../features/actions/shadowslip.md)이 아닌 주문을 시전하면 이 상태가 끝난다. |
| [상급 투명](greater-invisibility-condition.md) | • 개체는 [명중 굴림](../core-rules/attacks.md)에 [이점](../core-rules/advantage.md)을 받는다. 이 개체에 대한 명중 굴림은 [불리점](../core-rules/advantage.md)을 받는다<br>• 아이템과 상호작용하거나, 주문을 시전하거나, 공격할 때 투명을 유지하려면 [은신](../core-rules/skills/stealth.md) [판정](../core-rules/abilities.md)에 성공해야 한다. 판정은 성공할 때마다 더 어려워진다. |
| [평범한 풍경 속에 숨기](hide-in-plain-sight-condition.md) | • 영향을 받은 개체는 투명하다. [명중 굴림](../core-rules/attacks.md)에 [이점](../core-rules/advantage.md)을 받는다. 은신 판정에 +10 보너스를 받는다. 투명 상태인 개체가 이동하거나, 공격하거나, 다른 주문을 시전하거나, 행동을 하거나, 피해를 받으면 투명이 일찍 끝난다. |
| [투명](invisible.md) | • [명중 굴림](../core-rules/attacks.md)에 [이점](../core-rules/advantage.md)을 받고, 적의 명중 굴림에 [불리점](../core-rules/advantage.md)을 준다. 투명 상태인 개체가 공격하거나, 다른 주문을 시전하거나, 물체와 상호작용하거나, 행동 또는 추가 행동을 하거나, 피해를 받으면 투명이 일찍 끝난다. |
| [투명](invisible-misty-escape.md) | • [명중 굴림](../core-rules/attacks.md)에 [이점](../core-rules/advantage.md)을 받고, 적의 명중 굴림에 [불리점](../core-rules/advantage.md)을 준다.<br>• 투명 상태인 개체가 공격하거나, 다른 주문을 시전하거나, 행동을 하거나, 피해를 받으면 투명이 일찍 끝난다. |
| 그림자와 하나됨 | • 영향을 받은 개체는 투명하다. [명중 굴림](../core-rules/attacks.md)에 [이점](../core-rules/advantage.md)을 받고, 적의 명중 굴림에 [불리점](../core-rules/advantage.md)을 준다. 투명 상태인 개체가 이동하거나, 공격하거나, 다른 주문을 시전하거나, 행동을 하거나, 피해를 받으면 투명이 일찍 끝난다. |
| [그림자 장막](umbral-shroud-condition.md) | • [명중 굴림](../core-rules/attacks.md)에 [이점](../core-rules/advantage.md)을 받고, 적의 명중 굴림에 [불리점](../core-rules/advantage.md)을 준다. 투명 상태인 개체가 공격하거나, 다른 주문을 시전하거나, 행동을 하거나, 피해를 받으면 투명이 일찍 끝난다. |
