---
id: produce-flame
title_en: Produce Flame
title_ko: 불꽃 생성
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-0
source_url: https://bg3.wiki/wiki/Produce_Flame
source_revision: 387994
source_lastmod: '2026-11-28T13:21:52Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells that last until long rest
- Spells
- Cantrips
- Conjuration spells
- Spells that gain benefits at higher levels
- Actions
- Sources of Fire damage
- Bugs
- Light Emitting
uids:
- Shout_ProduceFlame
properties:
  Cost: Action
  'Damage: 1~8': 1d8 Fire
  Details: 'Range: Self'
---

# 불꽃 생성 (Produce Flame)

**불꽃 생성**은 [소마법 (소환술)](../spells.md)이다. 시전자의 손바닥에 푸른 불꽃을 만들어 내며, 이 불꽃은 빛을 내고 적에게 [던질](../../features/actions/throw.md) 수 있다.

## 설명

손에 든 불꽃이 반경 9 m (30 ft)에 빛을 비추고, 던지면 1d8 [화염](../../core-rules/damage-types/fire.md) 피해를 준다.

불꽃을 만든 직후에 던지면 [행동](../../core-rules/resources.md)을 소모하지 않는다. 이후 턴에 불꽃을 끄거나 던지려면 행동을 소모한다. 던지기의 사거리는 9 m (30 ft)이다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **피해: 1~8**: 1d8 [화염](../../core-rules/damage-types/fire.md)
- **세부 정보**: 사거리: 자신

## 상위 레벨에서

- [캐릭터 레벨](../../core-rules/character-level.md) 5에서 투척한 불꽃의 피해가 2d8 [화염](../../core-rules/damage-types/fire.md)으로 증가한다.
- 캐릭터 레벨 10에서 투척한 불꽃의 피해가 3d8 [화염](../../core-rules/damage-types/fire.md)으로 증가한다.

## 기술 정보

UID

`Shout_ProduceFlame`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 부여:

- [불꽃 생성: 투척](https://bg3.wiki/wiki/Produce_Flame:_Hurl)
- [불꽃 생성: 해제](https://bg3.wiki/wiki/Produce_Flame:_Dismiss)

## 상태: 불꽃 생성

**[불꽃 생성](https://bg3.wiki/wiki/Produce_Flame_(condition))**

지속 시간: [긴 휴식](../../core-rules/resting.md) 전까지

- 일렁이는 불꽃이 크리처 주위 반경 9 m (30 ft)에 빛을 비춘다.

## 습득 방법

클래스:

- 클래스 레벨 1: [클레릭](../../classes/cleric.md), [드루이드](../../classes/druid.md)

종족:

- 캐릭터 레벨 1: [아스모데우스 티플링](../../races/tiefling.md)

(*캐릭터 레벨*은 멀티클래스 캐릭터의 모든 클래스 레벨을 합한 값이다.)

재주로 부여: [마법 입문자: 클레릭](../../features/passive/magic-initiate-cleric.md), [마법 입문자: 드루이드](../../features/passive/magic-initiate-druid.md)

아이템으로 부여:

- [달의 헌신 로브](../../equipment/armour/moon-devotion-robe.md)

그 밖의 습득 방법:

- [위저드](../../classes/wizard.md)가 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있는 두루마리는 없다.

## 비고

- 횃불, 모닥불, 화로 같은 물체는 화염 피해를 받으면 불이 붙는다. 이 주문을 쓰면 멀리서도 쉽게 불을 붙일 수 있다.
- 콘솔에서는 불꽃을 손에 든 채로 전투에 들어가지 않았다면, 원형 메뉴에서 주문을 시전한 뒤 주문을 한 번 더 선택해 하위 메뉴를 열고 투척을 선택하면 투척 행동을 쓸 수 있다. 전투 시작 시 불꽃을 들고 있었다면 불꽃을 투척하는 원형 메뉴 항목을 직접 만들어야 할 수도 있다. 사용할 원형 메뉴 칸을 선택한 다음, 오른쪽 아래에 표시되는 "슬롯 설정" 버튼 안내를 따른다.
- 불꽃 생성의 주문 영창은 두 가지다. *"Fiat Lux"*는 라틴어로 "빛이 있으라", *"Sol Invictus"*는 라틴어로 "정복되지 않는 태양"이라는 뜻이다.

## 버그

- 불꽃 생성의 툴팁에는 레벨 5와 10에서 증가하는 피해가 올바르게 표시되지 않는다. 던지는 행동인 [불꽃 생성: 투척](https://bg3.wiki/wiki/Produce_Flame:_Hurl)의 툴팁은 올바르게 표시되며, 피해도 올바르게 증가한다.
- [아스모데우스 티플링](../../races/tiefling.md)에게 부여되는 이 소마법은 불꽃을 투척할 때 [불꽃 생성: 투척](https://bg3.wiki/wiki/Produce_Flame:_Hurl) 툴팁에 적힌 매력이 아니라 캐릭터의 지혜 수정치를 사용한다.
