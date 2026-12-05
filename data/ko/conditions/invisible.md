---
id: invisible
title_en: Invisible
title_ko: 투명
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Invisible
source_revision: 443849
source_lastmod: '2026-11-28T13:54:33Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- Has status groups
- No tick type
- No stack type
- Has stack priority
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- INVISIBILITY
- INVISIBILITY
---

# 투명 (Invisible)

**투명**

- [명중 굴림](../core-rules/attacks.md)에 [이점](../core-rules/advantage.md)을 얻고 적의 명중 굴림에 [불리점](../core-rules/advantage.md)을 부여한다.

투명 상태인 개체가 공격하거나, 다른 주문을 시전하거나, 물체와 상호작용하거나, 행동 또는 추가 행동을 하거나, 피해를 받으면 투명이 일찍 끝난다.

## 기술 정보

UID

`INVISIBILITY`

[중첩 ID](../core-rules/conditions.md): `INVISIBILITY`

[상태 그룹](../core-rules/status-groups.md): [SG_Invisible](technical/invisible-status-group.md), [SG_RemoveOnRespec](technical/sg-removeonrespec.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 시작 시

[중첩 우선순위](../core-rules/conditions.md): 4

[추가 속성](../core-rules/conditions.md): [ExcludeFromPortraitRendering](technical/status-properties-excludefromportraitrendering.md), [UnavailableInActiveRoll](technical/status-properties-unavailableinactiveroll.md)

## 비고

- [젖음](wet.md) 상태가 되면 투명이 제거된다.
- 일반적으로 상자를 열어 내용물을 살펴보는 것은 투명을 깨지 않지만, 내용물을 넣거나 빼면 투명이 깨진다.

## 투명의 출처

- [투명 물약](../items/consumables/potion-of-invisibility.md)
- [투명 두루마리](../items/consumables/scroll-of-invisibility.md)
- [선천적 투명](../features/passive/innate-invisibility.md)
- [마법사의 손 요술](../features/passive/mage-hand-legerdemain.md)
- [그림자 융화](../features/passive/shadowblend.md)
- [그림자 그 자체](../features/passive/the-shadow-itself.md)
- [투명 (공기 미르미돈)](../features/actions/invisibility-air-myrmidon.md)
- [투명 (클래스 행동)](../features/actions/invisibility-class-action.md)
- [투명 (두에르가)](../spells/level-0/invisibility-duergar.md)
- [투명 (임프)](../features/actions/invisibility-imp.md)
- [투명 (쿼짓)](../features/actions/invisibility-quasit.md)
- [투명 (주문)](../spells/level-2/invisibility-spell.md)
- [투명 통과](../features/actions/invisible-passage.md)
- [배회](../features/actions/prowl.md)
- [자기 은폐](../features/actions/shroud-self.md)
- [그림자에 덮임](../features/actions/shrouded-in-shadow.md)
- [최상의 잠행](../features/actions/supreme-sneak.md)

## 투명 상태인 크리처

- [디라](../creatures/deera.md)
- [오닐라](../creatures/onilla.md)
- [폴터가이스트](../creatures/poltergeist.md)
- [슈레브](../creatures/shrev.md)
- [스코안](../creatures/skoan.md)
- [바가](../creatures/vagga.md)

## 중첩 ID가 같은 상태

다음은 [중첩 ID](../core-rules/conditions.md) `INVISIBILITY`를 공유하는 상태로, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [신성 변환: 그림자 망토](channel-divinity-cloak-of-shadows-condition.md) | • [명중 굴림](../core-rules/attacks.md)에 [이점](../core-rules/advantage.md)을 얻고 적의 명중 굴림에 [불리점](../core-rules/advantage.md)을 부여한다. 투명 상태인 개체가 공격하거나, 다른 주문을 시전하거나, 행동을 하거나, 피해를 받으면 투명이 일찍 끝난다. |
| [그림자 망토](cloak-of-shadows-condition.md) | • [명중 굴림](../core-rules/attacks.md)에 [이점](../core-rules/advantage.md)을 얻고 적의 명중 굴림에 [불리점](../core-rules/advantage.md)을 부여한다.<br>• 공격하거나, 주문을 시전하거나, 밝게 빛나는 지역에 들어가면 이 상태가 끝난다. |
| [요정불](faerie-fire-condition.md) | • 희미한 빛을 낸다. 받는 공격은 [이점](../core-rules/advantage.md)을 얻는다. [투명](../core-rules/conditions.md) 상태가 될 수 없다. |
| [어둠 엮기](gloomweave.md) | • [명중 굴림](../core-rules/attacks.md)에 [이점](../core-rules/advantage.md)을 얻고 적의 명중 굴림에 [불리점](../core-rules/advantage.md)을 부여한다. 공격하거나 [그림자 미끄러짐](../features/actions/shadowslip.md)이 아닌 주문을 시전하면 이 상태가 끝난다. |
| [상급 투명](greater-invisibility-condition.md) | • 개체는 [명중 굴림](../core-rules/attacks.md)에 [이점](../core-rules/advantage.md)을 얻는다. 이 개체에 대한 명중 굴림은 [불리점](../core-rules/advantage.md)을 받는다<br>• 아이템과 상호작용하거나, 주문을 시전하거나, 공격할 때 투명을 유지하려면 [은신](../core-rules/skills/stealth.md) [판정](../core-rules/abilities.md)에 성공해야 한다. 판정은 성공할 때마다 더 어려워진다. |
| [평범한 풍경 속에 숨기](hide-in-plain-sight-condition.md) | • 영향을 받은 개체는 투명 상태이다. [명중 굴림](../core-rules/attacks.md)에 [이점](../core-rules/advantage.md)을 얻는다. 은신 판정에 +10 보너스를 얻는다. 투명 상태인 개체가 이동하거나, 공격하거나, 다른 주문을 시전하거나, 행동을 하거나, 피해를 받으면 투명이 일찍 끝난다. |
| 투명 | • [명중 굴림](../core-rules/attacks.md)에 [이점](../core-rules/advantage.md)을 얻고 적의 명중 굴림에 [불리점](../core-rules/advantage.md)을 부여한다. 투명 상태인 개체가 공격하거나, 다른 주문을 시전하거나, 물체와 상호작용하거나, 행동 또는 추가 행동을 하거나, 피해를 받으면 투명이 일찍 끝난다. |
| [투명](invisible-misty-escape.md) | • [명중 굴림](../core-rules/attacks.md)에 [이점](../core-rules/advantage.md)을 얻고 적의 명중 굴림에 [불리점](../core-rules/advantage.md)을 부여한다.<br>• 투명 상태인 개체가 공격하거나, 다른 주문을 시전하거나, 행동을 하거나, 피해를 받으면 투명이 일찍 끝난다. |
| [그림자와 하나됨](one-with-the-shadows.md) | • 영향을 받은 개체는 투명 상태이다. [명중 굴림](../core-rules/attacks.md)에 [이점](../core-rules/advantage.md)을 얻고 적의 명중 굴림에 [불리점](../core-rules/advantage.md)을 부여한다. 투명 상태인 개체가 이동하거나, 공격하거나, 다른 주문을 시전하거나, 행동을 하거나, 피해를 받으면 투명이 일찍 끝난다. |
| [그림자 장막](umbral-shroud-condition.md) | • [명중 굴림](../core-rules/attacks.md)에 [이점](../core-rules/advantage.md)을 얻고 적의 명중 굴림에 [불리점](../core-rules/advantage.md)을 부여한다. 투명 상태인 개체가 공격하거나, 다른 주문을 시전하거나, 행동을 하거나, 피해를 받으면 투명이 일찍 끝난다. |

## 간단 미리보기

명중 굴림에 이점을 얻고 적의 명중 굴림에 불리점을 부여한다.
