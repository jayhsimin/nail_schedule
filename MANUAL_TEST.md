# LINE Bot 手動測試指南

## 🚀 快速開始

### 步驟 1: 啟動應用
```bash
cd C:\Users\USER\Desktop\LINE_robbot
python app.py
```

### 步驟 2: 設定 ngrok (推薦)
1. 下載 ngrok: https://ngrok.com/download
2. 註冊帳號: https://dashboard.ngrok.com/signup
3. 取得 authtoken: https://dashboard.ngrok.com/get-started/your-authtoken
4. 設定 token:
   ```bash
   ngrok config add-authtoken YOUR_TOKEN_HERE
   ```
5. 啟動 tunnel:
   ```bash
   ngrok http 8000
   ```

### 步驟 3: 取得 Webhook URL
ngrok 會顯示類似:
```
Forwarding    https://abc123.ngrok.io -> http://localhost:8000
```

Webhook URL 就是: `https://abc123.ngrok.io/webhook`

### 步驟 4: 更新 LINE Console
1. 前往 https://developers.line.biz/console/
2. 進入您的 Channel (ID: 2009636966)
3. Messaging API 分頁
4. Webhook URL 欄位貼上: `https://abc123.ngrok.io/webhook`

### 步驟 5: 測試
在 LINE 中加入 Bot 並發送訊息測試！

## 🔄 替代方案

如果 ngrok 有問題，可以使用:

### LocalTunnel
```bash
npm install -g localtunnel
lt --port 8000
```

### Serveo
```bash
ssh -R 80:localhost:8000 serveo.net
```

## 🧪 測試訊息

```
我要預約明天下午三點
我有什麼預約？
取消明天的預約
改成晚上六點
```

## ⚠️ 注意

- 首次運行需要 30-60 秒載入 LLM 模型
- 確保網路穩定
- Webhook URL 必須是 HTTPS