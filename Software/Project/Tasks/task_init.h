#ifndef __TASK_INIT_H
#define __TASK_INIT_H

#include "FreeRTOS.h"
#include "cmsis_os.h"
#include "bsp_init.h"
#include "stream_buffer.h"


void USER_FREERTOS_Init(void);


extern osMessageQueueId_t LogPrintfHandle;
#endif


