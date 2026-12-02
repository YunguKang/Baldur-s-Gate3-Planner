---
id: harm
title_en: Harm
title_ko: 위해
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-6
source_url: https://bg3.wiki/wiki/Harm
source_revision: 446934
source_lastmod: '2026-11-28T13:24:19Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells that last until long rest
- Spells
- Level 6 Spells
- Necromancy spells
- Constitution saving throws
- Actions
- Sources of Necrotic damage
- Bugs
uids:
- Target_Harm
properties:
  Cost: Action + Level 6 Spell Slot
  'Damage: 14~84': 14d6 Necrotic
  Details:
  - 'CON Save (On Save: Target still takes half damage, but its maximum hit points are not reduced. [ See: Bugs ])'
  - 'Range: 18 m (60 ft)'
---

# 위해 (Harm)

**위해**는 [6레벨 사령술 주문](../spells.md)이다. 주문시전자가 적을 크게 쇠약하게 만들 수 있게 해 준다.

## 설명

대상의 최대 [생명력](../../core-rules/hit-points.md)을 감소시킵니다. 단, 1 미만으로는 내려가지 않습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [6레벨 주문 슬롯](../spells.md)
- **피해: 14~84**: 14d6 [사령](../../core-rules/damage-types/necrotic.md)
- **세부 정보**
  - [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) (내성 성공 시: 대상은 여전히 절반의 피해를 받지만 최대 생명력은 감소하지 않는다.*[참고: 버그]*)
  - 사거리: 18 m (60 ft)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이점은 없다.

## 기술 정보

UID

`Target_Harm`

주문 플래그

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 위해

**[위해](../../conditions/harm-condition.md)**

지속 시간: [긴 휴식](../../core-rules/resting.md) 전까지

[건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md))

- 영향을 받은 개체의 최대 [생명력](../../core-rules/hit-points.md)이 위해 주문으로 입은 피해만큼 감소했다.

## 습득 방법

클래스:

- 클래스 레벨 11: [클레릭](../../classes/cleric.md)

## 버그

- 내성 굴림에 실패하면 위해는 대상의 최대 생명력을 14d6만큼 줄이지만 실제로 [사령](../../core-rules/damage-types/necrotic.md) 피해를 주지는 않는다. 따라서 피해 라이더나 피해 원천이 필요한 다른 효과를 발동시키지 않는다. 또한 (최대 생명력 감소를 통한) 실질 피해는 대상이 이미 잃은 생명력만큼 줄어들며, 아예 없어질 수도 있다. 대상의 최대 생명력은 1 미만으로 줄일 수 없다. 최대 생명력이 1뿐인 대상이 내성 굴림에 실패하면 주문은 아무 효과가 없다.
  - 내성 굴림에 성공하면 위해는 예상대로 14d6 / 2 [사령](../../core-rules/damage-types/necrotic.md) 피해를 준다. 이 피해로 대상의 생명력이 1 미만이 될 경우, 대상은 생명력 1인 채로 [의식 불명](https://bg3.wiki/wiki/Knocked_Out_(Temporary))이 되며, 이로 인해 전투가 끝날 수도 있다.
- [질병](../../conditions/technical/diseased-status-group.md)에 면역인 크리처는 내성 굴림에 실패하면 피해를 받지 않지만, 성공하면 여전히 절반의 피해를 받는다.
