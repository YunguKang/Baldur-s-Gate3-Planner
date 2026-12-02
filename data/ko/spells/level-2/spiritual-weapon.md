---
id: spiritual-weapon
title_en: Spiritual Weapon
title_ko: 영체 무기
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-2
source_url: https://bg3.wiki/wiki/Spiritual_Weapon
source_revision: 434194
source_lastmod: '2026-11-28T13:23:58Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 2 Spells
- Evocation spells
- Spells that gain benefits at higher levels
- Bonus actions
- Sources of Force damage
uids:
- Target_SpiritualWeapon
properties:
  Cost: Bonus Action + Level 2 Spell Slot
  'Damage: 2~9 + modifiers': 1d8 + 1 + Spellcasting modifier Force
  Details:
  - 'Range: 18 m (60 ft)'
  - 'Duration: 10 turns'
---

# 영체 무기 (Spiritual Weapon)

> 이 문서는 기본 주문을 다룬다. 다른 용법은 [영체 무기 (동음이의)](https://bg3.wiki/wiki/Spiritual_Weapon_(disambiguation)) 참조.

**영체 무기**는 [2레벨 방출술 주문](../spells.md)이다. 적을 공격할 수 있는 떠다니는 무기를 소환한다. 시전자는 여러 무기 중에서 고를 수 있으며, 무기마다 [무기 행동](https://bg3.wiki/wiki/Weapon_action)이 다르다.

## 설명

당신과 함께 적을 공격하는, 떠다니는 유령 같은 무기를 소환한다.

## 속성

- **비용**: [추가 행동](../../core-rules/resources.md) + [2레벨 주문 슬롯](../spells.md)
- **피해: 2~9 + 수정치**: 1d8 + 1 + [주문 시전 수정치](../spells.md) [역장](../../core-rules/damage-types/force.md)
- **세부 정보**
  - 사거리: 18 m (60 ft)
  - 지속 시간: 10턴

## 상위 레벨에서

[상위 시전](../../core-rules/upcasting.md): 2레벨보다 주문 슬롯 레벨이 2 높아질 때마다 무기는 [생명력](../../core-rules/hit-points.md) 8을 얻고 1d8 [역장](../../core-rules/damage-types/force.md) 피해를 추가로 준다.

## 기술 정보

UID

`Target_SpiritualWeapon`

주문 플래그

CannotTargetCharacter, CannotTargetItems, [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsLinkedSpellContainer](https://bg3.wiki/wiki/IsLinkedSpellContainer_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 변형

- [영체 무기: 대형 도끼](https://bg3.wiki/wiki/Spiritual_Weapon:_Greataxe)
- [영체 무기: 대검](https://bg3.wiki/wiki/Spiritual_Weapon:_Greatsword)
- [영체 무기: 미늘창](https://bg3.wiki/wiki/Spiritual_Weapon:_Halberd)
- [영체 무기: 대형 망치](https://bg3.wiki/wiki/Spiritual_Weapon:_Maul)
- [영체 무기: 창](https://bg3.wiki/wiki/Spiritual_Weapon:_Spear)
- [영체 무기: 삼지창](https://bg3.wiki/wiki/Spiritual_Weapon:_Trident)

## 습득 방법

클래스:

- 클래스 레벨 3: [클레릭](../../classes/cleric.md), [전쟁 권역](../../classes/subclasses/war-domain.md) (권역 주문)
- 클래스 레벨 5: [왕관의 맹세](../../classes/subclasses/oath-of-the-crown.md) (맹세 주문)
- 클래스 레벨 6: [전승 학파](../../classes/subclasses/college-of-lore.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)
- 클래스 레벨 10: [바드](../../classes/bard.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)

아이템으로 부여:

- [세탄](../../equipment/weapons/sethan.md)
- [하퍼 신성타격자](../../equipment/weapons/harper-sacredstriker.md)

## 비고

- 소환된 무기는 우선권을 따로 굴리며(+0 보너스), 소환자의 턴이 아니라 자기 턴에 행동한다.
- 이 무기는 [에테르체](https://bg3.wiki/wiki/Ethereal)이며, [정신](../../core-rules/damage-types/psychic.md) 및 [독](../../core-rules/damage-types/poison.md) 피해에 [면역](../../core-rules/damage.md)이고 그 밖의 모든 피해 유형에 [저항](../../core-rules/damage.md)을 가진다.
- 영체 무기는 각각 10턴 동안 지속되며, 한 번에 하나의 영체 무기만 소환해 둘 수 있다.
- 시전자의 [주문 시전 수정치](../spells.md)는 소환된 영체 무기의 피해와 명중 굴림 양쪽에 더해진다.
  - 시전자가 [멀티클래스](../../classes/classes.md)라면 가장 나중에 얻은 시전자 클래스의 주문 시전 수정치가 쓰인다.
- 시전자의 [숙련 보너스](../../core-rules/proficiency.md)도 소환된 무기의 [명중 굴림](../../core-rules/attacks.md)에 더해진다.
- 반면 소환된 무기의 [무기 행동 난이도](../../core-rules/dice-rolls.md)(예를 들어 [영체 무기: 창](https://bg3.wiki/wiki/Spiritual_Weapon:_Spear)이 [관통 타격](../../features/actions/piercing-strike.md)으로 [벌어진 상처](../../conditions/gaping-wounds.md)를 입힐 때 쓰인다)는 12로 고정되어 있으며 시전자의 주문 시전 수정치의 혜택을 받지 않는다.
- **영체 무기**의 대형 도끼, 대검, 미늘창 변형은 기능이 같으며 모두 [찢기](../../features/actions/lacerate.md)를 가진다. 창과 삼지창 변형은 기능이 같으며 둘 다 [관통 타격](../../features/actions/piercing-strike.md)을 가진다. 대형 망치 변형은 [뇌진탕 내려치기](../../features/actions/concussive-smash.md)를 가진다.
- 영체 무기는 기회 공격을 할 수 없다.
- 영체 무기는 문을 열고 닫을 수 있다.
- 영체 무기의 영창은 **Ex Textura**로, 라틴어로 *"위브로부터"*라는 뜻이다.

- 원하는 상태:
  - [벌어진 상처](../../conditions/gaping-wounds.md) → 삼지창, 창
  - [출혈](../../conditions/bleeding.md) → 대형 도끼, 대검, 미늘창
  - [멍해짐](../../conditions/dazed.md) → 대형 망치
