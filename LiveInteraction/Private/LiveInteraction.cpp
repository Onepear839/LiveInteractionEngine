// Copyright Epic Games, Inc. All Rights Reserved.

#include "LiveInteraction.h"

#define LOCTEXT_NAMESPACE "FLiveInteractionModule"

void FLiveInteractionModule::StartupModule()
{
    UE_LOG(
        LogTemp,
        Warning,
        TEXT("========== LiveInteraction 插件模块已加载 ==========")
    );
}

void FLiveInteractionModule::ShutdownModule()
{
    UE_LOG(
        LogTemp,
        Warning,
        TEXT("========== LiveInteraction 插件模块已卸载 ==========")
    );
}

#undef LOCTEXT_NAMESPACE

IMPLEMENT_MODULE(FLiveInteractionModule, LiveInteraction)