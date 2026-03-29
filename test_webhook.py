#!/usr/bin/env python3
"""
簡單的 webhook 測試
"""

import requests
import json
from config import LINE_CHANNEL_SECRET

def test_webhook():
    """測試 webhook 端點"""
    url = "http://localhost:8000/webhook"

    # 模擬 LINE webhook payload
    payload = {
        "events": [
            {
                "type": "message",
                "message": {
                    "type": "text",
                    "text": "測試訊息"
                },
                "source": {
                    "type": "user",
                    "userId": "test_user"
                },
                "replyToken": "test_token"
            }
        ]
    }

    headers = {
        "Content-Type": "application/json",
        "X-Line-Signature": "test_signature"  # 實際不會驗證
    }

    try:
        response = requests.post(url, json=payload, headers=headers)
        print(f"Webhook 回應狀態碼: {response.status_code}")
        print(f"回應內容: {response.text}")
        return response.status_code == 200
    except Exception as e:
        print(f"測試失敗: {e}")
        return False

if __name__ == "__main__":
    print("🧪 測試 webhook 端點")
    print("請先在另一個終端運行: python app.py")
    print("-" * 40)

    if test_webhook():
        print("✅ Webhook 測試通過")
    else:
        print("❌ Webhook 測試失敗")