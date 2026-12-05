---
id: forever-indebted
title_en: Forever Indebted
title_ko: 영원한 채무
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Forever_Indebted
source_revision: 444689
source_lastmod: '2026-11-28T13:27:35Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Sources of Fire damage
- Summoning actions
uids:
- Projectile_LOW_HouseOfHope_DebtorExplode
properties:
  Details:
  - 'DEX Save (On Save: Targets still take half damage.)'
  - 'Range: 3 m (10 ft)'
  - 'AoE: 4 m (13 ft) Radius'
  - 'Targets: All non-fiend creatures in the radius'
---

# 영원한 채무 (Forever Indebted)

**영원한 채무**는 [희망의 집](../../locations/house-of-hope.md)의 여러 채무자가 사용할 수 있는 자유 행동이다. 사용자는 이 능력으로 적에게 자폭하며 악마 크리처를 만들어 낸다.

## 설명

죽을 때 폭발하고 다른 악마 크리처로 환생한다. 빚은 죽어서도 갚아야 한다.

## 속성

피해: 6~486d8 [화염](../../core-rules/damage-types/fire.md)

- **세부 정보**
  - [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) (내성 성공 시: 대상은 여전히 절반의 피해를 받는다.)
  - 사거리: 3 m (10 ft)
  - 효과 범위: 4 m (13 ft) 반경
  - 대상: 반경 내의 악마가 아닌 모든 크리처

## 기술 정보

UID

`Projectile_LOW_HouseOfHope_DebtorExplode`

주문 플래그

[CanAreaDamageEvade](../../spells/technical/canareadamageevade-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## 크리처: 복수심에 찬 멧돼지

| [근력](../../core-rules/abilities/strength.md) **18** (+4) | [민첩](../../core-rules/abilities/dexterity.md) **12** (+1) | [건강](../../core-rules/abilities/constitution.md) **16** (+3) | [지능](../../core-rules/abilities/intelligence.md) **6** (-2) | [지혜](../../core-rules/abilities/wisdom.md) **10** | [매력](../../core-rules/abilities/charisma.md) **5** (-3) |
|---|---|---|---|---|---|
| 생명력 | 생명력 | 생명력 | 34 | 34 | 34 |
| 방어력 | 방어력 | 방어력 | 12 | 12 | 12 |
| 이동 속도 | 이동 속도 | 이동 속도 | 12 m (40 ft) | 12 m (40 ft) | 12 m (40 ft) |

## 크리처: 복수심에 찬 임프

| [근력](../../core-rules/abilities/strength.md) **6** (-2) | [민첩](../../core-rules/abilities/dexterity.md) **17** (+3) | [건강](../../core-rules/abilities/constitution.md) **13** (+1) | [지능](../../core-rules/abilities/intelligence.md) **11** | [지혜](../../core-rules/abilities/wisdom.md) **12** (+1) | [매력](../../core-rules/abilities/charisma.md) **18** (+4) |
|---|---|---|---|---|---|
| 생명력 | 생명력 | 생명력 | 26 | 26 | 26 |
| 방어력 | 방어력 | 방어력 | 13 | 13 | 13 |
| 크기 | 크기 | 크기 | 소형 | 소형 | 소형 |

## 크리처: 복수심에 찬 메레곤

| [근력](../../core-rules/abilities/strength.md) **18** (+4) | [민첩](../../core-rules/abilities/dexterity.md) **14** (+2) | [건강](../../core-rules/abilities/constitution.md) **17** (+3) | [지능](../../core-rules/abilities/intelligence.md) **6** (-2) | [지혜](../../core-rules/abilities/wisdom.md) **12** (+1) | [매력](../../core-rules/abilities/charisma.md) **8** (-1) |
|---|---|---|---|---|---|
| 생명력 | 생명력 | 생명력 | 45 | 45 | 45 |
| 방어력 | 방어력 | 방어력 | 16 | 16 | 16 |

## 습득 방법

사용하는 크리처: [영원한 채무자](../../creatures/eternal-debtor.md)

## 비고

- 각 채무자는 이 행동으로 미리 정해진 악마로 변한다.
  - [복수심에 찬 멧돼지](../../creatures/vengeful-boar-creature.md) - [그을린](../../creatures/smouldering-eternal-debtor.md), [완벽한](../../creatures/perfect-eternal-debtor.md), [수치스러운](../../creatures/shameful-eternal-debtor.md), [충성스러운](../../creatures/loyal-eternal-debtor.md) 영원한 채무자
  - [복수심에 찬 임프](../../creatures/vengeful-imp-creature.md) - [포식](../../creatures/devoured-eternal-debtor.md), [관음하는](../../creatures/voyeur-eternal-debtor.md), [선견의](../../creatures/visionary-eternal-debtor.md), [왈츠 추는](../../creatures/waltzing-eternal-debtor.md), [불결한](../../creatures/unclean-eternal-debtor.md) 영원한 채무자
  - [복수심에 찬 메레곤](../../creatures/vengeful-merregon.md) - [신학자](../../creatures/theologist-eternal-debtor.md), [불멸의](../../creatures/immortal-eternal-debtor.md), [조롱하는](../../creatures/mocking-eternal-debtor.md) 영원한 채무자
