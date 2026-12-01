from than_thiet import loyal_customers, loyal_customers_fast


def run_tests():
   
    buyers_5 = ["KH01", "KH02", "KH01", "KH03", "KH01"]
    snapshot_5 = list(buyers_5)
    assert loyal_customers(buyers_5, 2) == ["KH01"]
    assert loyal_customers_fast(buyers_5, 2) == ["KH01"]
    assert buyers_5 == snapshot_5

    
    buyers_none = ["KH01", "KH02", "KH03"]
    assert loyal_customers(buyers_none, 2) == []
    assert loyal_customers_fast(buyers_none, 2) == []

    
    assert loyal_customers([], 2) == []
    assert loyal_customers_fast([], 2) == []

    
    assert loyal_customers(["KH01", "KH01"], 2) == ["KH01"]
    assert loyal_customers_fast(["KH01", "KH01"], 2) == ["KH01"]

    noisy = ["KH03", "KH01", "kh03 ", "KH02", " kh01", "KH03"]
    assert loyal_customers(noisy, 2) == ["KH01", "KH03"]
    assert loyal_customers_fast(noisy, 2) == ["KH01", "KH03"]

    unordered = ["KH09", "KH09", "KH02", "KH02"]
    assert loyal_customers(unordered, 2) == ["KH02", "KH09"]
    assert loyal_customers_fast(unordered, 2) == ["KH02", "KH09"]

    print("Tat ca cac kiem thu deu dat!")


if __name__ == "__main__":
    run_tests()