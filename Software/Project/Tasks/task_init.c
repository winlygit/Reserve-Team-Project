#include "task_init.h"

#include "user_task_led.h"
#include "user_task_uart.h"
#include "user_task_parse.h"

//队列

osMessageQueueId_t LogPrintfHandle;
const osMessageQueueAttr_t LogPrintf_attributes = {
  .name = "LogPrintf"
};

osMessageQueueId_t CmdRxHandle;
const osMessageQueueAttr_t CmdRx_attributes = {
  .name = "CmdRx"
};

//streamBuffer
StreamBufferHandle_t UartRxSB;


//任务
osThreadId_t LedTaskHandle;
const osThreadAttr_t LedTask_attributes = {
  .name = "LedTask",
  .stack_size = 128 * 4,
  .priority = (osPriority_t) osPriorityNormal,
};

osThreadId_t UartTxTaskHandle;
const osThreadAttr_t UartTxTask_attributes = {
    .name       = "UartTxTask",
    .stack_size = 1024,
    .priority   = osPriorityBelowNormal,
};

osThreadId_t UartRxTaskHandle;
static const osThreadAttr_t UartRxTask_attributes = {
    .name       = "UartRxTask",
    .stack_size = 2048,
    .priority   = osPriorityAboveNormal,
};

osThreadId_t DataParseTaskHandle;
static const osThreadAttr_t DataParseTask_attributes = {
    .name       = "DataParseTask",
    .stack_size = 1024,
    .priority   = osPriorityAboveNormal,
};



void USER_FREERTOS_Init(void) {
    /* USER CODE BEGIN Init */
    UartRxSB = xStreamBufferCreate(RX_SB_SIZE, 1);
    /* USER CODE END Init */

    /* USER CODE BEGIN RTOS_MUTEX */
    /* add mutexes, ... */
    /* USER CODE END RTOS_MUTEX */

    /* USER CODE BEGIN RTOS_SEMAPHORES */
    /* add semaphores, ... */
    /* USER CODE END RTOS_SEMAPHORES */

    /* USER CODE BEGIN RTOS_TIMERS */
    /* start timers, add new ones, ... */
    /* USER CODE END RTOS_TIMERS */

    /* USER CODE BEGIN RTOS_QUEUES */
    LogPrintfHandle = osMessageQueueNew(LOG_QUEUE_LEN, sizeof(LogMsg_t), &LogPrintf_attributes);
    CmdRxHandle     = osMessageQueueNew(CMD_QUEUE_LEN, sizeof(CmdMsg_t), &CmdRx_attributes);
    /* USER CODE END RTOS_QUEUES */

    /* Create the thread(s) */
    LedTaskHandle    = osThreadNew(LedTask,    NULL, &LedTask_attributes);
    UartTxTaskHandle = osThreadNew(UartTxTask, NULL, &UartTxTask_attributes);
    UartRxTaskHandle = osThreadNew(UartRxTask, NULL, &UartRxTask_attributes);
    DataParseTaskHandle = osThreadNew(DataParseTask, NULL, &DataParseTask_attributes);

    /* USER CODE BEGIN RTOS_EVENTS */
    /* add events, ... */
    /* USER CODE END RTOS_EVENTS */

}

