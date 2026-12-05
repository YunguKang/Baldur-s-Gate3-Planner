---
id: grave-shot
title_en: Grave Shot
title_ko: 무덤의 사격
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Grave_Shot
source_revision: 402414
source_lastmod: '2026-11-28T13:27:42Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Ranged weapon attacks
- Actions
- Sources of Necrotic damage
uids:
- Projectile_LOW_Houndmaster_GraveShot
- Projectile_LOW_Houndmaster_GraveShot_1
- Projectile_LOW_Houndmaster_GraveShot_2
- Projectile_LOW_Houndmaster_GraveShot_3
- Projectile_LOW_Houndmaster_GraveShot_4
- Projectile_LOW_Houndmaster_GraveShot_5
- Projectile_LOW_Houndmaster_GraveShot_6
properties:
  Cost: Action
  'Damage: 6~15': 1d10 + 5 Necrotic
  Details:
  - Ranged Weapon Attack Roll
  - 'Range: 18 m (60 ft)'
---

# 무덤의 사격 (Grave Shot)

**무덤의 사격**은 [사냥개 조련사 폴](https://bg3.wiki/wiki/Houndmaster_Pol)이 쓰는 고유 무기 행동이다. 사령 피해를 주는 볼트를 발사하며, [포식자의 정수](../../conditions/predator-essence.md)를 최대 6개까지 소모해 크게 강화할 수 있다.

## 설명

사령 에너지의 볼트를 쏩니다. [포식자의 정수](../../conditions/predator-essence.md)를 소모해 사격을 강화할 수 있습니다.

포식자의 정수 하나마다 4d10 [사령](../../core-rules/damage-types/necrotic.md) 피해가 더해지고 4d10 [생명력](../../core-rules/hit-points.md)을 회복합니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **피해: 6~15**: 1d10 + 5 [사령](../../core-rules/damage-types/necrotic.md)
- **세부 정보**
  - 원거리 무기 [명중 굴림](../../core-rules/attacks.md)
  - 사거리: 18 m (60 ft)

## 상위 레벨에서

- [포식자의 정수: 1](../../conditions/predator-essence.md)이면 공격이 5d10 + 5 [사령](../../core-rules/damage-types/necrotic.md) 피해를 주고 4d10 [생명력](../../core-rules/hit-points.md)을 회복한다.
- [포식자의 정수: 2](../../conditions/predator-essence.md)이면 공격이 9d10 + 5 [사령](../../core-rules/damage-types/necrotic.md) 피해를 주고 8d10 [생명력](../../core-rules/hit-points.md)을 회복한다.
- [포식자의 정수: 3](../../conditions/predator-essence.md)이면 공격이 13d10 + 5 [사령](../../core-rules/damage-types/necrotic.md) 피해를 주고 12d10 [생명력](../../core-rules/hit-points.md)을 회복한다.
- [포식자의 정수: 4](../../conditions/predator-essence.md)이면 공격이 17d10 + 5 [사령](../../core-rules/damage-types/necrotic.md) 피해를 주고 16d10 [생명력](../../core-rules/hit-points.md)을 회복한다.
- [포식자의 정수: 5](../../conditions/predator-essence.md)이면 공격이 21d10 + 5 [사령](../../core-rules/damage-types/necrotic.md) 피해를 주고 20d10 [생명력](../../core-rules/hit-points.md)을 회복한다.
- [포식자의 정수: 6](../../conditions/predator-essence.md)이면 공격이 25d10 + 5 [사령](../../core-rules/damage-types/necrotic.md) 피해를 주고 24d10 [생명력](../../core-rules/hit-points.md)을 회복한다.

## 기술 정보

UID

`Projectile_LOW_Houndmaster_GraveShot`

포식자의 정수가 없는 기본 버전

`Projectile_LOW_Houndmaster_GraveShot_1`

정수 1개로 해금되는 버전

`Projectile_LOW_Houndmaster_GraveShot_2`

정수 2개로 해금되는 버전

`Projectile_LOW_Houndmaster_GraveShot_3`

정수 3개로 해금되는 버전

`Projectile_LOW_Houndmaster_GraveShot_4`

정수 4개로 해금되는 버전

`Projectile_LOW_Houndmaster_GraveShot_5`

정수 5개로 해금되는 버전

`Projectile_LOW_Houndmaster_GraveShot_6`

정수 6개로 해금되는 버전

주문 플래그

DisplayInItemTooltip, [HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## 습득 방법

사용하는 크리처: [사냥개 조련사 폴](https://bg3.wiki/wiki/Houndmaster_Pol)

## 비고

- 이 공격은 사용할 때 모아 둔 정수를 모두 소모한다.
- 이 공격은 막대한 피해를 줄 수 있지만, 사냥개 조련사 폴이 [포식자의 정수](../../conditions/predator-essence.md)를 많이 모으기는 어려울 것이다. 포식자의 정수를 얻는 과정은 다음과 같다:
  - 폴이 대상에게 [사냥개 조련사의 표식](houndmasters-mark.md)을 시전한다.
  - 폴의 사냥개([고르디스](../../creatures/gordis.md), [로키](../../creatures/rocky.md), [지나](../../creatures/zina.md)) 중 하나가 표식이 찍힌 크리처에게 공격을 명중시켜 [먹잇감의 정수](../../conditions/prey-essence.md)를 얻는다.
  - 사냥개가 폴에게 달려 돌아와 [좋은 선물 받아라!](have-nice-gift.md)를 사용해 먹잇감의 정수를 폴의 포식자의 정수 중첩으로 바꾼다.
