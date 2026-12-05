---
id: fire-shield
title_en: Fire Shield
title_ko: '화염 방패'
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-4
source_url: https://bg3.wiki/wiki/Fire_Shield
source_revision: 380465
source_lastmod: '2026-11-28T13:23:56Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 4 Spells
- Evocation spells
- Spells that can be transcribed
- Actions
- Bugs
- Sources of Fire damage
- Sources of Cold damage
uids:
- Shout_FireShield
properties:
  Cost: Action + Level 4 Spell Slot
  Details: 'Range: Self'
---

# 화염 방패 (Fire Shield)

**화염 방패**는 [4레벨 방출술 주문](../spells.md)이다. 빛나는 에너지로 주문시전자를 보호한다.

## 설명

몸을 불꽃으로 감싸 3 m (10 ft) 반경에 빛을 밝히고, [화염](../../core-rules/damage-types/fire.md) 또는 [냉기](../../core-rules/damage-types/cold.md) 피해에 [저항](../../core-rules/resistances.md)을 얻으며, 근접 공격에 반격합니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [4레벨 주문 슬롯](../spells.md)
- **세부 정보**: 사거리: 자신

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 효과는 없다.

## 기술 정보

UID

`Shout_FireShield`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsLinkedSpellContainer](https://bg3.wiki/wiki/IsLinkedSpellContainer_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), Wildshape

## 변형

- [화염 방패: 온기](fire-shield-warm.md)
- [화염 방패: 오한](https://bg3.wiki/wiki/Fire_Shield:_Chill)

## 습득 방법

클래스:

- 클래스 레벨 7: [위저드](../../classes/wizard.md), [악마](../../classes/subclasses/the-fiend.md)
- 클래스 레벨 10: [바드](../../classes/bard.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)

아이템으로 부여:

- [원수의 문장 판금 갑옷](../../equipment/armour/emblazoned-plate-of-the-marshal.md) (재충전: [긴 휴식](../../core-rules/resting.md))

그 밖의 습득 방법:

- [4레벨 주문 슬롯](../spells.md)이 있는 [위저드](../../classes/wizard.md)는 [화염 방패 두루마리](https://bg3.wiki/wiki/Scroll_of_Fire_Shield)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있다.

## 비고

- 캐릭터는 이 주문의 두 변형을 동시에 활성화할 수 없다.

## 버그

- 설명과 달리, [화염 방패: 온기](https://bg3.wiki/wiki/Fire_Shield:_Warm_(condition))와 [화염 방패: 오한](https://bg3.wiki/wiki/Fire_Shield:_Chill_(condition)) 모두 영향을 받은 크리처에게 게임플레이상의 빛 효과를 적용하지 않는다.
