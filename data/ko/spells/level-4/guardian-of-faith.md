---
id: guardian-of-faith
title_en: Guardian of Faith
title_ko: 신앙의 수호자
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-4
source_url: https://bg3.wiki/wiki/Guardian_of_Faith
source_revision: 433661
source_lastmod: '2026-11-28T13:23:58Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 4 Spells
- Conjuration spells
- Actions
- Bugs
- Summoning actions
uids:
- Target_GuardianOfFaith
properties:
  Cost: Action + Level 4 Spell Slot
  Details: 'Range: 9 m (30 ft)'
---

# 신앙의 수호자 (Guardian of Faith)

> 이 문서는 주문에 관한 것이다. 다른 용법은 [신앙의 수호자 (동음이의)](https://bg3.wiki/wiki/Guardian_of_Faith_(disambiguation)) 문서를 참고.

**신앙의 수호자**는 [4레벨 소환술 주문](../spells.md)이다. 주문시전자는 자신의 생명력을 희생해 적에게 피해를 주는 신성한 수호자를 소환할 수 있다.

## 설명

주변의 적을 공격하는 [신성한 수호자](../../creatures/guardian-of-faith-creature.md)를 불러냅니다. 수호자는 피해를 줄 때마다 같은 양의 [생명력](../../core-rules/hit-points.md)을 잃습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [4레벨 주문 슬롯](../spells.md)
- **세부 정보**: 사거리: 9 m (30 ft)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 효과는 없다.

## 기술 정보

UID

`Target_GuardianOfFaith`

주문 플래그

CannotTargetCharacter, CannotTargetItems, [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 크리처: 신앙의 수호자 (크리처)

| [근력](../../core-rules/abilities/strength.md) **10** | [민첩](../../core-rules/abilities/dexterity.md) **10** | [건강](../../core-rules/abilities/constitution.md) **10** | [지능](../../core-rules/abilities/intelligence.md) **10** | [지혜](../../core-rules/abilities/wisdom.md) **10** | [매력](../../core-rules/abilities/charisma.md) **10** |
|---|---|---|---|---|---|
| 지속 시간 | 지속 시간 | 지속 시간 | 10턴 | 10턴 | 10턴 |
| 생명력 | 생명력 | 생명력 | 60 | 60 | 60 |
| 방어력 | 방어력 | 방어력 | 20 | 20 | 20 |
| 이동 속도 | 이동 속도 | 이동 속도 | 0 m (0 ft) | 0 m (0 ft) | 0 m (0 ft) |

- **[수호자의 일격](https://bg3.wiki/wiki/Strike_of_the_Guardian) (행동)**: 검의 일격에 당신이 섬기는 신의 힘을 실어, 당신을 불러낸 클레릭을 보호합니다.

- **[신성한 응징](https://bg3.wiki/wiki/Divine_Retaliation)**: 당신이나 아군을 공격한 적에게 반격합니다.

## 습득 방법

클래스:

- 클래스 레벨 7: [클레릭](../../classes/cleric.md), [빛 권역](../../classes/subclasses/light-domain.md) (권역 주문), [생명 권역](../../classes/subclasses/life-domain.md) (권역 주문)
- 클래스 레벨 10: [바드](../../classes/bard.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)

## 비고

- 신앙의 수호자의 주문 영창은 **Ex Textura**이며, 라틴어로 *"위브로부터"*라는 뜻이다.

## 버그

- 각 수호자의 방패에 소환자가 섬기는 [신](../../lore/deities.md)의 문장을 표시하는 코드가 있지만, 잘못된 컨텍스트 검사 때문에 표시되지 않는다.
- 신앙의 수호자에게는 이동 자원이 할당되어 있지 않지만 이동이 막혀 있지는 않다. 따라서 신앙의 수호자에게 이동을 부여하는 능력([영혼 낙인](https://bg3.wiki/wiki/Soul_Branding) 등)을 시전하면 수호자가 자기 턴에 이동할 수 있다.

**스포일러 경고! 이 단락은 *발더스 게이트 3*의 스토리에 관한 내용을 담고 있다.**

스크립트 오류 때문에, [섀도하트](../../creatures/shadowheart.md)가 [에일린](../../creatures/aylin.md)을 죽였고 *동시에* 부모를 구출한 경우 이 주문을 쓰면 신앙의 수호자를 둘 소환한다.
