#ifndef __PID_H
#define __PID_H


//PID
typedef struct
{
    float kp;
    float ki;
    float kd;
    float integral;
    float integral_min;   //积分下限，自动计算
    float integral_max;   //积分上限，自动计算
    float prev;
    float out_min;
    float out_max;
}PID_Raw;

void  PID_Raw_Init(PID_Raw *p, float kp, float ki, float kd, float out_min, float out_max);
void  PID_Raw_Reset(PID_Raw *p);
float PID_Raw_Update(PID_Raw *p, float target, float meas, float dt);

//PI
typedef struct
{
    float kp;
    float ki;
    float integral;
    float integral_min;
    float integral_max;
    float out_min;
    float out_max;
}PID_PI;

void  PID_PI_Init(PID_PI *p, float kp, float ki, float out_min, float out_max);
void  PID_PI_Reset(PID_PI *p);
float PID_PI_Update(PID_PI *p, float target, float meas, float dt);

#endif


