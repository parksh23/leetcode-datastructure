# Week 11 - Search Trees

- 교재 범위: 11.Search Trees
- 이번 주 LeetCode 태그: **Binary Search Tree, Binary Search**
- 일정: **11/16 3차 퀴즈**

## 개념 한 줄 요약

(이론 30% 대비 — 이번 챕터 핵심 개념을 배운 직후 여기에 3줄 이내로 정리)

-
-
-

## 풀이 로그

| 날짜 | 문제 (LeetCode #) | 태그 | 난이도 | 소요시간 | 접근 방식 요약 | 시간/공간복잡도 | 막힌 점 / 복습 필요 |
|---|---|---|---|---|---|---|---|
| 12-01 | 230 Kth Smallest Element in a BST | Tree, Depth-First Search, Binary Search Tree, Binary Tree | Medium | 50min | BST의 중위 순회(왼쪽 → 현재 → 오른쪽)가 오름차순으로 값을 방문한다는 성질을 이용해, 재귀 중위 순회로 모든 값을 리스트에 담은 뒤 k번째(result[k - 1]) 값을 반환 | 시간 O(n), 공간 O(n) (리스트 + 재귀 깊이) | 중위 순회 = 정렬된 순서라는 BST 성질을 기억하기. 리스트 없이 k번째에서 바로 멈추는 반복(스택) 방식이면 시간 O(h + k), 공간 O(h)로 줄일 수 있음. follow-up: BST가 자주 변경되면 노드마다 서브트리 크기를 저장해 O(h)에 찾기 |

풀이 코드는 `solutions/문제번호_영문슬러그.py` 형식으로 저장하세요.
