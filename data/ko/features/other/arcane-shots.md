---
id: arcane-shots
title_en: Arcane Shots
title_ko: 비전 사격
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/other
source_url: https://bg3.wiki/wiki/Arcane_Shots
source_revision: 401970
source_lastmod: '2026-11-23T05:26:14Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class features
---

# 비전 사격 (Arcane Shots)

비전 사격은 [비전 궁수](../../classes/subclasses/arcane-archer.md) 하위 클래스가 3레벨부터 사용할 수 있는 클래스 행동 모음이다. [비전 화살](arcane-arrow.md)을 사용해 원거리 공격에 추가 효과를 더하는 강력한 공격이다. [짧은 휴식](../../core-rules/resting.md)으로 회복되고 사용 횟수가 많아, 다른 많은 주문이나 클래스 능력보다 훨씬 자주 사용할 수 있다.

### 내성 난이도

- 비전 사격에 내성 난이도가 필요한 경우, 난이도는 8 + 숙련 수정치 + 지능 수정치와 같다

## 비전 사격 목록

| 이름 | 효과 범위 | 굴림 | 피해 | 상태 |
|---|---|---|---|---|
| [비전 사격: 추방의 화살](../actions/arcane-shot-banishing-arrow.md) | - | 원거리 무기 [명중 굴림](../../core-rules/attacks.md)[매력](../../core-rules/abilities/charisma.md) [내성 굴림](../../core-rules/saving-throws.md) | 일반 무기 피해 | [추방](../../conditions/banished.md) |
| [비전 사격: 현혹의 화살](../actions/arcane-shot-beguiling-arrow.md) | - | 원거리 무기 [명중 굴림](../../core-rules/attacks.md)[지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) | 일반 무기 피해+ 2d6 [정신](../../core-rules/damage-types/psychic.md) | [매혹](../../conditions/charmed.md) |
| [비전 사격: 폭발의 화살](../actions/arcane-shot-bursting-arrow.md) | 5 m (17 ft) (반경) | 원거리 무기 [명중 굴림](../../core-rules/attacks.md) | 일반 무기 피해+ 2d6 [역장](../../core-rules/damage-types/force.md) | - |
| [비전 사격: 약화의 화살](../actions/arcane-shot-enfeebling-arrow.md) | - | 원거리 무기 [명중 굴림](../../core-rules/attacks.md)[건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) | 일반 무기 피해+ 2d6 [사령](../../core-rules/damage-types/necrotic.md) | [허약](../../conditions/feeble.md) |
| [비전 사격: 붙잡는 화살](../actions/arcane-shot-grasping-arrow.md) | - | 원거리 무기 [명중 굴림](../../core-rules/attacks.md)[근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md) | 일반 무기 피해+ 2d6 [독](../../core-rules/damage-types/poison.md)+ 2d6 [참격](../../core-rules/damage-types/slashing.md) (이동 시 턴마다) | [붙잡는 화살: 얽힘](../../conditions/grasping-arrow-entangled.md) |
| [비전 사격: 관통의 화살](../actions/arcane-shot-piercing-arrow.md) | 10 m (33 ft) (직선) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 일반 무기 피해+ 1d6 [무기](../../equipment/weapons/weapons.md) | - |
| [비전 사격: 추적의 화살](../actions/arcane-shot-seeking-arrow.md) | - | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 일반 무기 피해+ 1d6 [역장](../../core-rules/damage-types/force.md) | [요정불](../../conditions/faerie-fire-condition.md) |
| [비전 사격: 그림자 화살](../actions/arcane-shot-shadow-arrow.md) | - | 원거리 무기 [명중 굴림](../../core-rules/attacks.md)[지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) | 일반 무기 피해+ 2d6 [정신](../../core-rules/damage-types/psychic.md) | [실명](../../conditions/blinded.md) |

## 버그

- 관통의 화살과 추적의 화살은 명중 굴림이 없기 때문에 다른 비전 사격과는 다르게 [피해 라이더](../../core-rules/damage-mechanics.md)와 상호작용한다. 그 결과 [타이탄 시위 활](../../equipment/weapons/titanstring-bow.md)과 [명사수: 전력](../passive/sharpshooter-all-in.md)의 추가 피해는 툴팁 표시와 달리 적용되지 않는다. 다만 [담근 무기](../actions/dip.md)나 [번개 충전](../../conditions/lightning-charges.md)과 비슷하게 작동하는 다른 피해 라이더는 이 화살들에도 추가 피해가 적용된다.
- `DamageBonus` 함수가 잘못 사용되어, 비전 사격이 적을 맞혔을 때 주는 추가 피해는 [치명타](../../core-rules/critical-hit.md) 시 두 배가 되지 않는다.
