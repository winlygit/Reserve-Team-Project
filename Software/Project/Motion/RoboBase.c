//底盘正逆运动学算法

#include "RoboBase.h"
#include "control.h"
#include <math.h>

uint8_t RoboBase_InverseKinematics(ROBOBASE_SPEED robobase_speed, WHEEL_SPEED *wheel_speed)
{
    
    wheel_speed->FL_speed =  (robobase_speed.x + robobase_speed.y - robobase_speed.z*(BASE_HALFWIDTH + BASE_HALFLENGTH))*30/WHEEL_RADIUS/PI;
    wheel_speed->FR_speed =  (robobase_speed.x - robobase_speed.y + robobase_speed.z*(BASE_HALFWIDTH + BASE_HALFLENGTH))*30/WHEEL_RADIUS/PI;
    wheel_speed->RL_speed =  (robobase_speed.x - robobase_speed.y - robobase_speed.z*(BASE_HALFWIDTH + BASE_HALFLENGTH))*30/WHEEL_RADIUS/PI;
    wheel_speed->RR_speed =  (robobase_speed.x + robobase_speed.y + robobase_speed.z*(BASE_HALFWIDTH + BASE_HALFLENGTH))*30/WHEEL_RADIUS/PI;

    float V[4] = {wheel_speed->FL_speed , wheel_speed->FR_speed , wheel_speed->RL_speed , wheel_speed->RR_speed};
    float MAX_MEM = fabsf(V[0]);         //找到轮速最大值
    float k = 0;                         //缩放比例
    for(int i=1;i<4;i++){
        if(MAX_MEM < fabsf(V[i])){
            MAX_MEM = fabsf(V[i]);
        }
    }
    
    if(MAX_MEM > MAX_RPM){
        k = MAX_RPM/MAX_MEM;             //缩放比例
        wheel_speed->FL_speed *= k;
        wheel_speed->FR_speed *= k;
        wheel_speed->RL_speed *= k;
        wheel_speed->RR_speed *= k;
        return 0;                       //轮速超过最大值，已缩放

    }

    return 1;                           //轮速未超过最大值，正常
}

void RoboBase_ForwardKinematics(WHEEL_SPEED wheel_speed, ROBOBASE_SPEED *robobase_speed)
{
    const float L = BASE_HALFWIDTH + BASE_HALFLENGTH; // 单位：m

    const float rpm_to_mps = (PI * WHEEL_RADIUS) / 30.0f;

    float v_fl = wheel_speed.FL_speed * rpm_to_mps;
    float v_fr = wheel_speed.FR_speed * rpm_to_mps;
    float v_rl = wheel_speed.RL_speed * rpm_to_mps;
    float v_rr = wheel_speed.RR_speed * rpm_to_mps;

    robobase_speed->x = 0.25f * (v_fl + v_fr + v_rl + v_rr);
    robobase_speed->y = 0.25f * (v_fl - v_fr - v_rl + v_rr);

    if (fabsf(L) > 1e-6f) {
        robobase_speed->z = (v_fr + v_rr - v_fl - v_rl) / (4.0f * L);
    } else {
        robobase_speed->z = 0.0f;
    }
}
//设置物理速度，单位:m/s
uint8_t RoboBase_SetSpeed(ROBOBASE_SPEED robobase_speed)
{
    WHEEL_SPEED wheel_speed;
    uint8_t Fine = RoboBase_InverseKinematics(robobase_speed, &wheel_speed);
    Control_SetTarget(wheel_speed.FL_speed, wheel_speed.FR_speed, wheel_speed.RL_speed, wheel_speed.RR_speed);
    return Fine;
}
