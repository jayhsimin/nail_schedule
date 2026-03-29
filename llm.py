import json
from transformers import AutoTokenizer, AutoModelForCausalLM, pipeline
import torch
import time

# 使用 Qwen1.5-1.8B 模型，支援中文和英文
MODEL_NAME = "Qwen/Qwen1.5-1.8B"

# 全局變數來儲存模型和tokenizer
model = None
tokenizer = None
pipe = None

def load_model():
    global model, tokenizer, pipe
    if model is None:
        print("Loading Qwen1.5-1.8B model...")
        start_time = time.time()
        try:
            tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME, trust_remote_code=True)
            model = AutoModelForCausalLM.from_pretrained(
                MODEL_NAME,
                torch_dtype=torch.float16 if torch.cuda.is_available() else torch.float32,
                device_map="auto",
                trust_remote_code=True,
                low_cpu_mem_usage=True
            )
            pipe = pipeline(
                "text-generation",
                model=model,
                tokenizer=tokenizer,
                max_new_tokens=100,  # 減少token數以加快速度
                temperature=0.1,
                do_sample=True,
                pad_token_id=tokenizer.eos_token_id
            )
            load_time = time.time() - start_time
            print(f"Model loaded successfully in {load_time:.2f} seconds!")
        except Exception as e:
            print(f"Model loading failed: {e}")
            raise

def parse_message(message: str) -> dict:
    """
    Use Qwen model to parse the user's message and return intent, datetime, missing_fields.
    """
    try:
        load_model()  # 確保模型已載入

        prompt = f"""你是一個預約助手，請解析用戶的訊息。

用戶訊息："{message}"

請以JSON格式回傳：
{{
  "intent": "booking | cancel | query | modify",
  "datetime": "ISO8601格式或null",
  "missing_fields": ["缺少的資訊清單"]
}}

只回傳JSON，不要其他文字。"""

        start_time = time.time()
        result = pipe(prompt, max_new_tokens=80)[0]['generated_text']  # 減少token
        process_time = time.time() - start_time

        # 提取JSON部分
        json_start = result.find('{')
        json_end = result.rfind('}') + 1
        if json_start != -1 and json_end > json_start:
            json_str = result[json_start:json_end]
            parsed = json.loads(json_str)
            print(f"LLM 處理時間: {process_time:.2f}秒")
            return parsed
        else:
            # 如果沒有找到JSON，返回預設值
            print("LLM 解析失敗，使用預設值")
            return {
                "intent": "query",
                "datetime": None,
                "missing_fields": []
            }
    except Exception as e:
        print(f"LLM 處理錯誤: {e}")
        # 返回安全的預設值
        return {
            "intent": "query",
            "datetime": None,
            "missing_fields": []
        }