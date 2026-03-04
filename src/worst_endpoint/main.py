from collections import defaultdict

def worst_endpoint(logs):
    total = defaultdict(int)
    fail = defaultdict(int)

    for ep, status in logs:
        total[ep] += 1
        if status >= 400:
            fail[ep] += 1

    # 比較キー: failure_rate desc, total desc, endpoint asc
    def key(ep):
        rate = fail[ep] / total[ep]
        return (-rate, -total[ep], ep)

    return min(total.keys(), key=key)

# サンプル
logs = [
 ("/login", 200),
 ("/login", 403),
 ("/login", 500),
 ("/search", 500),
 ("/search", 200),
 ("/billing", 404)
]
print(worst_endpoint(logs))  # "/billing"
