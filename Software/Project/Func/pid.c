#include "pid.h"


//完整PID算法

void PID_Raw_Init(PID_Raw *p, float kp, float ki, float kd, float out_min, float out_max)
{
    p->kp = kp;
    p->ki = ki;
    p->kd = kd;
    p->integral  = 0.0f;
    p->prev = 0.0f;
    p->out_min = out_min;
    p->out_max = out_max;

    // 积分限幅
    if (ki > 1e-6f)
    {
        p->integral_min = out_min / ki;
        p->integral_max = out_max / ki;
    }
    else
    {
        p->integral_min = 0.0f;
        p->integral_max = 0.0f;
    }
}

void PID_Raw_Reset(PID_Raw *p)
{
    p->integral  = 0.0f;
    p->prev = 0.0f;
}

float PID_Raw_Update(PID_Raw *p, float target, float actual, float dt)
{
    if (dt <= 0.0f)
    {
        return 0.0f;
    }

    float err = target - actual;
    float P = p->kp * err;

    p->integral += err * dt;
    if (p->integral > p->integral_max) p->integral = p->integral_max;
    if (p->integral < p->integral_min) p->integral = p->integral_min;
    float I = p->ki * p->integral;

    float D = -p->kd * (actual - p->prev) / dt;
    p->prev = actual;

    float out = P + I + D;
    if (out > p->out_max) out = p->out_max;
    if (out < p->out_min) out = p->out_min;

    return out;
}


//只有PI的PID算法

void PID_PI_Init(PID_PI *p, float kp, float ki, float out_min, float out_max)
{
    p->kp = kp;
    p->ki = ki;
    p->integral  = 0.0f;
    p->out_min = out_min;
    p->out_max = out_max;

    // 积分限幅
    if (ki > 1e-6f)
    {
        p->integral_min = out_min / ki;
        p->integral_max = out_max / ki;
    }
    else
    {
        p->integral_min = 0.0f;
        p->integral_max = 0.0f;
    }
}

void PID_PI_Reset(PID_PI *p)
{
    p->integral  = 0.0f;
}

float PID_PI_Update(PID_PI *p, float target, float actual, float dt)
{
    if (dt <= 0.0f)
    {
        return 0.0f;
    }

    float err = target - actual;
    float P = p->kp * err;

    p->integral += err * dt;
    if (p->integral > p->integral_max) p->integral = p->integral_max;
    if (p->integral < p->integral_min) p->integral = p->integral_min;
    float I = p->ki * p->integral;

    float out = P + I ;
    if (out > p->out_max) out = p->out_max;
    if (out < p->out_min) out = p->out_min;

    return out;
}

