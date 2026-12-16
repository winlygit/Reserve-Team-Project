#ifndef __TB6612_H
#define __TB6612_H

#include <stdint.h>
#include "stm32f4xx_hal.h"

#include "RoboBase.h"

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
void Motor_SetFL(int32_t pwm);
void Motor_SetFR(int32_t pwm);
void Motor_SetRL(int32_t pwm);
void Motor_SetRR(int32_t pwm);

void Motor_BrakeFL(void);
void Motor_BrakeFR(void);
void Motor_BrakeRL(void);
void Motor_BrakeRR(void);

void Motor_CoastFL(void);
void Motor_CoastFR(void);
void Motor_CoastRL(void);
void Motor_CoastRR(void);

void Motor_BrakeAll(void);
void Motor_CoastAll(void);


void Motor_DisableAll(void);
void Motor_EnableAll(void);


void Wheel_SetSpeed_test(int32_t FL_speed, int32_t FR_speed, int32_t RL_speed, int32_t RR_speed);

void Wheel_SetSpeed(WHEEL_SPEED speed);


#endif

