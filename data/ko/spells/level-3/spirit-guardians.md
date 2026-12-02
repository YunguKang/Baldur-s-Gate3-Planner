---
id: spirit-guardians
title_en: Spirit Guardians
title_ko: 영혼 수호자
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-3
source_url: https://bg3.wiki/wiki/Spirit_Guardians
source_revision: 423468
source_lastmod: '2026-11-28T13:23:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Conjuration spells
- Spells that gain benefits at higher levels
- Wisdom saving throws
- Actions
- Bugs
- Sources of Radiant damage
- Sources of Necrotic damage
uids:
- Shout_SpiritGuardians
properties:
  Cost: Action + Level 3 Spell Slot
  Details:
  - 'WIS Save (On Save: Targets still take half damage.)'
  - 'Range: Self'
  - 'AoE: 3 m (10 ft) Radius'
  - Concentration
---

# 영혼 수호자 (Spirit Guardians)

> 이 문서는 주문을 다룬다. 다른 뜻에 대해서는 [영혼 수호자 (동음이의)](https://bg3.wiki/wiki/Spirit_Guardians_(disambiguation))를 참조.

**영혼 수호자**는 [3레벨 소환술 주문](../spells.md)이다. 주문시전자가 영혼들을 불러내 주변 대상에게 피해를 주고 [이동](../../core-rules/resources.md)을 늦출 수 있게 해 준다.

## 설명

영혼들을 불러내 자신을 지킵니다.

주변의 적은 턴마다 3d8 [광휘](../../core-rules/damage-types/radiant.md) 또는 3d8 [사령](../../core-rules/damage-types/necrotic.md) 피해를 받고, [이동 속도](../../core-rules/resources.md)가 절반이 됩니다.

시전자는 이 주문에 [집중](../../core-rules/concentration.md)하는 동안 [투명](../../conditions/invisible.md) 상태가 될 수 없습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [3레벨 주문 슬롯](../spells.md)
- **세부 정보**
  - [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) (내성 성공 시: 대상은 여전히 절반의 피해를 받는다.)
  - 사거리: 자신
  - 효과 범위: 3 m (10 ft) 반경
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

4레벨 이상의 주문 슬롯으로 시전하면 3레벨을 넘는 주문 슬롯 레벨마다 피해가 1d8 [광휘](../../core-rules/damage-types/radiant.md) 또는 1d8 [사령](../../core-rules/damage-types/necrotic.md)만큼 증가한다.

## 기술 정보

UID

`Shout_SpiritGuardians`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsLinkedSpellContainer](https://bg3.wiki/wiki/IsLinkedSpellContainer_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 변형

- [영혼 수호자 (광휘)](https://bg3.wiki/wiki/Spirit_Guardians_(Radiant))
- [영혼 수호자 (사령)](https://bg3.wiki/wiki/Spirit_Guardians_(Necrotic))

## 습득 방법

클래스:

- 클래스 레벨 5: [클레릭](../../classes/cleric.md), [전쟁 권역](../../classes/subclasses/war-domain.md) (권역 주문)
- 클래스 레벨 6: [전승 학파](../../classes/subclasses/college-of-lore.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)
- 클래스 레벨 9: [왕관의 맹세](../../classes/subclasses/oath-of-the-crown.md) (맹세 주문)
- 클래스 레벨 10: [바드](../../classes/bard.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)

## 비고

- 이 주문에 집중하고 있는 시전자에게 [성역](../level-1/sanctuary.md)이 적용되면 영혼 수호자는 즉시 끝난다.
- 대부분의 주문과 달리, 영혼 수호자는 의식 불명 상태인 적에게 피해를 주지 않는다(따라서 죽이지도 않는다).
- 영혼 수호자의 주문 영창은 **Ira Et Dolor**로, 라틴어로 *"분노와 고통"*이라는 뜻이다.

## 버그

- 주문 슬롯 레벨 4로 상위 시전하면, 사령 피해 변형의 설명 상태 툴팁이 광휘 피해 변형으로 잘못 연결되고, 그 반대도 마찬가지다.
- 주문 슬롯 레벨 5 또는 6으로 상위 시전하면, 사령 피해 변형과 광휘 피해 변형의 설명 상태 툴팁이 모두 주문 슬롯 레벨 3 변형으로 잘못 연결된다.
