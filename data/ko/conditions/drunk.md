---
id: drunk
title_en: Drunk
title_ko: '취함'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Drunk
source_revision: 447585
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
- DRUNK
- TWN_DISTILLERY_DRANK_ONCE
- DRUNK
---

# 취함 (Drunk)

> 이 문서는 주문이나 다른 특성으로 걸리는 상태를 다룬다. 술을 마셔서 걸리는 동등한 상태는 [알코올 (상태)](alcohol-condition.md)를 참고. 취권의 길이 사용하는 버전은 [취함 (취권의 길)](drunk-drunken-master.md)를 참고.

**취함**

- [민첩](../core-rules/abilities/dexterity.md) 및 [매력](../core-rules/abilities/charisma.md) [판정](../core-rules/abilities.md)에 [불리점](../core-rules/advantage.md)을 받는다.

## 기술 정보

UIDs

`DRUNK`

`TWN_DISTILLERY_DRANK_ONCE`

티소볼드의 음주 판정 실패

[중첩 ID](../core-rules/conditions.md): `DRUNK`

[상태 그룹](../core-rules/status-groups.md): [SG_Drunk](technical/sg-drunk.md)

[추가 속성](../core-rules/conditions.md): [DisableCombatlog](technical/status-properties-disablecombatlog.md)

## 비고

- [대담한 한 잔](../features/passive/cheeky-tipple.md)은 이 상태의 부정적 효과에 면역을 부여한다.

## 취함의 출처

- [취중 들이마시기](../spells/level-1/drunken-inhale.md)
- [취하게 하는 일격](../features/actions/intoxicating-strike.md)
- [취하게 하는 일격 (추가 행동)](../features/actions/intoxicating-strike-bonus-action.md)

## 취함 상태를 가진 크리처

- [앙주뱅 트로이](../creatures/angevin-troy.md)
- [보르툰](../creatures/bortun.md)
- [컬크](../creatures/culk.md)
- [의지 둔화](../creatures/dullwill.md)
- [코볼드 약탈자](../creatures/kobold-looter.md)
- [셰크트](../creatures/shekt.md)
- [스팀크](../creatures/stimk.md)
- [실러법 프랜](../creatures/syllabub-fran.md)
- [타슬림](../creatures/taslim.md)
- [테군](../creatures/teghun.md)
- [빈 도르고](../creatures/vin-dorgo.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `DRUNK`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| 취함 | • [민첩](../core-rules/abilities/dexterity.md) 및 [매력](../core-rules/abilities/charisma.md) [판정](../core-rules/abilities.md)에 [불리점](../core-rules/advantage.md)을 받는다. |
| [화염주 뱃속](firewine-belly.md) | • 화염주에 취했다. [매력](../core-rules/abilities/charisma.md) 및 [민첩](../core-rules/abilities/dexterity.md) [판정](../core-rules/abilities.md)에 [불리점](../core-rules/advantage.md)을 받는다<br>• 취한 개체가 [화염](../core-rules/damage-types/fire.md) 피해로 죽으면 [화염주 폭발](../features/actions/firewine-explosion.md)이 일어난다. |
| [숙취](hungover.md) | • [민첩](../core-rules/abilities/dexterity.md) 및 [매력](../core-rules/abilities/charisma.md) [판정](../core-rules/abilities.md)에 [불리점](../core-rules/advantage.md)을 받는다.<br>• '다시는 술 안 마신다'고 스스로 다짐한다. 거짓말이다. |
| [카라바산의 선물 섭취](ingested-karabasans-gift.md) | • 1 턴 후 영향을 받은 개체는 [마비](paralysed.md) 상태가 된다 |

## 간단 미리보기

민첩 및 매력 판정에 불리점을 받는다.
