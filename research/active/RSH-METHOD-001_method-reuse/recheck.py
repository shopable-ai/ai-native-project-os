"""只读复验分流。输入由项目提供，不自行断言证据有效或影响范围完整。"""
import json
import sys


def split_cases(rows):
    if not isinstance(rows, list) or not rows:
        raise ValueError("需要非空验收项数组")
    groups = {"可沿用": [], "待复验": [], "待修复": []}
    seen = set()
    for row in rows:
        if not isinstance(row, dict):
            raise ValueError("每项需要一个对象")
        key = row.get("id")
        if not isinstance(key, str) or not key.strip() or key.strip() in seen:
            raise ValueError("ID 为空或重复")
        key = key.strip()
        seen.add(key)
        proof = row.get("evidence")
        if row.get("status") == "failed":
            group = "待修复"
        elif (row.get("status") == "passed" and row.get("affected") is False
              and row.get("verified") is True and isinstance(proof, str) and proof.strip()):
            group = "可沿用"
        else:
            group = "待复验"
        groups[group].append(key)
    return groups


def demo():
    return [{"id": str(i), "status": "passed" if i <= 80 else "failed",
             "evidence": f"fixture-{i}", "verified": True, "affected": i <= 8}
            for i in range(1, 101)]


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--demo"]):
        sys.exit("用法：加 --demo 或从标准输入提供 JSON 数组")
    try:
        result = split_cases(demo() if sys.argv[1:] else json.load(sys.stdin))
    except ValueError as error:
        sys.exit(str(error))
    print("模拟数据" if sys.argv[1:] else "按输入声明分流，未执行验收")
    for name, ids in result.items():
        print(name, len(ids), ", ".join(ids))
