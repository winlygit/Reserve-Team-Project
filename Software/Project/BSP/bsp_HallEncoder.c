#include "bsp_HallEncoder.h"
#include "tim.h"


Encoder s_encoder_left =
{
    .htim   = &htim2,
    .cpr    = ENCODER_CPR,
    .invert = -1,//方向，1或-1
};

//初始化传感器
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
static float encoder_delta_to_rpm(const Encoder *enc, int32_t delta, float dt)
{
    if (dt <= 0.0f)
    {
        return 0.0f;
    }
    return ((float)delta / enc->cpr) * (60.0f / dt);
}
//初始化
void Encoder_Init(void)
{
    encoder_init_one(&s_encoder_left);
}

//便携函数
int32_t Encoder_LeftDelta(void)  { return encoder_get_delta(&s_encoder_left);  }
/*add encoders...*/
int32_t Encoder_LeftTotal(void)  { return encoder_get_total(&s_encoder_left);  }
/*add encoders...*/
void Encoder_LeftReset(void)  { encoder_reset(&s_encoder_left);  }
/*add encoders...*/
float Encoder_LeftRPM(int32_t delta, float dt)  { return encoder_delta_to_rpm(&s_encoder_left,  delta, dt); }
/*add encoders...*/

