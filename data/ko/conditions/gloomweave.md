---
id: gloomweave
title_en: Gloomweave
title_ko: 어둠 엮기
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Gloomweave
source_revision: 443558
source_lastmod: '2026-11-28T13:57:04Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- Has status groups
- No tick type
- No stack type
- Has stack priority
- Has status properties
- Bugs
- Conditions with shared stack IDs
- Conditions
uids:
- INVISIBILITY_SHADARKAI_GLOOMWEAVER
- INVISIBILITY
---

# 어둠 엮기 (Gloomweave)

**어둠 엮기**

- [명중 굴림](../core-rules/attacks.md)에 [이점](../core-rules/advantage.md)을 얻고 적의 명중 굴림에 [불리점](../core-rules/advantage.md)을 준다. 공격하거나 [그림자 미끄러짐](../features/actions/shadowslip.md)이 아닌 주문을 시전하면 이 상태가 끝난다.

## 기술 정보

UID

`INVISIBILITY_SHADARKAI_GLOOMWEAVER`

[중첩 ID](../core-rules/conditions.md): `INVISIBILITY`

[상태 그룹](../core-rules/status-groups.md): [SG_Invisible](technical/invisible-status-group.md), [SG_RemoveOnRespec](technical/sg-removeonrespec.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 시작 시

[중첩 우선순위](../core-rules/conditions.md): 1

[추가 속성](../core-rules/conditions.md): [ExcludeFromPortraitRendering](technical/status-properties-excludefromportraitrendering.md), [UnavailableInActiveRoll](technical/status-properties-unavailableinactiveroll.md)

## 부여:

- **[그림자 미끄러짐](../features/actions/shadowslip.md) (추가 행동)**: 샤다르카이가 볼 수 있는 빈 공간으로 순간이동한다. (재충전: 턴마다.)

## 버그

- [안개의 존재](../features/passive/misty-presence.md)의 버그 때문에 이 상태는 절대 적용되지 않는다.

## 어둠 엮기의 출처

- [투명 (과거의 그)](../features/actions/invisibility-he-who-was.md)

## 중첩 ID가 같은 상태

다음은 [중첩 ID](../core-rules/conditions.md) `INVISIBILITY` 을(를) 가진 상태이며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [신성 변환: 그림자 망토](channel-divinity-cloak-of-shadows-condition.md) | • [명중 굴림](../core-rules/attacks.md)에 [이점](../core-rules/advantage.md)을 얻고 적의 명중 굴림에 [불리점](../core-rules/advantage.md)을 준다. 투명 개체가 공격하거나, 다른 주문을 시전하거나, 행동을 취하거나, 피해를 받으면 투명이 일찍 끝난다. |
| [그림자 망토](cloak-of-shadows-condition.md) | • [명중 굴림](../core-rules/attacks.md)에 [이점](../core-rules/advantage.md)을 얻고 적의 명중 굴림에 [불리점](../core-rules/advantage.md)을 준다.<br>• 공격하거나, 주문을 시전하거나, 밝게 빛나는 범위에 들어가면 이 상태가 끝난다. |
| [요정불](faerie-fire-condition.md) | • 희미한 빛을 발한다. 받는 공격에 [이점](../core-rules/advantage.md)이 적용된다. [투명](../core-rules/conditions.md) 상태가 될 수 없다. |
| 어둠 엮기 | • [명중 굴림](../core-rules/attacks.md)에 [이점](../core-rules/advantage.md)을 얻고 적의 명중 굴림에 [불리점](../core-rules/advantage.md)을 준다. 공격하거나 [그림자 미끄러짐](../features/actions/shadowslip.md)이 아닌 주문을 시전하면 이 상태가 끝난다. |
| [상급 투명](greater-invisibility-condition.md) | • 개체가 [명중 굴림](../core-rules/attacks.md)에 [이점](../core-rules/advantage.md)을 얻는다. 이 개체를 대상으로 한 명중 굴림에는 [불리점](../core-rules/advantage.md)이 적용된다<br>• 아이템과 상호작용하거나, 주문을 시전하거나, 공격할 때 투명을 유지하려면 [은신](../core-rules/skills/stealth.md) [판정](../core-rules/abilities.md)에 성공해야 한다. 판정은 성공할 때마다 더 어려워진다. |
| [평범한 풍경 속에 숨기](hide-in-plain-sight-condition.md) | • 영향을 받은 개체가 투명하다. [명중 굴림](../core-rules/attacks.md)에 [이점](../core-rules/advantage.md)을 얻는다. 은신 판정에 +10 보너스를 얻는다. 투명 개체가 이동하거나, 공격하거나, 다른 주문을 시전하거나, 행동을 취하거나, 피해를 받으면 투명이 일찍 끝난다. |
| [투명](invisible.md) | • [명중 굴림](../core-rules/attacks.md)에 [이점](../core-rules/advantage.md)을 얻고 적의 명중 굴림에 [불리점](../core-rules/advantage.md)을 준다. 투명 개체가 공격하거나, 다른 주문을 시전하거나, 물체와 상호작용하거나, 행동 또는 추가 행동을 취하거나, 피해를 받으면 투명이 일찍 끝난다. |
| [투명](invisible-misty-escape.md) | • [명중 굴림](../core-rules/attacks.md)에 [이점](../core-rules/advantage.md)을 얻고 적의 명중 굴림에 [불리점](../core-rules/advantage.md)을 준다.<br>• 투명 개체가 공격하거나, 다른 주문을 시전하거나, 행동을 취하거나, 피해를 받으면 투명이 일찍 끝난다. |
| [그림자와 하나됨](one-with-the-shadows.md) | • 영향을 받은 개체가 투명하다. [명중 굴림](../core-rules/attacks.md)에 [이점](../core-rules/advantage.md)을 얻고 적의 명중 굴림에 [불리점](../core-rules/advantage.md)을 준다. 투명 개체가 이동하거나, 공격하거나, 다른 주문을 시전하거나, 행동을 취하거나, 피해를 받으면 투명이 일찍 끝난다. |
| [그림자 장막](umbral-shroud-condition.md) | • [명중 굴림](../core-rules/attacks.md)에 [이점](../core-rules/advantage.md)을 얻고 적의 명중 굴림에 [불리점](../core-rules/advantage.md)을 준다. 투명 개체가 공격하거나, 다른 주문을 시전하거나, 행동을 취하거나, 피해를 받으면 투명이 일찍 끝난다. |
