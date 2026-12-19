
#include "user_task_led.h"
#include "user_task_uart.h"


uint8_t sta = 0;

void frame_parse(CmdMsg_t data)
{
    sta = data.payload[0];
    switch(sta){
        case 0x00: led_on();flag = 0;break;
        case 0x01: led_off();flag = 0;break;
        case 0x02: flag =1;break;
    }
}



void DataParseTask(void *argument)
{
  /* USER CODE BEGIN function_task0 */
    CmdMsg_t cmd;
  /* Infinite loop */
  for(;;)
  {
      if(osMessageQueueGet(CmdRxHandle, &cmd, NULL, osWaitForever) == osOK){
          frame_parse(cmd);
          
      }
  }
  /* USER CODE END function_task0 */
}

