def solve_investment_dp():
    total = 100
    step = 20
    n = 4

    amounts = list(range(0, total + step, step))

    g = {
        1: {0: 0, 20: 10, 40: 16, 60: 30, 80: 45, 100: 60},
        2: {0: 0, 20: 14, 40: 14, 60: 32, 80: 43, 100: 50},
        3: {0: 0, 20: 14, 40: 15, 60: 36, 80: 47, 100: 55},
        4: {0: 0, 20: 19, 40: 15, 60: 25, 80: 36, 100: 53},
    }

    dp = {k: {C: float("-inf") for C in amounts} for k in range(1, n + 2)}
    choice = {k: {C: None for C in amounts} for k in range(1, n + 1)}

    for C in amounts:
        dp[n + 1][C] = 0

    for k in range(n, 0, -1):
        for C in amounts:
            best_val = float("-inf")
            best_x = 0

            for x in range(0, C + step, step):
                val = g[k][x] + dp[k + 1][C - x]
                if val > best_val:
                    best_val = val
                    best_x = x
            dp[k][C] = best_val
            choice[k][C] = best_x

    plan = []
    C = total
    for k in range(1, n + 1):
        xk = choice[k][C]
        plan.append(xk)
        C -= xk

    print("Оптимальний розподіл (x1, x2, x3, x4) =", tuple(plan))
    print("Максимальний сумарний приріст =", dp[1][total])

    for k, xk in enumerate(plan, start=1):
        print(f"Підприємство {k}: x{k}={xk}, приріст g{k}(x{k})={g[k][xk]}")

if __name__ == "__main__":
    solve_investment_dp()