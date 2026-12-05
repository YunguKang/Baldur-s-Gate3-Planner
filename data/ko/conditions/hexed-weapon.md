---
id: hexed-weapon
title_en: Hexed Weapon
title_ko: '주술 무기'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Hexed_Weapon
source_revision: 443689
source_lastmod: '2026-11-28T13:57:05Z'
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
- Patch 8 content
uids:
- HEXBLADE_BIND
- PACT_BLADE
---

# 주술 무기 (Hexed Weapon)

**주술 무기**

- 이 무기에 결속된 워락은 항상 이 무기에 [숙련](../core-rules/proficiency.md)을 가진다.
- 이 무기의 피해는 마법 피해이며 워락의 [매력](../core-rules/abilities/charisma.md) 수정치를 사용한다.
- 워락이 이 무기로 공격하면 대상에게 [헥스블레이드의 저주](hexblades-curse-condition.md)가 걸릴 확률이 있다.

## 기술 정보

UID

`HEXBLADE_BIND`

[중첩 ID](../core-rules/conditions.md): `PACT_BLADE`

[상태 그룹](../core-rules/status-groups.md): [SG_RemoveOnRespec](technical/sg-removeonrespec.md)

[추가 속성](../core-rules/conditions.md): [IgnoreResting](technical/status-properties-ignoreresting.md)

## 상태: 헥스블레이드의 저주

**[헥스블레이드의 저주](hexblades-curse-condition.md)**

- 헥스블레이드 워락에게 저주받았다. 이 개체를 저주한 워락은 이 개체에 대한 피해 굴림에 자신의 [숙련 보너스](../core-rules/proficiency.md)를 더한다. 이 개체를 공격할 때 [치명타](../core-rules/critical-hit.md)를 [굴리는](../core-rules/attacks.md) 데 필요한 숫자도 1 줄어든다.

## 비고

- 헥스블레이드의 저주를 거는 굴림은 수정치 없는 d20이며 17 이상이 나와야 한다. 즉 적용 확률은 20%로 고정되어 있고, [이점](../core-rules/advantage.md)처럼 주사위 굴림을 조정하는 어떤 것에도 영향을 받지 않는다.
- 헥스블레이드의 저주의 지속 시간은 주술 무기로 공격해도 갱신되지 않는다. 현재 저주받지 않은 대상에게만 걸 수 있다.

## 주술 무기의 출처

- [계약에 묶인 도리깨](../equipment/weapons/pactbound-flail.md)
- [계약에 묶인 대형 망치](../equipment/weapons/pactbound-maul.md)
- [계약에 묶인 낫](../equipment/weapons/pactbound-sickle.md)
- [주술 무기 결속](../features/actions/bind-hexed-weapon.md)
- [칼날의 계약: 도리깨](../features/actions/pact-of-the-blade-flail.md)
- [칼날의 계약: 대형 망치](../features/actions/pact-of-the-blade-maul.md)
- [칼날의 계약: 낫](../features/actions/pact-of-the-blade-sickle.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `PACT_BLADE`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| 주술 무기 | • 이 무기에 결속된 워락은 항상 이 무기에 [숙련](../core-rules/proficiency.md)을 가진다.<br>• 이 무기의 피해는 마법 피해이며 워락의 [매력](../core-rules/abilities/charisma.md) 수정치를 사용한다.<br>• 워락이 이 무기로 공격하면 대상에게 [헥스블레이드의 저주](hexblades-curse-condition.md)가 걸릴 확률이 있다. |
| [계약 무기](pact-weapon.md) | • 이 무기에 결속된 워락은 항상 이 무기에 [숙련](../core-rules/proficiency.md)을 가진다. 이 무기의 피해는 마법 피해이다.<br>• 이 무기는 [명중 굴림](../core-rules/attacks.md)과 피해 굴림에 시전자의 [매력 수정치](../core-rules/abilities.md)를 사용한다.<br>• 무기를 떨어뜨리거나 다른 방식으로 무장 해제당하지 않게 한다. |
