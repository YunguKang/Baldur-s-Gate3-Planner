---
id: soul-ascension
title_en: Soul Ascension
title_ko: 영혼 승천
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: spells/level-6
source_url: https://bg3.wiki/wiki/Soul_Ascension
source_revision: 449328
source_lastmod: '2026-11-28T13:27:50Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Honour mode
- Spells
- Level 6 Spells
- Evocation spells
- Dexterity saving throws
- Sources of Necrotic damage
- Bugs
- Reactions
- Legendary actions
uids:
- Target_LOW_Raphael_CascadeOfSouls
properties:
  Details:
  - 'DEX Save (On Save: Targets still take half damage.)'
  - 'Range: 18 m (60 ft)'
  - 'Creates Area: Soul Ascension'
---

# 영혼 승천 (Soul Ascension)

이 문서는 [명예 모드](https://bg3.wiki/wiki/Honour_mode) 전용 콘텐츠를 다룬다.

**영혼 승천**은 [6레벨 방출술 주문](https://bg3.wiki/wiki/Spells)이다. [라파엘](https://bg3.wiki/wiki/Raphael)이 [승천한 악마](https://bg3.wiki/wiki/Fiendish_Ascension) 형태일 때 쓸 수 있다. 범위를 생성하며, 그 안에 있는 라파엘의 캠비온은 지옥불 피해를 주게 되고 적은 사령 피해를 받는다. 파티원은 배울 수 없다.

## 설명

몸부림치는 영혼의 기둥을 만들어, 아군 [캠비온](https://bg3.wiki/wiki/Vengeful_Cambion)을 [지옥불 캠비온](https://bg3.wiki/wiki/Hellfire_Cambion)으로 바꾸고 안에 갇힌 악마가 아닌 모든 대상에게 6d10 [사령](https://bg3.wiki/wiki/Necrotic) 피해를 줍니다.

이 폭포로 승천한 캠비온은 지옥불 피해를 주며, 이 피해는 화염 피해에 대한 [저항](https://bg3.wiki/wiki/Resistance)과 [면역](https://bg3.wiki/wiki/Immunity)을 무시합니다.

## 속성

피해: 6~606d10 [사령](https://bg3.wiki/wiki/Necrotic)

- **세부 정보**
  - [민첩](https://bg3.wiki/wiki/Dexterity) [내성 굴림](https://bg3.wiki/wiki/Saving_throws) (내성 성공 시: 대상은 여전히 절반의 피해를 받는다.)
  - 사거리: 18 m (60 ft)
  - 범위 생성: 영혼 승천

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이점은 없다.

## 기술 정보

UID

`Target_LOW_Raphael_CascadeOfSouls`

주문 플래그

CannotTargetItems, [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 범위: 영혼 승천

**[영혼 승천](https://bg3.wiki/wiki/Soul_Ascension_(area))**지속 시간: 2턴효과 범위: 3 m (10 ft) 반경 유형: [소환됨](https://bg3.wiki/wiki/Area#Summoned) 상태: 몸부림치는 영혼 **[몸부림치는 영혼](https://bg3.wiki/wiki/Writhing_Souls)**[민첩](https://bg3.wiki/wiki/Dexterity) [내성 굴림](https://bg3.wiki/wiki/Saving_throws) ([주문 내성 난이도](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC)) • 영혼 승천 안에 서 있는 동안, 악마가 아닌 이 대상은 영혼이 찢기며 매 턴 6d10 [사령](https://bg3.wiki/wiki/Necrotic) 피해를 받는다. 상태: 지옥불 캠비온 **[지옥불 캠비온](https://bg3.wiki/wiki/Hellfire_Cambion)** • 이 캠비온의 공격은 지옥불 피해를 주며, [화염](https://bg3.wiki/wiki/Fire) 피해에 대한 [저항](https://bg3.wiki/wiki/Resistance)과 [면역](https://bg3.wiki/wiki/Immunity)을 무시한다.

## 습득 방법

사용하는 크리처: [라파엘](https://bg3.wiki/wiki/Raphael)

## 비고

- 라파엘은 공격받았을 때(근접 공격, 원거리 공격, 주문을 가리지 않는다) 반응으로 이 주문을 시전하지만, [반응](https://bg3.wiki/wiki/Resources#Reaction)을 소모하지는 않는다. 대신 [전설적 행동: 영혼 승천](https://bg3.wiki/wiki/Legendary_Action:_Soul_Ascension) 충전을 1 소모한다.
- 라파엘은 공격자가 이 주문의 이전 시전으로 생긴 몸부림치는 영혼 범위 안에 이미 서 있지 않을 때만 이 주문을 시전한다.
- 라파엘이 이 주문을 다시 시전할 때마다 이전의 몸부림치는 영혼 범위는 사라진다.

## 버그

- 이 주문은 기술적으로 음성 구성요소가 필요한데도 [침묵](https://bg3.wiki/wiki/Silenced)으로 라파엘의 시전을 막을 수 없다.
