---
id: rolans-fireball
title_en: Rolan's Fireball
title_ko: 롤란의 화염구
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-4
source_url: https://bg3.wiki/wiki/Rolan's_Fireball
source_revision: 422457
source_lastmod: '2026-11-28T13:29:06Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 4 Spells
- Evocation spells
- Dexterity saving throws
- Actions
- Sources of Fire damage
uids:
- Projectile_LOW_Rolan_Fireball
properties:
  Cost: Action + Level 4 Spell Slot
  'Damage: 7~42': 7d6 Fire
  Details:
  - 'DEX Save (On Save: Targets still take half damage.)'
  - 'Range: 18 m (60 ft)'
  - 'AoE: 4 m (13 ft) Radius'
---

# 롤란의 화염구 (Rolan's Fireball)

> 원래 주문은 [화염구](https://bg3.wiki/wiki/Fireball) 문서를 참고.

**롤란의 화염구**는 [4레벨 방출술 주문](https://bg3.wiki/wiki/Spells)이다. [화염구](https://bg3.wiki/wiki/Fireball)의 특수 버전으로, [로로아칸](https://bg3.wiki/wiki/Lorroakan)이 쓰러지고 [롤란](https://bg3.wiki/wiki/Rolan)이 [라마지스의 탑](https://bg3.wiki/wiki/Ramazith%27s_Tower)의 주인이 된 경우에만 롤란이 사용한다. 사거리 내에서 선택한 지점에 큰 폭발을 일으키고, 적이 장착한 무기를 떨어뜨리게 한다.

## 설명

손가락에서 밝은 불꽃을 쏘아 보냅니다. 불꽃은 닿는 순간 폭발해 주변의 모든 것을 불태우고, 불길에 휩싸인 금속 무기와 갑옷을 [가열](https://bg3.wiki/wiki/Heat_Metal_(condition))합니다.

크리처가 금속 갑옷만 착용하고 있다면 항상 불리점을 받습니다.

크리처가 여전히 금속에 닿아 있다면, 이후의 턴에 추가 행동을 사용해 다시 피해를 주고 크리처가 금속을 놓거나 불리점을 받도록 강제할 수 있습니다.

## 속성

- **비용**: [행동](https://bg3.wiki/wiki/Resources#Action) + [4레벨 주문 슬롯](https://bg3.wiki/wiki/Spells#Spell_slots)
- **피해: 7~42**: 7d6 [화염](https://bg3.wiki/wiki/Fire)
- **세부 정보**
  - [민첩](https://bg3.wiki/wiki/Dexterity) [내성 굴림](https://bg3.wiki/wiki/Saving_throws) (내성 성공 시: 대상은 여전히 절반의 피해를 받는다.)
  - 사거리: 18 m (60 ft)
  - 효과 범위: 4 m (13 ft) 반경

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 효과는 없다.

## 기술 정보

UID

`Projectile_LOW_Rolan_Fireball`

주문 플래그

[CanAreaDamageEvade](https://bg3.wiki/wiki/CanAreaDamageEvade_(spell_flag)), [HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## 상태: 금속 가열

**[금속 가열](https://bg3.wiki/wiki/Heat_Metal_(condition))**

지속 시간: 10턴

- 크리처가 지닌 금속 무기나 갑옷을 내성 굴림 없이 가열한다 (무기가 자동으로 우선된다).
- 금속 무기를 들고 있는 크리처가 최초의 [내성 굴림](https://bg3.wiki/wiki/Saving_Throw)에 실패하면 그 무기를 떨어뜨린다.
- 크리처가 가열된 금속 아이템에 닿아 있으면 [명중 굴림](https://bg3.wiki/wiki/Attack_Roll)과 [능력 판정](https://bg3.wiki/wiki/Ability_Check)에 [불리점](https://bg3.wiki/wiki/Disadvantage)을 받는다.
- 이후의 턴마다, 크리처가 여전히 금속에 닿아 있으면 주문시전자는 [금속 가열: 피해 재적용](https://bg3.wiki/wiki/Heat_Metal:_Reapply_Damage)을 사용해 2d8 [화염](https://bg3.wiki/wiki/Fire) 피해를 다시 줄 수 있으며, 크리처는 다시 내성 굴림에 성공하거나 아이템을 떨어뜨려야 한다 (금속 무기인 경우).

## 상태: 금속 가열: 불리점

**[금속 가열: 불리점](https://bg3.wiki/wiki/Heat_Metal:_Disadvantage)**

지속 시간: 10턴

- 시전자의 다음 턴이 시작될 때까지 [명중 굴림](https://bg3.wiki/wiki/Attack_Roll)과 [능력 판정](https://bg3.wiki/wiki/Ability_Check)에 [불리점](https://bg3.wiki/wiki/Disadvantage)을 받는다.

## 습득 방법

사용하는 크리처: [롤란](https://bg3.wiki/wiki/Rolan)

## 비고

- [금속 가열](https://bg3.wiki/wiki/Heat_Metal) 주문과 달리, 롤란의 화염구는 피해자에게 [무기 떨어뜨림!](https://bg3.wiki/wiki/Weapon_Dropped!) 상태를 부여해 무기를 떨어뜨리게 하지 않는다.
