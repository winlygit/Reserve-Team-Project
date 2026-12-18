#ifndef __USER_UARTTASK_H__
#define __USER_UARTTASK_H__

#include "task_init.h"

#define LOG_MAX_LEN   64   //单条日志最大字节数
#define LOG_QUEUE_LEN 8    //队列深度

//发送
typedef struct {
    uint16_t len;
    char     data[LOG_MAX_LEN];
} LogMsg_t;

void log_printf(const char *fmt, ...) __attribute__((format(printf, 1, 2)));

//数据帧
#define CMD_QUEUE_LEN   8
#define CMD_MAX_PAYLOAD 64

typedef struct {
    uint8_t id;
    uint8_t len;
    uint8_t payload[CMD_MAX_PAYLOAD];
} CmdMsg_t;

extern osMessageQueueId_t CmdRxHandle;

//接收
#define RX_DMA_SIZE     256
#define RX_SB_SIZE      512

extern StreamBufferHandle_t UartRxSB;


void UartRxTask(void *argument);
void UartTxTask(void *argument);


#endif

