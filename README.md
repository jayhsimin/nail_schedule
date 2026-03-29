# LINE 預約機器人 (LINE Booking Bot)

一個使用自然語言處理的 LINE Bot，讓使用者可以預約、查詢、取消和修改預約。

## 功能

- 自然語言預約 (e.g., "我要預約明天下午三點")
- 查詢預約
- 取消預約
- 修改預約
- 對話式補問 (e.g., 缺少時間時自動詢問)

## 技術棧

- **Backend**: FastAPI (Python)
- **Database**: SQLite
- **AI**: Qwen1.5-1.8B (Hugging Face, 免費本地模型)
- **Messaging**: LINE Messaging API
- **Deployment**: Render / Railway (免費 tier)

## 環境設定

1. 複製此專案
2. 安裝依賴: `pip install -r requirements.txt`
3. 建立 `.env` 文件:

```
LINE_CHANNEL_SECRET=your_line_channel_secret
LINE_CHANNEL_ACCESS_TOKEN=your_line_channel_access_token
```

**注意**: 現在使用免費的 Hugging Face Qwen1.5-1.8B 模型，無需 OpenAI API Key！

## LINE Bot 設定

1. 前往 [LINE Developers Console](https://developers.line.biz/)
2. 建立新 Channel (Messaging API)
3. 取得 Channel Secret 和 Channel Access Token
4. 設定 Webhook URL: `https://your-app-url.onrender.com/webhook`

## 部署到 Render

1. 註冊 [Render](https://render.com/)
2. 建立新 Web Service
3. 連接 GitHub 倉庫
4. 設定環境變數 (同上 .env)
5. 部署

## 部署到 Railway

1. 註冊 [Railway](https://railway.app/)
2. 建立新專案
3. 連接 GitHub 倉庫
4. 設定環境變數
5. 部署

## 🧪 本地測試

### 自動測試 (推薦)
```bash
python test_local.py
```
這個腳本會：
- 啟動 FastAPI 應用
- 自動載入 LLM 模型
- 啟動 ngrok tunnel
- 提供 Webhook URL

### 手動測試
```bash
# 1. 安裝 ngrok (如果沒有)
pip install pyngrok

# 2. 啟動應用
python app.py

# 3. 新開終端視窗，啟動 ngrok
ngrok http 8000

# 4. 複製 ngrok 提供的 URL
# 5. 更新 LINE Console 的 Webhook URL
```

### 測試步驟
1. 運行測試腳本
2. 複製顯示的 Webhook URL
3. 在 LINE Developers Console 更新 Webhook URL
4. 在 LINE 中加入您的 Bot
5. 發送測試訊息：
   - "我要預約明天下午三點"
   - "我有什麼預約？"
   - "取消明天的預約"

## 資料庫

專案使用 SQLite，schema 在 `schema.sql`。

## 測試案例

1. "我要預約明天下午三點" → 預約成功
2. "我要預約明天" → 詢問時間
3. "取消我明天的預約" → 取消成功
4. "我有什麼預約？" → 列出預約
5. "改成晚上六點" → 修改成功

## 注意事項

- 使用免費的 Hugging Face Qwen1.5-1.8B 模型進行自然語言處理
- SQLite 適合小型應用，生產環境可考慮升級
- 模型首次載入需要時間，請耐心等待
- 確保部署環境有足夠RAM (建議至少2GB)