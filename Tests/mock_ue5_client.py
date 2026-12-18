import asyncio
import json
import websockets

SERVER_URI = "ws://127.0.0.1:8765"

#print("正在连接到WebSocket服务器...")
async def main():
    print("正在连接到WebSocket服务器...")

    async with websockets.connect(SERVER_URI) as websocket:

        #告诉服务器：我是UE5客户端
        await websocket.send(json.dumps({"client_type": "subscriber"}))

        print("连接成功！开始接收直播事件。")

        #持续接收消息
        async for message in websocket:
            try:
                event = json.loads(message)
                print("\n========== 收到直播事件 ==========")
                print(f"事件类型：{event.get('event_type')}")
                print(f"用户昵称：{event.get('username')}")
                print(f"礼物名称：{event.get('gift_name')}")
                print(f"礼物数量：{event.get('count')}")
                print("==================================")
            except json.JSONDecodeError:
                print("收到非JSON格式的消息:", message)
if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("UE5客户端已停止接收事件。")