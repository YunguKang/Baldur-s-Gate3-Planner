---
id: mortal-reminder
title_en: Mortal Reminder
title_ko: 필멸의 경고
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/passive
source_url: https://bg3.wiki/wiki/Mortal_Reminder
source_revision: 444720
source_lastmod: '2026-11-28T13:22:33Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Class features
- Passive features
uids:
- ClarifiedMortality
---

# 필멸의 경고 (Mortal Reminder)

**필멸의 경고**는 [위대한 옛것](../../classes/subclasses/the-great-old-one.md) 워락 하위 클래스 고유의 지속 효과 특성으로, 치명타 시 크리처에게 [공포를 유발](../../conditions/frightened.md)한다.

## 설명

크리처에게 [치명타](../../core-rules/critical-hit.md)를 적중시키면,*[참고: 버그]* 그 크리처와 주변의 모든 적은 [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md)에 성공하지 못하면 자신의 다음 턴이 끝날 때까지 [공포](../../conditions/frightened.md) 상태가 된다.

## 기술 정보

UID

`ClarifiedMortality`

속성 플래그: Highlighted

스탯 펑터 컨텍스트: `OnAttack`

## 상태: 공포 (필멸의 경고)

**[공포](../../conditions/frightened-mortal-reminder.md)**

지속 시간: 1턴

[지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md)

- 이동할 수 없다. 공포 상태인 개체는 [능력 판정](../../core-rules/abilities.md)과 [명중 굴림](../../core-rules/attacks.md)에도 [불리점](../../core-rules/advantage.md)을 받는다.

## 습득 방법

클래스:

- 클래스 레벨 1: [위대한 옛것](../../classes/subclasses/the-great-old-one.md)

사용하는 크리처:

- [저주받은 임프](../../creatures/cursed-imp.md), [크리 데릭](../../creatures/kree-derryck.md)

## 비고

- 지혜 내성 난이도는 공격자가 마지막으로 1레벨을 찍은 클래스의 [주문 시전 능력치 수정치](https://bg3.wiki/wiki/Item_spellcasting_ability)를 사용한다. 워락에서 다른 클래스로 멀티클래스했다면 매력이 아닐 수 있다.
- 필멸의 경고의 지혜 내성 굴림은 치명타를 맞은 대상의 3 m (10 ft) 반경 내 모든 적에게 적용된다.
- 이 지속 효과는 예상치 못한 몇몇 치명타 출처로도 발동한다.
  - 효과 반경 내의 적에게 숨겨진 명중 굴림을 하는 행동과 소모품이 이를 발동시킬 수 있다. 구체적으로 [무리 파괴자](horde-breaker.md), [얼음 칼](../../spells/level-1/ice-knife.md), 원소 [화살](../../items/consumables/arrows.md)([산성](../../items/consumables/arrow-of-acid.md), [화염](../../items/consumables/arrow-of-fire.md), [얼음](../../items/consumables/arrow-of-ice.md), [번개](../../items/consumables/arrow-of-lightning.md), [포효하는 천둥](../../items/consumables/arrow-of-roaring-thunder.md))이 그렇다. 숨겨진 치명타가 여러 번 나오면 한 번의 사용으로 필멸의 경고가 여러 번 발동할 수도 있다.

## 버그

- 게임 내 툴팁의 설명과 달리, 치명타의 대상이 *크리처*여야 한다는 조건은 없다. 예를 들어 땅에 놓인 물체를 타격하면 [아다만틴](../../disambiguation/adamantine.md) 무기의 [다이아몬드 파괴](diamondsbane.md) 지속 효과가 필멸의 경고를 발동시킨다.
  - 필멸의 경고는 치명타마다 발동하고 파괴 가능한 물체는 [행동 자원](../../core-rules/actions.md)을 쓰지 않고 떨어뜨릴 수 있으므로, [추가 공격](extra-attack.md)과 [주문 내성 난이도](../../core-rules/dice-rolls.md)에 보너스를 주는 [아이템](../../lists/list-of-sources-that-affect-spell-save-dc.md)을 가진 캐릭터는 이 버그를 매우 효과적으로 활용할 수 있다.
  - [전투 예리함](battle-acuity.md)도 물체에 무기 피해를 줄 때 발동하므로, [비전 예리함의 투구](../../equipment/headwear/helmet-of-arcane-acuity.md)는 이 특성과 잘 어울린다.
- 이 특성은 [대항 매혹](../actions/countercharm.md)이나 [불신자의 방패](../../equipment/shields/shield-of-the-undevout.md)처럼 [공포](../../conditions/frightened.md) 상태에 대한 [내성 굴림](../../core-rules/saving-throws.md)에 [이점](../../core-rules/advantage.md) 또는 [불리점](../../core-rules/advantage.md)을 부여하는 효과를 무시한다.
