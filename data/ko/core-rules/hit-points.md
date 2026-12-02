---
id: hit-points
title_en: Hit points
title_ko: 생명력
translation: {status: draft, translator: fable, glossary: 0.2-draft}
section: core-rules
source_url: https://bg3.wiki/wiki/Hit_points
source_revision: 425339
source_lastmod: '2026-11-16T20:35:59Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Gameplay mechanics
---

# 생명력 (Hit points)

> 참고: [치유](healing.md)

**생명력**(또는 **HP**)은 숫자로 표시되며, 크리처의 생명력이나 물체의 구조적 내구도를 나타낸다. 크리처의 경우 [쓰러짐](https://bg3.wiki/wiki/Downed) 상태가 되기 전까지 받을 수 있는 피해량을 뜻한다. 아이템의 경우 파괴되기 전까지 받을 수 있는 피해량을 뜻한다.

[피해](damage.md)를 받으면 현재 생명력이 줄어들고 캐릭터의 부상 정도가 겉모습에 반영되어, HP 비율이 떨어질수록 멍이 더 많이 나타난다. 잃은 생명력은 [치유](healing.md)나 [휴식](resting.md)으로 회복한다.

## 캐릭터의 생명력 결정

캐릭터의 최대 생명력은 주로 [클래스](https://bg3.wiki/wiki/Classes)에 따라 결정된다. 무예 클래스는 더 많고, 주문 시전자는 더 적다.

- [바바리안](https://bg3.wiki/wiki/Barbarian)은 12 HP로 시작하며 레벨이 오를 때마다 7을 얻는다.
- [파이터](https://bg3.wiki/wiki/Fighter), [팔라딘](https://bg3.wiki/wiki/Paladin), [레인저](https://bg3.wiki/wiki/Ranger)는 10 HP로 시작하며 레벨이 오를 때마다 6을 얻는다.
- [바드](https://bg3.wiki/wiki/Bard), [클레릭](../classes/cleric.md), [드루이드](../classes/druid.md), [몽크](https://bg3.wiki/wiki/Monk), [로그](https://bg3.wiki/wiki/Rogue), [워락](../classes/warlock.md)은 8 HP로 시작하며 레벨이 오를 때마다 5를 얻는다.
- [소서러](../classes/sorcerer.md)와 [위저드](../classes/wizard.md)는 6 HP로 시작하며 레벨이 오를 때마다 4를 얻는다.

캐릭터의 [건강](abilities/constitution.md) [수정치](abilities.md)도 최대 생명력에 영향을 준다. 첫 레벨과 그 이후의 모든 레벨에서 최대 생명력이 이 값만큼 증가한다(건강이 10 미만이면 감소한다).

예시:

- 건강이 15인 레벨 1 [파이터](https://bg3.wiki/wiki/Fighter)는 건강 수정치가 +2이므로 최대 생명력은 10 + 2 = 12 HP이다. 레벨 2에서는 8이 증가한다. 파이터 증가분 6과 건강 보너스 2를 더한 값이며, 합계는 (10 + 2)와 (6 + 2) = 20 HP이다. 레벨 3에서는 다시 8이 증가해 28 HP가 된다.
- 건강이 8인 레벨 1 [위저드](../classes/wizard.md)는 건강 수정치가 -1이므로 시작 최대 생명력은 6 - 1 = 5 HP에 불과하다. 레벨 2에서는 4 - 1 = 3이 증가해 합계 8 HP가 된다. 레벨 3에서는 다시 3이 증가해 합계 11 HP가 된다.

## 최대치 변경

이 기본 최대 생명력은 여러 방식으로 바뀔 수 있다.

### 건강 수정치 변경

캐릭터의 [건강](abilities/constitution.md) 수정치가 바뀌면, 레벨 1부터 처음부터 그 수정치를 가지고 있었던 것처럼 최대 생명력이 소급해서 바뀐다.

- 예를 들어 위에 나온 최대 생명력 28 HP의 레벨 3 [파이터](https://bg3.wiki/wiki/Fighter)를 보자. 레벨 4에 도달하면 보통 8 HP가 더해져 최대 36 HP가 된다. 재주로 [능력치 향상](https://bg3.wiki/wiki/Feats)을 선택하면 건강이 2 올라 17이 된다. 이제 건강 수정치는 +3이고, 새 최대 생명력은 (10 + 3) + (6 + 3) + (6 + 3) + (6 + 3) = 40 HP이다.
- 같은 시점에 [위저드](../classes/wizard.md)는 [원소 숙련자](https://bg3.wiki/wiki/Feats) 재주를 선택한다. 평소대로 +3 HP를 얻어 최대치는 14 HP에 그치며, 같은 레벨인 파이터의 삼분의 일을 겨우 넘는다.

이는 주문이나 아이템이 부여하는 것과 같은 [영구적인](abilities/constitution.md) 또는 [일시적인](abilities/constitution.md) 건강 조정에도 적용된다.

### 주문 및 상태

- [원조](https://bg3.wiki/wiki/Aid_(condition)): 최대 생명력이 5만큼 증가하며, 사용한 [주문 슬롯 레벨](https://bg3.wiki/wiki/Spells)이 2를 넘는 레벨마다 5씩 더 증가한다.
- [완전히 배부름](https://bg3.wiki/wiki/Thoroughly_Stuffed): 영향을 받는 파티원의 최대 생명력이 12 증가한다.
- [위해](https://bg3.wiki/wiki/Harm_(condition)): 영향을 받는 대상의 최대 생명력이 [위해](https://bg3.wiki/wiki/Harm) 주문이 입힌 피해(14d6 [사령](damage-types/necrotic.md))만큼 감소한다.

### 지속 효과 특성

- [드워프의 강인함](https://bg3.wiki/wiki/Dwarven_Toughness): [골드 드워프](https://bg3.wiki/wiki/Dwarf)의 지속 효과 특성으로, 최대 생명력을 레벨당 1씩 올린다.
- [용의 탄력](https://bg3.wiki/wiki/Draconic_Resilience): [용의 혈통](https://bg3.wiki/wiki/Draconic_Bloodline) 하위 클래스의 지속 효과 특성으로, 생명력을 [소서러](../classes/sorcerer.md) 레벨당 1씩 올린다.
- [언데드에 단련됨](https://bg3.wiki/wiki/Inured_to_Undeath): 레벨 10 [사령술 학파](https://bg3.wiki/wiki/Necromancy_School) 위저드의 지속 효과 특성으로, 최대 생명력이 감소하지 않게 한다.

### 0 HP 미만으로 내려가는 경우

크리처의 생명력은 영보다 적거나 최대 생명력보다 많을 수 없다.

## 임시 생명력과 최대 생명력

*임시 생명력*은 일반(기본) 생명력과 같은 방식으로 다뤄지지 않는다. 별도의 풀이며 마지막에 적용된다. 따라서 임시 생명력을 얻거나 잃어도 크리처의 *기본* 생명력이나 *최대* 생명력에는 영향이 없다. 다만 임시 생명력은 보통 한동안 *총* 생명력을 늘려 준다.

예를 들어 기본 생명력이 24인 크리처가 임시 생명력 7을 받으면 총 생명력은 31이 된다. 이 크리처가 14의 피해를 입은 뒤 완전히 치유되면 총 생명력은 24가 되는데, 추가된 7은 *임시*였기 때문이다. 반대로 생명력이 80인 파티원이 [완전히 배부름](https://bg3.wiki/wiki/Thoroughly_Stuffed)으로 12를 더 받으면 총 생명력은 92가 되며, 추가된 12는 (다음 긴 휴식 전까지) *최대* 생명력의 일부이다. 이 캐릭터가 14의 피해를 입은 뒤 나중에 완전히 치유되면 총 생명력은 그대로 92이다. [완전히 배부름](https://bg3.wiki/wiki/Thoroughly_Stuffed)으로 추가된 12는 최대치에 더해진 것이며, [거짓 생명](https://bg3.wiki/wiki/False_Life)으로 추가된 생명력처럼 임시적인 것이 아니기 때문이다.

끝으로, 생명력이 80인 캐릭터가 [완전히 배부름](https://bg3.wiki/wiki/Thoroughly_Stuffed)을 받은 뒤 주문 슬롯 레벨 1로 [거짓 생명](https://bg3.wiki/wiki/False_Life)을 시전하면 생명력은 80 + 12 + 7로 합계 99가 된다.

임시 생명력의 작동 방식은 아래에서 설명한다.

### 임시 생명력

*임시 생명력*은 기본 생명력보다 먼저 소모되는 추가 생명력이다. 위에서 설명한 대로 크리처의 *총* 생명력에는 더해지지만 *최대* 생명력에는 더해지지 않는다. 임시 생명력은 [다양한 주문과 효과](https://bg3.wiki/wiki/Sources_of_Temporary_Hit_Points)로 얻을 수 있다.

예를 들어 레벨 1 슬롯으로 시전한 [거짓 생명](https://bg3.wiki/wiki/False_Life)은 시전자에게 임시 생명력 7을 준다. 어떤 원인으로든 받는 피해는 이 풀에서 먼저 빠진다. 임시 HP 7이 모두 사라지면 남은 피해는 평소처럼 기본 생명력으로 넘어간다. 이 경우 거짓 생명을 시전한 위저드가 4의 피해를 입으면 임시 HP가 3 남는다. 다시 5의 피해를 입으면 남은 임시 생명력을 잃고, 남은 피해 2는 일반(기본) 생명력에 적용된다.

크리처는 한 번에 한 벌의 임시 생명력만 가질 수 있으며, 치유로는 임시 생명력이 회복되지 않는다.

집중 중일 때 크리처의 임시 생명력에 적용된 피해는 기본 생명력으로 넘어가지 않더라도 집중 판정을 일으킨다.

임시 생명력은 [쓰러짐](https://bg3.wiki/wiki/Downed)을 해제하지 않으며, 그 전에 사라지지 않았다면 [긴 휴식](resting.md) 후에 사라진다.

### 임시 생명력 중첩

임시 생명력은 흔히 예상하는 방식으로 합쳐지지 않는다. 임시 생명력을 부여하는 상태 대부분이 `TEMPORARY_HP` `StackId`라는 내부 상태 분류를 공유하기 때문이다. 이 `StackId`에 속한 새 효과가 발동되거나 시전되면, 게임 엔진은 새 수치가 기존 합계보다 높든 낮든 현재 임시 생명력 풀을 새 값으로 자동으로 *덮어쓴다*.

예를 들어 레벨 1 슬롯으로 거짓 생명을 시전하면 임시 생명력 7을 얻는다. 그 뒤 시전자가 함정을 밟아 5를 잃어도 2가 남는다. 거짓 생명을 다시 시전하면 남은 임시 생명력(2)이 새로 적용된 7로 대체된다. 기존 임시 생명력 풀은 더해지는 것이 아니라 대체되므로, 결과는 9(2 + 7)가 아니라 7이다.

또 다른 예로, [타르키에이트의 활력](https://bg3.wiki/wiki/Tharchiate_Vigour)으로 임시 생명력 20을 받은 캐릭터는 전투 시작 시 ([강력한 로브](https://bg3.wiki/wiki/Potent_Robe)의) 지속 효과 [호감과 방비를 모두 갖춤](https://bg3.wiki/wiki/Well-Liked_and_Well-Fortified)이 주는 더 적은 수치로 덮어쓰이는 것을 보게 된다.

마찬가지로 [아가시스의 갑옷](https://bg3.wiki/wiki/Armour_of_Agathys)을 레벨 3으로 시전하면 임시 HP 15를 얻는다. 이는 앞서 적용된 거짓 생명의 기존 7(또는 남아 있는 수치)을 덮어쓰며, 거기에 더해지지 않는다.
