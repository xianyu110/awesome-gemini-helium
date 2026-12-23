#!/usr/bin/env python3
"""用 OpenAI 兼容接口调用 gemini-helium。

环境变量：
    TRYALLAPI_KEY=你的 TryAllAPI 密钥
    TRYALLAPI_BASE_URL=https://tryallapi.com/v1   # 国内节点：https://api.tryallapi.com/v1

说明：实际扣费 = unit_price × 令牌分组倍率，请以模型实测专页与调用当日页面为准。
"""
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["TRYALLAPI_KEY"],
    base_url=os.environ.get("TRYALLAPI_BASE_URL", "https://tryallapi.com/v1"),
)

resp = client.chat.completions.create(
    model="gemini-helium",
    messages=[
        {"role": "system", "content": "你是严谨、可验证的技术助手，输出要给出依据。"},
        {"role": "user", "content": '把一份 200 页技术文档拆成 12 个独立子任务并行抽取要点，输出主代理汇总表与冲突项清单；先给执行计划'},
    ],
)
print(resp.choices[0].message.content)
