#include "control.h"
#include "bsp_init.h"
#include "pid.h"
#include "tim.h"



static PID s_pid_l;

static volatile float s_target_left_rpm  = 0.0f;
static volatile float s_target_right_rpm = 0.0f;
static volatile uint8_t s_estop = 0;

volatile float vl = 0;

static void control_update(void)
{
    if (s_estop)
    {
        Motor_BrakeAll();
        PID_Reset(&s_pid_l);
        return;
    }

    int32_t dl = Encoder_LeftDelta();

    vl = Encoder_LeftRPM(dl, CTRL_DT);

    float pl = PID_Update(&s_pid_l, s_target_left_rpm, vl, CTRL_DT);

    Motor_LeftSet((int32_t)pl);
}

void Control_Init(void)
{
    PID_Init(&s_pid_l, PID_KP, PID_KI, PID_KD, -PWM_MAX, PWM_MAX);

    s_target_left_rpm  = 0.0f;

    s_estop = 0;

    HAL_TIM_Base_Start_IT(&htim3);
}

void Control_SetTarget(float left_rpm)
{
    s_target_left_rpm  = left_rpm;
}

void Control_EStop(void)
{
    s_estop = 1;
}

void Control_ClearEStop(void)
{
    s_estop = 0;
}

void HAL_TIM_PeriodElapsedCallback(TIM_HandleTypeDef *htim)
{
    if (htim->Instance == TIM3)
    {
        static uint8_t count = 0;
        count++;
        if(count>=50){
            HAL_GPIO_TogglePin(GPIOC,GPIO_PIN_13);
            count = 0;
        }
        control_update();
    }
}




