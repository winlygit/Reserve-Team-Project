#ifndef __HALLENCODER_H
#define __HALLENCODER_H

#include <stdint.h>
#include "stm32f4xx_hal.h"

#define ENCODER_PPR        13.0f                                      //霍尔传感器线数
#define ENCODER_QUAD       4                                          //软件倍数
#define GEAR_RATIO         30.0f                                      //电机减速比
#define ENCODER_CPR        (ENCODER_PPR * ENCODER_QUAD * GEAR_RATIO)  //一圈脉冲数

//编码器配置
typedef struct
{
    TIM_HandleTypeDef *htim;      //定时器
    float              cpr;       //一圈脉冲数
    int8_t             invert;    //翻转 1 or -1
    uint16_t           last_cnt;  //上一次计数位置
    int32_t            total_pos; //总计数
}Encoder;

void Encoder_Init(void);

//便携函数
int32_t Encoder_DeltaFL(void);
int32_t Encoder_DeltaFR(void);
int32_t Encoder_DeltaRL(void);
int32_t Encoder_DeltaRR(void);

int32_t Encoder_TotalFL(void);
int32_t Encoder_TotalFR(void);
int32_t Encoder_TotalRL(void);
int32_t Encoder_TotalRR(void);

void Encoder_ResetFL(void);
void Encoder_ResetFR(void);
void Encoder_ResetRL(void);
void Encoder_ResetRR(void);

float Encoder_RPMFL(float dt);
float Encoder_RPMFR(float dt);
float Encoder_RPMRL(float dt);
float Encoder_RPMRR(float dt);



#endif

