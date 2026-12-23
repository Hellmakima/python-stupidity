class SegmentTree:
    def __init__(self, arr):
        self.n = len(arr)
        self.tree = [0] * (4 * self.n)

        if self.n:
            self.build(arr, 0, 0, self.n - 1)

    def __str__(self):
        return self._str('', 0, 0, self.n - 1) if self.n else ''

    def _str(self, prefix='', index=0, start=0, end=0):
        mid = (start + end) // 2

        return (
            (self._str(prefix + '\t', index*2+1, start, mid) + '\n'
            if start < end else '')
            + prefix + str(self.tree[index]) + '\n'
            + (self._str(prefix + '\t', index*2+2, mid+1, end)
            if start < end else '')
        ).rstrip('\n')

    def raw(self, prefix='', index=0):
        return (
            (self._str(prefix + '\t', index*2+1) + '\n' if index*2+1 < len(self.tree) and self.tree[index*2+1] is not None else '')
            + prefix + str(self.tree[index]) + '\n'
            + (self._str(prefix + '\t', index*2+2) if index*2+2 < len(self.tree) and self.tree[index*2+2] is not None else '')
        ).rstrip('\n')

    def build(self, arr, node, start, end):
        if start == end:
            self.tree[node] = arr[start]
            return

        mid = (start + end) // 2

        self.build(arr, 2*node+1, start, mid)
        self.build(arr, 2*node+2, mid+1, end)

        self.tree[node] = max(
            self.tree[2*node+1],
            self.tree[2*node+2]
        )

    def change(self, index, value):
        self._change(index, value, 0, 0, self.n - 1)

    def _change(self, index: int, value: int, node: int, start: int, end: int):
        """
        in any iteration, what does mid indicate? it comes from start and end which come from n which comes from arr so mid is mid of the slice of original arr. and it is so beautiful that we are playing with the shadow of the array that is not even here. we compare index to mid so we chage the right parts of tree. this works because tree's leaves are in seq element of original arr. but after this I am confused coz what do you mean
        """

        if start == end:
            self.tree[node] = value
            return

        mid = (start + end) // 2

        # if index <= mid:
        #     self._change(index, value, 2*node+1, start, mid)
        # else:
        #     self._change(index, value, 2*node+2, mid+1, end)

        if index <= mid:
            self._change(index, value, 2*node+1, start, mid)
        else:
            self._change(index, value, 2*node+2, mid+1, end)

        c1 = node*2 + 1
        c2 = node*2 + 2
        self.tree[node] = max(self.tree[c1], self.tree[c2])


def main():
    # l = [2, 5, 4, 7]
    # st = SegmentTree(l)
    # print(l)
    # print(st.tree[:7])
    # print(st)
    # print('#'*23)
    # st.change(3, 4)
    # print(st.tree[:7])
    # print(st)
    # print('#'*23)
    # # [7, 5, 7, 2, 5, 4, 7]

    arr = [12, -5, 38, 7, 0, 91, -23, 45, 16, 72, 3, -8, 54]

    st = SegmentTree(arr)

    print("INITIAL TREE")
    print(st)

    changes = [
        (5, -100),
        (0, 150),
        (12, 200),
        (7, -50),
        (2, 999),
        (0, -999),
        (12, -200),
        (6, 1000),
    ]

    for index, value in changes:
        print("\n" + "#" * 40)
        print(f"CHANGE: arr[{index}] = {value}")
        st.change(index, value)
        print(st)
        print(f"Current maximum: {st.tree[0]}")

# in a heap, the storage itself is data, in rangesd trees, data and value are stored separately.

























# # Trie data structure
# from dataclasses import dataclass

# @dataclass
# class Node:
#     value: int
#     start: int
#     end: int
#     left: Node | None = None
#     right: Node | None = None
#     def __str__(self):
#         return self._str()

#     def _str(self, prefix=''):
#         return (
#             (self.left._str(prefix + '\t') + '\n' if self.left else '')
#             + prefix + str(self.value) + '\n'
#             + (self.right._str(prefix + '\t') if self.right else '')
#         ).rstrip('\n')

# def rangify(l: list[int]):
#     l = [Node(x, i, i) for i, x in enumerate(l)]

#     while len(l) > 1:
#         a = []
#         for i in range(0, len(l), 2):
#             v1 = l[i]
#             v2 = l[i+1] if i+1 < len(l) else None

#             if v2 is None:
#                 a.append(v1)
#             else:
#                 node = Node(
#                     value=max(v1.value, v2.value),
#                     start=v1.start,
#                     end=v2.end,
#                     left=v1,
#                     right=v2
#                 )
#                 a.append(node)

#         l = a

#     return l[0]
# def get_max(root, start, end):
#     print(root.value if root else 'None')
#     if root is None:
#         return float("-inf")
#     if root.start > end or root.end < start:
#         return float("-inf")
#     if start <= root.start and root.end <= end:
#         return root.value
#     return max(get_max(root.left, start, end), get_max(root.right, start, end))

# def main():
#     l = [-23,34,32,55,34,-12,1111,-9,12,356,-26452,-453,2,5,4,7]
#     root = rangify(l)
#     # print(root.value)
#     print(root)
#     print(get_max(root, 1, 2))