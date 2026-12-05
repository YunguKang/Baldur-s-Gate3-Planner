---
id: blinded-blinding-smite
title_en: Blinded (Blinding Smite)
title_ko: 실명 (실명의 강타)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Blinded_(Blinding_Smite)
source_revision: 446291
source_lastmod: '2026-11-28T13:57:04Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- Has status groups
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- BLINDING_SMITE_BLINDED
- BLINDED
---

# 실명 (실명의 강타) (Blinded (Blinding Smite))

> [실명](blinded.md)도 참고

**실명**

- 영향받은 크리처는 [명중 굴림](../core-rules/attacks.md)에 [불리점](../core-rules/advantage.md)을 받는다.
- 영향받은 크리처의 원거리 공격과 주문은 사거리가 3 m (10 ft)가 된다.
- 영향받은 크리처에 대한 명중 굴림은 [이점](../core-rules/advantage.md)을 받는다.
- 턴이 끝날 때마다 영향받은 크리처는 [건강](../core-rules/abilities/constitution.md) [내성 굴림](../core-rules/saving-throws.md)을 한다. 성공하면 이 상태가 제거된다.

[실명](technical/blinded-status-group.md)

## 기술 정보

UID

`BLINDING_SMITE_BLINDED`

[중첩 ID](../core-rules/conditions.md): `BLINDED`

[상태 그룹](../core-rules/status-groups.md): [SG_Blinded](technical/blinded-status-group.md), [SG_Condition](technical/sg-condition.md)

[추가 속성](../core-rules/conditions.md): [Blind](technical/status-properties-blind.md), [InitiateCombat](technical/status-properties-initiatecombat.md)

## 비고

- 실명 상태는 [던지기](../features/actions/throw.md)나 [IgnoreVisionBlock](../spells/technical/ignorevisionblock-spell-flag.md) 플래그가 있는 다른 행동의 사거리에는 영향을 주지 않는다.

## 실명의 출처

- [실명의 강타](../spells/level-3/blinding-smite.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `BLINDED`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| 실명 | • 영향받은 크리처는 [명중 굴림](../core-rules/attacks.md)에 [불리점](../core-rules/advantage.md)을 받는다.<br>• 영향받은 크리처의 원거리 공격과 주문은 사거리가 3 m (10 ft)가 된다.<br>• 영향받은 크리처에 대한 명중 굴림은 [이점](../core-rules/advantage.md)을 받는다.<br>• 턴이 끝날 때마다 영향받은 크리처는 [건강](../core-rules/abilities/constitution.md) [내성 굴림](../core-rules/saving-throws.md)을 한다. 성공하면 이 상태가 제거된다. |
| [실명](blinded-sunbeam.md) | • [명중 굴림](../core-rules/attacks.md)에 [불리점](../core-rules/advantage.md)을 받는다. 공격과 주문의 사거리가 3 m (10 ft)로 줄어든다.<br>• 실명 상태인 크리처에 대한 명중 굴림은 [이점](../core-rules/advantage.md)을 받는다. |
| [실명](blinded.md) | • [명중 굴림](../core-rules/attacks.md)에 [불리점](../core-rules/advantage.md)을 받는다. 공격과 주문의 사거리가 3 m (10 ft)로 줄어든다.<br>• 실명 상태인 크리처에 대한 명중 굴림은 [이점](../core-rules/advantage.md)을 받는다. |
