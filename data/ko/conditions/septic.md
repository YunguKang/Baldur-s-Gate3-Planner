---
id: septic
title_en: Septic
title_ko: 패혈
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Septic
source_revision: 447805
source_lastmod: '2026-11-28T13:54:49Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No stack type (temp)
- No stack priority (temp)
- Has status groups
- Has tick type
- Has status properties
- Conditions
uids:
- INFECTIOUS_BITE_WOLF
- INFECTIOUS_BITE_WOLF
---

# 패혈 (Septic)

**패혈**

- 영향받은 개체는 [건강](../core-rules/abilities/constitution.md)이 1 감소하고, 건강 [내성 굴림](../core-rules/saving-throws.md)에 [불리점](../core-rules/advantage.md)을 받는다

[질병](technical/diseased-status-group.md)

## 기술 정보

UID

`INFECTIOUS_BITE_WOLF`

[중첩 ID](../core-rules/conditions.md): `INFECTIOUS_BITE_WOLF`

[상태 그룹](../core-rules/status-groups.md): [SG_Disease](https://bg3.wiki/wiki/SG_Disease)

[지속 시간 감소](../core-rules/conditions.md): 턴 종료 시

[추가 속성](../core-rules/conditions.md): [TickingWithSource](technical/status-properties-tickingwithsource.md)

## 비고

- [건강](../core-rules/abilities/constitution.md) 수치가 짝수인 크리처의 건강을 낮추면, 상태가 제거될 때까지 최대 [생명력](../core-rules/hit-points.md)이 사실상 레벨당 1씩 감소한다. 최대 생명력이 줄어들면 현재 생명력과 최대 생명력 사이에 있던 생명력도 함께 사라지므로, [감염성 물기 (늑대 동료)](../features/actions/infectious-bite-wolf-companion.md)가 표시된 것보다 더 많은 피해를 줄 수도 있다.

## 패혈의 출처

- [감염성 물기 (늑대 동료)](../features/actions/infectious-bite-wolf-companion.md)
