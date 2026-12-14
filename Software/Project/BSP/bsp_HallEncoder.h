#ifndef __HALLENCODER_H
#define __HALLENCODER_H

#include <stdint.h>
#include "stm32f4xx_hal.h"

#define ENCODER_PPR        13.0f  //霍尔传感器线数
#define ENCODER_QUAD       4      //软件倍数
#define GEAR_RATIO         30.0f  //电机减速比
#define ENCODER_CPR        (ENCODER_PPR * ENCODER_QUAD * GEAR_RATIO)  //一圈脉冲数

typedef struct
{
    TIM_HandleTypeDef *htim;
    float              cpr;
    int8_t             invert;
    uint16_t           last_cnt;
    int32_t            total_pos;
} Encoder;

extern Encoder s_encoder_left;
void Encoder_Init(void);

int32_t Encoder_LeftDelta(void);

int32_t Encoder_LeftTotal(void);

void    Encoder_LeftReset(void);

float   Encoder_LeftRPM(int32_t delta, float dt);


#endif

