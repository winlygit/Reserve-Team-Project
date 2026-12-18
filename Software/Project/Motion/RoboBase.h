#ifndef __ROBOBASE_H
#define __ROBOBASE_H


#include <stdint.h>
#include "stm32f4xx_hal.h"

#define PI 3.14159f
#define MAX_RPM 250.0f          //最大转速，单位：rpm
#define WHEEL_RADIUS 0.02f      //轮子半径，单位：m
#define BASE_HALFWIDTH   0.2f   //底盘半宽，单位：m
#define BASE_HALFLENGTH  0.2f   //底盘半长，单位：m


typedef struct{
    float x,y,z;
}ROBOBASE_SPEED;                //单位：m/s  or rad/s

typedef struct{
    float FL_speed;
    float FR_speed;
    float RL_speed;
    float RR_speed;
}WHEEL_SPEED;                   //单位：rpm

uint8_t RoboBase_InverseKinematics(ROBOBASE_SPEED robobase_speed, WHEEL_SPEED *wheel_speed);
void    RoboBase_ForwardKinematics(WHEEL_SPEED wheel_speed, ROBOBASE_SPEED *robobase_speed);
uint8_t RoboBase_SetSpeed(ROBOBASE_SPEED robobase_speed);          //设置物理速度，单位:m/s 

#endif


