#ifndef __CONTROL_H
#define __CONTROL_H

#include <stdint.h>
#include "stm32f4xx_hal.h"

// 控制频率与周期
#define CTRL_FREQ_HZ        100
#define CTRL_DT             (1.0f / CTRL_FREQ_HZ)

// 速度环 PID 初值
#define PID_KP              100.0f
#define PID_KI              0.0f
#define PID_KD              0.0f

extern volatile float vl;
void Control_Init(void);

void Control_SetTarget(float left_rpm);
void Control_EStop(void);
void Control_ClearEStop(void);

#endif

