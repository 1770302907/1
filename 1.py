import openai

# 模拟不同平台的 Prompt 模板，体现“多 Agent”思维
PLATFORM_PROMPTS = {
    "instagram": "你是一位 INS 精致生活博主，擅长使用感性词汇、Emoji，并生成相关的 Hashtags。输出字数控制在 100 字以内。",
    "twitter": "你是一位科技数码博主，推文风格简练且富有争议性或吸引力，擅长使用短句。字数严格控制在 280 字符内。",
    "red_book": "你是一位小红书种草达人，标题要吸引人（含 Emoji），正文多用感叹号，结尾要有关键词标签，语气要亲切。"
}

class MarketingOrchestrator:
    def __init__(self, api_key):
        self.api_key = api_key
        openai.api_key = self.api_key

    def generate_copy(self, product_info, platform, language="中文"):
        """
        调用 Sub-Agent 逻辑生成特定平台的文案
        """
        system_prompt = PLATFORM_PROMPTS.get(platform, "你是一位全能营销专家。")
        user_content = f"产品信息：{product_info}\n请使用{language}生成文案。"

        response = openai.ChatCompletion.create(
            model="gpt-4-turbo",  # 或使用申请的特定大模型
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_content}
            ],
            temperature=0.7
        )
        return response.choices[0].message.content

    def run_campaign(self, product_info, platforms, languages):
        """
        核心逻辑流：多平台、多语言并行生成
        """
        results = {}
        for lang in languages:
            results[lang] = {}
            for plat in platforms:
                print(f"正在生成 [{lang}] - [{plat}] 平台的营销文案...")
                copy = self.generate_copy(product_info, plat, lang)
                results[lang][plat] = copy
        return results

# --- 使用示例 ---
if __name__ == "__main__":
    # 模拟输入：一款智能降噪耳机
    product_data = "产品名称：ZenBuds Pro。卖点：-45dB 主动降噪，50小时超长续航，极简哑光设计。"
    
    # 实例化主控 Agent
    orchestrator = MarketingOrchestrator(api_key="YOUR_API_KEY")
    
    # 执行任务：生成中文和英文，适配 INS 和 Twitter
    campaign_output = orchestrator.run_campaign(
        product_info=product_data,
        platforms=["instagram", "twitter", "red_book"],
        languages=["中文", "English"]
    )

    # 打印结果
    for lang, plats in campaign_output.items():
        print(f"\n--- {lang} 渠道成果 ---")
        for plat, text in plats.items():
            print(f"[{plat.upper()}]:\n{text}\n")