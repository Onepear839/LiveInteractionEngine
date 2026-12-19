class EventDispatcher:
    def __init__(self):
        self.clients = set()

    async def register_client(self, websocket):
        #注册客户端
        self.clients.add(websocket)
        print(f"客户端已注册: {websocket.remote_address},当前连接数: {len(self.clients)}")
    
    async def unregister_client(self, websocket):
        #注销客户端
        self.clients.remove(websocket)
        print(f"客户端已注销: {websocket.remote_address},当前连接数: {len(self.clients)}")

    async def broadcast(self, message):
        #广播消息给所有客户端
        if not self.clients:
            print("没有客户端连接，无法广播消息")
            return

        disconnected_clients = set()
        for client in self.clients:
            try:
                await client.send(message)
                print(f"[发送成功] 目标客户端: {client.remote_address}")
                print(f"[发送内容] {message}")
            except Exception as e:
                print(f"发送消息给客户端 {client.remote_address} 失败: {e}")
                disconnected_clients.add(client)

        # 移除已断开连接的客户端
        for client in disconnected_clients:
            self.clients.remove(client)

        print(f"已广播消息给 {len(self.clients)} 个客户端: {message}")