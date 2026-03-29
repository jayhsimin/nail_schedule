#!/usr/bin/env python3
"""
快速測試 LINE Bot 功能
"""

from booking import init_db, create_booking, get_user_bookings
from llm import parse_message
from config import LINE_CHANNEL_SECRET, LINE_CHANNEL_ACCESS_TOKEN

def test_database():
    """測試資料庫功能"""
    print("🗄️ 測試資料庫...")
    try:
        init_db()
        # 測試預約
        result = create_booking("test_user", "2026-03-31T14:30:00")
        print(f"✅ 預約測試: {result}")

        # 測試查詢
        bookings = get_user_bookings("test_user")
        print(f"✅ 查詢測試: {len(bookings)} 個預約")
        return True
    except Exception as e:
        print(f"❌ 資料庫測試失敗: {e}")
        return False

def test_llm():
    """測試 LLM 功能"""
    print("🤖 測試 LLM...")
    try:
        result = parse_message("我要預約明天三點")
        print(f"✅ LLM 解析測試: {result}")
        return True
    except Exception as e:
        print(f"❌ LLM 測試失敗: {e}")
        return False

def test_config():
    """測試設定"""
    print("⚙️ 測試設定...")
    try:
        if LINE_CHANNEL_SECRET and LINE_CHANNEL_ACCESS_TOKEN != "your_line_channel_access_token_here":
            print("✅ LINE 設定完整")
            return True
        else:
            print("❌ LINE 設定不完整")
            return False
    except Exception as e:
        print(f"❌ 設定測試失敗: {e}")
        return False

def main():
    print("🧪 LINE Bot 功能測試")
    print("=" * 40)

    tests = [
        ("設定檢查", test_config),
        ("資料庫功能", test_database),
        ("LLM 解析", test_llm),
    ]

    passed = 0
    total = len(tests)

    for name, test_func in tests:
        print(f"\n🔍 執行 {name}...")
        if test_func():
            passed += 1
        print("-" * 30)

    print(f"\n📊 測試結果: {passed}/{total} 通過")

    if passed == total:
        print("🎉 所有測試通過！您的 LINE Bot 準備就緒")
        print("\n🚀 下一步:")
        print("1. 運行 python test_local.py 開始本地測試")
        print("2. 或部署到 Render/Railway")
    else:
        print("⚠️ 部分測試失敗，請檢查設定")

if __name__ == "__main__":
    main()