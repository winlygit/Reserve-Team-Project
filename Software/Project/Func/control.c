#include "control.h"
#include "bsp_init.h"
#include "pid.h"
#include "tim.h"



static PID_PI s_pi_FL;
static PID_PI s_pi_FR;
static PID_PI s_pi_RL;
static PID_PI s_pi_RR;

static volatile float target_FL_rpm  = 0.0f;
static volatile float target_FR_rpm  = 0.0f;
static volatile float target_RL_rpm  = 0.0f;
static volatile float target_RR_rpm  = 0.0f;

static volatile uint8_t s_estop = 0;

volatile float  actual_FL_rpm  = 0.0f;
volatile float  actual_FR_rpm  = 0.0f;
volatile float  actual_RL_rpm  = 0.0f;
volatile float  actual_RR_rpm  = 0.0f;



void Control_Init(void)
{
    PID_PI_Init(&s_pi_FL, PI_KP_FL, PI_KI_FL, -PWM_MAX, PWM_MAX);
    PID_PI_Init(&s_pi_FR, PI_KP_FR, PI_KI_FR, -PWM_MAX, PWM_MAX);
    PID_PI_Init(&s_pi_RL, PI_KP_RL, PI_KI_RL, -PWM_MAX, PWM_MAX);
    PID_PI_Init(&s_pi_RR, PI_KP_RR, PI_KI_RR, -PWM_MAX, PWM_MAX);
    
    target_FL_rpm = 0.0f;
    target_FR_rpm = 0.0f;
    target_RL_rpm = 0.0f;
    target_RR_rpm = 0.0f;

    s_estop = 0;

    HAL_TIM_Base_Start_IT(&htim7);
}

void Control_SetTarget(float FL_rpm, float FR_rpm, float RL_rpm, float RR_rpm)
{
    target_FL_rpm = FL_rpm;
    target_FR_rpm = FR_rpm;
    target_RL_rpm = RL_rpm;
    target_RR_rpm = RR_rpm;
}

void Control_EStop(void)
{
    s_estop = 1;
}

void Control_ClearEStop(void)
{
    s_estop = 0;
}

void control_update(void)
{
    if (s_estop)
    {
        Motor_BrakeAll();
        PID_PI_Reset(&s_pi_FL);
        PID_PI_Reset(&s_pi_FR);
        PID_PI_Reset(&s_pi_RL);
        PID_PI_Reset(&s_pi_RR);
        return;
    }

    actual_FL_rpm = Encoder_RPMFL(CTRL_DT);
    actual_FR_rpm = Encoder_RPMFR(CTRL_DT);
    actual_RL_rpm = Encoder_RPMRL(CTRL_DT);
    actual_RR_rpm = Encoder_RPMRR(CTRL_DT);

    float FL_value = PID_PI_Update(&s_pi_FL, target_FL_rpm, actual_FL_rpm, CTRL_DT);
    float FR_value = PID_PI_Update(&s_pi_FR, target_FR_rpm, actual_FR_rpm, CTRL_DT);
    float RL_value = PID_PI_Update(&s_pi_RL, target_RL_rpm, actual_RL_rpm, CTRL_DT);
    float RR_value = PID_PI_Update(&s_pi_RR, target_RR_rpm, actual_RR_rpm, CTRL_DT);

    Motor_SetFL((int32_t)FL_value);
    Motor_SetFR((int32_t)FR_value);
    Motor_SetRL((int32_t)RL_value);
    Motor_SetRR((int32_t)RR_value);
}



