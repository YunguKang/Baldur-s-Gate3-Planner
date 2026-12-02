---
id: hex
title_en: Hex
title_ko: 주술
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-1
source_url: https://bg3.wiki/wiki/Hex
source_revision: 383189
source_lastmod: '2026-11-28T13:22:03Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Enchantment spells
- Bonus actions
- Sources of Necrotic damage
- Bugs
- Recastable spells
uids:
- Target_Hex
properties:
  Cost: Bonus Action + Level 1 Spell Slot
  'Damage: 1~6': 1d6 Necrotic (Per attack from caster)
  Details:
  - 'Range: 18 m (60 ft)'
  - Concentration
---

# 주술 (Hex)

**주술**은 [1레벨 환혹술 주문](../spells.md)이다. 주문시전자가 크리처를 저주해 추가 사령 피해를 준다. 이 저주는 선택한 능력 판정에 불리점도 부여한다.

## 설명

자신의 공격이 대상에게 추가로 1d6 [사령](../../core-rules/damage-types/necrotic.md) 피해를 주게 하고, 자신이 선택한 [능력치](../../core-rules/abilities.md)에 [불리점](../../core-rules/advantage.md)을 부여한다.

주문이 끝나기 전에 대상이 죽으면 [주문 슬롯](../spells.md)을 소모하지 않고 새로운 크리처에게 [주술 재적용](https://bg3.wiki/wiki/Reapply_Hex)을 할 수 있다.

## 속성

- **비용**: [추가 행동](../../core-rules/resources.md) + [1레벨 주문 슬롯](../spells.md)
- **피해: 1~6**: 1d6 [사령](../../core-rules/damage-types/necrotic.md) (시전자의 공격마다)
- **세부 정보**
  - 사거리: 18 m (60 ft)
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이점은 없다.

## 기술 정보

UID

`Target_Hex`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsLinkedSpellContainer](https://bg3.wiki/wiki/IsLinkedSpellContainer_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 변형

- [주술 (근력)](https://bg3.wiki/wiki/Hex_(Strength))
- [주술 (민첩)](https://bg3.wiki/wiki/Hex_(Dexterity))
- [주술 (건강)](https://bg3.wiki/wiki/Hex_(Constitution))
- [주술 (지능)](https://bg3.wiki/wiki/Hex_(Intelligence))
- [주술 (지혜)](https://bg3.wiki/wiki/Hex_(Wisdom))
- [주술 (매력)](https://bg3.wiki/wiki/Hex_(Charisma))

## 상태: 주술 재적용

**[주술 재적용](https://bg3.wiki/wiki/Reapply_Hex_(condition))**

- 새 [주문 슬롯](../spells.md)을 소모하지 않고 주술을 시전할 수 있다.

## 습득 방법

클래스:

- 클래스 레벨 1: [워락](../../classes/warlock.md)
- 클래스 레벨 6: [전승 학파](../../classes/subclasses/college-of-lore.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)
- 클래스 레벨 10: [바드](../../classes/bard.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)

재주로 부여: [마법 입문자: 워락](../../features/passive/magic-initiate-warlock.md)

## 비고

- "자신이 선택한 능력치에 불리점"은 선택한 능력치의 [*판정*](../../core-rules/dice-rolls.md)에만 적용되며, 그 [능력치](../../core-rules/abilities.md)를 쓰는 *모든 굴림*에 적용되는 것은 아니다. 대상은 [내성 굴림](../../core-rules/saving-throws.md)과 [명중 굴림](../../core-rules/attacks.md)을 여전히 정상적으로 굴린다.
- 주문의 지속 시간이 끝나기 전에 대상이 죽거나 의식 불명이 되면 [주술 재적용](https://bg3.wiki/wiki/Reapply_Hex)을 얻는다. 이 상태인 동안 시전자의 머리 위에 빛나는 깨진 수정이 나타난다.
- 주술 피해는 [명중 굴림](../../core-rules/attacks.md)이 여러 번 성공하면 그때마다 적용될 수 있다. *단, 주술을 시전한 워락 본인이 한 공격이어야 한다*. 예시 상황:
  - 워락이 근접 또는 원거리 무기 공격으로 대상을 명중시킨다: 추가 1d6 [사령](../../core-rules/damage-types/necrotic.md).
  - 1레벨 워락이 [섬뜩한 파동](../level-0/eldritch-blast.md)을 시전해 대상을 명중시킨다: 추가 1d6 [사령](../../core-rules/damage-types/necrotic.md).
  - 5레벨 워락이 [섬뜩한 파동](../level-0/eldritch-blast.md)을 시전해 광선 *두 발 모두*를 대상에게 명중시킨다: 두 번 명중했으므로 추가 2d6 [사령](../../core-rules/damage-types/necrotic.md).
  - 3레벨 워락이 [작열 광선](../level-2/scorching-ray.md)을 시전해 광선 *세 발 모두*를 대상에게 명중시킨다: 세 번 명중했으므로 추가 3d6 [사령](../../core-rules/damage-types/necrotic.md).
  - 5레벨 워락이 [작열 광선](../level-2/scorching-ray.md)을 시전해 광선 *네 발 모두*를 대상에게 명중시킨다: 네 번 명중했으므로 추가 4d6 [사령](../../core-rules/damage-types/necrotic.md).
- 주술은 [명중 굴림](../../core-rules/attacks.md)에 성공해 대상을 명중시켰을 때만 발동하며, 다른 피해 원천으로는 발동하지 않는다. 예시 상황:
  - 워락이 [마법 화살](magic-missile.md)(명중 굴림이 필요 없다)을 시전한다: 주술의 추가 피해 없음.
  - 워락이 [화염구](../level-3/fireball.md)(명중 굴림이 아니라 [내성 굴림](../../core-rules/saving-throws.md)이 필요하다)를 시전한다: 주술의 추가 피해 없음.
- 테이블탑 버전과 달리 이 주문은 시전자의 집중이 깨질 때까지 지속된다.
- 주술에는 두 가지 영창이 있다. **Te Exsecro**는 라틴어로 *"너를 저주한다"*, **Maledictus**는 라틴어로 *"험담하다 / 욕하다"*라는 뜻이다.

## 버그

- 주술이 걸린 크리처가 시전자에게 치명타를 명중시키고, 그 치명타가 "명중 시 / 피해 시" 능력을 발동시켜 주술에 걸린 크리처에게 피해를 주면, 주술의 피해가 일반 피해와 함께 두 배가 된다.
  - 예를 들어 고블린 워락이 자신에게 [아가시스의 갑옷](armour-of-agathys.md)을 시전한 뒤 레이젤에게 주술을 시전한다. 그 뒤 레이젤이 고블린 워락에게 치명타를 명중시키고, 그 과정에서 **아가시스의 갑옷**으로 5 [냉기](../../core-rules/damage-types/cold.md) 피해를 받는다. 이것이 **주술**을 발동시켜 레이젤에게 추가 1d6 [사령](../../core-rules/damage-types/necrotic.md) 피해를 주는데, 이 피해가 치명타 때문에 (잘못) 두 배가 되어 2d6 [사령](../../core-rules/damage-types/necrotic.md)이 된다.
