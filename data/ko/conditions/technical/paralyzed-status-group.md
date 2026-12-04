---
id: paralyzed-status-group
title_en: Paralyzed (status group)
title_ko: 마비 (상태 그룹)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions/technical
source_url: https://bg3.wiki/wiki/Paralyzed_(status_group)
source_revision: 426487
source_lastmod: '2026-11-26T22:41:52Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Status groups
---

# 마비 (상태 그룹) (Paralyzed (status group))

**SG_Paralyzed**는 [상태 그룹](https://bg3.wiki/wiki/Status_group)이다.

## 제거

다음 아이템은 이 상태 그룹의 모든 상태를 제거한다:

- [치유의 화살](../../items/consumables/arrow-of-salving.md)
- [교활한 이동의 영약](../../items/consumables/elixir-of-guileful-movement.md)
- [오르페우스의 망치](../../equipment/weapons/orphic-hammer.md)
- [치료 물약](../../items/consumables/remedial-potion.md)
- [자닐의 장갑](../../equipment/handwear/jhannyls-gloves.md)

다음 주문/행동은 이 상태 그룹의 모든 상태를 제거한다:

- [하급 회복](../../spells/level-2/lesser-restoration.md)
- [속박 해제 일격](../../features/actions/unshackling-strike.md)

## 면역

다음 아이템은 이 상태 그룹의 모든 상태에 대한 면역을 부여한다:

- [교활한 이동의 영약](../../items/consumables/elixir-of-guileful-movement.md)
- [자유 행동의 반지](../../equipment/rings/ring-of-free-action.md)

다음 주문/행동은 이 상태 그룹의 모든 상태에 대한 면역을 부여한다:

- [이동의 자유](../../spells/level-4/freedom-of-movement.md)

다음 지속 효과 특성은 이 상태 그룹의 모든 상태에 대한 면역을 부여한다:

- [자연의 걸음](../../features/passive/natures-step.md)

다음 상태는 이 상태 그룹의 모든 상태에 대한 면역을 부여한다:

- [흡수한 정수: 일라세라](../absorbed-essence-illasera.md)

## SG_Paralyzed에 속한 상태 목록

| 상태 | 효과 |
|---|---|
| [명령: 정지](../command-halt-condition.md) | • 이동할 수 없다.<br>• [행동](../../core-rules/resources.md), [추가 행동](../../core-rules/resources.md), [반응](../../core-rules/resources.md)을 할 수 없다. |
| [거미줄 무덤](../gossamer-tomb-condition.md) | • 이 크리처는 [기생충 감염](../infested-ettercap.md)된 거미줄에 갇혀 이동하거나 행동할 수 없다. [산성](../../core-rules/damage-types/acid.md) 또는 [화염](../../core-rules/damage-types/fire.md) 피해로 거미줄을 제거하지 않으면 거미줄이 폭발하여 갇힌 크리처에게 10d8 [독](../../core-rules/damage-types/poison.md)*[[참고: 버그](../gossamer-tomb-condition.md)]* 피해를 준다. |
| [괴물 포박](../hold-monster-condition.md) | • 영향을 받은 개체는 [이동](../../core-rules/resources.md)하거나 [행동](../../core-rules/resources.md), [추가 행동](../../core-rules/resources.md), [반응](../../core-rules/resources.md)을 할 수 없다.<br>• 개체에 대한 공격은 [이점](../../core-rules/advantage.md)을 얻는다.<br>• 공격자가 3 m (10 ft) 이내에 있으면 개체에 대한 공격은 항상 [치명타](../../core-rules/critical-hit.md)가 된다.<br>• 영향을 받은 개체는 모든 [근력](../../core-rules/abilities/strength.md) 및 [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md)에 자동으로 실패한다.<br>• 턴 종료 시마다 영향을 받은 개체는 [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md)을 한다. 내성 굴림에 성공하면 상태가 제거된다. |
| [인간형 포박](../hold-person-condition.md) | • 영향을 받은 개체는 [이동](../../core-rules/resources.md)하거나 [행동](../../core-rules/resources.md), [추가 행동](../../core-rules/resources.md), [반응](../../core-rules/resources.md)을 할 수 없다.<br>• 개체에 대한 공격은 [명중 굴림](../../core-rules/attacks.md)에 자동으로 성공한다.<br>• 공격자가 사거리: 3 m (10 ft) 이내에 있으면 개체에 대한 공격은 항상 [치명타](../../core-rules/critical-hit.md)가 된다.<br>• 영향을 받은 개체는 모든 [근력](../../core-rules/abilities/strength.md) 및 [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md)에 자동으로 실패한다.<br>• 턴 종료 시마다 영향을 받은 개체는 [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md)을 한다. 내성 굴림에 성공하면 상태가 제거된다. |
| [지옥의 기절](../infernal-stun.md) | • 이 크리처는 이동하거나 행동할 수 없으며, 라파엘은 이 크리처에게 [영혼 흡수](../../spells/level-6/soul-drain.md)를 자유 사용할 수 있다. |
| [마비](../paralysed-karabasans-gift.md) | • 크리처는 [행동 불능](../incapacitated-condition.md) 상태이다<br>• [참격](../../core-rules/damage-types/slashing.md), [관통](../../core-rules/damage-types/piercing.md), [타격](../../core-rules/damage-types/bludgeoning.md) 피해에 [취약](../../core-rules/resistances.md)하다.<br>• 모든 [근력](../../core-rules/abilities/strength.md) 및 [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md)에 자동으로 실패한다<br>• 3 m (10 ft) 이내의 공격자가 이 크리처에게 하는 명중 굴림은 자동으로 명중하며 자동으로 [치명타](../../core-rules/critical-hit.md)가 된다 |
| [마비](../paralysed.md) | • 영향을 받은 개체는 이동하거나 [행동](../../core-rules/resources.md), [추가 행동](../../core-rules/resources.md), [반응](../../core-rules/resources.md)을 할 수 없다.<br>• 공격자가 3 m (10 ft) 이내에 있으면 개체에 대한 공격은 항상 [치명타](../../core-rules/critical-hit.md)가 된다.<br>• 개체에 대한 명중 굴림은 [이점](../../core-rules/advantage.md)을 얻는다.<br>• 영향을 받은 개체는 모든 [근력](../../core-rules/abilities/strength.md) 및 [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md)에 자동으로 실패한다. |
| [영혼이 갇힘](../soul-caged-mind-flayer-colony.md) | • 영혼 우리가 [나이트송](../../creatures/aylin.md)을 케더릭이 모든 피해에 [면역](../../core-rules/resistances.md)이 되게 하는 동력원으로 묶어 두고 있다.<br>• 나이트송이 영혼 우리에서 빠져나오도록 [돕기](../../features/actions/help.md)를 할 수 있다. |
| [크롤러 점액에 중독됨](../stricken-with-crawler-mucus.md) | • 영향을 받은 개체는 [중독](../poisoned.md) 및 [마비](../paralysed.md) 상태이다<br>• 영향을 받은 개체가 [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md)에 성공할 때까지 지속된다. |

## 비고

- [교활한 이동의 영약](../../items/consumables/elixir-of-guileful-movement.md)은 마비를 방지할 수 있지만, 마비를 제거할 수 있는지는 확인이 필요하다.
