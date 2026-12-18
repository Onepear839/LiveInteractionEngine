import asyncio
import json
import uuid
from datetime import datetime,timezone
import random

import websockets

SERVER_URI = "ws://localhost:8765"

#模拟观众
VIEWERS = ["Alice", "Bob", "Charlie", "David", "Eve"]

#模拟礼物
GIFTS = [
    {"gift_name": "玫瑰花", "count": 1},
    {"gift_name": "巧克力", "count": 2},
    {"gift_name": "泰迪熊", "count": 1},
    {"gift_name": "钻石", "count": 5},
    {"gift_name": "跑车", "count": 1}
]

async def send_gift(websocket, username, gift):
    event = {
        "event_id": str(uuid.uuid4()),
        "platform": "douyin",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "event_type": "gift",
        "username": username,
        "gift_name": gift["gift_name"],
        "count": gift["count"]
    }
    message = json.dumps(event, ensure_ascii=False)
    await websocket.send(message)
    print(f"已发送礼物事件: {message} 送出{gift['count']}个{gift['gift_name']}")

async def main():
    print("正在连接到WebSocket服务器...")

    async with websockets.connect(SERVER_URI) as websocket:

        await websocket.send(json.dumps({"client_type": "publisher"}))
        print("连接成功！开始模拟发送礼物事件。")

        while True:
            # 随机选择一个观众和礼物
            username = random.choice(VIEWERS)
            gift = random.choice(GIFTS)

            # 发送礼物事件
            await send_gift(websocket, username, gift)

            # 等待一段时间再发送下一个事件
            await asyncio.sleep(random.uniform(1, 5))  # 随机等待1到5秒

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("模拟礼物发送已停止。")
