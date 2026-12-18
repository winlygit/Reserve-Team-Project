#include "bsp_HallEncoder.h"
#include "tim.h"


Encoder encoder_FL =
{
    .htim   = &htim2,
    .cpr    = ENCODER_CPR,
    .invert = -1,//方向，1或-1
};

Encoder encoder_FR =
{
    .htim   = &htim3,
    .cpr    = ENCODER_CPR,
    .invert = -1,//方向，1或-1
};

Encoder encoder_RL =
{
    .htim   = &htim4,
    .cpr    = ENCODER_CPR,
    .invert = -1,//方向，1或-1
};

Encoder encoder_RR =
{
    //    .htim   = &htim5,////////////////////////////// / / / //////LED灯gpio重复，暂时测试led
    .cpr    = ENCODER_CPR,
    .invert = -1,//方向，1或-1
};

//初始化霍尔编码器
static void encoder_init_one(Encoder *enc)
{
    HAL_TIM_Encoder_Start(enc->htim, TIM_CHANNEL_ALL);
    __HAL_TIM_SET_COUNTER(enc->htim, 0);
    enc->last_cnt  = 0;
    enc->total_pos = 0;
}

//得到与上次调用的差值
static int32_t encoder_get_delta(Encoder *enc)
{
    uint16_t now  = __HAL_TIM_GET_COUNTER(enc->htim);
    int16_t  diff = (int16_t)(now - enc->last_cnt);
    enc->last_cnt = now;

    int32_t delta = (int32_t)diff * enc->invert;//方向
    enc->total_pos += delta;
    return delta;
}
//得到总值
static int32_t encoder_get_total(const Encoder *enc)
{
    return enc->total_pos;
}
//清零
static void encoder_reset(Encoder *enc)
{
    __HAL_TIM_SET_COUNTER(enc->htim, 0);
    enc->last_cnt  = 0;
    enc->total_pos = 0;
}
//计算转速
static float encoder_delta_to_rpm(Encoder *enc, float dt)
{
    if (dt <= 0.0f)
    {
        return 0.0f;
    }
    int32_t delta = encoder_get_delta(enc);
    return ((float)delta / enc->cpr) * (60.0f / dt);
}
//初始化
void Encoder_Init(void)
{
    encoder_init_one(&encoder_FL);
    encoder_init_one(&encoder_FR);
    encoder_init_one(&encoder_RL);
    encoder_init_one(&encoder_RR);
}

//便携函数
int32_t Encoder_DeltaFL(void)  { return encoder_get_delta(&encoder_FL);  }
int32_t Encoder_DeltaFR(void)  { return encoder_get_delta(&encoder_FR);  }
int32_t Encoder_DeltaRL(void)  { return encoder_get_delta(&encoder_RL);  }
int32_t Encoder_DeltaRR(void)  { return encoder_get_delta(&encoder_RR);  }

int32_t Encoder_TotalFL(void)  { return encoder_get_total(&encoder_FL);  }
int32_t Encoder_TotalFR(void)  { return encoder_get_total(&encoder_FR);  }
int32_t Encoder_TotalRL(void)  { return encoder_get_total(&encoder_RL);  }
int32_t Encoder_TotalRR(void)  { return encoder_get_total(&encoder_RR);  }

void    Encoder_ResetFL(void)  { encoder_reset(&encoder_FL);  }
void    Encoder_ResetFR(void)  { encoder_reset(&encoder_FR);  }
void    Encoder_ResetRL(void)  { encoder_reset(&encoder_RL);  }
void    Encoder_ResetRR(void)  { encoder_reset(&encoder_RR);  }

float   Encoder_RPMFL(float dt)  { return encoder_delta_to_rpm(&encoder_FL, dt); }
float   Encoder_RPMFR(float dt)  { return encoder_delta_to_rpm(&encoder_FR, dt); }
float   Encoder_RPMRL(float dt)  { return encoder_delta_to_rpm(&encoder_RL, dt); }
float   Encoder_RPMRR(float dt)  { return encoder_delta_to_rpm(&encoder_RR, dt); }


