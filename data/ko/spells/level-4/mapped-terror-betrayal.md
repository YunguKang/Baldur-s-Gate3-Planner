---
id: mapped-terror-betrayal
title_en: 'Mapped Terror: Betrayal'
title_ko: '지도화된 공포: 배신'
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-4
source_url: https://bg3.wiki/wiki/Mapped_Terror:_Betrayal
source_revision: 420802
source_lastmod: '2026-11-28T13:27:45Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 4 Spells
- Illusion spells
- Wisdom saving throws
- Actions
uids:
- Target_LOW_HouseOfGrief_ExploitFear_Betrayal
properties:
  Cost: Action + Level 4 Spell Slot
  Details:
  - WIS Save
  - 'Range: 18 m (60 ft)'
  - 'AoE: 18 m (60 ft) Radius'
  - 'Recharge: Per turn'
---

# 지도화된 공포: 배신 (Mapped Terror: Betrayal)

> 지도화된 공포의 다른 버전에 대해서는 [지도화된 공포 (동음이의)](https://bg3.wiki/wiki/Mapped_Terror_(disambiguation))를 참조.

**지도화된 공포: 배신**은 [4레벨 환영술 주문](https://bg3.wiki/wiki/Spells)이다. 이 주문은 대상 하나를 지배한 다음, 피할 수 없는 배신의 공포로 그 아군을 공포에 빠뜨린다. 파티원은 습득할 수 없다.

## 설명

지도로 그려진 대상의 두려움을 이용해 대상에게 [공포를 유발](https://bg3.wiki/wiki/Frightened)하고 그 아군 중 하나를 [지배](https://bg3.wiki/wiki/Dominated)합니다.

## 속성

- **비용**: [행동](https://bg3.wiki/wiki/Resources#Action) + [4레벨 주문 슬롯](https://bg3.wiki/wiki/Spells#Spell_slots)
- **세부 정보**
  - [지혜](https://bg3.wiki/wiki/Wisdom) [내성 굴림](https://bg3.wiki/wiki/Saving_throws)
  - 사거리: 18 m (60 ft)
  - 효과 범위: 18 m (60 ft) 반경
  - 재충전: 턴마다

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 효과는 없다.

## 기술 정보

UID

`Target_LOW_HouseOfGrief_ExploitFear_Betrayal`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsEnemySpell](https://bg3.wiki/wiki/IsEnemySpell_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag))

## 상태: 공포

**[공포](https://bg3.wiki/wiki/Frightened)**

지속 시간: 2턴

[지혜](https://bg3.wiki/wiki/Wisdom) [내성 굴림](https://bg3.wiki/wiki/Saving_throws) ([난이도](https://bg3.wiki/wiki/DC) 16)

- 이동할 수 없다. 공포에 걸린 개체는 [능력 판정](https://bg3.wiki/wiki/Ability_Check)과 [명중 굴림](https://bg3.wiki/wiki/Attack_Roll)에도 [불리점](https://bg3.wiki/wiki/Disadvantage)을 받는다.

## 상태: 지배됨

**[지배됨](https://bg3.wiki/wiki/Dominated)**

지속 시간: 2턴

[지혜](https://bg3.wiki/wiki/Wisdom) [내성 굴림](https://bg3.wiki/wiki/Saving_throws) ([난이도](https://bg3.wiki/wiki/DC) 16)

- 영향을 받은 개체는 이 주문의 시전자를 따르며 함께 싸운다.
- 피해를 받을 때마다 지혜 [내성 굴림](https://bg3.wiki/wiki/Saving_Throw)에 성공하면 시전자의 통제에서 벗어날 수 있다.

## 습득 방법

사용하는 크리처: [비코니아 드비어](https://bg3.wiki/wiki/Viconia_DeVir)

## 비고

- [비코니아 드비어](https://bg3.wiki/wiki/Viconia_DeVir)가 [심장의 지도 그리기](https://bg3.wiki/wiki/Mapping_of_the_Heart) 중에 "배신"을 두려워한다고 밝힌 캐릭터에게 [심장형체 징벌](https://bg3.wiki/wiki/Castigate_Heartform)을 사용한 뒤 시전한다
- 이 주문은 심장의 지도 그리기를 *받지 않은* 파티원 중 하나를 대상으로 한다. 내성 굴림에 실패하면 그 파티원은 [지배됨](https://bg3.wiki/wiki/Dominated) 상태가 된다. 지도 그리기를 받은 캐릭터가 그 파티원으로부터 18 m (60 ft) 이내에 있으면, 그 캐릭터도 같은 내성 굴림을 하고 실패하면 [공포](https://bg3.wiki/wiki/Frightened) 상태가 된다.
- 이 주문은 `StackPriority`가 2인 특수한 버전의 지배됨 상태를 건다. 즉 이미 걸려 있는 지배됨 상태를 덮어쓴다.
- 지배됨 상태에 대한 내성 굴림을 하는 대상은 [대항 매혹](https://bg3.wiki/wiki/Countercharm_(condition))처럼 공포 상태에 대한 내성 굴림에 이점이나 불리점을 주는 효과의 적용을 여전히 받는다.
