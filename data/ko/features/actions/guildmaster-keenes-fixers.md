---
id: guildmaster-keenes-fixers
title_en: Guildmaster Keene's Fixers
title_ko: 길드마스터 킨의 해결사들
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Guildmaster_Keene's_Fixers
source_revision: 375698
source_lastmod: '2026-11-28T13:27:19Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Summoning actions
uids:
- Target_END_AllyAbilities_KeeneSummon
properties:
  Cost: Action
  Details: 'Range: 18 m (60 ft)'
---

# 길드마스터 킨의 해결사들 (Guildmaster Keene's Fixers)

**길드마스터 킨의 해결사들**은 [엘더 브레인과 맞서기](../../quests/confront-the-elder-brain.md) 퀘스트 중에만 쓸 수 있는 고유한 클래스 행동이다. 파티가 [레이디 크루프](../../creatures/lady-croup.md)와 [레이디 록조](../../creatures/lady-lockjaw.md)를 소환해 최종 전투에서 도움을 받을 수 있게 한다.

## 설명

길드 소속의 정예 암살자 용병 둘을 소환합니다.

전투가 끝나면 다시 소환할 때까지 해제됩니다.<br>전투 중에 죽으면 다시 소환할 수 없습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **세부 정보**: 사거리: 18 m (60 ft)

## 기술 정보

UID

`Target_END_AllyAbilities_KeeneSummon`

주문 플래그

CannotTargetCharacter, CannotTargetItems, [HasVerbalComponent](../../spells/technical/hasverbalcomponent-spell-flag.md), [IgnoreVisionBlock](../../spells/technical/ignorevisionblock-spell-flag.md), [IsLinkedSpellContainer](../../spells/technical/islinkedspellcontainer-spell-flag.md), Wildshape

## 크리처: 레이디 크루프

| [근력](../../core-rules/abilities/strength.md) **10** | [민첩](../../core-rules/abilities/dexterity.md) **12** (+1) | [건강](../../core-rules/abilities/constitution.md) **14** (+2) | [지능](../../core-rules/abilities/intelligence.md) **16** (+3) | [지혜](../../core-rules/abilities/wisdom.md) **12** (+1) | [매력](../../core-rules/abilities/charisma.md) **18** (+4) |
|---|---|---|---|---|---|
| 지속 시간 | 지속 시간 | 지속 시간 | 전투 종료 시까지 | 전투 종료 시까지 | 전투 종료 시까지 |
| 생명력 | 생명력 | 생명력 | 76 | 76 | 76 |
| 방어력 | 방어력 | 방어력 | 12 | 12 | 12 |

- **[실명](../../spells/level-2/blindness.md) (행동 + 2레벨 주문 슬롯)**: 크리처 하나를 [실명](https://bg3.wiki/wiki/Blindness_(Condition))시킵니다. 대상에 대한 [명중 굴림](../../core-rules/attacks.md)은 [이점](../../core-rules/advantage.md)을 얻고, 대상은 [불리점](../../core-rules/advantage.md)을 받은 채 공격합니다.

- **[바드의 고양감](bardic-inspiration-class-action.md) (추가 행동 + 바드의 고양감)**: 공연으로 아군이 자신의 한계를 넘어서도록 고양합니다. 아군은 다음 [명중 굴림](../../core-rules/attacks.md), [능력 판정](../../core-rules/abilities.md), 또는 [내성 굴림](../../core-rules/saving-throws.md)에 +1d6 보너스를 더할 수 있습니다.

- **[교활한 행동: 질주](cunning-action-dash.md) (추가 행동)**: 이번 턴에 더 먼 거리를 이동합니다. [이동 속도](../../core-rules/resources.md)가 두 배가 됩니다.

- **[요정불](../../spells/level-1/faerie-fire.md) (행동 + 1레벨 주문 슬롯)**: 빛 안의 모든 대상이 눈에 보이게 되고, 대상에 대한 [명중 굴림](../../core-rules/attacks.md)은 [이점](../../core-rules/advantage.md)을 얻습니다.

## 크리처: 레이디 록조

| [근력](../../core-rules/abilities/strength.md) **12** (+1) | [민첩](../../core-rules/abilities/dexterity.md) **20** (+5) | [건강](../../core-rules/abilities/constitution.md) **12** (+1) | [지능](../../core-rules/abilities/intelligence.md) **14** (+2) | [지혜](../../core-rules/abilities/wisdom.md) **10** | [매력](../../core-rules/abilities/charisma.md) **12** (+1) |
|---|---|---|---|---|---|
| 지속 시간 | 지속 시간 | 지속 시간 | 전투 종료 시까지 | 전투 종료 시까지 | 전투 종료 시까지 |
| 생명력 | 생명력 | 생명력 | 82 | 82 | 82 |
| 방어력 | 방어력 | 방어력 | 16 | 16 | 16 |
| 이동 속도 | 이동 속도 | 이동 속도 | 7.5 m (25 ft) | 7.5 m (25 ft) | 7.5 m (25 ft) |

- **[교활한 행동: 질주](cunning-action-dash.md) (추가 행동)**: 이번 턴에 더 먼 거리를 이동합니다. [이동 속도](../../core-rules/resources.md)가 두 배가 됩니다.

## 습득 방법

이 주문은 다음 주문의 변형이다:<br>[동맹 규합](gather-your-allies-class-action.md)

그 밖의 습득 방법:

- [동맹 규합](../../quests/gather-your-allies-quest.md) 중에 [지하공작 돕기](../../quests/aid-the-underduke.md)를 완료하고 길드 편에 서서 [아홉 손가락 킨](../../creatures/nine-fingers-keene.md)을 동맹으로 얻는다.
