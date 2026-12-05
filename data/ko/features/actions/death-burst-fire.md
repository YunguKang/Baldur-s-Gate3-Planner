---
id: death-burst-fire
title_en: Death Burst (Fire)
title_ko: 죽음의 폭발 (화염)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Death_Burst_(Fire)
source_revision: 417597
source_lastmod: '2026-11-28T13:27:46Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Sources of Fire damage
uids:
- Projectile_DeathBurst_MagmaMephit
properties:
  Details:
  - 'DEX Save (DC 11) (On Save: Targets still take half damage.)'
  - 'Range: Self'
  - 'AoE: 2 m (7 ft) Radius'
  - 'Creates Area: Fire'
---

# 죽음의 폭발 (화염) (Death Burst (Fire))

> 이 문서는 마그마 메핏의 죽음의 폭발 중 폭발 행동 부분을 다룬다. 이에 대응하는 지속 효과 특성은 [죽음의 폭발: 화염](../passive/death-burst-fire.md) 문서를 참고. 죽음의 폭발의 다른 변형은 [죽음의 폭발](../passive/death-burst.md) 문서를 참고.

**죽음의 폭발**은 [마그마 메핏](../../creatures/magma-mephit.md)이 죽을 때 사용하는 클래스 행동이다. 마그마 메핏이 폭발하여 주변 크리처에게 2d6 [화염](../../core-rules/damage-types/fire.md) 피해를 주고 바닥에 불을 붙인다.

## 설명

불길을 터뜨리며 폭발합니다.

## 속성

피해: 2~122d6 [화염](../../core-rules/damage-types/fire.md)

- **세부 정보**
  - [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) ([난이도](../../core-rules/dice-rolls.md) 11) (내성 성공 시: 대상은 그래도 절반의 피해를 받는다.)
  - 사거리: 자신
  - 효과 범위: 2 m (7 ft) 반경
  - 범위 생성: 화염

## 기술 정보

UID

`Projectile_DeathBurst_MagmaMephit`

주문 플래그

[CanAreaDamageEvade](../../spells/technical/canareadamageevade-spell-flag.md), [IsTrap](../../spells/technical/istrap-spell-flag.md)

## 범위: 화염

**[화염](../../core-rules/surfaces/fire-surface.md)**효과 범위: 3 m (10 ft) 반경 턴마다 1d4 [화염](../../core-rules/damage-types/fire.md) 피해를 준다. 유형: [지면 효과](../../core-rules/areas.md) 상태: 연소 **[연소](../../conditions/burning.md)**지속 시간: 1턴 • 턴마다 1d4 [화염](../../core-rules/damage-types/fire.md) 피해를 받는다.

## 습득 방법

사용하는 크리처: [마그마 메핏](../../creatures/magma-mephit.md)

## 비고

- 대응하는 [죽음의 폭발 (냉기)](death-burst-cold.md)나 [죽음의 폭발 (진흙)](death-burst-mud.md)과 달리, 이 버전의 죽음의 폭발은 수동으로 발동해 두 배의 피해를 줄 수 없다.
