---
id: produce-flame-hurl
title_en: 'Produce Flame: Hurl'
title_ko: '불꽃 생성: 투척'
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-0
source_url: https://bg3.wiki/wiki/Produce_Flame:_Hurl
source_revision: 401922
source_lastmod: '2026-11-28T13:21:52Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Spells
- Cantrips
- Conjuration spells
- Spells that gain benefits at higher levels
- Actions
- Sources of Fire damage
- Bugs
uids:
- Projectile_ProduceFlame_Hurl
properties:
  Cost: Action
  'Damage: 1~8': 1d8 Fire
  Details:
  - Attack Roll
  - 'Range: 9 m (30 ft)'
---

# 불꽃 생성: 투척 (Produce Flame: Hurl)

**불꽃 생성: 투척**은 [소마법 (소환술)](https://bg3.wiki/wiki/Spells)이다. [불꽃 생성](https://bg3.wiki/wiki/Produce_Flame)으로 손에 불러낸 불꽃을 대상에게 던진다.

## 설명

손에 불러낸 불꽃을 대상에게 던져 사그라지게 합니다.

## 속성

- **비용**: [행동](https://bg3.wiki/wiki/Resources#Action)
- **피해: 1~8**: 1d8 [화염](https://bg3.wiki/wiki/Fire)
- **세부 정보**
  - [명중 굴림](https://bg3.wiki/wiki/Attack_Roll)
  - 사거리: 9 m (30 ft)

## 상위 레벨에서

- [캐릭터 레벨](https://bg3.wiki/wiki/Character_level) 5에서 피해가 2d8 [화염](https://bg3.wiki/wiki/Fire)으로 증가한다.
- 캐릭터 레벨 10에서 피해가 3d8 [화염](https://bg3.wiki/wiki/Fire)으로 증가한다.

## 기술 정보

UID

`Projectile_ProduceFlame_Hurl`

주문 플래그

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag)), [Temporary](https://bg3.wiki/wiki/Temporary_(spell_flag))

## 습득 방법

주문으로 부여:

- [불꽃 생성](https://bg3.wiki/wiki/Produce_Flame)

## 비고

- [불꽃 생성](https://bg3.wiki/wiki/Produce_Flame)을 시전한 턴에는 이 능력을 사용하는 데 행동이 들지 않는다.

## 버그

- [아스모데우스 티플링](https://bg3.wiki/wiki/Asmodeus_tiefling) 하위 종족이 부여하는 이 소마법 버전은, 티플링에게 부여되는 다른 모든 종족 주문처럼 매력을 쓰지 않고 캐릭터의 지혜 수정치를 써서 불꽃을 던진다.
- 클레릭의 경우 불꽃 생성의 툴팁에 5레벨과 10레벨의 피해 증가가 올바르게 표시되지 않는다. 던지는 행동인 불꽃 생성: 투척의 툴팁은 올바르게 표시되며, 피해도 올바르게 증가한다.
- 불꽃 생성: 투척은 캐릭터에게 99턴 동안만 남아 있지만, [불꽃 생성: 해제](https://bg3.wiki/wiki/Produce_Flame:_Dismiss)는 긴 휴식 전까지 남아 있다. 게임 내 시간으로 10분이 지나면 캐릭터에게는 불꽃을 해제하는 능력만 남고 던질 수는 없게 된다.
