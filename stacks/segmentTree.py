class SegmentTree:
    # ---- 여기를 고치세요 ----

    # 세그먼트 트리의 쿼리에서 적용할 연산.
    # 연산을 a*b라고 하면, (a*b)*c = a*(b*c)를 만족해야 한다. (결합법칙)
    @staticmethod
    def oper(a, b):
        return a + b

    # 위 연산에 대한 항등원 e; a*e = e*a = a를 만족해야 한다.
    # ex) 연산이 max라면 -float('inf')
    @staticmethod
    def identity():
        return 0

    # -----------------------

    def __init__(self, arr):
        self.size = n = len(arr)
        self.tree = [0] * len(arr) + arr
        for i in range(n - 1, 0, -1): self.tree[i] = SegmentTree.oper(self.tree[i * 2], self.tree[i * 2 + 1])

    def query(self, l, r):
        tree = self.tree
        l, r = l + self.size, r + self.size
        resl = SegmentTree.identity()
        resr = SegmentTree.identity()
        while l < r:
            if l & 1: resl = SegmentTree.oper(resl, tree[l]); l += 1
            if r & 1: resr = SegmentTree.oper(tree[r - 1], resr); r -= 1
            l >>= 1;
            r >>= 1
        return SegmentTree.oper(resl, resr)

    def update(self, idx, value):
        tree = self.tree
        idx += self.size
        tree[idx] = value
        while idx:
            tree[idx // 2] = SegmentTree.oper(tree[idx], tree[idx ^ 1])
            idx >>= 1