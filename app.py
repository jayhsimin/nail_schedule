from fastapi import FastAPI, Request, HTTPException
from linebot.exceptions import InvalidSignatureError
from linebot.models import MessageEvent, TextMessage
from webhook import handler, handle_message
from booking import init_db
from llm import load_model  # 預載入模型
import uvicorn

app = FastAPI()

@app.on_event("startup")
def startup_event():
    init_db()
    # 嘗試預載入 LLM 模型 (非阻塞)
    try:
        print("正在載入 LLM 模型...")
        load_model()
        print("✅ LLM 模型預載入成功")
    except Exception as e:
        print(f"⚠️  LLM 模型載入失敗，將在需要時載入: {e}")
        print("應用仍會正常運行")

@app.post("/webhook")
async def webhook(request: Request):
    try:
        # Get request body
        body = await request.body()
        signature = request.headers.get('X-Line-Signature', '')

        # 處理 webhook
        handler.handle(body.decode('utf-8'), signature)

        # 總是返回 200
        return {"status": "ok"}

    except InvalidSignatureError:
        print("無效的簽名")
        # 即使簽名無效，也返回 200 避免重試
        return {"status": "ok"}
    except Exception as e:
        print(f"Webhook 處理錯誤: {e}")
        # 返回 200 避免 LINE 重試
        return {"status": "ok"}

@handler.add(MessageEvent, message=TextMessage)
def handle_text_message(event):
    try:
        # 立即回覆，避免超時
        quick_reply = "正在處理您的請求..."
        line_bot_api.reply_message(
            event.reply_token,
            TextSendMessage(text=quick_reply)
        )

        # 非同步處理實際邏輯
        import threading
        def process_message():
            try:
                handle_message(event)
            except Exception as e:
                print(f"訊息處理錯誤: {e}")
                # 如果需要，可以發送錯誤訊息
                try:
                    line_bot_api.reply_message(
                        event.reply_token,
                        TextSendMessage(text="抱歉，系統目前有問題，請稍後再試。")
                    )
                except:
                    pass

        # 啟動背景處理
        thread = threading.Thread(target=process_message)
        thread.daemon = True
        thread.start()

    except Exception as e:
        print(f"立即回覆失敗: {e}")
        # 確保至少有回應
        try:
            line_bot_api.reply_message(
                event.reply_token,
                TextSendMessage(text="收到您的訊息，正在處理中...")
            )
        except Exception as e2:
            print(f"最終回覆也失敗: {e2}")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)