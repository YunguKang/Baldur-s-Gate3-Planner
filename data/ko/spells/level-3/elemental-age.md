---
id: elemental-age
title_en: Elemental Age
title_ko: 원소의 시대
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-3
source_url: https://bg3.wiki/wiki/Elemental_Age
source_revision: 426003
source_lastmod: '2026-11-28T13:24:24Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Transmutation spells
- Bonus actions
- Bugs
uids:
- Shout_MAG_Self_ElementalWeapon
properties:
  Cost: Bonus Action
  Details: 'Range: Self'
---

# 원소의 시대 (Elemental Age)

**원소의 시대**는 [3레벨 변환술 주문](../spells.md)이다. 시전자의 주 무기 손 무기에 선택한 원소를 부여해 피해와 명중률을 높인다.

## 설명

주 무기 손 무기의 [명중 굴림](../../core-rules/attacks.md)에 +1 보너스를 주고, 구현한 원소의 시대에 따라 타격에 1d4 [산성](../../core-rules/damage-types/acid.md), [냉기](../../core-rules/damage-types/cold.md) 또는 [화염](../../core-rules/damage-types/fire.md) 피해를 추가합니다.

## 속성

- **비용**: [추가 행동](../../core-rules/resources.md)
- **세부 정보**: 사거리: 자신

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이점은 없다.

## 기술 정보

UID

`Shout_MAG_Self_ElementalWeapon`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsLinkedSpellContainer](https://bg3.wiki/wiki/IsLinkedSpellContainer_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 변형

- [부식의 시대](https://bg3.wiki/wiki/Corrosive_Age)
- [빙하의 시대](https://bg3.wiki/wiki/Glacial_Age)
- [불타는 시대](https://bg3.wiki/wiki/Burning_Age)

## 습득 방법

아이템으로 부여:

- [시대의 도리깨](../../equipment/weapons/flail-of-ages.md) (재충전: [긴 휴식](../../core-rules/resting.md))

## 비고

- 이 주문은 다음과 같은 방법으로 다른 근접 무기에 마법을 부여하는 데 쓸 수 있다.
  - [쌍수 전문가](../../features/passive/dual-wielder.md) [재주](../../feats/feats.md)가 있는 파티원의 주 무기 손에 마법을 부여할 무기를, 보조 손에 도리깨를 장착한다.
  - 주문을 시전해 주 무기 손의 근접 무기에 마법을 부여한다. 마법이 부여된 무기는 다른 파티원에게 넘기거나 도리깨를 장착 해제하거나 다른 파티원에게 넘겨도 마법이 유지된다.
- 이 주문은 [용의 원소 무기](draconic-elemental-weapon.md), [원소 무기](elemental-weapon.md), 또는 원소의 시대의 다른 변형과 중첩되지 않는다.
- [마법 무기](../level-2/magic-weapon.md), [원소의 도끼](../../features/actions/elemental-cleaver.md)와는 중첩된다.

## 버그

- 바닥에 놓인 무기 위에 서서 원소의 시대를 시전하면 시대의 도리깨와 그 무기들에 동시에 마법이 부여된다.
- 설명에는 "검은 장착 해제했다가 다시 장착할 수 있지만 주문시전자가 계속 지니고 있어야 한다."라고 적혀 있지만, 이는 부모 주문 `Shout_FlameBlade`에서 물려받은 문구일 뿐이며 여기에는 적용되지 않는다.
- 무기를 던지면 추가 피해가 적용되지 않는다.
