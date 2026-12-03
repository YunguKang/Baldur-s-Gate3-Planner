---
id: crusaders-mantle
title_en: Crusader's Mantle
title_ko: 성전사의 망토
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-3
source_url: https://bg3.wiki/wiki/Crusader's_Mantle
source_revision: 362593
source_lastmod: '2026-11-28T13:23:58Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Evocation spells
- Actions
- Sources of Radiant damage
- Bugs
uids:
- Shout_CrusadersMantle
properties:
  Cost: Action + Level 3 Spell Slot
  'Damage: 1~4': 1d4 Radiant (Per weapon attack)
  Details:
  - 'Range: Self'
  - 'AoE: 9 m (30 ft) Radius'
  - Concentration
  - 'Duration: 10 turns'
---

# 성전사의 망토 (Crusader's Mantle)

**성전사의 망토**는 [3레벨 방출술 주문](../spells.md)이다. 주문시전자가 아군의 무기에 신성한 힘을 불어넣어 추가 광휘 피해를 주게 한다.

## 설명

자신과 주변 아군의 용기를 북돋는 신성한 힘을 발산합니다. 이들의 무기 공격은 1d4 [광휘](../../core-rules/damage-types/radiant.md) 피해를 추가로 줍니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [3레벨 주문 슬롯](../spells.md)
- **피해: 1~4**: 1d4 [광휘](../../core-rules/damage-types/radiant.md) (무기 공격마다)
- **세부 정보**
  - 사거리: 자신
  - 효과 범위: 반경 9 m (30 ft)
  - [집중](../../core-rules/concentration.md)
  - 지속 시간: 10턴

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이점은 없다.

## 기술 정보

UID

`Shout_CrusadersMantle`

주문 플래그

[HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 성전사의 망토 오라

**[성전사의 망토 오라](https://bg3.wiki/wiki/Crusader's_Mantle_Aura)**

지속 시간: 10턴

- 신성한 오라를 발산하고 있다. 자신과 주변 아군의 무기 공격은 1d4 [광휘](../../core-rules/damage-types/radiant.md) 피해를 추가로 준다.

## 습득 방법

클래스:

- 클래스 레벨 5: [전쟁 권역](../../classes/subclasses/war-domain.md) (권역 주문)
- 클래스 레벨 6: [전승 학파](../../classes/subclasses/college-of-lore.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)
- 클래스 레벨 9: [팔라딘](../../classes/paladin.md), [왕관의 맹세](../../classes/subclasses/oath-of-the-crown.md) (맹세 주문)
- 클래스 레벨 10: [바드](../../classes/bard.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)

아이템으로 부여:

- [성스러운 전사의 망토](../../equipment/cloaks/mantle-of-the-holy-warrior.md) (재충전: [짧은 휴식](../../core-rules/resting.md))

## 버그

- 성전사의 망토는 아군 캐릭터뿐 아니라 중립 크리처에게도 영향을 준다.
