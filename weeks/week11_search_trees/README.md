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
| 12-06 | 450 Delete Node in a BST | Tree, Binary Search Tree, Binary Tree | Medium | 50min | 삭제할 값이 현재 값보다 작으면 왼쪽, 크면 오른쪽으로 재귀 탐색해 결과를 자식에 다시 연결. 삭제할 노드를 찾으면 자식이 없거나 한쪽만 있을 때는 그 자식(또는 None)으로 대체하고, 자식이 둘이면 오른쪽 서브트리의 최솟값(후속자) 값을 현재 노드에 복사한 뒤 오른쪽 서브트리에서 그 후속자를 재귀 삭제 | 시간 O(h) (균형이면 O(log n), 최악 O(n)), 공간 O(h) (재귀 깊이) | 자식이 둘인 경우에는 후속자 값을 복사한 뒤 후속자 노드를 다시 삭제해야 함을 기억하기. 왼쪽 서브트리의 최댓값(전임자)을 써도 되고, 자식이 한쪽만 있을 때 반환값을 부모에 다시 연결하는 구조가 핵심. |
| 12-06 | 98 Validate Binary Search Tree | Tree, Depth-First Search, Binary Search Tree, Binary Tree | Medium | 35min | 각 노드가 가져야 하는 값의 범위(min_val, max_val)를 재귀로 내려보내며 검사. 현재 값이 범위 밖이면 False, 왼쪽 자식에는 최대 범위를 현재 값으로, 오른쪽 자식에는 최소 범위를 현재 값으로 좁혀 전달하고 양쪽 모두 만족해야 True | 시간 O(n), 공간 O(h) (재귀 깊이) | 부모-자식 값만 비교하면 안 되고 조상 전체의 범위를 내려보내야 함을 기억하기(왼쪽 서브트리의 오른쪽 자손이 루트보다 큰 경우). 중복 값은 허용되지 않으므로 부등호에 등호를 넣지 않음. 중위 순회가 오름차순인지 확인하는 방법으로도 가능 |
| 12-06 | 783 Minimum Distance Between BST Nodes | Tree, Depth-First Search, Binary Search Tree, Binary Tree | Easy | 45min | BST의 중위 순회가 오름차순이라는 성질을 이용해, 중위 순회 중 직전에 방문한 값(prev_value)과 현재 값의 차이를 계산하며 최솟값(min_distance)을 갱신. 정렬된 순서에서는 인접한 값끼리의 차이가 최소이므로 리스트 없이 한 번의 순회로 해결 | 시간 O(n), 공간 O(h) (재귀 깊이) | 최소 차이는 항상 중위 순회에서 인접한 두 값 사이에서 나오므로 모든 쌍을 비교할 필요가 없음을 기억하기. prev_value를 None으로 시작해 첫 노드를 따로 처리해야 하고, 230과 같은 중위 순회 활용 문제 |
| 12-07 | 235 Lowest Common Ancestor of a Binary Search Tree | Tree, Depth-First Search, Binary Search Tree, Binary Tree | Medium | 25min | BST 성질을 이용해 현재 노드 값이 p, q 둘보다 모두 크면 왼쪽, 둘보다 모두 작으면 오른쪽으로 내려가고, 그렇지 않으면(p와 q가 양쪽으로 갈리거나 둘 중 하나와 같으면) 현재 노드가 LCA이므로 반환 | 시간 O(h) (균형이면 O(log n), 최악 O(n)), 공간 O(h) (재귀 깊이) | 일반 이진 트리의 LCA(236)처럼 양쪽 서브트리를 모두 탐색하지 않고 값 비교만으로 한쪽으로 내려갈 수 있음을 기억하기. p나 q가 다른 쪽의 조상인 경우도 같은 조건(else)에서 처리됨. 재귀 대신 while 반복문으로 쓰면 공간 O(1) |
| 12-07 | 938 Range Sum of BST | Tree, Depth-First Search, Binary Search Tree, Binary Tree | Easy | 25min | 재귀 DFS로 현재 값이 low보다 작으면 오른쪽 서브트리만, high보다 크면 왼쪽 서브트리만 탐색해 범위 밖 가지를 건너뛰고, 범위 안이면 값을 더한 뒤 양쪽 서브트리를 모두 탐색 | 시간 O(n) (최악), 공간 O(h) (재귀 깊이) | BST 성질로 범위 밖 서브트리를 가지치기(pruning)할 수 있음을 기억하기. 범위 안일 때만 값을 더하고 양쪽을 모두 탐색해야 함 |
| 12-08 | 108 Convert Sorted Array to Binary Search Tree | Array, Divide and Conquer, Tree, Binary Search Tree, Binary Tree | Easy | 20min | 정렬된 배열의 가운데 원소를 루트로 삼고, 왼쪽 구간은 왼쪽 서브트리, 오른쪽 구간은 오른쪽 서브트리로 재귀 구성(분할 정복). 구간이 비면(left > right) None을 반환하여 높이가 균형 잡힌 BST를 만듦 | 시간 O(n), 공간 O(log n) (재귀 깊이, 결과 트리 제외) | 가운데를 루트로 잡아야 양쪽 크기가 비슷해져 높이 균형이 맞는다는 점을 기억하기. 슬라이싱(nums[:mid])을 쓰면 복사 비용이 생기므로 인덱스(left, right)로 구간을 넘기는 방식이 효율적. 로컬 실행 시 TreeNode 정의 필요 |
| 12-08 | 110 Balanced Binary Tree | Tree, Depth-First Search, Binary Tree | Easy | 20min | 후위 순회 DFS로 각 노드의 서브트리 높이를 구하되, 왼쪽·오른쪽 높이 차가 1을 넘거나 이미 하위에서 불균형(-1)이 발견되면 -1을 위로 전달. 최종 반환값이 -1이 아니면 균형 이진 트리 | 시간 O(n), 공간 O(h) (재귀 깊이) | 높이를 구하는 함수와 균형 검사를 분리하면 노드마다 높이를 다시 계산해 O(n²)이 되므로, 높이 반환값에 불균형 신호(-1)를 함께 담아 한 번의 순회로 해결하는 방식을 기억하기. 104 Maximum Depth의 확장 문제 |
| 12-09 | 1382 Balance a Binary Search Tree | Divide and Conquer, Greedy, Tree, Depth-First Search, Binary Search Tree, Binary Tree | Medium | 35min | 중위 순회로 BST의 값을 오름차순 리스트에 모은 뒤, 가운데 원소를 루트로 삼아 왼쪽·오른쪽 구간을 재귀로 구성해 높이가 균형 잡힌 BST를 새로 만듦(108과 같은 방식) | 시간 O(n), 공간 O(n) (리스트 + 재귀 깊이) | 기존 노드를 회전시키지 않고 "정렬 리스트 → 균형 BST" 변환으로 단순화할 수 있음을 기억하기(230 중위 순회 + 108 구성의 조합). 새 노드를 만들기 때문에 공간이 O(n) 필요. 로컬 실행 시 TreeNode 정의 필요 |

풀이 코드는 `solutions/문제번호_영문슬러그.py` 형식으로 저장하세요.
