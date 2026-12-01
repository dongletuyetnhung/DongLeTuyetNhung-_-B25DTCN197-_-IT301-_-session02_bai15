def _normalize_code(code):
    return code.strip().upper()


def loyal_customers(buyers, min_orders):
    """Trả về list mã khách có từ min_orders đơn trở lên, xếp tăng dần theo mã."""
    
    cleaned_buyers = [_normalize_code(b) for b in buyers]
    result = []

   
    for code in cleaned_buyers:
        if not code:
            continue
        if cleaned_buyers.count(code) >= min_orders and code not in result:
            result.append(code)

    result.sort()
    return result


def loyal_customers_fast(buyers, min_orders):
    """Giải pháp nhanh hơn không dùng set/dict/collections: chuẩn hóa, sắp xếp rồi đếm cụm."""
   
    cleaned_buyers = [_normalize_code(b) for b in buyers if _normalize_code(b)]
    if not cleaned_buyers or min_orders <= 0:
        return []

   
    cleaned_buyers.sort()

    result = []
    current_code = cleaned_buyers[0]
    current_count = 1

   
    for code in cleaned_buyers[1:]:
        if code == current_code:
            current_count += 1
        else:
            if current_count >= min_orders:
                result.append(current_code)
            current_code = code
            current_count = 1

    if current_count >= min_orders:
        result.append(current_code)

    return result


if __name__ == "__main__":
    sample_buyers = ["KH01", "KH02", "KH01", "KH03", "KH01"]
    print("Danh sách đơn:", sample_buyers)
    print("Khách có từ 2 đơn (sửa):", loyal_customers(sample_buyers, 2))
    print("Khách có từ 2 đơn (nhanh):", loyal_customers_fast(sample_buyers, 2))

    edge_cases = [
        (["KH01", "KH01"], 2),
        (["kh03 ", "KH03"], 2),
        (["KH09", "KH09", "KH02", "KH02"], 2),
        (["KH01", "KH01", "KH02"], 2),
        (["KH01", "KH02"], 2),
        ([], 2),
    ]
    for data, threshold in edge_cases:
        print(
            f"Input={data}, min={threshold} -> "
            f"loyal_customers={loyal_customers(data, threshold)} | "
            f"fast={loyal_customers_fast(data, threshold)}"
        )