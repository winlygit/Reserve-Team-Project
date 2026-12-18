#ifndef __BSP_LIGHTSOUND_H
#define __BSP_LIGHTSOUND_H

#include <stdint.h>
#include "stm32f4xx_hal.h"


#define LED_Port GPIOA
#define LED_Pin  GPIO_PIN_1

void led_on(void);
void led_off(void);
void led_toggle(void);

void LightSound_Init(void);

#endif

