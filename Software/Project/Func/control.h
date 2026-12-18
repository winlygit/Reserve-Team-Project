#ifndef __CONTROL_H
#define __CONTROL_H

#include <stdint.h>
#include "stm32f4xx_hal.h"

// 控制频率与周期
#define CTRL_FREQ_HZ        100
#define CTRL_DT             (1.0f / CTRL_FREQ_HZ)

// 速度环 PI 参数
#define PI_KP_FL              100.0f
#define PI_KI_FL              0.0f

#define PI_KP_FR              100.0f
#define PI_KI_FR              0.0f

#define PI_KP_RL              100.0f
#define PI_KI_RL              0.0f

#define PI_KP_RR              100.0f
#define PI_KI_RR              0.0f



//实际转速
extern volatile float actual_FL_rpm;
extern volatile float actual_FR_rpm;
extern volatile float actual_RL_rpm;
extern volatile float actual_RR_rpm;

void Control_Init(void);
//设置目标速度
void Control_SetTarget(float FL_rpm, float FR_rpm, float RL_rpm, float RR_rpm);
//急停
void Control_EStop(void);
void Control_ClearEStop(void);
//核心更新函数
void control_update(void);

#endif

