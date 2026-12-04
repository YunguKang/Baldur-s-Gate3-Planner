---
id: summon-quothe-the-raven
title_en: Summon Quothe the Raven
title_ko: 큰까마귀 쿼스 소환
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-3
source_url: https://bg3.wiki/wiki/Summon_Quothe_the_Raven
source_revision: 438786
source_lastmod: '2026-11-28T13:25:02Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Conjuration spells
- Actions
- Bugs
- Summoning actions
uids:
- Target_MAG_FindFamiliar_Raven
properties:
  Cost: Action
  Details:
  - 'Range: 18 m (60 ft)'
  - 'Recharge: Short rest'
---

# 큰까마귀 쿼스 소환 (Summon Quothe the Raven)

> [패밀리어 찾기: 큰까마귀](https://bg3.wiki/wiki/Find_Familiar:_Raven)도 참고

**큰까마귀 쿼스 소환**은 [3레벨 소환술 주문](../spells.md)이다. 큰까마귀 쿼스를 소환한다.

## 설명

부리로 적을 실명시킬 수 있는 큰까마귀 패밀리어를 소환합니다.

적대적 크리처가 큰까마귀 패밀리어를 죽이면, 그 크리처는 민첩 [내성 굴림](../../core-rules/saving-throws.md)에 성공하지 못할 경우 [올가미에 걸림](https://bg3.wiki/wiki/Ensnared) 상태가 됩니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **세부 정보**
  - 사거리: 18 m (60 ft)
  - 재충전: [짧은 휴식](../../core-rules/resting.md)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 효과는 없다.

## 기술 정보

UID

`Target_MAG_FindFamiliar_Raven`

주문 플래그

CannotTargetCharacter, CannotTargetItems, [HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 크리처: 쿼스

| [근력](../../core-rules/abilities/strength.md) **2** (-4) | [민첩](../../core-rules/abilities/dexterity.md) **14** (+2) | [건강](../../core-rules/abilities/constitution.md) **8** (-1) | [지능](../../core-rules/abilities/intelligence.md) **2** (-4) | [지혜](../../core-rules/abilities/wisdom.md) **12** (+1) | [매력](../../core-rules/abilities/charisma.md) **6** (-2) |
|---|---|---|---|---|---|
| 지속 시간 | 지속 시간 | 지속 시간 | 영구 | 영구 | 영구 |
| 생명력 | 생명력 | 생명력 | 1 | 1 | 1 |
| 방어력 | 방어력 | 방어력 | 12 | 12 | 12 |
| 크기 | 크기 | 크기 | 초소형 | 초소형 | 초소형 |

- **[부리 공격](https://bg3.wiki/wiki/Beak_Attack_(Raven_Familiar)) (행동)**: 대상을 쪼습니다.

- **[비행](../../features/actions/fly-class-action.md) (이동 속도 (절반 비용))**: 목표 위치로 날아갑니다

- **[시야 찢기](https://bg3.wiki/wiki/Rend_Vision_(Raven_Familiar)) (행동)**: 크리처의 눈을 공격해 [실명](../../conditions/blinded.md)시킵니다.

## 습득 방법

아이템으로 부여:

- [큰까마귀 장갑](https://bg3.wiki/wiki/Raven_Gloves)

## 비고

- 큰까마귀 장갑을 해제하면 큰까마귀의 소환이 해제된다.
- 이 주문은 3레벨 [패밀리어 찾기: 큰까마귀](https://bg3.wiki/wiki/Find_Familiar:_Raven)로 취급된다. 따라서
  - 착용자는 [패밀리어 찾기](../level-1/find-familiar.md)의 어떤 변형과도 이 주문을 동시에 사용할 수 없다.
  - 소환된 큰까마귀는 1레벨 버전과 마찬가지로 생명력 1, 방어력 12이다.
- 큰까마귀의 이름은 에드거 앨런 포의 시 "갈까마귀"의 유명한 후렴구 "Quoth the Raven, 'Nevermore.'"를 가리키는 [문화적 인용](https://bg3.wiki/wiki/Cultural_references#Edgar_Allan_Poe)이다. 테리 프래쳇의 [디스크월드](https://bg3.wiki/wiki/Cultural_References#Discworld) 소설에 나오는 큰까마귀 쿼스(Quoth)를 가리키는 것일 수도 있는데, 이 이름 역시 포의 시에서 따온 것이다.

## 버그

- 코딩 오류 때문에, 적대적 크리처가 소환된 큰까마귀를 죽여도 올가미에 걸림 상태가 되는 일은 없다.
- 소환된 큰까마귀는 ([사슬의 계약](../../features/passive/pact-of-the-chain.md)을 가진 워락이 소환한 것처럼) 기본적으로 [깊어진 계약: 추가 공격](https://bg3.wiki/wiki/Deepened_Pact:_Extra_Attack)을 가지고 있지만, 코딩 오류 때문에 큰까마귀의 첫 턴 동안만 지속된다.
