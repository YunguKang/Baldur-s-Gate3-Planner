---
id: pact-weapon
title_en: Pact Weapon
title_ko: '계약 무기'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Pact_Weapon
source_revision: 444919
source_lastmod: '2026-11-28T13:54:32Z'
retrieved: '2026-12-01'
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
- PACT_BLADE
- PACT_BLADE
---

# 계약 무기 (Pact Weapon)

**계약 무기**

- 이 무기에 결속된 워락은 항상 이 무기에 [숙련](../core-rules/proficiency.md)된다. 무기의 피해는 마법 피해다.
- 이 무기는 [명중 굴림](../core-rules/attacks.md)과 피해 굴림에 시전자의 [매력 수정치](../core-rules/abilities.md)를 사용한다.
- 무기를 떨어뜨리거나 다른 방식으로 무장 해제당하지 않게 한다.

## 기술 정보

UID

`PACT_BLADE`

[중첩 ID](../core-rules/conditions.md): `PACT_BLADE`

[상태 그룹](../core-rules/status-groups.md): [SG_RemoveOnRespec](technical/sg-removeonrespec.md)

[추가 속성](../core-rules/conditions.md): [IgnoreResting](technical/status-properties-ignoreresting.md)

## 계약 무기의 출처

- [계약에 묶인 전투 도끼](../equipment/weapons/pactbound-battleaxe.md)
- [계약에 묶인 글레이브](../equipment/weapons/pactbound-glaive.md)
- [계약에 묶인 대검](../equipment/weapons/pactbound-greatsword.md)
- [계약에 묶인 레이피어](../equipment/weapons/pactbound-rapier.md)
- [계약에 묶인 삼지창](../equipment/weapons/pactbound-trident.md)
- [계약에 묶인 전쟁망치](../equipment/weapons/pactbound-warhammer.md)
- [계약 무기 결속](../features/actions/bind-pact-weapon.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `PACT_BLADE`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [주술 무기](hexed-weapon.md) | • 이 무기에 결속된 워락은 항상 이 무기에 [숙련](../core-rules/proficiency.md)된다.<br>• 무기의 피해는 마법 피해이며 워락의 [매력](../core-rules/abilities/charisma.md) 수정치를 사용한다.<br>• 워락이 이 무기로 공격하면 대상에게 [헥스블레이드의 저주](hexblades-curse-condition.md)가 걸릴 확률이 있다. |
| 계약 무기 | • 이 무기에 결속된 워락은 항상 이 무기에 [숙련](../core-rules/proficiency.md)된다. 무기의 피해는 마법 피해다.<br>• 이 무기는 [명중 굴림](../core-rules/attacks.md)과 피해 굴림에 시전자의 [매력 수정치](../core-rules/abilities.md)를 사용한다.<br>• 무기를 떨어뜨리거나 다른 방식으로 무장 해제당하지 않게 한다. |
