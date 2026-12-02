---
id: dimension-door
title_en: Dimension Door
title_ko: 차원문
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-4
source_url: https://bg3.wiki/wiki/Dimension_Door
source_revision: 448300
source_lastmod: '2026-11-30T07:14:42Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 4 Spells
- Conjuration spells
- Spells that can be transcribed
- Actions
- Teleportation actions
uids:
- Teleportation_DimensionDoor
properties:
  Cost: Action + Level 4 Spell Slot
  Details:
  - 'Range: 30 m (100 ft)'
  - 'Targets: 1 moveable ally, Medium or smaller'
---

# 차원문 (Dimension Door)

**차원문**은 [4레벨 소환술 주문](../spells.md)이다. 시전자와 아군 한 명을 순간이동시킨다.

## 설명

자신과 인접한 아군 최대 한 명을 눈에 보이는 장소로 순간이동시킵니다. 아군은 [중형](https://bg3.wiki/wiki/Creature_Size)보다 클 수 없습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [4레벨 주문 슬롯](../spells.md)
- **세부 정보**
  - 사거리: 30 m (100 ft)
  - 대상: 이동시킬 수 있는 아군 1명, [중형](../../core-rules/creature-size.md) 이하

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이점은 없다.

## 기술 정보

UID

`Teleportation_DimensionDoor`

주문 플래그

CannotTargetItems, [HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## 습득 방법

클래스:

- 클래스 레벨 7: [바드](../../classes/bard.md), [소서러](../../classes/sorcerer.md), [워락](../../classes/warlock.md), [위저드](../../classes/wizard.md), [속임수 권역](../../classes/subclasses/trickery-domain.md) (권역 주문)

아이템으로 부여:

- [공간 도약 장화](../../equipment/footwear/spaceshunt-boots.md) (재충전: [긴 휴식](../../core-rules/resting.md))

그 밖의 습득 방법:

- [4레벨 주문 슬롯](../spells.md)이 있는 [위저드](../../classes/wizard.md)는 [차원문 두루마리](https://bg3.wiki/wiki/Scroll_of_Dimension_Door)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있다.

## 비고

- 아군 크리처는 시전자로부터 2 m (7 ft) 이내에 있어야 한다.
- 시전자는 자기 자신을 *아군 크리처*로 선택할 수 있다. 이 경우 [행동](../../core-rules/resources.md)을 소모해 혼자 순간이동하며, 이는 [위치 전환의 화살](https://bg3.wiki/wiki/Arrow_of_Transposition)과 같은 효과다.
- 이 주문은 움직일 수 없거나 강제 이동에 면역인 아군을 순간이동시킬 수 없다. [헬더스크 장화](../../equipment/footwear/helldusk-boots.md)의 [굳건함](../../features/passive/steadfast.md)이 그런 예다. 이런 캐릭터를 대상으로 지정하려 하면 "이 캐릭터는 강제로 이동시킬 수 없습니다"라는 메시지가 표시된다.
  - 탐험가 난이도에서는 파티원이 아닌 아군과 소환수가 밀쳐짐에 면역이 되는 강화 효과를 받는다. 그 결과 이들도 차원문의 대상으로 지정할 수 없다.
