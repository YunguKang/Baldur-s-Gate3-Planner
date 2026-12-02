---
id: flaming-sphere
title_en: Flaming Sphere
title_ko: 화염 구체
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-2
source_url: https://bg3.wiki/wiki/Flaming_Sphere
source_revision: 374774
source_lastmod: '2026-11-28T13:23:20Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 2 Spells
- Conjuration spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Dexterity saving throws
- Actions
- Sources of Fire damage
- Bugs
- Summoning actions
- Light Emitting
uids:
- Target_FlamingSphere
properties:
  Cost: Action + Level 2 Spell Slot
  'Damage: 2~12': 2d6 Fire
  Details:
  - 'DEX Save (On Save: Targets still take half damage.)'
  - 'Range: 18 m (60 ft)'
  - 'AoE: 2 m (7 ft) Radius'
  - Concentration
  - 'Duration: 10 turns'
---

# 화염 구체 (Flaming Sphere)

**화염 구체**는 [2레벨 소환술 주문](../spells.md)이다. 주문시전자는 적을 공격하고 불태울 수 있는 화염 구체를 불러낼 수 있다.

## 설명

주변의 적과 물체에 2d6 [화염](../../core-rules/damage-types/fire.md) 피해를 주는 [화염 구체](../../creatures/flaming-sphere-creature.md)를 소환합니다. 구체는 6 m (20 ft) 반경에 밝은 빛을, 그 바깥 6 m (20 ft)까지 약한 빛을 비춥니다. 구체를 이동시킬 수 있습니다.

이 주문을 시전하는 동안 숨음 상태를 유지할 수 있습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [2레벨 주문 슬롯](../spells.md)
- **피해: 2~12**: 2d6 [화염](../../core-rules/damage-types/fire.md)
- **세부 정보**
  - [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) (내성 성공 시: 대상은 여전히 절반의 피해를 받는다.)
  - 사거리: 18 m (60 ft)
  - 효과 범위: 2 m (7 ft) 반경
  - [집중](../../core-rules/concentration.md)
  - 지속 시간: 10턴

## 상위 레벨에서

[상위 시전](../../core-rules/upcasting.md): 이 주문을 더 높은 레벨로 시전하면 2레벨을 넘는 주문 슬롯 레벨마다 1d6 [화염](../../core-rules/damage-types/fire.md) 피해를 추가로 준다.

## 기술 정보

UID

`Target_FlamingSphere`

주문 플래그

CannotTargetCharacter, CannotTargetItems, [HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 크리처: 화염 구체 (크리처)

| [근력](../../core-rules/abilities/strength.md) **10** | [민첩](../../core-rules/abilities/dexterity.md) **10** | [건강](../../core-rules/abilities/constitution.md) **10** | [지능](../../core-rules/abilities/intelligence.md) **10** | [지혜](../../core-rules/abilities/wisdom.md) **10** | [매력](../../core-rules/abilities/charisma.md) **10** |
|---|---|---|---|---|---|
| 지속 시간 | 지속 시간 | 지속 시간 | 10턴 | 10턴 | 10턴 |
| 생명력 | 생명력 | 생명력 | 20 | 20 | 20 |
| 방어력 | 방어력 | 방어력 | 16 | 16 | 16 |

- **[불타오름](https://bg3.wiki/wiki/Ablaze)**: 구체가 불타오르는 동안에는 지나간 자리에 [화염](../../core-rules/surfaces/fire-surface.md) 지면 효과를 남기고, 주변의 크리처와 물체에 2d6 [화염](../../core-rules/damage-types/fire.md) 피해를 줍니다.

- **[들이받기](https://bg3.wiki/wiki/Ram) (추가 행동)**: 적 크리처나 물체를 들이받습니다. 대상이 내성 굴림에 성공해도 절반의 피해를 받습니다.

## 습득 방법

클래스:

- 클래스 레벨 3: [드루이드](../../classes/druid.md), [위저드](../../classes/wizard.md), [빛 권역](../../classes/subclasses/light-domain.md) (권역 주문)
- 클래스 레벨 8: [비전 괴도](../../classes/subclasses/arcane-trickster.md), [비술 기사](../../classes/subclasses/eldritch-knight.md)

다른 습득 방법:

- [2레벨 주문 슬롯](../spells.md)이 있는 [위저드](../../classes/wizard.md)는 [화염 구체 두루마리](https://bg3.wiki/wiki/Scroll_of_Flaming_Sphere)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있다.

## 비고

- 화염 구체는 언뜻 약해 보일 수 있지만,
  - [참격](../../core-rules/damage-types/slashing.md), [타격](../../core-rules/damage-types/bludgeoning.md), [관통](../../core-rules/damage-types/piercing.md), [산성](../../core-rules/damage-types/acid.md), [번개](../../core-rules/damage-types/lightning.md) 피해에 저항이 있다.
  - 또한 [사령](../../core-rules/damage-types/necrotic.md), [정신](../../core-rules/damage-types/psychic.md), [독](../../core-rules/damage-types/poison.md), [화염](../../core-rules/damage-types/fire.md)에 면역이다.
- 구체는 추가 행동을 쓰지 않고 일반 이동 비용만으로 도약할 수 있다.

## 버그

- **들이받기** 공격과 **불타오름**의 난이도는 [위저드](../../classes/wizard.md)의 경우에도 항상 시전자의 지혜 수정치로 계산된다.
