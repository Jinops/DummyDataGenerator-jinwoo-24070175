import argparse
import itertools
import json
import random

_product_code_counter = itertools.count(1)

DOMAINS = {
    "재고관리": {
        "상품코드": lambda: f"PRD-{next(_product_code_counter):04d}",
        "상품명": lambda: random.choice(
            ["무선 마우스", "기계식 키보드", "노트북 거치대", "USB 허브", "모니터 암",
             "블루투스 스피커", "웹캠", "외장 SSD", "케이블 정리함", "노트북 파우치"]
        ),
        "카테고리": lambda: random.choice(["전자기기", "액세서리", "사무용품"]),
        "수량": lambda: random.randint(0, 500),
        "단가": lambda: random.randint(1000, 150000),
        "창고위치": lambda: random.choice(["A동-1층", "A동-2층", "B동-1층", "B동-2층"]),
        "상태": lambda: random.choice(["재고있음", "품절", "입고예정"]),
    },
}


def generate_record(domain):
    return {field: gen() for field, gen in DOMAINS[domain].items()}


def generate_records(domain, rows):
    return [generate_record(domain) for _ in range(rows)]


def main():
    parser = argparse.ArgumentParser(description="더미 데이터 생성기")
    parser.add_argument("--domain", required=True, choices=DOMAINS.keys(), help="생성할 도메인")
    parser.add_argument("--rows", type=int, default=10, help="생성할 데이터 개수")
    parser.add_argument("--output", default="output.json", help="저장할 JSON 파일 경로")
    args = parser.parse_args()

    records = generate_records(args.domain, args.rows)

    with open(args.output, "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)

    print(f"{args.rows}건 생성 완료 -> {args.output}")


if __name__ == "__main__":
    main()
