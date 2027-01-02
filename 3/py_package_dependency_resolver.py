def package_dependency_resolver(packages: dict[str, list[str]]) -> list[str]:
    res = []
    while True:
        ready = sorted(p for p in packages if p not in res and all(d in res or d not in packages for d in packages[p]))
        if not ready:
            return res if len(res) == len(packages) else []
        res.extend(ready)

print(package_dependency_resolver({"app": ["database"], "database": ["driver"], "driver": []}))  # Expected: ["driver", "database", "app"]
print(package_dependency_resolver({"A": [], "B": ["A"], "C": ["A", "B"]}))  # Expected: ["A", "B", "C"]
print(package_dependency_resolver({}))  # Expected: []
print(package_dependency_resolver({"X": ["Y"], "Y": ["X"]}))  # Expected: []
print(package_dependency_resolver({"web": [], "api": [], "frontend": ["web"], "backend": ["api"]}))  # Expected: ["api", "web", "backend", "frontend"]
