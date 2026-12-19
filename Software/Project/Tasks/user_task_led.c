
#include "user_task_led.h"

#include "user_task_uart.h"

uint8_t flag = 0;

void LedTask(void *argument)
{
  /* USER CODE BEGIN function_task0 */
  /* Infinite loop */
  for(;;)
  {
      if(flag){
      led_toggle();
//      log_printf("LED Toggled!");
      osDelay(500);
      }
      osDelay(1);
  }
  /* USER CODE END function_task0 */
}

