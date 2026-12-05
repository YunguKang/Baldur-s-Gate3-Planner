---
id: blindness-condition
title_en: Blindness (condition)
title_ko: 실명 (상태)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Blindness_(condition)
source_revision: 438829
source_lastmod: '2026-11-28T13:57:04Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- Has status groups
- Has tick type
- No stack type
- No stack priority
- Has status properties
- Conditions
uids:
- BLINDNESS
- BLINDNESS
---

# 실명 (상태) (Blindness (condition))

> 주문 효과인 이 상태를 일반 상태 이상 [실명](blinded.md)(Blinded)과 혼동하지 말 것

**실명**

- [명중 굴림](../core-rules/attacks.md)에 [불리점](../core-rules/advantage.md)을 받는다. 공격과 주문의 사거리가 3 m (10 ft)로 줄어든다.
- 실명 상태인 크리처에 대한 명중 굴림은 [이점](../core-rules/advantage.md)을 받는다.
- 영향을 받은 크리처는 매 턴 종료 시 시전자의 [주문 내성 난이도](../core-rules/dice-rolls.md)에 대해 [건강](../core-rules/abilities/constitution.md) [내성 굴림](../core-rules/saving-throws.md)을 굴린다. 성공하면 상태가 제거된다.

[실명](technical/blinded-status-group.md)

## 기술 정보

UID

`BLINDNESS`

[중첩 ID](../core-rules/conditions.md): `BLINDNESS`

[상태 그룹](../core-rules/status-groups.md): [SG_Blinded](technical/blinded-status-group.md), [SG_Condition](technical/sg-condition.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 종료 시

[추가 속성](../core-rules/conditions.md): [Blind](technical/status-properties-blind.md), [InitiateCombat](technical/status-properties-initiatecombat.md)

## 비고

- 실명은 [던지기](../features/actions/throw.md)나 [IgnoreVisionBlock](../spells/technical/ignorevisionblock-spell-flag.md) 플래그가 있는 다른 행동의 사거리에는 영향을 주지 않는다.

## 실명의 출처

- [실명 두루마리](../items/consumables/scroll-of-blindness.md)
- [실명](../spells/level-2/blindness.md)
- [따가운 털](../features/actions/urticating-hairs.md)
