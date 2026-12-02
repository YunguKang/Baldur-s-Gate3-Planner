---
id: bless
title_en: Bless
title_ko: 축복
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-1
source_url: https://bg3.wiki/wiki/Bless
source_revision: 404078
source_lastmod: '2026-11-28T13:21:47Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Enchantment spells
- Spells that gain benefits at higher levels
- Actions
uids:
- Target_Bless
properties:
  Cost: Action + Level 1 Spell Slot
  Details:
  - 'Range: 9 m (30 ft)'
  - 'Targets: 3 non-hostile creatures'
  - Concentration
---

# 축복 (Bless)

**축복**은 [1레벨 환혹술 주문](../spells.md)이다. 주문시전자가 자신과 아군의 공격과 내성 굴림을 일시적으로 강화할 수 있게 해 준다.

## 설명

크리처를 최대 3명까지 축복합니다. 대상은 [명중 굴림](../../core-rules/attacks.md)과 [내성 굴림](../../core-rules/saving-throws.md)에 **+1d4** 보너스를 얻습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [1레벨 주문 슬롯](../spells.md)
- **세부 정보**
  - 사거리: 9 m (30 ft)
  - 대상: 적대적이지 않은 크리처 3명
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

[상위 시전](../../core-rules/upcasting.md): 1레벨을 넘는 주문 슬롯 레벨마다 대상 하나에게 추가로 영향을 준다.

## 기술 정보

UID

`Target_Bless`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IgnorePreviouslyPickedEntities](https://bg3.wiki/wiki/IgnorePreviouslyPickedEntities_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 축복

**[축복](../../conditions/bless-condition.md)**

지속 시간: 10턴

- [명중 굴림](../../core-rules/attacks.md)과 [내성 굴림](../../core-rules/saving-throws.md)에 **+1d4** 보너스를 얻는다.

## 습득 방법

클래스:

- 클래스 레벨 1: [클레릭](../../classes/cleric.md), [생명 권역](../../classes/subclasses/life-domain.md) (권역 주문)
- 클래스 레벨 2: [팔라딘](../../classes/paladin.md)
- 클래스 레벨 6: [전승 학파](../../classes/subclasses/college-of-lore.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)
- 클래스 레벨 10: [바드](../../classes/bard.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)

재주로 부여: [마법 입문자: 클레릭](../../features/passive/magic-initiate-cleric.md)

아이템으로 부여:

- [비전 축복의 지팡이](../../equipment/weapons/staff-of-arcane-blessing.md) (재충전: [긴 휴식](../../core-rules/resting.md))

그 밖의 습득 방법:

- [위저드](../../classes/wizard.md)가 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있는 두루마리는 없다. [축복 두루마리](https://bg3.wiki/wiki/Scroll_of_Bless)는 게임에서 완전히 삭제되었다.

## 비고

- 비슷한 효과(시각 효과는 없음)인 [달콤한 석상의 용모](../../conditions/sweet-stone-features.md)는 [최후의 날 서커스](../../locations/circus-of-the-last-days.md)에서 [보니](../../creatures/boney.md)에게 캐릭터의 석상을 구입하면 영구적으로 얻을 수 있다.
- 캐릭터가 [속삭이는 약속](../../equipment/rings/the-whispering-promise.md) 반지를 착용하고 있으면, *어떤* 치유 행동으로든 (주문이 아닌 행동과 자가 치유 포함) 자신이 치유한 크리처에게 **축복**도 건다. 이 버전의 축복은 2턴만 지속되지만 [집중](../../core-rules/concentration.md)이 필요 없다.
- 축복의 주문 영창은 **Mactē Virtutē**로, 라틴어로 *"큰 덕으로"*라는 뜻이다.
