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
| 12-02 | 700 Search in a Binary Search Tree | Tree, Binary Search Tree, Binary Tree | Easy | 15min | BST 성질을 이용해 현재 노드 값이 찾는 값과 같으면 그 노드를 반환하고, 현재 값이 더 크면 왼쪽 서브트리, 더 작으면 오른쪽 서브트리로 재귀 탐색. 노드가 없으면 None 반환 | 시간 O(h) (균형이면 O(log n), 최악 O(n)), 공간 O(h) (재귀 깊이) | 한쪽 서브트리만 탐색하므로 모든 노드를 보는 일반 트리 탐색보다 빠르고, 재귀 대신 while 반복문으로 쓰면 공간 O(1)로 줄일 수 있음을 기억하기 |
| 12-02 | 701 Insert into a Binary Search Tree | Tree, Binary Search Tree, Binary Tree | Medium | 35min | 빈 자리(None)를 만나면 새 노드를 만들어 반환하고, 삽입할 값이 현재 값보다 작으면 왼쪽, 아니면 오른쪽 자식에 재귀 결과를 다시 연결(root.left/right = ...)한 뒤 root를 반환. 새 값은 항상 리프 위치에 삽입됨 | 시간 O(h) (균형이면 O(log n), 최악 O(n)), 공간 O(h) (재귀 깊이) | 재귀 호출 결과를 자식에 다시 대입해야 새 노드가 트리에 연결되고, 마지막에 root를 반환하는 구조를 기억하기. 로컬 실행 시 TreeNode 정의 필요 |

풀이 코드는 `solutions/문제번호_영문슬러그.py` 형식으로 저장하세요.
