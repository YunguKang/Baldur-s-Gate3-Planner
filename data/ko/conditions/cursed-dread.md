---
id: cursed-dread
title_en: 'Cursed: Dread'
title_ko: '저주: 공포'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Cursed:_Dread
source_revision: 446430
source_lastmod: '2026-11-28T13:54:31Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No stack type (temp)
- No stack priority (temp)
- No status properties (temp)
- Has status groups
- Has tick type
- Bugs
- Conditions with shared stack IDs
- Conditions
- Wisdom saving throws
uids:
- CURSE_SKIP_TURN
- BESTOW_CURSE
---

# 저주: 공포 (Cursed: Dread)

**저주: 공포**

- 영향받은 개체는 매 턴 [지혜](../core-rules/abilities/wisdom.md) [내성 굴림](../core-rules/saving-throws.md)에 성공해야 하며, 실패하면 턴을 건너뛴다.

[저주](technical/cursed-status-group.md)

## 기술 정보

UID

`CURSE_SKIP_TURN`

[중첩 ID](../core-rules/conditions.md): `BESTOW_CURSE`

[상태 그룹](../core-rules/status-groups.md): [SG_Cursed](https://bg3.wiki/wiki/SG_Cursed)

[지속 시간 감소](../core-rules/conditions.md): 턴 시작 시

## 상태: 저주: 공포에 사로잡힘

**[저주: 공포에 사로잡힘](cursed-filled-with-dread.md)**

지속 시간: 1 턴

[지혜](../core-rules/abilities/wisdom.md) [내성 굴림](../core-rules/saving-throws.md) ([주문 내성 난이도](../core-rules/dice-rolls.md))

- 저주가 불러온 공포에 굴복해, 이동하거나 행동, 추가 행동, 반응을 할 수 없다.

## 버그

- 코딩 오류로 인해, 내성 굴림에 실패한 크리처가 직전 턴을 건너뛰었다면 이번 턴은 건너뛰지 않는다.

## 저주: 공포의 출처

- [저주 부여: 공포](../spells/level-3/bestow-curse-dread.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `BESTOW_CURSE`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [저주: 추가 피해](cursed-additional-damage.md) | • 주문시전자의 공격이나 주문으로부터 1d8 [사령](../core-rules/damage-types/necrotic.md) 피해를 추가로 받는다. |
| [저주: 공격 불리점](cursed-attack-disadvantage.md) | • 저주의 근원에 대한 [명중 굴림](../core-rules/attacks.md)에 [불리점](../core-rules/advantage.md)을 받는다. |
| [저주: 매력](cursed-charisma.md) | • [매력](../core-rules/abilities/charisma.md)을 사용하는 [능력 판정](../core-rules/abilities.md)과 [내성 굴림](../core-rules/saving-throws.md)에 [불리점](../core-rules/advantage.md)을 받는다. |
| [저주: 건강](cursed-constitution.md) | • [건강](../core-rules/abilities/constitution.md)을 사용하는 [능력 판정](../core-rules/abilities.md)과 [내성 굴림](../core-rules/saving-throws.md)에 [불리점](../core-rules/advantage.md)을 받는다. |
| [저주: 민첩](cursed-dexterity.md) | • [민첩](../core-rules/abilities/dexterity.md)을 사용하는 [능력 판정](../core-rules/abilities.md)과 [내성 굴림](../core-rules/saving-throws.md)에 [불리점](../core-rules/advantage.md)을 받는다. |
| 저주: 공포 | • 영향받은 개체는 매 턴 [지혜](../core-rules/abilities/wisdom.md) [내성 굴림](../core-rules/saving-throws.md)에 성공해야 하며, 실패하면 턴을 건너뛴다. |
| [저주: 지능](cursed-intelligence.md) | • [지능](../core-rules/abilities/intelligence.md)을 사용하는 [능력 판정](../core-rules/abilities.md)과 [내성 굴림](../core-rules/saving-throws.md)에 [불리점](../core-rules/advantage.md)을 받는다. |
| [저주: 근력](cursed-strength.md) | • [근력](../core-rules/abilities/strength.md)을 사용하는 [능력 판정](../core-rules/abilities.md)과 [내성 굴림](../core-rules/saving-throws.md)에 [불리점](../core-rules/advantage.md)을 받는다. |
| [저주: 지혜](cursed-wisdom.md) | • [지혜](../core-rules/abilities/wisdom.md)를 사용하는 [능력 판정](../core-rules/abilities.md)과 [내성 굴림](../core-rules/saving-throws.md)에 [불리점](../core-rules/advantage.md)을 받는다. |
