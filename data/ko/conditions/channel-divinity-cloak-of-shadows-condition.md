---
id: channel-divinity-cloak-of-shadows-condition
title_en: 'Channel Divinity: Cloak of Shadows (condition)'
title_ko: '신성 변환: 그림자 망토 (상태)'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Channel_Divinity:_Cloak_of_Shadows_(condition)
source_revision: 446346
source_lastmod: '2026-11-28T13:56:14Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No stack type (temp)
- Has status groups
- Has tick type
- Has stack priority
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- CLOAK_OF_SHADOWS
- INVISIBILITY
---

# 신성 변환: 그림자 망토 (상태) (Channel Divinity: Cloak of Shadows (condition))

> [그림자의 길](../classes/subclasses/way-of-shadow.md) 몽크 행동 [그림자 망토](../features/actions/cloak-of-shadows.md)가 부여하는 비슷한 효과에 대해서는 [그림자 망토](cloak-of-shadows-condition.md) 문서를 참조.

**신성 변환: 그림자 망토**

- [명중 굴림](../core-rules/attacks.md)에 [이점](../core-rules/advantage.md)을 받고, 적의 명중 굴림에 [불리점](../core-rules/advantage.md)을 준다.

투명 상태인 개체가 공격하거나, 다른 주문을 시전하거나, 행동을 하거나, 피해를 받으면 투명이 일찍 끝난다.

## 기술 정보

UID

`CLOAK_OF_SHADOWS`

[중첩 ID](../core-rules/conditions.md): `INVISIBILITY`

[상태 그룹](../core-rules/status-groups.md): [SG_Invisible](technical/invisible-status-group.md), [SG_RemoveOnRespec](technical/sg-removeonrespec.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 종료 시

[중첩 우선순위](../core-rules/conditions.md): 2

[추가 속성](../core-rules/conditions.md): [ExcludeFromPortraitRendering](technical/status-properties-excludefromportraitrendering.md), [UnavailableInActiveRoll](technical/status-properties-unavailableinactiveroll.md)

## 비고

- 이 상태는 [가려지지 않은 구역](clear-area.md)에 들어가도 사라지지 않는다는 점에서 이름이 비슷한 [그림자 망토](cloak-of-shadows-condition.md)와 다르다.

## 신성 변환: 그림자 망토의 출처

- [신성 변환: 그림자 망토](../features/actions/channel-divinity-cloak-of-shadows.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `INVISIBILITY`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| 신성 변환: 그림자 망토 | • [명중 굴림](../core-rules/attacks.md)에 [이점](../core-rules/advantage.md)을 받고, 적의 명중 굴림에 [불리점](../core-rules/advantage.md)을 준다. 투명 상태인 개체가 공격하거나, 다른 주문을 시전하거나, 행동을 하거나, 피해를 받으면 투명이 일찍 끝난다. |
| [그림자 망토](cloak-of-shadows-condition.md) | • [명중 굴림](../core-rules/attacks.md)에 [이점](../core-rules/advantage.md)을 받고, 적의 명중 굴림에 [불리점](../core-rules/advantage.md)을 준다.<br>• 공격하거나, 주문을 시전하거나, 밝게 빛나는 구역에 들어가면 이 상태가 끝난다. |
| [요정불](faerie-fire-condition.md) | • 희미한 빛을 낸다. 이 개체를 향한 공격은 [이점](../core-rules/advantage.md)을 받는다. [투명](../core-rules/conditions.md) 상태가 될 수 없다. |
| [어둠 엮기](gloomweave.md) | • [명중 굴림](../core-rules/attacks.md)에 [이점](../core-rules/advantage.md)을 받고, 적의 명중 굴림에 [불리점](../core-rules/advantage.md)을 준다. 공격하거나 [그림자 미끄러짐](../features/actions/shadowslip.md)이 아닌 주문을 시전하면 이 상태가 끝난다. |
| [상급 투명](greater-invisibility-condition.md) | • 개체는 [명중 굴림](../core-rules/attacks.md)에 [이점](../core-rules/advantage.md)을 받는다. 이 개체에 대한 명중 굴림은 [불리점](../core-rules/advantage.md)을 받는다<br>• 아이템과 상호작용하거나, 주문을 시전하거나, 공격할 때 투명을 유지하려면 [은신](../core-rules/skills/stealth.md) [판정](../core-rules/abilities.md)에 성공해야 한다. 판정은 성공할 때마다 더 어려워진다. |
| [평범한 풍경 속에 숨기](hide-in-plain-sight-condition.md) | • 영향을 받은 개체는 투명하다. [명중 굴림](../core-rules/attacks.md)에 [이점](../core-rules/advantage.md)을 받는다. 은신 판정에 +10 보너스를 받는다. 투명 상태인 개체가 이동하거나, 공격하거나, 다른 주문을 시전하거나, 행동을 하거나, 피해를 받으면 투명이 일찍 끝난다. |
| [투명](invisible.md) | • [명중 굴림](../core-rules/attacks.md)에 [이점](../core-rules/advantage.md)을 받고, 적의 명중 굴림에 [불리점](../core-rules/advantage.md)을 준다. 투명 상태인 개체가 공격하거나, 다른 주문을 시전하거나, 물체와 상호작용하거나, 행동 또는 추가 행동을 하거나, 피해를 받으면 투명이 일찍 끝난다. |
| [투명](invisible-misty-escape.md) | • [명중 굴림](../core-rules/attacks.md)에 [이점](../core-rules/advantage.md)을 받고, 적의 명중 굴림에 [불리점](../core-rules/advantage.md)을 준다.<br>• 투명 상태인 개체가 공격하거나, 다른 주문을 시전하거나, 행동을 하거나, 피해를 받으면 투명이 일찍 끝난다. |
| [그림자와 하나됨](one-with-the-shadows.md) | • 영향을 받은 개체는 투명하다. [명중 굴림](../core-rules/attacks.md)에 [이점](../core-rules/advantage.md)을 받고, 적의 명중 굴림에 [불리점](../core-rules/advantage.md)을 준다. 투명 상태인 개체가 이동하거나, 공격하거나, 다른 주문을 시전하거나, 행동을 하거나, 피해를 받으면 투명이 일찍 끝난다. |
| [그림자 장막](umbral-shroud-condition.md) | • [명중 굴림](../core-rules/attacks.md)에 [이점](../core-rules/advantage.md)을 받고, 적의 명중 굴림에 [불리점](../core-rules/advantage.md)을 준다. 투명 상태인 개체가 공격하거나, 다른 주문을 시전하거나, 행동을 하거나, 피해를 받으면 투명이 일찍 끝난다. |
