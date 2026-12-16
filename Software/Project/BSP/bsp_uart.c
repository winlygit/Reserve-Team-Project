#include "bsp_uart.h"
#include "usart.h"

void BSP_Printf_SendByte(uint8_t ch)
{
    HAL_UART_Transmit(&huart1, &ch, 1,HAL_MAX_DELAY);
}

