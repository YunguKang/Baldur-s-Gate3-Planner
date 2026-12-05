---
id: florricks-cohort
title_en: Florrick's Cohort
title_ko: 플로릭의 부대
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Florrick's_Cohort
source_revision: 294938
source_lastmod: '2026-11-28T13:27:19Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Summoning actions
uids:
- Target_END_AllyAbilities_FlamingFistSummon
properties:
  Cost: Action
  Details: 'Range: 18 m (60 ft)'
---

# 플로릭의 부대 (Florrick's Cohort)

**플로릭의 부대**는 [플로릭 고문](../../creatures/florrick.md)을 아군으로 둔 채 [엘더 브레인과 맞서기](../../quests/confront-the-elder-brain.md) 퀘스트를 진행하는 동안에만 쓸 수 있는 고유 클래스 행동이다. 파티가 [주먹단 공격병](../../creatures/fist-attacker.md) 둘과 [주먹단 방어병](../../creatures/fist-defender.md) 하나를 소환해 최종 전투에서 도움을 받을 수 있게 해 준다.

## 설명

플로릭의 개인 경비병들을 소환한다. 근접전에서 제 몫을 해내는, 방어에 매우 능한 전사들이다.

전투 중에만 사용할 수 있다.<br>전투가 끝나면 다시 소환할 때까지 물러난다.<br>전투 중에 죽으면 다시 소환할 수 없다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **세부 정보**: 사거리: 18 m (60 ft)

## 기술 정보

UID

`Target_END_AllyAbilities_FlamingFistSummon`

주문 플래그

CannotTargetCharacter, CannotTargetItems, [HasVerbalComponent](../../spells/technical/hasverbalcomponent-spell-flag.md), [IgnoreVisionBlock](../../spells/technical/ignorevisionblock-spell-flag.md), [IsLinkedSpellContainer](../../spells/technical/islinkedspellcontainer-spell-flag.md), Wildshape

## 크리처: 주먹단 공격병

| [근력](../../core-rules/abilities/strength.md) **21** (+5) | [민첩](../../core-rules/abilities/dexterity.md) **13** (+1) | [건강](../../core-rules/abilities/constitution.md) **17** (+3) | [지능](../../core-rules/abilities/intelligence.md) **10** | [지혜](../../core-rules/abilities/wisdom.md) **12** (+1) | [매력](../../core-rules/abilities/charisma.md) **8** (-1) |
|---|---|---|---|---|---|
| 지속 시간 | 지속 시간 | 지속 시간 | 전투 종료까지 | 전투 종료까지 | 전투 종료까지 |
| 생명력 | 생명력 | 생명력 | 62 | 62 | 62 |
| 방어력 | 방어력 | 방어력 | 16 | 16 | 16 |

[미늘창](../../equipment/weapons/halberd.md)을 장착한 공격형 근접 전투원 둘이며, 다음 특성과 효과를 지닌다:

**[영웅심의 영약](../../conditions/elixir-of-heroism-condition.md)**

- 영향을 받는 개체는 다음 긴 휴식 전까지 [명중 굴림](../../core-rules/attacks.md)과 [내성 굴림](../../core-rules/saving-throws.md)에 **1d4** 보너스를 받는다.

- **[추가 공격](../passive/extra-attack.md)**: 비무장 공격이나 무기 공격을 한 뒤 추가로 자유 공격을 한 번 할 수 있다.

- **[대형 무기 전투](../passive/great-weapon-fighting.md)**: [양손](../../equipment/weapon-properties/two-handed.md) 근접 무기 공격의 피해 주사위에서 1이나 2가 나오면 그 주사위를 한 번 다시 굴린다.

- **[밀집 대형](../passive/phalanx-formation.md)**: 방패를 든, [행동 불능](../../conditions/incapacitated-condition.md)이 아닌 아군으로부터 3 m (10 ft) 이내에 있으면 [명중 굴림](../../core-rules/attacks.md)에 [이점](../../core-rules/advantage.md)을 얻는다.

## 크리처: 주먹단 방어병

| [근력](../../core-rules/abilities/strength.md) **21** (+5) | [민첩](../../core-rules/abilities/dexterity.md) **13** (+1) | [건강](../../core-rules/abilities/constitution.md) **17** (+3) | [지능](../../core-rules/abilities/intelligence.md) **10** | [지혜](../../core-rules/abilities/wisdom.md) **12** (+1) | [매력](../../core-rules/abilities/charisma.md) **8** (-1) |
|---|---|---|---|---|---|
| 지속 시간 | 지속 시간 | 지속 시간 | 전투 종료까지 | 전투 종료까지 | 전투 종료까지 |
| 생명력 | 생명력 | 생명력 | 64 | 64 | 64 |
| 방어력 | 방어력 | 방어력 | 18 | 18 | 18 |
| 이동 속도 | 이동 속도 | 이동 속도 | 7.5 m (25 ft) | 7.5 m (25 ft) | 7.5 m (25 ft) |

[창](../../equipment/weapons/spear.md)과 [금속 방패](../../equipment/shields/metal-shield.md)를 장착한 방어형 근접 전투원이며, 다음 특성과 효과를 지닌다:

**[영웅심의 영약](../../conditions/elixir-of-heroism-condition.md)**

- 영향을 받는 개체는 다음 긴 휴식 전까지 [명중 굴림](../../core-rules/attacks.md)과 [내성 굴림](../../core-rules/saving-throws.md)에 **1d4** 보너스를 받는다.

- **[추가 공격](../passive/extra-attack.md)**: 비무장 공격이나 무기 공격을 한 뒤 추가로 자유 공격을 한 번 할 수 있다.

- **[보호](../passive/protection.md)**: [방패](../../equipment/other/shields-equipment.md)를 들고 있을 때, 1.5 m (5 ft) 이내에 있는 아군 중 하나를 공격하는 적에게 [불리점](../../core-rules/advantage.md)을 부과한다. 그 적이 보여야 한다.

## 습득 방법

이 주문은 다음의 변형이다:<br>[동맹 규합](gather-your-allies-class-action.md)

다른 습득 방법:

- [플로릭 고문 구출](../../quests/free-counsellor-florrick.md)을 완료하고 [동맹 규합](../../quests/gather-your-allies-quest.md) 중에 [플로릭 고문](../../creatures/florrick.md)을 아군으로 얻으면 부여된다.
