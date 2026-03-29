#!/usr/bin/env python3
"""
LINE Bot 本地測試腳本
使用 ngrok 將本地端口暴露到公網，讓 LINE 可以訪問
"""

import subprocess
import time
import signal
import sys
from pyngrok import ngrok
import os

def start_ngrok(port=8000):
    """啟動 ngrok tunnel"""
    print("啟動 ngrok tunnel...")
    try:
        # 直接設定 authtoken
        ngrok.set_auth_token("3Bd3LJRFuWO4j65hYgBC4yG0vHq_6xkwY2PwJFhc78DFbVTtv")

        # 設定 ngrok
        tunnel = ngrok.connect(port, "http")
        public_url = tunnel.public_url
        print(f"✅ ngrok tunnel 建立成功!")
        print(f"🌐 公網 URL: {public_url}")
        print(f"🔗 Webhook URL: {public_url}/webhook")
        return public_url
    except Exception as e:
        print(f"❌ ngrok 啟動失敗: {e}")
        print("\n🔄 嘗試替代方案...")
        return start_alternative_tunnel(port)

def start_alternative_tunnel(port=8000):
    """替代的 tunnel 方案"""
    print("嘗試使用替代 tunnel 服務...")

    try:
        # 使用 localtunnel 或其他服務
        import subprocess
        print("💡 建議安裝 localtunnel:")
        print("npm install -g localtunnel")
        print(f"然後運行: lt --port {port}")
        print("並使用顯示的 URL + /webhook")
        return None
    except:
        print("❌ 無法啟動替代 tunnel")
        print("\n📋 手動設定步驟:")
        print("1. 下載 ngrok: https://ngrok.com/download")
        print("2. 註冊帳號並取得 authtoken")
        print("3. 設定 authtoken: ngrok config add-authtoken YOUR_TOKEN")
        print(f"4. 運行: ngrok http {port}")
        print("5. 使用顯示的 URL + /webhook 更新 LINE Console")
        return None

def start_fastapi():
    """啟動 FastAPI 應用"""
    print("啟動 FastAPI 應用...")
    try:
        # 使用 subprocess 啟動 FastAPI
        process = subprocess.Popen(
            [sys.executable, "app.py"],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            bufsize=1,
            universal_newlines=True
        )
        print("✅ FastAPI 應用啟動中...")
        return process
    except Exception as e:
        print(f"❌ FastAPI 啟動失敗: {e}")
        return None

def main():
    print("🚀 LINE Bot 本地測試啟動")
    print("=" * 50)

    # 檢查環境變數
    from config import LINE_CHANNEL_SECRET, LINE_CHANNEL_ACCESS_TOKEN
    if not LINE_CHANNEL_SECRET or LINE_CHANNEL_ACCESS_TOKEN == "your_line_channel_access_token_here":
        print("❌ 請先設定 LINE_CHANNEL_ACCESS_TOKEN 環境變數")
        return

    # 啟動 FastAPI
    fastapi_process = start_fastapi()
    if not fastapi_process:
        return

    # 等待應用啟動
    print("⏳ 等待應用完全啟動 (約 30-60 秒載入模型)...")
    time.sleep(10)  # 給點時間讓應用啟動

    # 啟動 ngrok
    public_url = start_ngrok(8000)
    if not public_url:
        fastapi_process.terminate()
        return

    print("\n" + "=" * 50)
    print("🎯 測試步驟:")
    print("1. 複製以下 Webhook URL:")
    print(f"   {public_url}/webhook")
    print("2. 前往 LINE Developers Console")
    print("3. 在 Messaging API 分頁更新 Webhook URL")
    print("4. 在 LINE 中加入您的 Bot 並發送訊息測試")
    print("\n" + "=" * 50)
    print("按 Ctrl+C 停止測試")

    try:
        # 保持運行並監控進程
        while True:
            if fastapi_process.poll() is not None:
                print("❌ FastAPI 應用已停止")
                break
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n🛑 正在停止測試...")
    finally:
        # 清理
        ngrok.kill()
        if fastapi_process and fastapi_process.poll() is None:
            fastapi_process.terminate()
            fastapi_process.wait()
        print("✅ 測試結束")

if __name__ == "__main__":
    main()