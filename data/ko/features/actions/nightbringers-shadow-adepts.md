---
id: nightbringers-shadow-adepts
title_en: Nightbringer's Shadow Adepts
title_ko: 밤을 부르는 자의 그림자 숙련자
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Nightbringer's_Shadow_Adepts
source_revision: 375707
source_lastmod: '2026-11-28T13:27:19Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Summoning actions
uids:
- Target_END_AllyAbilties_ShadowAdepts
properties:
  Cost: Action
  Details: 'Range: 18 m (60 ft)'
---

# 밤을 부르는 자의 그림자 숙련자 (Nightbringer's Shadow Adepts)

**밤을 부르는 자의 그림자 숙련자**는 [엘더 브레인과 맞서기](../../quests/confront-the-elder-brain.md) 퀘스트 중에만 쓸 수 있는 고유 클래스 행동이다. 최종 전투에서 파티가 [샤의 추종자 수련자](../../creatures/sharran-novice.md) 두 명과 [샤의 추종자 충신](../../creatures/sharran-fidelian.md) 두 명을 소환할 수 있게 한다.

## 설명

강력한 샤의 추종자 클레릭과 그 휘하의 전사들을 전투에 소환합니다.

전투가 끝나면 다시 소환할 때까지 해제됩니다.<br>전투 중에 죽으면 다시 소환할 수 없습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **세부 정보**: 사거리: 18 m (60 ft)

## 기술 정보

UID

`Target_END_AllyAbilties_ShadowAdepts`

주문 플래그

CannotTargetCharacter, CannotTargetItems, [HasVerbalComponent](../../spells/technical/hasverbalcomponent-spell-flag.md), [IgnoreVisionBlock](../../spells/technical/ignorevisionblock-spell-flag.md), [IsLinkedSpellContainer](../../spells/technical/islinkedspellcontainer-spell-flag.md), Wildshape

## 크리처: 샤의 추종자 수련자

| [근력](../../core-rules/abilities/strength.md) **14** (+2) | [민첩](../../core-rules/abilities/dexterity.md) **10** | [건강](../../core-rules/abilities/constitution.md) **12** (+1) | [지능](../../core-rules/abilities/intelligence.md) **10** | [지혜](../../core-rules/abilities/wisdom.md) **10** | [매력](../../core-rules/abilities/charisma.md) **10** |
|---|---|---|---|---|---|
| 지속 시간 | 지속 시간 | 지속 시간 | 전투 종료 시까지 | 전투 종료 시까지 | 전투 종료 시까지 |
| 생명력 | 생명력 | 생명력 | 38 | 38 | 38 |
| 방어력 | 방어력 | 방어력 | 11 | 11 | 11 |

[철퇴](../../equipment/weapons/mace.md)를 든 샤의 추종자 수련자 2명을 소환한다.

## 크리처: 샤의 추종자 충신

| [근력](../../core-rules/abilities/strength.md) **14** (+2) | [민첩](../../core-rules/abilities/dexterity.md) **10** | [건강](../../core-rules/abilities/constitution.md) **10** | [지능](../../core-rules/abilities/intelligence.md) **14** (+2) | [지혜](../../core-rules/abilities/wisdom.md) **12** (+1) | [매력](../../core-rules/abilities/charisma.md) **10** |
|---|---|---|---|---|---|
| 지속 시간 | 지속 시간 | 지속 시간 | 전투 종료 시까지 | 전투 종료 시까지 | 전투 종료 시까지 |
| 생명력 | 생명력 | 생명력 | 49 | 49 | 49 |
| 방어력 | 방어력 | 방어력 | 11 | 11 | 11 |

- **[손짓하는 어둠](../../spells/level-4/beckoning-darkness.md) (추가 행동)**: 크리처에게 어둠에 시달리는 저주를 겁니다. 대상은 약하게 또는 심하게 가려짐 지역에 들어가거나 그곳에서 턴을 시작하면 2d8 [사령](../../core-rules/damage-types/necrotic.md) 피해를 받습니다.

- **[뼈 냉기](../../spells/level-0/bone-chill.md) (행동)**: 자신의 다음 턴까지 대상이 치유받지 못하게 합니다. 대상은 [쓰러짐](../../conditions/downed.md) 상태인 캐릭터를 도울 수 없습니다. 언데드 대상은 [명중 굴림](../../core-rules/attacks.md)에 [불리점](../../core-rules/advantage.md)을 받습니다.

- **[어둠](../../spells/level-2/darkness.md) (행동 + 2레벨 주문 슬롯)**: 마법의 어둠으로 된 구름을 만들어 안에 있는 크리처를 [심하게 가림](../../conditions/heavily-obscured.md) 상태로 만들고 [실명](../../conditions/blinded.md)시킵니다. 크리처는 구름 안으로 또는 구름 밖으로 원거리 공격을 할 수 없습니다.

- **[그림자 걸음](shadow-step.md) (추가 행동)**: 그림자에서 그림자로 순간이동합니다. 이후 다음 근접 [명중 굴림](../../core-rules/attacks.md)에 [이점](../../core-rules/advantage.md)을 얻습니다.

## 습득 방법

이 주문은 다음의 변형이다:<br>[동맹 규합](gather-your-allies-class-action.md)

그 밖의 습득 방법:

- [동맹 규합](../../quests/gather-your-allies-quest.md) 중에 [비탄의 집 조사](../../quests/investigate-the-house-of-grief.md)를 완료하고 [섀도하트](../../creatures/shadowheart.md)나 [비코니아](../../creatures/viconia-devir.md) 중 한쪽을 아군으로 얻는다.

## 비고

- [섀도하트의 퀘스트](../../quests/investigate-the-house-of-grief.md)에서 파티가 누구 편을 드는지에 따라 고유한 음성 대사가 나온다.
