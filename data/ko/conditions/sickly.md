---
id: sickly
title_en: Sickly
title_ko: '병약함'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Sickly
source_revision: 445337
source_lastmod: '2026-11-28T13:56:58Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- No status properties (temp)
- Conditions without sources
- Unobtainable
- Has status groups
- Conditions with shared stack IDs
- Conditions
uids:
- CAMP_DAISY_SICK
- POISONED
---

# 병약함 (Sickly)

|  | 이 문서는 패치 8 기준으로 **일반적인 게임 플레이에는 등장하지 않지만** 서드파티 도구로는 여전히 접근할 수 있는 콘텐츠(캐릭터, 퀘스트, 아이템, 메커니즘 등)를 다룬다. |
|---|---|

**병약함**

- 몸 상태가 몹시 이상하다 - 수상할 정도로.

[중독](technical/poisoned-status-group.md)

## 기술 정보

UID

`CAMP_DAISY_SICK`

[중첩 ID](../core-rules/conditions.md): `POISONED`

[상태 그룹](../core-rules/status-groups.md): [SG_Surface](technical/sg-surface.md), [SG_Condition](technical/sg-condition.md), [SG_Poisoned](https://bg3.wiki/wiki/SG_Poisoned)

## 비고

- `CAMP_Wyll`, `CAMP_Astarion`, `CAMP_Gale`에 이 상태를 확인하는 흔적이 남아 있다
- [기진맥진](worn-out.md)과 함께 삭제된 진행 단계의 일부였던 것으로 보인다

## 중첩 ID가 같은 상태

[중첩 ID](../core-rules/conditions.md)가 `POISONED`인 상태로, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [암살자의 피](assassins-blood-condition.md) | • 크리처는 건강 [내성 굴림](../core-rules/saving-throws.md)에 성공하지 못하면 1d12 [독](../core-rules/damage-types/poison.md) 피해를 받고 다음 긴 휴식까지 중독된다.<br>• 내성 굴림에 성공해도 절반의 피해를 받는다. |
| [유독 연기](noxious-fumes-bibberbang-condition.md) | • 영향받은 개체는 매 턴 1d4 [독](../core-rules/damage-types/poison.md) 피해를 받는다. [난이도](../core-rules/dice-rolls.md) 15의 [건강](../core-rules/abilities/constitution.md) [내성 굴림](../core-rules/saving-throws.md)에 성공하지 못하면 2d4 [독](../core-rules/damage-types/poison.md) 피해를 추가로 받으며, 성공하면 절반의 피해를 받는다. |
| [중독](poisoned.md) | • [명중 굴림](../core-rules/attacks.md)과 [능력 판정](../core-rules/abilities.md)에 [불리점](../core-rules/advantage.md)을 받는다. |
| [독성 연기](poisonous-fumes.md) | • 턴마다 1d4 [독](../core-rules/damage-types/poison.md) 피해를 받는다.<br>• [명중 굴림](../core-rules/attacks.md)과 [능력 판정](../core-rules/abilities.md)에 [불리점](../core-rules/advantage.md)을 받는다. |
| 병약함 | • 몸 상태가 몹시 이상하다 - 수상할 정도로. |
