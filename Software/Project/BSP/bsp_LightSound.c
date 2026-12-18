#include "bsp_LightSound.h"
#include "gpio.h"

void led_on(void)
{
    HAL_GPIO_WritePin(LED_Port, LED_Pin, GPIO_PIN_RESET);
}

void led_off(void)
{
    HAL_GPIO_WritePin(LED_Port, LED_Pin, GPIO_PIN_SET);
}

void led_toggle(void)
{
    HAL_GPIO_TogglePin(LED_Port, LED_Pin);
}


void LightSound_Init(void)
{
    led_on();
}
