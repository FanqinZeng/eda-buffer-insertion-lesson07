"""Implement the decision and use the teacher's three edge estimates.
补全超限判据。运行后逐项通过自检。
"""
def needs_buffer(slew, limit):
    # TODO: apply the teacher's absolute tolerance of one billionth.
    # 提示：相等与容差内均应通过。
    return False

assert not needs_buffer(99, 99), 'equality / 相等'
assert not needs_buffer(99, 98.9999999995), 'inside tolerance / 容差内'
assert needs_buffer(99, 98.999999998), 'outside tolerance / 容差外'
for limit, expected in [(8, 3), (96, 1), (99, 0)]:
    count = sum(needs_buffer(s, limit) for s in [44, 99, 95.04])
    assert count == expected, (limit, count, expected)
    print(limit, count)
