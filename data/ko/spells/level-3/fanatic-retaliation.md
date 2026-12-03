---
id: fanatic-retaliation
title_en: Fanatic Retaliation
title_ko: 광신도의 응징
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-3
source_url: https://bg3.wiki/wiki/Fanatic_Retaliation
source_revision: 418392
source_lastmod: '2026-11-28T13:28:04Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Honour mode
- Spells
- Level 3 Spells
- Evocation spells
- Intelligence saving throws
- Sources of Psychic damage
- Bugs
uids:
- Target_SCL_Drider_PsionicVengeance
properties:
  Details:
  - 'INT Save (Spell save DC) (On Save: Target still takes half damage.)'
  - 'Range: 18 m (60 ft)'
---

# 광신도의 응징 (Fanatic Retaliation)

이 문서는 [명예 모드](https://bg3.wiki/wiki/Honour_mode) 전용 콘텐츠를 다룬다.

**광신도의 응징**은 [3레벨 방출술 주문](https://bg3.wiki/wiki/Spells)이다. [카르니스](https://bg3.wiki/wiki/Kar%27niss)가 방추거미줄 광신도 중 하나가 죽었을 때 사용하는 전설적 행동으로, 죽인 자를 대상으로 한다. 파티원은 배울 수 없다.

## 설명

쓰러진 [방추거미줄 광신도](https://bg3.wiki/wiki/Spindleweb_Fanatic)의 복수로 초능력 포화를 퍼부어, 죽인 자를 [침묵](https://bg3.wiki/wiki/Silenced)시킬 수 있습니다.

## 속성

피해: 6~606d10 [정신](https://bg3.wiki/wiki/Psychic)

- **세부 정보**
  - [지능](https://bg3.wiki/wiki/Intelligence) [내성 굴림](https://bg3.wiki/wiki/Saving_throws) ([주문 내성 난이도](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC)) (내성 성공 시: 대상은 여전히 절반의 피해를 받는다.)
  - 사거리: 18 m (60 ft)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이점은 없다.

## 기술 정보

UID

`Target_SCL_Drider_PsionicVengeance`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 침묵

**[침묵](https://bg3.wiki/wiki/Silenced)**

지속 시간: 2턴

[건강](https://bg3.wiki/wiki/Constitution) [내성 굴림](https://bg3.wiki/wiki/Saving_throws) ([주문 내성 난이도](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- 크리처는 말을 하거나 음성 구성요소가 있는 주문을 시전할 수 없으며, [천둥](https://bg3.wiki/wiki/Thunder) 피해에 면역이다.

## 습득 방법

특성으로 부여:

- [전설적 행동: 광신도의 응징](https://bg3.wiki/wiki/Legendary_Action:_Fanatic_Retaliation)

사용하는 크리처: [카르니스](https://bg3.wiki/wiki/Kar%27niss)

## 버그

- [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)) 플래그가 있는데도 이 반응은 침묵 상태에서 시전할 수 있다.
