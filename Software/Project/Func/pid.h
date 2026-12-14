#ifndef __PID_H
#define __PID_H

typedef struct
{
    float kp;
    float ki;
    float kd;
    float integral;
    float integral_min;
    float integral_max;
    float prev;
    float out_min;
    float out_max;
}PID;

void  PID_Init(PID *p, float kp, float ki, float kd, float out_min, float out_max);
void  PID_Reset(PID *p);
float PID_Update(PID *p, float target, float meas, float dt);

#endif


