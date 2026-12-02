---
id: protection-from-poison
title_en: Protection from Poison
title_ko: 독으로부터의 보호
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-2
source_url: https://bg3.wiki/wiki/Protection_from_Poison
source_revision: 444820
source_lastmod: '2026-11-28T13:23:20Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells that last until long rest
- Spells
- Level 2 Spells
- Abjuration spells
- Actions
- Bugs
uids:
- Target_ProtectionFromPoison
properties:
  Cost: Action + Level 2 Spell Slot
  Details: 'Melee: 1.5 m (5 ft)'
---

# 독으로부터의 보호 (Protection from Poison)

**독으로부터의 보호**는 [2레벨 방호술 주문](../spells.md)이다. 주문시전자가 자신이 접촉한 크리처에게 독과 독성 효과로부터의 보호를 부여할 수 있게 해 준다.

## 설명

크리처에 접촉해 그 크리처에게 영향을 주는 모든 독을 중화하고, 독성 영향으로부터의 보호를 부여합니다.

[중독](../../conditions/poisoned.md)에 대한 [내성 굴림](../../core-rules/saving-throws.md)에 [이점](../../core-rules/advantage.md)을 주고, [독](../../core-rules/damage-types/poison.md) 피해에 [저항](../../core-rules/resistances.md)을 부여합니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [2레벨 주문 슬롯](../spells.md)
- **세부 정보**: 근접: 1.5 m (5 ft)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이득은 없다.

## 기술 정보

UID

`Target_ProtectionFromPoison`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 독으로부터의 보호

**[독으로부터의 보호](https://bg3.wiki/wiki/Protection_from_Poison_(condition))**

지속 시간: [긴 휴식](../../core-rules/resting.md) 전까지

- 대상에게 걸려 있던 모든 독성 효과가 중화된다
- 대상은 중독에 대한 [내성 굴림](../../core-rules/saving-throws.md)에 [이점](../../core-rules/advantage.md)을 얻는다
- 대상은 [독](../../core-rules/damage-types/poison.md) 피해에 [저항](../../core-rules/damage.md)을 얻는다

## 습득 방법

클래스:

- 클래스 레벨 3: [클레릭](../../classes/cleric.md), [드루이드](../../classes/druid.md)
- 클래스 레벨 5: [팔라딘](../../classes/paladin.md), [레인저](../../classes/ranger.md)

그 밖의 습득 방법:

- [위저드](../../classes/wizard.md)가 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있는 두루마리는 없다. [독으로부터의 보호 두루마리](https://bg3.wiki/wiki/Scroll_of_Protection_from_Poison)는 게임에서 완전히 삭제되었다.

## 비고

- [클레릭](../../classes/cleric.md), [드루이드](../../classes/druid.md), [팔라딘](../../classes/paladin.md)이 시전했다면 이 주문을 계속 [준비된](../spells.md) 상태로 두어야 한다. 시전자의 준비된 주문 목록에서 독으로부터의 보호를 빼면 시전자가 걸어 준 모든 파티원에게서 이 강화 효과가 사라진다.
- 이 주문은 [중독](../../conditions/poisoned.md) 외에 [죽음의 구름](../level-5/cloudkill.md), [메스꺼움](https://bg3.wiki/wiki/Nauseous), [독성 점액 폭탄](https://bg3.wiki/wiki/Poisonous_Slime_Bomb), 독 도포제에 대한 [내성 굴림](../../core-rules/saving-throws.md)에도 [이점](../../core-rules/advantage.md)을 준다.

## 버그

- 잘못된 코드 한 줄 때문에, 이 지속 효과는 [단순](../../items/consumables/simple-toxin.md), [뱀 송곳니](../../items/consumables/serpent-fang-toxin.md), [와이번](../../items/consumables/wyvern-toxin.md), [퍼플 웜](../../items/consumables/purple-worm-toxin.md) 독소에 대한 [내성 굴림](../../core-rules/saving-throws.md)에 [이점](../../core-rules/advantage.md)을 주지 않는다.
