---
id: recast-sunbeam
title_en: Recast Sunbeam
title_ko: 태양 광선 재시전
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-6
source_url: https://bg3.wiki/wiki/Recast_Sunbeam
source_revision: 446298
source_lastmod: '2026-11-28T13:26:51Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 6 Spells
- Evocation spells
- Constitution saving throws
- Actions
- Sources of Radiant damage
uids:
- Zone_Sunbeam_Recreate
properties:
  Cost: Action
  'Damage: 6~48': 6d8 Radiant
  Details:
  - 'CON Save (On Save: Targets still take half damage.)'
  - 'Range: Self'
  - 'AoE: 18 m (60 ft) Line'
---

# 태양 광선 재시전 (Recast Sunbeam)

**태양 광선 재시전**은 [6레벨 방출술 주문](../spells.md)이다. 주문시전자가 빛줄기를 쏘아 경로에 있는 모든 것을 실명시키고 광휘 피해를 줄 수 있게 해 준다. 이후 턴에는 주문 슬롯을 소모하지 않고 다시 시전할 수 있다.

## 설명

[주문 슬롯](../spells.md)을 소모하지 않고, 경로에 있는 모든 크리처를 태우고 [실명](../../conditions/blinded.md)시키는 빛줄기를 다시 불러냅니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **피해: 6~48**: 6d8 [광휘](../../core-rules/damage-types/radiant.md)
- **세부 정보**
  - [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) (내성 성공 시: 대상은 여전히 절반의 피해를 받는다.)
  - 사거리: 자신
  - 효과 범위: 18 m (60 ft) 직선

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이점은 없다.

## 기술 정보

UID

`Zone_Sunbeam_Recreate`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [Temporary](https://bg3.wiki/wiki/Temporary_(spell_flag))

## 상태: 실명 (태양 광선)

**[실명](https://bg3.wiki/wiki/Blinded_(Sunbeam))**

지속 시간: 10턴

[건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md))

- [명중 굴림](../../core-rules/attacks.md)에 [불리점](../../core-rules/advantage.md)을 받는다. 공격과 주문의 사거리가 3 m (10 ft)로 줄어든다.
- 실명 상태인 크리처에 대한 명중 굴림은 [이점](../../core-rules/advantage.md)을 얻는다.

## 습득 방법

주문으로 부여:

- [태양 광선](sunbeam.md)
