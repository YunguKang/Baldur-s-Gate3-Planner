---
id: charmed
title_en: Charmed
title_ko: 매혹
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Charmed
source_revision: 442370
source_lastmod: '2026-11-28T13:54:04Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No stack type (temp)
- No stack priority (temp)
- No status properties (temp)
- Has status groups
- Has tick type
- Conditions with shared stack IDs
- Conditions
uids:
- CHARMED
- CHARMED
---

# 매혹 (Charmed)

> "매혹"은 이 문서로 연결된다. 상태 그룹에 대해서는 [매혹 (상태 그룹)](technical/charmed-status-group.md) 문서를 참조. 동식물 매혹이 부여하는 상태에 대해서는 [매혹 (동식물 매혹)](charmed-charm-animals-and-plants.md) 문서를 참조.

**매혹**

- 주문시전자를 공격할 수 없다. 주문시전자는 대화에서 [매력](../core-rules/abilities/charisma.md) [판정](../core-rules/abilities.md)에 [이점](../core-rules/advantage.md)을 받는다.

[매혹](technical/charmed-status-group.md)

## 기술 정보

UID

`CHARMED`

[중첩 ID](../core-rules/conditions.md): `CHARMED`

[상태 그룹](../core-rules/status-groups.md): [SG_Charmed](https://bg3.wiki/wiki/SG_Charmed), [SG_Condition](technical/sg-condition.md), [SG_Charmed_Subtle](technical/sg-charmed-subtle.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 시작 시

## 비고

- 크리처가 상태의 근원, 즉 자신을 매혹한 주문시전자에게 공격받으면 상태가 제거된다.
- 이를 판단할 때 [IsHarmful](../spells/technical/isharmful-spell-flag.md) 플래그를 확인한다. 일부 주문은 이 플래그 없이 피해를 줄 수 있으며, 이 경우 매혹이 제거되지 않는다.

## 매혹의 출처

- [동물 친화 두루마리](../items/consumables/scroll-of-animal-friendship.md)
- [인간형 매혹 두루마리](../items/consumables/scroll-of-charm-person.md)
- [본능적 매혹](../features/passive/instinctive-charm.md)
- [고양감의 망토](../features/passive/mantle-of-inspiration-passive-feature.md)
- [동물 친화](../spells/level-1/animal-friendship.md)
- [인간형 매혹](../spells/level-1/charm-person.md)
- [요정의 존재감: 현혹](../features/actions/fey-presence-beguiling.md)
- [악마의 매혹](../spells/level-1/fiendish-charm.md)
- [고양감의 망토](../features/actions/mantle-of-inspiration.md)
- [위풍당당](../features/actions/panache.md)
- [올챙이 매혹](../features/illithid-powers/tadpole-charm.md)
- [움버리의 찬양](../spells/level-2/umberlees-praise.md)
- [비전 사격: 현혹의 화살](../features/actions/arcane-shot-beguiling-arrow.md)

## 매혹 상태인 크리처

- [재리드](../creatures/jaryd.md)
- [메로니](../creatures/merony.md)
- [레클란](../creatures/reklan.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `CHARMED`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [현혹](beguiled.md) | • 이 크리처는 [라파엘](../creatures/raphael.md)에게 매혹되어 공격이나 주문으로 그를 대상으로 삼을 수 없다. |
| 매혹 | • 주문시전자를 공격할 수 없다. 주문시전자는 대화에서 [매력](../core-rules/abilities/charisma.md) [판정](../core-rules/abilities.md)에 [이점](../core-rules/advantage.md)을 받는다. |
| [악마의 복종](fiendish-obeisance.md) | • 영향받은 개체는 자신을 직접 조종하는 악마의 명령에 복종해야 한다. |
| [스펙테이터의 매혹](spectators-charm.md) | • 허약한 마법이 이 크리처가 스펙테이터를 공격하지 못하게 막는다. 어떤 피해든 이를 깨뜨릴 수 있다... |
