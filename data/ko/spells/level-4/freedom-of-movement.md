---
id: freedom-of-movement
title_en: Freedom of Movement
title_ko: 이동의 자유
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-4
source_url: https://bg3.wiki/wiki/Freedom_of_Movement
source_revision: 379132
source_lastmod: '2026-11-28T13:23:56Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells that last until long rest
- Spells
- Level 4 Spells
- Abjuration spells
- Actions
- Bugs
uids:
- Target_FreedomOfMovement
properties:
  Cost: Action + Level 4 Spell Slot
  Details: 'Melee: 1.5 m (5 ft)'
---

# 이동의 자유 (Freedom of Movement)

**이동의 자유**는 [4레벨 방호술 주문](../spells.md)이다. 주문시전자가 아군에게 일부 감속 효과를 피하는 능력을 부여할 수 있게 해 준다.

## 설명

아군을 모든 [기절](../../conditions/stunned.md)에서 깨웁니다. [험지](../../conditions/difficult-terrain.md)가 대상을 느리게 할 수 없고, 대상은 마법으로 [마비](../../conditions/paralysed.md)되거나 [포박](../../conditions/restrained.md)되지 않습니다.

대상이 비마법적인 수단으로 포박되어 있으면 [이동](../../core-rules/resources.md) 1.5 m (5 ft)를 써서 풀려날 수 있습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [4레벨 주문 슬롯](../spells.md)
- **세부 정보**: 근접: 1.5 m (5 ft)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 효과는 없다.

## 기술 정보

UID

`Target_FreedomOfMovement`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 이동의 자유

**[이동의 자유](../../conditions/freedom-of-movement-condition.md)**

지속 시간: [긴 휴식](../../core-rules/resting.md) 전까지

- 영향을 받은 크리처의 [이동 속도](../../core-rules/resources.md)는 [험지](../../conditions/technical/difficult-terrain-status-group.md), 주문, 마법 효과로 줄어들지 않는다.
- 영향을 받은 크리처는 [마비](../../conditions/technical/paralyzed-status-group.md)나 [포박](../../conditions/technical/restrained-status-group.md) 상태가 되지 않는다.

## 습득 방법

클래스:

- 클래스 레벨 7: [바드](../../classes/bard.md), [클레릭](../../classes/cleric.md), [드루이드](../../classes/druid.md), [전쟁 권역](../../classes/subclasses/war-domain.md) (권역 주문), [폭풍 권역](../../classes/subclasses/tempest-domain.md) (권역 주문), [땅의 회합](../../classes/subclasses/circle-of-the-land.md) (해안 또는 초원)

## 비고

- 이동의 자유는 [험지](../../conditions/difficult-terrain.md)의 추가 이동 비용만 무시한다. 지형의 부수적인 효과([얼음](../../core-rules/surfaces/ice.md) 지면 효과에서 [넘어짐](../../conditions/prone.md) 상태가 되거나 [전기가 흐르는 물](../../core-rules/surfaces/electrified-water.md) 지면 효과에서 [번개](../../core-rules/damage-types/lightning.md) 피해를 받는 것 등)는 이동의 자유가 걸린 파티원에게도 여전히 영향을 줄 수 있다.
- 이동의 자유를 권역/회합 주문으로 가지고 있지 않은 [클레릭](../../classes/cleric.md)이나 [드루이드](../../classes/druid.md)가 시전했다면, 이 주문은 계속 [준비된](../spells.md) 상태여야 한다. 시전자의 준비된 주문 목록에서 이 주문을 빼면 시전자가 이 주문을 걸어 준 모든 파티원에게서 강화 효과가 사라진다.

## 버그

- 설명과 달리 [마비](../../conditions/paralysed.md)나 [포박](../../conditions/restrained.md)의 출처가 마법적인지 비마법적인지는 구분되지 않으며(모두 제거/방지된다), 영향을 받은 크리처가 이동 1.5 m (5 ft)를 써서 어떤 효과에서 풀려나게 해 주는 기능도 없다.
- [불구](../../conditions/maimed.md)에는 효과가 없다.
