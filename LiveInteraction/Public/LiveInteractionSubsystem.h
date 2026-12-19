
#pragma once

#include "CoreMinimal.h"
#include "Subsystems/GameInstanceSubsystem.h"
#include "LiveInteractionSubsystem.generated.h"

DECLARE_DYNAMIC_MULTICAST_DELEGATE(FOnLiveInteractionConnected);

DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam(
    FOnLiveInteractionMessageReceived,
    const FString&,
    Message
);

DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam(
    FOnLiveInteractionConnectionError,
    const FString&,
    Error
);

class IWebSocket;

UCLASS(BlueprintType)
class LIVEINTERACTION_API ULiveInteractionSubsystem
    : public UGameInstanceSubsystem
{
    GENERATED_BODY()

public:

    virtual void Deinitialize() override;

    UFUNCTION(BlueprintCallable, Category = "Live Interaction")
    void ConnectToServer(const FString& ServerURL);

    UFUNCTION(BlueprintCallable, Category = "Live Interaction")
    void DisconnectFromServer();

    UFUNCTION(BlueprintCallable, Category = "Live Interaction")
    void SendMessage(const FString& Message);
    
    UFUNCTION(BlueprintCallable, Category = "Live Interaction")
    bool ParseGiftMessage(
        const FString& JsonString,
        FString& Username,
        FString& Giftname,
        int32& Count
    );

    UFUNCTION(BlueprintPure, Category = "Live Interaction")
    bool IsConnected() const;

    UPROPERTY(BlueprintAssignable, Category = "Live Interaction")
    FOnLiveInteractionConnected OnConnected;

    UPROPERTY(BlueprintAssignable, Category = "Live Interaction")
    FOnLiveInteractionMessageReceived OnMessageReceived;

    UPROPERTY(BlueprintAssignable, Category = "Live Interaction")
    FOnLiveInteractionConnectionError OnConnectionError;

private:

    TSharedPtr<IWebSocket> WebSocket;
};
