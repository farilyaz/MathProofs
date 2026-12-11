"""Check the endpoint recurrences independently by computing all fiber endpoints."""


def verify(through=18):
    if not __debug__:
        raise RuntimeError("run the certificate with assertions enabled")
    for order in range(2, 9):
        weights = [1 << i for i in range(order)]
        while len(weights) < through:
            weights.append(sum(weights[-order:]))
        minimum = [0]
        maximum = [0]
        counts = [1]
        shifted = {}
        for size, weight in enumerate(weights, 1):
            old_length = len(minimum)
            minimum.extend([None] * weight)
            maximum.extend([None] * weight)
            bit = 1 << (size - 1)
            for value in range(old_length - 1, -1, -1):
                if minimum[value + weight] is None:
                    minimum[value + weight] = minimum[value] | bit
                maximum[value + weight] = maximum[value] | bit
            counts.append(sum(a & b == 0 for a, b in zip(minimum, maximum)))
            shifted[size] = sum(
                (minimum[weight + u] & maximum[u]) == 0
                for u in range((old_length - 1) // 2 + 1)
            )
            if size <= order:
                assert counts[size] == shifted[size] == 1
            else:
                assert counts[size] - counts[size - 1] == shifted[size - order]
                assert shifted[size] == sum(
                    shifted.get(size - delay, 0) for delay in range(order, 2 * order)
                )
        print(f"Order {order}, endpoint counts verified through {through} weights")


if __name__ == "__main__":
    verify()
