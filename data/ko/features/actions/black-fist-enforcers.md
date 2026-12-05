---
id: black-fist-enforcers
title_en: Black Fist Enforcers
title_ko: 검은 주먹 집행자
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Black_Fist_Enforcers
source_revision: 448728
source_lastmod: '2026-11-28T13:28:04Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Summoning actions
uids:
- Target_END_AllyAbilities_ZhentarimSummon
properties:
  Cost: Action
  Details: 'Range: 18 m (60 ft)'
---

# 검은 주먹 집행자 (Black Fist Enforcers)

**검은 주먹 집행자**는 [엘더 브레인과 맞서기](../../quests/confront-the-elder-brain.md) 퀘스트 중에만 쓸 수 있는 고유 클래스 행동이다. 파티가 [슬릭 이나트라](../../creatures/slick-inatra.md)와 [물고기 미끼 아르노](../../creatures/fishbait-arno.md)를 소환해 최종 전투에서 도움을 받을 수 있게 해 준다.

## 설명

젠타림 소속의 정예 암살자 용병 둘을 소환한다.

전투 중에만 사용할 수 있다.<br>전투가 끝나면 다시 소환할 때까지 물러난다.<br>전투 중에 죽으면 다시 소환할 수 없다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **세부 정보**: 사거리: 18 m (60 ft)

## 기술 정보

UID

`Target_END_AllyAbilities_ZhentarimSummon`

주문 플래그

CannotTargetCharacter, CannotTargetItems, [HasVerbalComponent](../../spells/technical/hasverbalcomponent-spell-flag.md), [IgnoreVisionBlock](../../spells/technical/ignorevisionblock-spell-flag.md), [IsLinkedSpellContainer](../../spells/technical/islinkedspellcontainer-spell-flag.md), Wildshape

## 크리처: 슬릭 이나트라

| [근력](../../core-rules/abilities/strength.md) **12** (+1) | [민첩](../../core-rules/abilities/dexterity.md) **18** (+4) | [건강](../../core-rules/abilities/constitution.md) **12** (+1) | [지능](../../core-rules/abilities/intelligence.md) **10** | [지혜](../../core-rules/abilities/wisdom.md) **17** (+3) | [매력](../../core-rules/abilities/charisma.md) **10** |
|---|---|---|---|---|---|
| 지속 시간 | 지속 시간 | 지속 시간 | 전투 종료까지 | 전투 종료까지 | 전투 종료까지 |
| 생명력 | 생명력 | 생명력 | 82 | 82 | 82 |
| 방어력 | 방어력 | 방어력 | 16 | 16 | 16 |

슬릭 이나트라는 [레인저](../../classes/ranger.md)/[로그](../../classes/rogue.md) 멀티클래스로, [암습 (원거리)](sneak-attack-ranged.md)와 [추가 공격](../passive/extra-attack.md)을 지녔으며 [장궁 +1](../../equipment/weapons/longbow-plus-1.md)을 장착하고 있다.

- **[교활한 행동: 질주](cunning-action-dash.md) (추가 행동)**: 이번 턴에 더 먼 거리를 이동한다. [이동 속도](../../core-rules/resources.md)가 두 배가 된다.

- **[올가미 타격 (원거리)](../../spells/level-1/ensnaring-strike-ranged.md) (행동 + 추가 행동 + 1레벨 주문 슬롯)**: 공격이 가시 덩굴을 소환해 대상을 [올가미에 걸리게](https://bg3.wiki/wiki/Ensnared_(Ensnaring_Strike)_(Condition)) 할 수 있다.

- **[암습 (원거리)](sneak-attack-ranged.md) (행동)**: 내가 [이점](../../core-rules/advantage.md)을 가진 적에게 1d6의 추가 피해를 준다. (재충전: 턴마다.)

- **[늑대 동료](wolf-companion.md) (행동)**: [덮쳐 물기](lunging-bite.md)로 치명적인 상처를 입히고 적을 쓰러뜨릴 수 있는 늑대를 소환한다. (재충전: [짧은 휴식](../../core-rules/resting.md).)

## 크리처: 물고기 미끼 아르노

| [근력](../../core-rules/abilities/strength.md) **11** | [민첩](../../core-rules/abilities/dexterity.md) **16** (+3) | [건강](../../core-rules/abilities/constitution.md) **13** (+1) | [지능](../../core-rules/abilities/intelligence.md) **12** (+1) | [지혜](../../core-rules/abilities/wisdom.md) **10** | [매력](../../core-rules/abilities/charisma.md) **10** |
|---|---|---|---|---|---|
| 지속 시간 | 지속 시간 | 지속 시간 | 전투 종료까지 | 전투 종료까지 | 전투 종료까지 |
| 생명력 | 생명력 | 생명력 | 76 | 76 | 76 |
| 방어력 | 방어력 | 방어력 | 14 | 14 | 14 |
| 이동 속도 | 이동 속도 | 이동 속도 | 7.5 m (25 ft) | 7.5 m (25 ft) | 7.5 m (25 ft) |
| 크기 | 크기 | 크기 | 소형 | 소형 | 소형 |

물고기 미끼 아르노는 [로그](../../classes/rogue.md)이며 [레이피어 +1](../../equipment/weapons/rapier-plus-1.md)을 장착하고 있다.

- **[교활한 행동: 질주](cunning-action-dash.md) (추가 행동)**: 이번 턴에 더 먼 거리를 이동한다. [이동 속도](../../core-rules/resources.md)가 두 배가 된다.

- **[현란한 공격](flourish.md) (추가 행동)**: 공격하는 척 속여 상대를 [균형 상실](https://bg3.wiki/wiki/Off_Balance_(Condition)) 상태로 만들 수 있다. (재충전: [짧은 휴식](../../core-rules/resting.md).)

- **[관통 타격](piercing-strike.md) (행동)**: 적을 찔러 [벌어진 상처](https://bg3.wiki/wiki/Gaping_Wounds_(Condition))를 입힐 수 있다. (재충전: [짧은 휴식](../../core-rules/resting.md).)

- **[암습 (근접)](sneak-attack-melee.md) (행동)**: 내가 [이점](../../core-rules/advantage.md)을 가진 적에게 1d6의 추가 피해를 준다. (재충전: 턴마다.)

- **[약화의 일격](weakening-strike.md) (행동)**: 비살상 공격으로 적의 손을 노려 [약한 악력](https://bg3.wiki/wiki/Weak_Grip_(Condition))을 유발할 수 있다. (재충전: [짧은 휴식](../../core-rules/resting.md).)

## 습득 방법

이 주문은 다음의 변형이다:<br>[동맹 규합](gather-your-allies-class-action.md)

다른 습득 방법:

- [지하공작 돕기](../../quests/aid-the-underduke.md) 퀘스트를 완료하면서 길드에 맞서 [젠타림](../../lore/zhentarim.md) 편을 들어, [동맹 규합](../../quests/gather-your-allies-quest.md) 중에 젠타림을 아군으로 얻는다.

## 비고

- 슬릭 이나트라와 물고기 미끼 아르노가 길드홀 전투에서 죽었다면 [무덤지기 카르센](../../creatures/gravedigger-karcen.md)과 [페이즈](../../creatures/phase.md)가 그 자리를 대신한다. 이들마저 죽었다면 일반 NPC인 [젠트 엘프](../../creatures/zhent-elf.md)와 [젠트 하프엘프](../../creatures/zhent-half-elven.md)가 대신 소환된다.
