from flask import Flask, request
from openai import OpenAI
import os

app = Flask(__name__)

# 从环境变量读取密钥（Railway上设置）
client = OpenAI(
    api_key=os.environ.get("DOUBAO_API_KEY"),
    base_url="https://ark.cn-beijing.volces.com/api/v3"
)

MODEL_NAME = "ep-20260705180241-s57gl"

# 知识库
KNOWLEDGE = """
老成都火锅店
营业时间：10:00-23:00
预约电话：13812345678
有3个包间，需提前1天预订
人均消费：120元
招牌菜：酸菜鱼、麻辣香锅、蒜蓉小龙虾
会员充值500送50，1000送150
每周二会员日全场8折
"""

def ai_reply(user_msg):
    """调用AI生成回复"""
    try:
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {"role": "system", "content": f"你是老成都火锅店的微信客服。根据以下店铺知识，用亲切自然的语气回答顾客问题。回答简洁，30-60字。\n{KNOWLEDGE}"},
                {"role": "user", "content": user_msg}
            ],
            temperature=0.7,
            max_tokens=300
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"系统繁忙，请稍后再试。紧急问题请拨打电话13812345678。"

@app.route('/')
def home():
    return "🤖 店小秘AI客服已运行"

@app.route('/chat', methods=['POST'])
def chat():
    """接收消息，返回AI回复"""
    data = request.get_json()
    user_msg = data.get("message", "")
    
    if not user_msg:
        return {"reply": "请输入您的问题~"}
    
    reply = ai_reply(user_msg)
    return {"reply": reply}

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))