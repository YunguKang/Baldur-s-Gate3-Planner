---
id: poisonous-fumes
title_en: Poisonous Fumes
title_ko: '독성 연기'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Poisonous_Fumes
source_revision: 444970
source_lastmod: '2026-11-28T13:54:33Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- Conditions without sources
- Inaccessible
- Has status groups
- No tick type
- No stack type
- No stack priority
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- POISONED_CLOUD
- POISONED
---

# 독성 연기 (Poisonous Fumes)

|  | 이 문서는 게임 안에 존재하지만 **일반적인 게임 플레이로는 접근할 수 없고,** 게임 내 악용 수단이나 서드파티 도구로는 접근할 수 있는 콘텐츠(캐릭터, 퀘스트, 아이템, 메커니즘 등)를 다룬다. |
|---|---|

**독성 연기**

- 턴마다 1d4 [독](../core-rules/damage-types/poison.md) 피해를 받는다.
- [명중 굴림](../core-rules/attacks.md)과 [능력 판정](../core-rules/abilities.md)에 [불리점](../core-rules/advantage.md)을 받는다.

[중독](technical/poisoned-status-group.md)

## 기술 정보

UID

`POISONED_CLOUD`

[중첩 ID](../core-rules/conditions.md): `POISONED`

[상태 그룹](../core-rules/status-groups.md): [SG_Surface](technical/sg-surface.md), [SG_Poisoned](https://bg3.wiki/wiki/SG_Poisoned), [SG_Condition](technical/sg-condition.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 시작 시

[추가 속성](../core-rules/conditions.md): [InitiateCombat](technical/status-properties-initiatecombat.md)

## 중첩 ID가 같은 상태

[중첩 ID](../core-rules/conditions.md)가 `POISONED`인 상태로, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [암살자의 피](assassins-blood-condition.md) | • 크리처는 건강 [내성 굴림](../core-rules/saving-throws.md)에 성공하지 못하면 1d12 [독](../core-rules/damage-types/poison.md) 피해를 받고 다음 긴 휴식까지 중독된다.<br>• 내성 굴림에 성공해도 절반의 피해를 받는다. |
| [유독 연기](noxious-fumes-bibberbang-condition.md) | • 영향받은 개체는 매 턴 1d4 [독](../core-rules/damage-types/poison.md) 피해를 받는다. [난이도](../core-rules/dice-rolls.md) 15의 [건강](../core-rules/abilities/constitution.md) [내성 굴림](../core-rules/saving-throws.md)에 성공하지 못하면 2d4 [독](../core-rules/damage-types/poison.md) 피해를 추가로 받으며, 성공하면 절반의 피해를 받는다. |
| [중독](poisoned.md) | • [명중 굴림](../core-rules/attacks.md)과 [능력 판정](../core-rules/abilities.md)에 [불리점](../core-rules/advantage.md)을 받는다. |
| 독성 연기 | • 턴마다 1d4 [독](../core-rules/damage-types/poison.md) 피해를 받는다.<br>• [명중 굴림](../core-rules/attacks.md)과 [능력 판정](../core-rules/abilities.md)에 [불리점](../core-rules/advantage.md)을 받는다. |
| [병약함](sickly.md) | • 몸 상태가 몹시 이상하다 - 수상할 정도로. |
