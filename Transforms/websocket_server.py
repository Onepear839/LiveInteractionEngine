import asyncio
import json
import websockets
async def handle_client(websocket):
    #handle things
    print("connected!")

    try:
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
    
    except websockets.exceptions.ConnectionClosed:
        print("客户端已断开连接")

async def main():
    async with websockets.serve(
        handle_client, "localhost", 8765
    ):
        print("LiveInteractionEngine WebSocket服务器已启动，监听端口8765")
        await asyncio.Future()  # 运行直到手动停止
if __name__ == "__main__":
    asyncio.run(main())