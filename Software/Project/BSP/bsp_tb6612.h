#ifndef __TB6612_H
#define __TB6612_H

#include <stdint.h>
#include "stm32f4xx_hal.h"

/*==========配置==========*/
//PWM配置
#define PWM_MAX        7200//AutoReload Value
#define PWM_DEADZONE   200//DeadZone

//motorset Struct
typedef struct {
    TIM_HandleTypeDef *htim;         //定时器
    uint32_t           pwm_channel;
    int8_t             invert;       //方向，1或-1
    GPIO_TypeDef      *in1_port;
    uint16_t           in1_pin;
    GPIO_TypeDef      *in2_port;
    uint16_t           in2_pin;
} MotorConfig;

//STBY引脚
#define STBY_PORT      GPIOA
#define STBY_PIN       GPIO_PIN_8

/*==========API==========*/
void Motor_Init(void);
void Motor_SetDuty(const MotorConfig *cfg, int32_t pwm);
void Motor_Brake(const MotorConfig *cfg);
void Motor_Coast(const MotorConfig *cfg);

//便捷封装
void Motor_LeftSet(int32_t pwm);
void Motor_RightSet(int32_t pwm);
/*add motors...*/
void Motor_LeftBrake(void);
void Motor_RightBrake(void);
/*add motors...*/
void Motor_LeftCoast(void);
void Motor_RightCoast(void);
/*add motors...*/
void Motor_BrakeAll(void);
void Motor_CoastAll(void);


void Motor_DisableAll(void);
void Motor_EnableAll(void);

#endif

