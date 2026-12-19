import asyncio
import json
import websockets

from Core.event_dispatcher import EventDispatcher

dispatcher = EventDispatcher()

HOST = "127.0.0.1"
PORT = 8765

async def handle_client(websocket):
    #处理不同类型客户端连接

    client_type = None

    try:
        #等待客户端发送类型信息
        message = await asyncio.wait_for(websocket.recv(), timeout=10)

        data = json.loads(message)
        client_type = data.get("client_type")

        if client_type == "publisher":
            print("Publisher已连接")

        elif client_type == "subscriber":
            await dispatcher.register_client(websocket)
            print("Subscriber已连接")
        else:
            print("未知客户端类型，关闭连接")
            await websocket.close()
            return

        async for message in websocket:
            if client_type == "publisher":
                try:
                    event = json.loads(message)

                    print("\n========== 收到直播事件 ==========")
                    print(f"事件类型：{event.get('event_type')}")
                    print(f"用户昵称：{event.get('username')}")
                    print(f"礼物名称：{event.get('gift_name')}")
                    print(f"礼物数量：{event.get('count')}")
                    print("==================================")

                    #将事件广播给所有订阅者
                    await dispatcher.broadcast(message)

                except json.JSONDecodeError:
                    print("收到非JSON格式的消息:", message)
    except asyncio.TimeoutError:
        print("客户端身份认证超时，关闭连接")

    except websockets.exceptions.ConnectionClosed:
        print("客户端已断开连接")

    finally:
        if client_type == "subscriber":
            await dispatcher.unregister_client(websocket)
            print("Subscriber已断开连接")

async def main():
    async with websockets.serve(
        handle_client, 
        HOST, 
        PORT
    ):
        print("LiveInteractionEngine WebSocket服务器已启动，监听端口:", PORT)
        await asyncio.Future()  # 运行直到手动停止
if __name__ == "__main__":
    asyncio.run(main())