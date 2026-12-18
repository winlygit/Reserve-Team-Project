
#include "user_task_led.h"

#include "user_task_uart.h"

void LedTask(void *argument)
{
  /* USER CODE BEGIN function_task0 */
  /* Infinite loop */
  for(;;)
  {
      led_toggle();
//      log_printf("LED Toggled!");
      osDelay(500);
  }
  /* USER CODE END function_task0 */
}

