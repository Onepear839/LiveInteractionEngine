
#include "LiveInteractionSubsystem.h"

#include "IWebSocket.h"
#include "WebSocketsModule.h"
#include "Async/Async.h"
#include "Dom/JsonObject.h"
#include "Serialization/JsonReader.h"
#include "Serialization/JsonSerializer.h"

void ULiveInteractionSubsystem::ConnectToServer(const FString& ServerURL)
{
    if (WebSocket.IsValid())
    {
        return;
    }

    WebSocket = FWebSocketsModule::Get().CreateWebSocket(ServerURL);
    UE_LOG(LogTemp, Warning, TEXT("正在连接WebSocket服务器: %s"), *ServerURL);

    TWeakObjectPtr<ULiveInteractionSubsystem> WeakThis(this);

    WebSocket->OnConnected().AddLambda([WeakThis]()
        {
            AsyncTask(ENamedThreads::GameThread, [WeakThis]()
                {
                    if (!WeakThis.IsValid() || !WeakThis->WebSocket.IsValid())
                    {
                        return;
                    }

                    WeakThis->OnConnected.Broadcast();

                    WeakThis->WebSocket->Send(
                        TEXT("{\"client_type\":\"subscriber\"}")
                    );
                });
        });

    WebSocket->OnConnectionError().AddLambda([WeakThis](const FString& Error)
        {
            AsyncTask(ENamedThreads::GameThread, [WeakThis, Error]()
                {
                    if (!WeakThis.IsValid())
                    {
                        return;
                    }

                    WeakThis->OnConnectionError.Broadcast(Error);
                });
        });

    WebSocket->OnMessage().AddLambda([WeakThis](const FString& Message)
        {
            UE_LOG(LogTemp, Warning, TEXT("收到WebSocket原始消息: %s"), *Message);
            AsyncTask(ENamedThreads::GameThread, [WeakThis, Message]()
                {
                    if (!WeakThis.IsValid())
                    {
                        return;
                    }

                    WeakThis->OnMessageReceived.Broadcast(Message);
                });
        });

    WebSocket->Connect();
}

void ULiveInteractionSubsystem::Deinitialize()
{
    DisconnectFromServer();

    Super::Deinitialize();
}

bool ULiveInteractionSubsystem::ParseGiftMessage(
    const FString& JsonString,
    FString& Username,
    FString& GiftName,
    int32& Count
)
{
    TSharedPtr<FJsonObject> JsonObject;

    TSharedRef<TJsonReader<>> Reader =
        TJsonReaderFactory<>::Create(JsonString);

    if (!FJsonSerializer::Deserialize(Reader, JsonObject) || !JsonObject.IsValid())
    {
        UE_LOG(LogTemp, Warning, TEXT("JSON解析失败"));
        return false;
    }

    if (!JsonObject->TryGetStringField(TEXT("username"), Username))
    {
        return false;
    }

    if (!JsonObject->TryGetStringField(TEXT("gift_name"), GiftName))
    {
        return false;
    }

    double CountValue = 0.0;

    if (!JsonObject->TryGetNumberField(TEXT("count"), CountValue))
    {
        return false;
    }

    Count = static_cast<int32>(CountValue);

    return true;
}

void ULiveInteractionSubsystem::DisconnectFromServer()
{
    if (WebSocket.IsValid())
    {
        WebSocket->Close();
        WebSocket.Reset();
    }
}

void ULiveInteractionSubsystem::SendMessage(const FString& Message)
{
    if (WebSocket.IsValid() && WebSocket->IsConnected())
    {
        WebSocket->Send(Message);
    }
}

bool ULiveInteractionSubsystem::IsConnected() const
{
    return WebSocket.IsValid() && WebSocket->IsConnected();
}
